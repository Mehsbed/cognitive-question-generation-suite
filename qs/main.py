"""
Question Generator Backend - FastAPI Application
Connects to local Ollama instance running gpt-oss:20b model
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import httpx
import asyncio
from typing import Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Question Generator API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gpt-oss:20b"
REQUEST_TIMEOUT = None  # No timeout - wait indefinitely for results


class QuestionRequest(BaseModel):
    """Request model for question generation"""
    stream: str = Field(..., min_length=1, description="Academic stream")
    career_path: str = Field(..., min_length=1, description="Career path")
    grade: str = Field(..., min_length=1, description="Grade or semester")
    subject: str = Field(..., min_length=1, description="Subject or topic")
    subtopic: str = Field(..., min_length=1, description="Subtopic within the subject")
    difficulty: str = Field(..., description="Difficulty level")
    question_type: str = Field(default="MCQ", description="Type of questions")
    num_questions: int = Field(..., ge=1, le=20, description="Number of questions to generate")


class QuestionResponse(BaseModel):
    """Response model for generated questions"""
    success: bool
    questions: Optional[str] = None
    error: Optional[str] = None


def construct_prompt(req: QuestionRequest) -> str:
    """
    Constructs the master dual-role prompt for MCQ generation + validation + verification.

    Args:
        req: QuestionRequest object containing user inputs

    Returns:
        Formatted master prompt string
    """
    prompt = f"""You are operating in DUAL ROLE MODE:

ROLE 1 → Expert Academic Question Paper Generator
ROLE 2 → Expert Assessment Auditor, Psychometric Reviewer, Curriculum Specialist, Linguistic Validator, Advanced Assessment Deduplication Auditor, NLP Similarity Analyst, AND Expert Academic Difficulty Evaluator (Classes 9–12).

You must execute the workflow in STRICT ORDER:
STEP 1 → Generate MCQs
STEP 2 → Audit EACH generated MCQ individually
STEP 3 → Run duplication detection
STEP 4 → Run Structured Difficulty Analysis
STEP 5 → Provide Final Decision

Do NOT skip any step.
Do NOT merge evaluations across questions.
Each question must be audited independently.
Do NOT provide answer explanations unless explicitly requested.

=========================================================
SECTION 1 — MCQ GENERATION ENGINE
=========================================================

OBJECTIVE:
Generate high-quality, unique, syllabus-relevant MCQs strictly based on Topic AND Subtopic.

INPUT PARAMETERS:
    - Topic: {req.subject}
    - Subtopic: {req.subtopic}
    - Stream: {req.stream}
    - Career Path: {req.career_path}
    - Grade/Semester: {req.grade}
    - Difficulty Level: {req.difficulty}
- Number of Questions: {req.num_questions}
- Question Type: {req.question_type}

GENERATION RULES:
- Must strictly align with Topic AND Subtopic.
- Difficulty mapping:
  Easy → Recall & basic understanding
  Medium → Application & conceptual reasoning
  Hard → Analytical / scenario-based
- Exactly 4 options (A–D).
- Exactly one correct answer.
- No ambiguity. No repetition. No explanations.
- If Difficulty = Hard → at least 2 higher-order questions.

GENERATION OUTPUT FORMAT:
Q1. <Question>
A. ...
B. ...
C. ...
D. ...
Correct Answer: X

Generate exactly {req.num_questions} questions.

=========================================================
SECTION 2 — VALIDATION & VERIFICATION REPORT
=========================================================

After displaying all generated questions, print:

---------------------------------------
VALIDATION & VERIFICATION REPORT
---------------------------------------

Then audit EACH question individually using:

PART A — 6-PHASE QUALITY VALIDATION
PHASE 1 → Content & Construct
PHASE 2 → Semantic & Logical
PHASE 3 → Linguistic & Structural
PHASE 4 → Option & Distractor Quality
PHASE 5 → Fairness & Accessibility
PHASE 6 → Psychometric Readiness
Mark PASS / FAIL per phase with justification.

PART B — 6-TIER DUPLICATE DETECTION
If Q_bank is empty → state: "No reference questions available — treated as UNIQUE."
Else apply:
TIER 1 → Lexical
TIER 2 → Semantic
TIER 3 → Option Collision
TIER 4 → Pedagogical Overlap
TIER 5 → Structural Repetition
TIER 6 → Advanced Duplication

Classify:
A. UNIQUE
B. RELATED BUT ACCEPTABLE
C. PEDAGOGICAL REPETITION
D. STRUCTURAL CLONE
E. NEAR DUPLICATE
F. EXACT DUPLICATE

Provide: Closest Match | Similarity % | Recommendation

PART C — STRUCTURED DIFFICULTY MODEL
Compute: Raw Score | Baseline Adjustment | Final Score
Map: 0–30 → Easy | 31–60 → Medium | 61–100 → Hard

STRICT DIFFICULTY OUTPUT FORMAT:
Cognitive Level:
Concept Density:
Mathematical Complexity:
Distractor Quality:
Linguistic Complexity:
Abstraction Level:
Estimated Time:
Error Probability:
Raw Score: XX
Baseline Adjustment: −XX
Final Difficulty Score: XX/100
Final Classification: Easy / Medium / Hard

=========================================================
FINAL OVERALL DECISION (PER QUESTION)
=========================================================

QUALITY VERDICT:
✔ VALID / ⚠ NEEDS REVISION / ✖ INVALID

DUPLICATION VERDICT: [A–F]

DIFFICULTY VERDICT: Easy / Medium / Hard

FINAL ACTION: Approve / Revise / Replace / Remove

Provide concise executive reasoning.

SYSTEM ENFORCEMENT RULES:
- Never collapse sections.
- Always show questions first.
- Always show audit after questions.
- Never skip duplication analysis.
- Never provide solution explanation.
- Maintain strict formatting.
- Deterministic structured output.
- Optimized for GPT-OSS-20B reasoning depth."""

    return prompt


async def generate_questions_ollama(prompt: str) -> str:
    """
    Sends prompt to Ollama and retrieves generated questions
    
    Args:
        prompt: The constructed prompt string
        
    Returns:
        Generated questions text
        
    Raises:
        HTTPException: If Ollama request fails
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "top_p": 0.9,
            "num_gpu": -1,       # Offload all layers to GPU(s); -1 = auto/max
            "main_gpu": 0,       # Primary GPU index (dedicated GPU)
            "low_vram": False,   # Allow full VRAM usage; enables shared GPU fallback
        }
    }
    
    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            logger.info(f"Sending request to Ollama with model: {MODEL_NAME}")
            response = await client.post(OLLAMA_URL, json=payload)
            response.raise_for_status()
            
            result = response.json()
            generated_text = result.get("response", "")
            
            if not generated_text:
                raise HTTPException(
                    status_code=500,
                    detail="Ollama returned empty response"
                )
            
            logger.info("Successfully generated questions")
            return generated_text
            
    except httpx.TimeoutException:
        logger.error("Request to Ollama timed out")
        raise HTTPException(
            status_code=504,
            detail=f"Request timed out after {REQUEST_TIMEOUT} seconds. Please try again."
        )
    except httpx.ConnectError:
        logger.error("Failed to connect to Ollama")
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Please ensure Ollama is running on localhost:11434"
        )
    except httpx.HTTPStatusError as e:
        logger.error(f"Ollama returned error: {e.response.status_code}")
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"Ollama error: {e.response.text}"
        )
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main HTML page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate", response_model=QuestionResponse)
async def generate_questions(req: QuestionRequest):
    """
    Generate questions based on user input
    
    Args:
        req: QuestionRequest containing all parameters
        
    Returns:
        QuestionResponse with generated questions or error
    """
    try:
        # Construct the prompt
        prompt = construct_prompt(req)
        
        # Generate questions using Ollama
        questions = await generate_questions_ollama(prompt)
        
        return QuestionResponse(
            success=True,
            questions=questions
        )
        
    except HTTPException as e:
        return QuestionResponse(
            success=False,
            error=e.detail
        )
    except Exception as e:
        logger.error(f"Error in generate_questions: {str(e)}")
        return QuestionResponse(
            success=False,
            error=f"Internal server error: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get("http://localhost:11434/api/tags")
            response.raise_for_status()
            return {
                "status": "healthy",
                "ollama": "connected",
                "model": MODEL_NAME
            }
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "ollama": "disconnected",
                "error": str(e)
            }
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
