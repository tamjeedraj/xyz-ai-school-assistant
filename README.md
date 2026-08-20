# XYZ AI - Human-Like AI School Assistant

XYZ AI is an AI-powered school assistant designed for Students, Parents, Teachers and Principals.

It provides text chat, voice conversation, conversation memory, role-specific assistance, mock school services and human escalation support.

---

## 🚀 Features

- 🤖 Human-like AI school assistant
- 💬 Text-based chat
- 🎤 Voice input and AI voice response
- 🧠 Conversation memory
- 👨‍🎓 Student assistance
- 👨‍👩‍👦 Parent assistance
- 👩‍🏫 Teacher assistance
- 🏫 Principal assistance
- 📊 Attendance information
- 📝 School-related support
- 🚨 Human escalation
- 🔐 Backend authorization and security handling
- 🌐 Multi-language interface
- ⚡ FastAPI backend
- 🎨 Responsive web interface

---

## 👥 Supported Roles

### Student

Students can ask questions about:

- Attendance
- School information
- Academic support
- General school-related requests

### Parent

Parents can:

- Check child attendance
- Ask school-related questions
- Request student support
- Escalate issues when required

### Teacher

Teachers can:

- Access school-related information
- Handle student support requests
- Assist with attendance-related tasks

### Principal

Principals can:

- View school analytics
- Handle escalated conversations
- Access administrative school information

---

# 🏗️ Project Architecture

```text
XYZ AI
│
├── frontend/
│   └── index.html
│
├── backend/
│   ├── main.py
│   └── routes/
│       ├── chat.py
│       ├── voice.py
│       ├── escalation.py
│       └── mock_apis.py
│
├── AI Agent
│   └── AI conversation processing
│
├── Conversation Memory
│   └── User conversation history
│
├── Speech-to-Text
│   └── Voice → Text
│
└── Text-to-Speech
    └── AI Response → Voice

▶️ Run Backend

From the project root:

cd /d "D:\SHIKSHORA AI\shikshora-ai"

Activate the environment:

.venv\Scripts\activate

Start FastAPI:

python -m uvicorn backend.main:app --reload

The backend will run at:

http://127.0.0.1:8000

❤️ Backend Health Check

Open this in your browser:

http://127.0.0.1:8000/health

Expected response:

{
  "status": "healthy",
  "service": "XYZ AI"
}

FastAPI documentation:

http://127.0.0.1:8000/docs

Keep the backend terminal running.

🎨 Run Frontend

Open a second terminal.

Go to the frontend directory:

cd /d "D:\SHIKSHORA AI\shikshora-ai\frontend"

Start the frontend server:

python -m http.server 5500

The frontend will run at:

http://127.0.0.1:5500
Open this URL in your browser.

🖥️ Run Backend + Frontend Together
You need two terminals.

Terminal 1 - Backend
cd /d "D:\SHIKSHORA AI\shikshora-ai"

.venv\Scripts\activate

python -m uvicorn backend.main:app --reload

Terminal 2 - Frontend
cd /d "D:\SHIKSHORA AI\shikshora-ai\frontend"
python -m http.server 5500

Then open:

http://127.0.0.1:5500

🔗 API Configuration

The frontend communicates with the FastAPI backend using:

const API_URL = "http://127.0.0.1:8000";

Therefore:

Frontend
   │
   │ HTTP Requests
   ▼
FastAPI Backend
   │
   ├── Chat API
   ├── Voice API
   ├── Mock School APIs
   └── Escalation API


💬 Demo Questions
For the project demonstration, try these questions:

1. Student
What is my attendance?
2. Parent
How much attendance does my child have?
3. Teacher
Mark Rahul absent today.
4. Principal
What is the overall school attendance?
5. Human Escalation
I have a problem with my attendance. Can you connect me with a teacher?
6. Voice

Click:

🎤 Voice

and speak a school-related question.

🎤 Voice Pipeline
User Voice
     ↓
Speech-to-Text
     ↓
Conversation Memory
     ↓
AI Agent
     ↓
Text-to-Speech
     ↓
AI Voice Response

🌐 Supported Languages
The interface supports:

English
हिन्दी
বাংলা
తెలుగు
मराठी
தமிழ்
ગુજરાતી
ಕನ್ನಡ
മലയാളം
ਪੰਜਾਬੀ
اردو
