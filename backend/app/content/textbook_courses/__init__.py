"""Textbook courses: Newton-written notes that follow a specific A-level
textbook chapter by chapter. Kept deliberately SEPARATE from the finished,
hand-verified library in app/content/*.py (`_AVAILABLE_TOPICS`): these are
generated drafts, stored as JSON under `<course id>/<slug>.json`, listed by
their own endpoints and shown in their own section of the notes page.

Generate (or regenerate) pages with:
    python -m app.content.textbook_courses.generate --course edexcel-ial
"""
import json
from pathlib import Path

from app.content.textbook_courses.edexcel_ial import BOOKS
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_DIR = Path(__file__).parent

# Book -> chapter -> pages. Each page groups one or more textbook sections
# into a single Newton notes page; `sections` is shown on the page card.
COURSES: list[dict] = [
    {
        "id": "edexcel-ial",
        "title": "Edexcel International A Level",
        "curriculum": Curriculum.EDEXCEL_IAL.value,
        # Shown when the student picks either A-level option on the notes page.
        "applicable_curricula": [Curriculum.EDEXCEL_IAL.value, Curriculum.A_LEVEL.value],
        "books": BOOKS,
    },
]


def iter_pages(course: dict):
    """Yields (book, chapter, page) for every page in a course, in order."""
    for book in course["books"]:
        for chapter in book["chapters"]:
            for page in chapter["pages"]:
                yield book, chapter, page


def page_path(course_id: str, slug: str) -> Path:
    return _DIR / course_id / f"{slug}.json"


def load_page(course_id: str, slug: str) -> NoteContent | None:
    path = page_path(course_id, slug)
    if not path.exists():
        return None
    return NoteContent.model_validate(json.loads(path.read_text(encoding="utf-8")))


def get_course(course_id: str) -> dict | None:
    return next((c for c in COURSES if c["id"] == course_id), None)
