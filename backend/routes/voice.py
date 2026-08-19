import os
import tempfile
from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Form,
)
from fastapi.responses import FileResponse

from backend.data.school_data import users
from backend.services.memory import add_message, get_history
from backend.services.speech_to_text import speech_to_text
from backend.services.ai_agent import chat_with_ai
from backend.services.text_to_speech import text_to_speech


router = APIRouter(
    prefix="/voice",
    tags=["Voice"],
)


ALLOWED_AUDIO_EXTENSIONS = {
    ".wav",
    ".mp3",
    ".m4a",
    ".ogg",
    ".webm",
    ".flac",
}

MAX_AUDIO_SIZE = 15 * 1024 * 1024


@router.post("/chat")
async def voice_chat(
    user_id: str = Form(...),
    audio: UploadFile = File(...),
):
    user_id = user_id.strip()

    # --------------------------------------------------------
    # USER VALIDATION
    # --------------------------------------------------------

    if not user_id:
        raise HTTPException(
            status_code=400,
            detail="User ID is required.",
        )

    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found.",
        )

    # --------------------------------------------------------
    # AUDIO VALIDATION
    # --------------------------------------------------------

    if not audio.filename:
        raise HTTPException(
            status_code=400,
            detail="Audio file is required.",
        )

    extension = Path(audio.filename).suffix.lower()

    if extension not in ALLOWED_AUDIO_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=(
                "Unsupported audio format. "
                "Supported formats: WAV, MP3, M4A, "
                "OGG, WEBM and FLAC."
            ),
        )

    input_path = None
    output_path = None

    try:
        # ----------------------------------------------------
        # READ AUDIO
        # ----------------------------------------------------

        audio_data = await audio.read()

        if not audio_data:
            raise HTTPException(
                status_code=400,
                detail="Audio file is empty.",
            )

        if len(audio_data) > MAX_AUDIO_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Audio file is too large. Maximum allowed size is 15 MB.",
            )

        # ----------------------------------------------------
        # SAVE TEMP AUDIO
        # ----------------------------------------------------

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension,
        ) as temp_file:
            temp_file.write(audio_data)
            input_path = temp_file.name

        # ----------------------------------------------------
        # SPEECH TO TEXT
        # ----------------------------------------------------

        try:
            transcript = speech_to_text(input_path)
        except Exception as exc:
            raise HTTPException(
                status_code=500,
                detail=f"Speech-to-text processing failed: {exc}",
            )

        transcript = str(transcript or "").strip()

        if not transcript:
            return {
                "success": False,
                "stage": "speech_to_text",
                "transcript": "",
                "response": "",
                "message": (
                    "I could not understand your voice. "
                    "Please speak clearly and try again."
                ),
            }

        # ----------------------------------------------------
        # GET HISTORY BEFORE SAVING NEW MESSAGE
        # ----------------------------------------------------

        history = get_history(user_id)

        # ----------------------------------------------------
        # SAVE USER MESSAGE
        # ----------------------------------------------------

        add_message(
            user_id,
            "user",
            transcript,
        )

        # ----------------------------------------------------
        # AI
        # ----------------------------------------------------

        try:
            result = chat_with_ai(
                user_id=user_id,
                message=transcript,
                history=history,
            )
        except Exception as exc:
            return {
                "success": False,
                "stage": "ai",
                "transcript": transcript,
                "response": "",
                "message": "AI service is temporarily unavailable.",
                "error": str(exc),
            }

        # ----------------------------------------------------
        # NORMALIZE AI RESULT
        # ----------------------------------------------------

        if isinstance(result, dict):
            success = result.get("success", False)
            response = str(result.get("response", "") or "").strip()
            error = result.get("error")

            if not success:
                return {
                    "success": False,
                    "stage": "ai",
                    "transcript": transcript,
                    "response": response or (
                        "Sorry, I could not generate a response."
                    ),
                    "message": error or "AI request failed.",
                }

        else:
            response = str(result or "").strip()

        if not response:
            response = "Sorry, I could not generate a response."

        # ----------------------------------------------------
        # SAVE AI RESPONSE
        # ----------------------------------------------------

        add_message(
            user_id,
            "assistant",
            response,
        )

        # ----------------------------------------------------
        # TEXT TO SPEECH
        # ----------------------------------------------------

        output_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3",
        )

        output_path = output_file.name
        output_file.close()

        try:
            tts_result = text_to_speech(
                text=response,
                output_path=output_path,
            )

            if hasattr(tts_result, "__await__"):
                await tts_result

        except Exception as exc:
            return {
                "success": False,
                "stage": "text_to_speech",
                "transcript": transcript,
                "response": response,
                "message": (
                    "AI response was generated, "
                    "but voice output could not be created."
                ),
                "error": str(exc),
            }

        # ----------------------------------------------------
        # VERIFY OUTPUT
        # ----------------------------------------------------

        if (
            not os.path.exists(output_path)
            or os.path.getsize(output_path) == 0
        ):
            return {
                "success": False,
                "stage": "text_to_speech",
                "transcript": transcript,
                "response": response,
                "message": (
                    "AI response was generated, "
                    "but no audio output was produced."
                ),
            }

        # ----------------------------------------------------
        # RETURN AUDIO
        # ----------------------------------------------------

        return FileResponse(
            path=output_path,
            media_type="audio/mpeg",
            filename="xyz_ai_response.mp3",
            headers={
                "X-Transcript": transcript,
                "X-AI-Response": response,
            },
        )

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Voice processing failed: {exc}",
        )

    finally:
        # ----------------------------------------------------
        # DELETE INPUT FILE
        # ----------------------------------------------------

        if input_path and os.path.exists(input_path):
            try:
                os.remove(input_path)
            except OSError:
                pass


@router.get("/health")
def voice_health():
    return {
        "success": True,
        "service": "XYZ AI Voice",
        "pipeline": [
            "speech-to-text",
            "conversation-memory",
            "ai-agent",
            "text-to-speech",
        ],
        "status": "ready",
    }