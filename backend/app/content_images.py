"""Past-paper / chapter-review pictures, plus the answer lock for previews."""
import base64
from pathlib import Path

from app.config import get_settings


def image_src(path: Path) -> str:
    """A URL under the frontend's static files when PAST_PAPER_IMAGE_BASE is set
    (live site), else the PNG inlined as a data URL (local use)."""
    settings = get_settings()
    if settings.past_paper_image_base:
        rel = Path(path).resolve().relative_to(Path(settings.private_content_dir).resolve()).as_posix()
        return f"{settings.past_paper_image_base.rstrip('/')}/{rel}"
    return f"data:image/png;base64,{base64.b64encode(Path(path).read_bytes()).decode()}"


def lock_answers(question: dict) -> dict:
    """Keep the question and part labels/marks, drop the model answers."""
    parts = [{"label": p.get("label"), "marks": p.get("marks")} for p in question.get("parts") or []]
    return {**question, "parts": parts, "answers_locked": True}
