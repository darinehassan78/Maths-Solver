import httpx
from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user_optional, get_current_user_required
from app.config import get_settings
from app.db.models import User
from app.db.session import get_db
from app.providers.elevenlabs_provider import synthesize_speech
from app.schemas.tutor import (
    TutorGreeting,
    TutorMessageRequest,
    TutorMessageResponse,
    TutorSpeechRequest,
)
from app.services.tutor_service import handle_turn
from app.utils.speech_text import to_speakable

router = APIRouter(prefix="/api/tutor", tags=["tutor"])

# Static — no LLM call, so the page's first render is instant. See
# services/tutor_service.py for why the same "don't call the LLM unless
# something actually changed" principle is applied to every ordinary turn.
_GREETING = TutorGreeting(
    speech="Hi, I'm Ada. What are we working on today?",
    quick_replies=["Solve a problem", "Teach me a topic", "Just chat"],
)


@router.get("/greeting", response_model=TutorGreeting)
def get_greeting():
    return _GREETING


@router.post("/message", response_model=TutorMessageResponse)
async def send_message(
    request: TutorMessageRequest, db: Session = Depends(get_db), _user=Depends(get_current_user_optional)
):
    if request.turn_intent == "new_problem" and not request.student_message and not request.image:
        raise HTTPException(400, "Provide a question in student_message and/or an image.")
    if request.turn_intent == "teach_topic" and not request.notes_slug and not (request.topic and request.subtopic):
        raise HTTPException(400, "Provide notes_slug, or both topic and subtopic.")
    if request.turn_intent == "start_revision" and not request.topic:
        raise HTTPException(400, "Provide a topic to start a revision quiz.")
    try:
        return await handle_turn(db, request)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/speech")
async def synthesize(request: TutorSpeechRequest):
    """Proxies to ElevenLabs so the API key never reaches the browser. On
    any failure the frontend (lib/speech.ts) falls back to the browser's
    own built-in voice — this endpoint returning an error is expected and
    handled, not a bug to chase, whenever voice isn't configured/available.
    """
    try:
        audio = await synthesize_speech(to_speakable(request.text))
    except Exception as exc:
        raise HTTPException(503, f"Voice synthesis unavailable: {exc}") from exc
    return Response(content=audio, media_type="audio/mpeg")


@router.post("/talking-video")
async def synthesize_talking_video(request: TutorSpeechRequest, user: User = Depends(get_current_user_required)):
    """Ada's optional talking-head video: synthesizes her voice (same path as
    /speech), then hands that audio to the isolated Wav2Lip microservice
    (backend/lipsync/service.py, its own process/venv) to lip-sync it onto
    her portrait. CPU-only inference there is slow, so the frontend only
    calls this when the student has explicitly turned video on — never as
    the default per-turn path. Any failure (service not running, missing
    checkpoint, timeout) surfaces as a plain error; the frontend falls back
    to the existing audio-only avatar, which must keep working regardless.

    Premium-gated (see app/billing/*): requires a signed-in account with an
    active subscription, checked fresh from the DB on every call rather than
    trusted from a token, so a cancelled subscription takes effect immediately.
    """
    if not user.has_active_subscription:
        raise HTTPException(402, "The talking-video avatar is a premium feature — subscribe to unlock it.")
    settings = get_settings()
    try:
        audio = await synthesize_speech(to_speakable(request.text))
    except Exception as exc:
        raise HTTPException(503, f"Voice synthesis unavailable: {exc}") from exc

    try:
        async with httpx.AsyncClient(timeout=settings.lipsync_timeout_seconds) as client:
            response = await client.post(
                f"{settings.lipsync_service_url}/lipsync",
                content=audio,
                headers={"Content-Type": "audio/mpeg"},
            )
            response.raise_for_status()
            return Response(content=response.content, media_type="video/mp4")
    except Exception as exc:
        raise HTTPException(503, f"Talking-video avatar unavailable: {exc}") from exc
