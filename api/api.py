"""
FastAPI Backend Server

This module provides a REST API for the MCQ generation system using FastAPI.
It exposes endpoints for generating questions and health checks.

Endpoints:
    GET /health: Health check endpoint
    POST /generate: Generate MCQs from a document

The API handles:
- Request validation using Pydantic models
- CORS middleware for cross-origin requests
- Qdrant initialization on startup
- Error handling and logging

Models:
    GenerateRequest: Pydantic model for /generate endpoint request body
"""

import asyncio
import queue
import threading
from contextlib import asynccontextmanager
from typing import Dict, Optional, Set

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from pydantic import BaseModel, HttpUrl
from core.qdrant_store import init_collection
from core.logger import get_logger
from pipeline import run_pipeline
from fastapi.middleware.cors import CORSMiddleware

logger = get_logger("api")

_progress_loop: Optional[asyncio.AbstractEventLoop] = None


class ProgressHub:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._connections: Dict[str, Set[WebSocket]] = {}

    async def connect(self, knowledge_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        with self._lock:
            self._connections.setdefault(knowledge_id, set()).add(websocket)

    async def disconnect(self, knowledge_id: str, websocket: WebSocket) -> None:
        with self._lock:
            conns = self._connections.get(knowledge_id)
            if not conns:
                return
            conns.discard(websocket)
            if not conns:
                self._connections.pop(knowledge_id, None)

    def _snapshot(self, knowledge_id: str) -> list[WebSocket]:
        with self._lock:
            return list(self._connections.get(knowledge_id, set()))

    async def broadcast(self, knowledge_id: str, payload: dict) -> None:
        for ws in self._snapshot(knowledge_id):
            try:
                await ws.send_json(payload)
            except Exception:
                await self.disconnect(knowledge_id, ws)

    def broadcast_sync(self, knowledge_id: str, payload: dict) -> None:
        if _progress_loop is None:
            return
        asyncio.run_coroutine_threadsafe(
            self.broadcast(knowledge_id, payload),
            _progress_loop,
        )


progress_hub = ProgressHub()


# ---------------------------------------------------------------------------
# Job Queue  (FIFO, single background worker thread)
# ---------------------------------------------------------------------------

class JobState:
    """Tracks queue/lifecycle state for one knowledgeId job."""

    def __init__(self, knowledge_id: str, workflow_id: str, url: str, no: int) -> None:
        self.knowledge_id    = knowledge_id
        self.workflow_id     = workflow_id
        self.url             = url
        self.no              = no
        self.status          = "received"
        self.percent         = 0
        self.queue_position: Optional[int] = None


class JobQueue:
    """
    Thread-safe FIFO queue. One background daemon thread processes jobs
    sequentially; all others wait with status "queued".
    """

    def __init__(self) -> None:
        self._q: queue.Queue              = queue.Queue()
        self._lock                        = threading.Lock()
        self._states: Dict[str, JobState] = {}
        self._waiting: list[str]          = []
        self._worker                      = threading.Thread(target=self._run, daemon=True)
        self._worker.start()

    def enqueue(self, state: JobState, task_fn) -> None:
        with self._lock:
            self._states[state.knowledge_id] = state
            self._waiting.append(state.knowledge_id)
            self._q.put((state, task_fn))
        self._broadcast_queue_positions()

    def get_state(self, knowledge_id: str) -> Optional[JobState]:
        with self._lock:
            return self._states.get(knowledge_id)

    def _broadcast_queue_positions(self) -> None:
        with self._lock:
            waiting_snapshot = list(self._waiting)
            states_snapshot  = dict(self._states)
        for idx, kid in enumerate(waiting_snapshot):
            state = states_snapshot.get(kid)
            if state is None:
                continue
            state.queue_position = idx + 1
            state.status = "queued"
            progress_hub.broadcast_sync(kid, {
                "type":          "queued",
                "status":        "queued",
                "knowledgeId":   state.knowledge_id,
                "workflowId":    state.workflow_id,
                "url":           state.url,
                "no":            state.no,
                "percent":       0,
                "queuePosition": state.queue_position,
            })

    def _run(self) -> None:
        while True:
            state, task_fn = self._q.get()
            kid = state.knowledge_id
            with self._lock:
                if kid in self._waiting:
                    self._waiting.remove(kid)
            self._broadcast_queue_positions()
            try:
                task_fn(state)
            except Exception as exc:
                logger.error(f"❌ Worker error for knowledgeId={kid}: {exc}")
            finally:
                self._q.task_done()


job_queue = JobQueue()


class GenerateRequest(BaseModel):
    """
    Request model for MCQ generation endpoint.
    
    Attributes:
        s3_url (HttpUrl): URL of the document to process
        easy (int): Number of Easy difficulty questions to generate (default: 0)
        medium (int): Number of Medium difficulty questions to generate (default: 0)
        hard (int): Number of Hard difficulty questions to generate (default: 0)
        workflowId (str): Unique workflow identifier
        subjectId (str): Subject ID (numeric string)
        userId (str): User ID who is generating the questions
        knowledgeId (str): Knowledge base identifier
        subject (str): Subject name (e.g., "Chemistry", "Physics")
        grade (str): Grade/level (e.g., "10th", "12th")
    """
    s3_url:  HttpUrl
    easy:    int = 0
    medium:  int = 0
    hard:    int = 0

    workflowId:  str
    subjectId:   str
    userId:      str
    knowledgeId: str
    subject:     str
    grade:       str


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _progress_loop
    _progress_loop = asyncio.get_running_loop()
    logger.info("🚀 API starting up")
    try:
        init_collection()
    except Exception as e:
        logger.error(f"❌ Qdrant init failed on startup: {e}")
    yield
    logger.info("🛑 API shutting down")
    _progress_loop = None


app = FastAPI(title="AI MCQ Generator API", version="2.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    """
    Health check endpoint.
    
    Returns:
        dict: Status dictionary with "ok" status
        
    Example:
        >>> GET /health
        {"status": "ok"}
    """
    return {"status": "ok"}


@app.get("/queue/status/{knowledge_id}")
def queue_status(knowledge_id: str) -> dict:
    """
    Poll current status for a knowledgeId without a WebSocket.

    Returns:
        {
            "status":        "received" | "queued" | "processing" | "completed" | "error" | "unknown",
            "knowledgeId":   str,
            "percent":       int,
            "queuePosition": int | None,
        }
    """
    state = job_queue.get_state(knowledge_id)
    if state is None:
        return {"status": "unknown", "knowledgeId": knowledge_id, "percent": 0, "queuePosition": None}
    return {
        "status":        state.status,
        "knowledgeId":   state.knowledge_id,
        "percent":       state.percent,
        "queuePosition": state.queue_position,
    }


@app.websocket("/ws/progress/{knowledge_id}")
async def ws_progress(websocket: WebSocket, knowledge_id: str) -> None:
    await progress_hub.connect(knowledge_id, websocket)

    # Push current state snapshot to a client that connects mid-job
    state = job_queue.get_state(knowledge_id)
    if state is not None:
        try:
            await websocket.send_json({
                "type":          state.status,
                "status":        state.status,
                "knowledgeId":   state.knowledge_id,
                "workflowId":    state.workflow_id,
                "url":           state.url,
                "no":            state.no,
                "percent":       state.percent,
                "queuePosition": state.queue_position,
            })
        except Exception:
            pass

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        await progress_hub.disconnect(knowledge_id, websocket)
    except Exception:
        await progress_hub.disconnect(knowledge_id, websocket)


@app.post("/generate")
def generate(req: GenerateRequest) -> dict:
    """
    Generate MCQs from a document.
    
    This endpoint processes a document and generates multiple choice
    questions based on the content. It validates the request, calls the
    pipeline, and returns comprehensive results.
    
    Args:
        req (GenerateRequest): Request body containing document URL, question counts,
                              and metadata
    
    Returns:
        dict: Result dictionary containing:
            - workflowId (str): Workflow identifier
            - total_generated (int): Total questions generated
            - topicId (str): MongoDB topic ObjectId
            - subtopics (dict): Subtopic name to ObjectId mapping
            - topic_summary (dict): Questions per topic
            - bloom_summary (dict): Questions per Bloom's level
            - errors (list[str]): Error/warning messages
            - questions (list[dict]): Generated questions (for preview)
            - status (str): Status of the request (e.g., "queued")
            - percentage (int): Current process percentage
            - knowledgeId (str): Knowledge base identifier
    
    Raises:
        HTTPException: 400 if validation fails (e.g., all counts are 0)
        HTTPException: 500 if pipeline execution fails
        
    Example Request:
        POST /generate
        {
            "s3_url": "https://example.com/doc.pdf",
            "easy": 20,
            "medium": 20,
            "hard": 10,
            "workflowId": "abc123",
            "subjectId": "2",
            "subject": "Chemistry",
            "userId": "1",
            "knowledgeId": "kb123",
            "grade": "10th"
        }
    """
    logger.info(f"📥 /generate called for knowledgeId={req.knowledgeId}: {req.model_dump()}")

    if req.easy + req.medium + req.hard == 0:
        raise HTTPException(
            status_code=400,
            detail="At least one of easy / medium / hard must be greater than 0",
        )

    # ── Broadcast "received" (0%) immediately on request arrival ──────────
    total_target = req.easy + req.medium + req.hard
    state = JobState(
        knowledge_id=req.knowledgeId,
        workflow_id=req.workflowId,
        url=str(req.s3_url),
        no=total_target,
    )
    state.status  = "received"
    state.percent = 0
    progress_hub.broadcast_sync(req.knowledgeId, {
        "type":          "received",
        "status":        "received",
        "knowledgeId":   req.knowledgeId,
        "workflowId":    req.workflowId,
        "url":           str(req.s3_url),
        "no":            total_target,
        "percent":       0,
        "queuePosition": None,
    })

    def task(s: JobState) -> None:
        # ── Broadcast "processing" (5%) when dequeued ─────────────────
        s.status         = "processing"
        s.percent        = 5
        s.queue_position = None
        progress_hub.broadcast_sync(req.knowledgeId, {
            "type":          "processing",
            "status":        "processing",
            "knowledgeId":   req.knowledgeId,
            "workflowId":    req.workflowId,
            "url":           str(req.s3_url),
            "no":            total_target,
            "percent":       5,
            "queuePosition": None,
        })

        # ── Everything below is identical to the original generate() ──

        metadata = {
            "workflowId":  req.workflowId,
            "subjectId":   req.subjectId,
            "userId":      req.userId,
            "knowledgeId": req.knowledgeId,
            "subject":     req.subject,
        }

        last_percent = -1

        def progress_cb(generated: int, target: int) -> None:
            nonlocal last_percent
            percent = int(round((generated / target) * 100)) if target > 0 else 0
            if percent == last_percent:
                return
            last_percent = percent
            s.percent = percent
            
            logger.info(f"⏳ Progress for knowledgeId={req.knowledgeId}: {percent}% done ({generated}/{target})")

            progress_hub.broadcast_sync(req.knowledgeId, {
                "type":        "progress",
                "knowledgeId": req.knowledgeId,
                "generated":   generated,
                "target":      target,
                "percent":     percent,
            })

        try:
            result = run_pipeline(
                s3_url=str(req.s3_url),
                easy_n=req.easy,
                medium_n=req.medium,
                hard_n=req.hard,
                grade=req.grade,          # ✅ PASS GRADE
                subject=req.subject,      # ✅ PASS SUBJECT
                metadata=metadata,
                progress_cb=progress_cb,
            )
        except Exception as e:
            logger.error(f"❌ Pipeline error for knowledgeId={req.knowledgeId}: {e}")
            progress_hub.broadcast_sync(req.knowledgeId, {
                "type":       "error",
                "knowledgeId": req.knowledgeId,
                "message":    str(e),
            })
            return

        total_generated = result.get("total_generated", 0)
        final_percent = int(round((total_generated / total_target) * 100)) if total_target > 0 else 100
        s.status  = "completed"
        s.percent = final_percent
        progress_hub.broadcast_sync(req.knowledgeId, {
            "type":      "complete",
            "knowledgeId": req.knowledgeId,
            "generated": total_generated,
            "target":    total_target,
            "percent":   final_percent,
            "errors":    len(result.get("errors", [])),
        })

        error_count = len(result.get("errors", []))
        status = "Success" if error_count == 0 else "Failed"

        logger.info(
            f"✅ /generate completed | knowledgeId={req.knowledgeId} "
            f"total={total_generated} errors={error_count}"
        )

    # Enqueue and return immediately (asynchronous behaviour)
    job_queue.enqueue(state, task)

    return {
        "status": "queued",
        "percentage": 0,
        "knowledgeId": req.knowledgeId
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)