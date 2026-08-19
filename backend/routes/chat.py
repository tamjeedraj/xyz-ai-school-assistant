from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.memory import add_message, get_history
from backend.data.school_data import users
from backend.services.ai_agent import chat_with_ai


router = APIRouter(
    prefix="/chat",
    tags=["XYZ AI Chat"],
)


class ChatRequest(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=100)
    message: str = Field(..., min_length=1, max_length=4000)


@router.post("")
def chat(request: ChatRequest):
    # =========================================================
    # AUTHENTICATED USER VALIDATION
    # =========================================================

    user_id = request.user_id.strip()

    user = users.get(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    # =========================================================
    # MESSAGE VALIDATION
    # =========================================================

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty.",
        )

    # =========================================================
    # GET HISTORY BEFORE SAVING CURRENT MESSAGE
    # =========================================================

    history = get_history(user_id)

    # Keep history from becoming unnecessarily large.
    if not isinstance(history, list):
        history = []

    history = history[-20:]

    # =========================================================
    # SAVE USER MESSAGE
    # =========================================================

    try:
        add_message(
            user_id=user_id,
            role="user",
            content=message,
        )
    except Exception:
        # Chat should still be able to continue even if
        # temporary memory storage fails.
        pass

    # =========================================================
    # AI REQUEST
    # =========================================================

    try:
        result = chat_with_ai(
            user_id=user_id,
            message=message,
            history=history,
        )

    except Exception:
        return {
            "success": False,
            "response": (
                "Sorry, I am temporarily unable "
                "to process your request."
            ),
            "error": "AI_SERVICE_UNAVAILABLE",
            "history": get_history(user_id),
        }

    # =========================================================
    # NORMALIZE RESULT
    # =========================================================

    if not isinstance(result, dict):
        result = {
            "success": True,
            "response": str(result),
        }

    success = bool(result.get("success", False))
    response_text = str(
        result.get("response") or ""
    ).strip()

    error_code = result.get("error")

    # =========================================================
    # AI FAILURE
    # =========================================================

    if not success:
        return {
            "success": False,
            "response": response_text or (
                "Sorry, I could not complete "
                "your request."
            ),
            "error": error_code or "AI_REQUEST_FAILED",
            "history": get_history(user_id),
        }

    # =========================================================
    # EMPTY AI RESPONSE
    # =========================================================

    if not response_text:
        return {
            "success": False,
            "response": (
                "Sorry, I could not generate "
                "a response."
            ),
            "error": "EMPTY_AI_RESPONSE",
            "history": get_history(user_id),
        }

    # =========================================================
    # SAVE ASSISTANT RESPONSE
    # =========================================================

    try:
        add_message(
            user_id=user_id,
            role="assistant",
            content=response_text,
        )
    except Exception:
        pass

    # =========================================================
    # RETURN RESPONSE
    # =========================================================

    return {
        "success": True,
        "response": response_text,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "role": user["role"],
        },
        "history": get_history(user_id),
    }