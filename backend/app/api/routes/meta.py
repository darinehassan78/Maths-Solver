from fastapi import APIRouter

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
    }
