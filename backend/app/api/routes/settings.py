from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.auth.dependencies import get_current_user_optional
from app.config import get_settings
from app.db.models import User
from app.user_settings import get_user_gemini_api_key, set_user_gemini_api_key

router = APIRouter(prefix="/api/settings", tags=["settings"])


class ApiKeyPayload(BaseModel):
    api_key: str


@router.get("/status")
def get_status(user: User | None = Depends(get_current_user_optional)):
    """Lets the frontend decide whether to show the "enter your API key"
    setup screen before letting anyone use Logic or Newton. A signed-in
    user's own saved key (see app/api/routes/auth.py) counts too, so logging
    in on a new device skips this screen instead of asking again.
    """
    settings = get_settings()
    if settings.require_account:
        # The shared .env key and the single-file local-settings key (below)
        # are both disabled in this mode — see app/providers/factory.py.
        # Reporting them here would incorrectly skip the sign-in/own-key gate.
        return {"has_api_key": bool(user and user.gemini_api_key)}
    has_key = bool((user and user.gemini_api_key) or get_user_gemini_api_key() or settings.gemini_api_key)
    return {"has_api_key": has_key}


@router.post("/api-key")
def save_api_key(payload: ApiKeyPayload):
    if get_settings().paywall_enabled:  # live site: never let visitors overwrite the site's key
        raise HTTPException(403, "Not available on this site.")
    set_user_gemini_api_key(payload.api_key)
    return {"has_api_key": bool(payload.api_key.strip())}
