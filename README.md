# Academic Question Generation & Psychometric Analysis Suite

A modular, enterprise-grade academic question generator and difficulty validator. This suite allows developers and educators to generate syllabus-aligned exam questions (MCQs and subjective) and analyze their cognitive depth using standard psychometric frameworks (Bloom's Taxonomy and Webb's Depth of Knowledge).

---

## 🚀 Key Features

*   **Offline Psychometric Difficulty Analyzer**: Evaluates questions using a 6-signal scoring model (Concept Density, Steps, Bloom's level, Webb's DOK, Language Complexity, Distractor strength).
*   **Local AI MCQ Generator**: Standalone FastAPI + Web UI portal designed to run local Ollama models (`gpt-oss:20b`) using a structured Dual-Role prompt architecture.
*   **FIFO Job Queue & WebSocket Server**: A high-throughput production API backend that processes tasks asynchronously and broadcasts progress parameters.
*   **Gateway Proxy Middleware**: A proxy layer introducing API key validation, rate-limiting, and resilience retry handlers.
*   **CBSE/JEE Syllabus Graph**: Aligned for Physics and Mathematics syllabus topics.

---

## 📁 Repository Directory Structure

This project is organized into several self-contained modules:

*   **[`question_generator/`](file:///d:/Desktop/projects/question%20generator/question_generator)**: The core Python library and interactive CLI tool for batch question generation and offline DOK analysis.
*   **[`qs/`](file:///d:/Desktop/projects/question%20generator/qs)**: A FastAPI web portal with a styled CSS frontend to trigger Ollama-powered generation and validations.
*   **[`api/`](file:///d:/Desktop/projects/question%20generator/api)**: Production API backend implementing WebSockets (`/ws/progress/`) and a background job queue worker thread.
*   **[`api wrapper/`](file:///d:/Desktop/projects/question%20generator/api%20wrapper)**: Middleware proxy wrapping downstream LLM endpoints with rate-limiting and tenacious retry rules.
*   **[`docs/`](file:///d:/Desktop/projects/question%20generator/docs)**: Documentation detailing system specifications:
    *   [Difficulty & Cognitive Complexity Framework](file:///d:/Desktop/projects/question%20generator/docs/difficulty_framework.md)
    *   [Student Scholarship Relational Database Schema](file:///d:/Desktop/projects/question%20generator/docs/database_schema.md)
    *   [Sample Generated Questions Output](file:///d:/Desktop/projects/question%20generator/docs/sample_questions.md)

---

## 🛠️ Setup & Installation

### Prerequisites
*   Python 3.10+
*   Ollama (if running local AI models)

### Step 1: Clone and Configure Environment Variables
Clone the repository and create a `.env` file in the `question_generator/` directory containing your credentials:

```bash
# In question_generator/.env
GROQ_API_KEY=your_actual_groq_api_key_here
```

### Step 2: Set up Virtual Environments
Each module is self-contained. Activate virtual environments individually inside their respective directories:

```bash
# Example: For the core question generator
cd question_generator
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

---

## 🎮 Running the Applications

### 1. Running the CLI Question Generator
Trigger the interactive CLI prompt to generate questions batch-wise:
```bash
cd question_generator
python main.py
```

### 2. Running the Web Generator (Ollama UI)
Ensure Ollama is running (`ollama serve`) and the model is pulled (`ollama pull gpt-oss:20b`), then:
```bash
cd qs
pip install -r requirements.txt
python main.py
```
Open your browser and navigate to `http://localhost:8000`.

### 3. Running the Gateway Wrapper Proxy
```bash
cd "api wrapper"
pip install -r requirements.txt
uvicorn app:app --port 9000
```
This gateway will intercept requests, validate the `x-api-key` header, apply rate limits (5 req/sec), and retry connections to the base model endpoint.
