from fastapi import APIRouter, HTTPException

from app.content.completing_the_square import COMPLETING_THE_SQUARE
from app.schemas.notes import NoteContent, NotesRequest
from app.services.notes_service import generate_verified_notes

router = APIRouter(prefix="/api/notes", tags=["notes"])

# Slug -> static, hand-verified content. This is the ONE sample topic
# approved so far (see app/content/completing_the_square.py's docstring for
# why static rather than always-live). Add more slugs here only once each
# topic has been generated, verified, and approved the same way.
_AVAILABLE_TOPICS: dict[str, NoteContent] = {
    "completing-the-square": COMPLETING_THE_SQUARE,
}


@router.get("/available")
def list_available_topics():
    """Lets the frontend know which topics have a real notes page yet, so
    it can show an honest empty state for everything else instead of a
    broken link.
    """
    return {"slugs": list(_AVAILABLE_TOPICS.keys())}


@router.get("/sample/{slug}", response_model=NoteContent)
def get_sample_notes(slug: str):
    content = _AVAILABLE_TOPICS.get(slug)
    if content is None:
        raise HTTPException(404, f"No notes available yet for {slug!r}.")
    return content


@router.post("/generate", response_model=NoteContent)
async def generate_notes(request: NotesRequest):
    """Live generation path for the Maths Notes Creator agent (generate ->
    verify -> revise, see services/notes_service.py). Used to produce new
    topics for review before they're frozen into app/content/ like the
    Completing the Square sample.
    """
    return await generate_verified_notes(request)
