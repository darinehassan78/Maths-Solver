"""PRIVATE Edexcel IAL "Chapter review" sets cut from the student books (built
by app/chapter_reviews/build.py into private_content/, which is never
committed or deployed). Same access rule as the past papers: an ADMIN_EMAILS
account, or PAST_PAPERS_OPEN=true on this machine; otherwise 404."""
import json
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException

from app.auth.dependencies import get_current_user_optional, get_private_viewer
from app.billing.access import LOCKED, access_level
from app.content_images import image_src, lock_answers
from app.config import get_settings

router = APIRouter(prefix="/api/chapter-reviews", tags=["chapter-reviews"], dependencies=[Depends(get_private_viewer)])


def _root() -> Path:
    return Path(get_settings().private_content_dir) / "chapter_reviews"


def _index() -> dict:
    path = _root() / "index.json"
    if not path.exists():
        raise HTTPException(404, "Not found")
    return json.loads(path.read_text(encoding="utf-8"))


@router.get("")
def list_chapter_reviews(book: str | None = None):
    """Reviews in book order (book, then chapter), no images; `book` keeps
    one book only (e.g. GCSE for the GCSE revision guide)."""
    return {"reviews": [
        {
            "id": r["id"], "book": r["book"], "book_label": r["book_label"], "chapter": r["chapter"], "title": r["title"],
            "kind": r.get("kind", "review"),
            "count": len(r["questions"]), "solved": sum(1 for q in r["questions"] if q.get("parts")),
        }
        for r in _index()["reviews"]
        if book is None or r["book"] == book
    ]}


@router.get("/questions")
def get_questions(review: str, user=Depends(get_current_user_optional)):
    result = _get_questions(review)
    if access_level(user) == LOCKED:  # previews: the questions, not the model answers
        result = {**result, "answers_locked": True, "questions": [lock_answers(q) for q in result["questions"]]}
    return result


def _get_questions(review: str):
    """One printable set: every question of one chapter review, in order."""
    entry = next((r for r in _index()["reviews"] if r["id"] == review), None)
    if entry is None:
        raise HTTPException(404, "Not found")
    revision = entry.get("kind") == "revision"
    label = f"{entry['book_label']} · " + (f"Section {entry['chapter']}" if revision else f"Chapter review {entry['chapter']}")
    questions = []
    for q in entry["questions"]:
        questions.append({
            "n": q["n"], "label": q["label"], "marks": q.get("marks"), "parts": q.get("parts", []),
            # the revision guide's topic headings ("Fractions (p7-8)") and answer-space estimate
            "topic": None, "subtopic": "", "group": q.get("topic", "") if isinstance(q.get("topic"), str) else "",
            "space": q.get("space"),
            "paper_label": label, "image": image_src(_root() / q["image"]),
        })
    title = f"{label}: {entry['title']}" if not revision else f"Revision Questions · Section {entry['chapter']}: {entry['title']}"
    return {"title": title, "questions": questions, "compact": revision}
