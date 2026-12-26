from fastapi import APIRouter

from app.config import get_settings
from app.core.curriculum_data import TOPICS, Curriculum, TeachingMode, TutorMode

router = APIRouter(prefix="/api/meta", tags=["meta"])


@router.get("/options")
def get_options():
    """Single source of truth for the frontend's selectors, so curriculum/
    topic/mode lists never drift out of sync between frontend and backend.
    """
    return {
        "curricula": [c.value for c in Curriculum],
        "topics": TOPICS,
        "teaching_modes": [
            {"value": m.value, "label": m.value.replace("_", " ").title()} for m in TeachingMode
        ],
        "tutor_modes": [
            {"value": m.value, "label": m.value.replace("_", " ").title()} for m in TutorMode
        ],
        # Tells the frontend whether it must gate every AI feature behind
        # sign-in + a personal Gemini key (see app/config.py's
        # require_account) rather than allowing anonymous use.
        "require_account": get_settings().require_account,
        # Live-site paywall (app/billing/access.py): no forced log-in or
        # personal-key wizard on the frontend; previews for logged-out users.
        "paywall_enabled": get_settings().paywall_enabled,
    }
