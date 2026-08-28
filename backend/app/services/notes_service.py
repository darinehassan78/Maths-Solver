"""Orchestrates the Maths Notes Creator agent: generate -> verify -> revise
if needed, bounded to MAX_VERIFICATION_REVISIONS retries — the same shape
as app/services/pipeline.py's solve flow, reused deliberately rather than
inventing a different pattern for the second agent.
"""
from app.agents.notes_agent import generate_notes_content
from app.agents.notes_verifier_agent import verify_notes
from app.config import get_settings
from app.schemas.notes import NoteContent, NotesRequest


async def generate_verified_notes(request: NotesRequest) -> NoteContent:
    settings = get_settings()

    content = await generate_notes_content(request.topic, request.subtopic, request.curriculum.value, request.level)
    verification = await verify_notes(request.subtopic, content)

    attempts = 0
    while not verification.get("is_correct", True) and attempts < settings.max_verification_revisions:
        attempts += 1
        revision_note = "; ".join(verification.get("issues", []))
        content = await generate_notes_content(
            request.topic,
            request.subtopic,
            request.curriculum.value,
            request.level,
            revision_note=revision_note,
        )
        verification = await verify_notes(request.subtopic, content)

    return NoteContent(
        **content,
        curriculum=request.curriculum.value,
        level=request.level,
        verified=verification.get("is_correct", True),
        verification_notes=verification.get("issues", []),
    )
