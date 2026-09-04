from fastapi import APIRouter
from pydantic import BaseModel

from app.config import get_settings
from app.user_settings import get_user_gemini_api_key, set_user_gemini_api_key

router = APIRouter(prefix="/api/settings", tags=["settings"])


class ApiKeyPayload(BaseModel):
    api_key: str


@router.get("/status")
def get_status():
    """Lets the frontend decide whether to show the "enter your API key"
    setup screen before letting anyone use Logic or Newton.
    """
    settings = get_settings()
    has_key = bool(get_user_gemini_api_key() or settings.gemini_api_key)
    return {"has_api_key": has_key}


@router.post("/api-key")
def save_api_key(payload: ApiKeyPayload):
    set_user_gemini_api_key(payload.api_key)
    return {"has_api_key": bool(payload.api_key.strip())}
