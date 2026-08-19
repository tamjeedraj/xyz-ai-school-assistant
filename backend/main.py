from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.voice import router as voice_router
from backend.routes.mock_apis import router as mock_api_router
from backend.routes.chat import router as chat_router
from backend.routes.escalation import router as escalation_router


# ============================================================
# FASTAPI APP
# ============================================================

app = FastAPI(
    title="XYZ AI - Human-Like AI School Assistant",
    version="1.0.0",
    description=(
        "AI-powered school assistant for "
        "Students, Parents, Teachers and Principals."
    ),
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# API ROUTES
# ============================================================

app.include_router(mock_api_router)
app.include_router(chat_router)
app.include_router(escalation_router)
app.include_router(voice_router)


# ============================================================
# ROOT
# ============================================================

@app.get("/", include_in_schema=False)
def root():
    return {
        "success": True,
        "service": "XYZ AI School Assistant",
        "status": "running",
        "message": "FastAPI backend is running.",
        "docs": "/docs",
        "health": "/health",
        "api": "/api",
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():
    return {
        "success": True,
        "status": "healthy",
        "service": "XYZ AI",
    }


# ============================================================
# API INFO
# ============================================================

@app.get("/api")
def api_info():
    return {
        "success": True,
        "service": "XYZ AI School Assistant",
        "status": "running",
        "endpoints": {
            "chat": "/chat",
            "health": "/health",
            "voice": "/voice",
            "voice_chat": "/voice/chat",
            "voice_health": "/voice/health",
            "escalation": "/escalation",
        },
    }