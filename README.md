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

## 🏗️ Project Architecture

```text
XYZ AI
│
├── Frontend
│   └── HTML / CSS / JavaScript
│
├── FastAPI Backend
│   ├── Chat API
│   ├── Voice API
│   ├── Escalation API
│   └── Mock School APIs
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
