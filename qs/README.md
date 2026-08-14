# AI Question Generator

A professional web-based question generator powered by **gpt-oss:20b** running locally via **Ollama**.

## 🌟 Features

- ✨ Modern, responsive UI with dark theme
- 🤖 Local AI-powered question generation
- 📝 Customizable question parameters (difficulty, topic, grade, etc.)
- 🎯 High-quality MCQ generation with proper formatting
- ⚡ Fast response with timeout handling
- 🔒 Runs completely locally - no external API calls
- 📋 Copy-to-clipboard functionality

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.8+**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify: `python --version`

2. **Ollama**
   - Download from [ollama.ai](https://ollama.ai/)
   - Install and start the Ollama service

3. **gpt-oss:20b Model**
   - Pull the model: `ollama pull gpt-oss:20b`
   - Verify: `ollama list`

## 🚀 Setup Instructions

### Step 1: Clone or Download the Project

```bash
cd "d:\Desktop\projects\question generator\qs"
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Verify Ollama is Running

Ensure Ollama is running and the model is available:

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Test the model
ollama run gpt-oss:20b "Hello"
```

## 🎮 Running the Application

### Start the Server

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at: **http://localhost:8000**

### Access the Application

1. Open your browser
2. Navigate to: **http://localhost:8000**
3. Fill in the form with your requirements
4. Click "Generate Questions"
5. Wait for AI to generate questions (may take 30-60 seconds)

## 🧪 Testing

### Test Health Endpoint

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "ollama": "connected",
  "model": "gpt-oss:20b"
}
```

### Test Question Generation (curl)

```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d "{
    \"stream\": \"Science\",
    \"career_path\": \"Engineering\",
    \"grade\": \"12th Grade\",
    \"subject\": \"Photosynthesis\",
    \"difficulty\": \"Medium\",
    \"question_type\": \"MCQ\",
    \"num_questions\": 3
  }"
```

### Test Question Generation (PowerShell)

```powershell
$body = @{
    stream = "Science"
    career_path = "Engineering"
    grade = "12th Grade"
    subject = "Photosynthesis"
    difficulty = "Medium"
    question_type = "MCQ"
    num_questions = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/generate" -Method Post -Body $body -ContentType "application/json"
```

## 📁 Project Structure

```
question-generator/
│
├── venv/                  # Virtual environment (created after setup)
├── main.py               # FastAPI backend application
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html       # Frontend HTML
├── static/
│   └── styles.css       # CSS styling
└── README.md            # This file
```

## 🔧 Configuration

### Modify Ollama Settings

Edit `main.py` to change:

```python
OLLAMA_URL = "http://localhost:11434/api/generate"  # Ollama endpoint
MODEL_NAME = "gpt-oss:20b"                          # Model name
REQUEST_TIMEOUT = 120.0                             # Timeout in seconds
```

### Modify Question Limits

Edit the validation in `main.py`:

```python
num_questions: int = Field(..., ge=1, le=20, description="Number of questions")
```

## 🐛 Troubleshooting

### Issue: "Cannot connect to Ollama"

**Solution:**
1. Ensure Ollama is running: `ollama serve`
2. Check if model exists: `ollama list`
3. Pull model if missing: `ollama pull gpt-oss:20b`

### Issue: "Request timed out"

**Solution:**
1. Reduce number of questions
2. Increase timeout in `main.py`: `REQUEST_TIMEOUT = 180.0`
3. Check system resources (RAM, CPU)

### Issue: "Module not found"

**Solution:**
1. Ensure virtual environment is activated: `venv\Scripts\activate`
2. Reinstall dependencies: `pip install -r requirements.txt`

### Issue: "Port already in use"

**Solution:**
```bash
# Use a different port
uvicorn main:app --port 8001
```

## 🎨 Customization

### Change UI Theme

Edit `static/styles.css` and modify CSS variables:

```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --bg-dark: #0f172a;
    /* ... other variables ... */
}
```

### Modify Prompt Template

Edit the `construct_prompt()` function in `main.py` to customize the AI prompt.

## 📝 Usage Example

1. **Stream:** Science
2. **Career Path:** Medical
3. **Grade:** 11th Grade
4. **Subject:** Human Digestive System
5. **Difficulty:** Medium
6. **Question Type:** MCQ
7. **Number of Questions:** 5

Click "Generate Questions" and wait for AI-generated MCQs!

## 🔒 Security Notes

- This application runs completely locally
- No data is sent to external servers
- Ollama API is accessed only on localhost
- Suitable for offline use

## 📄 License

This project is open-source and available for educational purposes.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify Ollama is running properly
3. Check server logs for detailed error messages

## 🎯 Future Enhancements

- [ ] Support for multiple question types (True/False, Short Answer)
- [ ] Export questions to PDF/Word
- [ ] Question bank storage
- [ ] Batch generation
- [ ] Custom prompt templates

---

**Built with ❤️ using FastAPI, Ollama, and gpt-oss:20b**
