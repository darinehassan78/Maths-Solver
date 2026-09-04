"""Orchestrates the Maths Notes Creator agent: generate -> verify -> revise
if needed, bounded to MAX_VERIFICATION_REVISIONS retries — the same shape
as app/services/pipeline.py's solve flow, reused deliberately rather than
inventing a different pattern for the second agent.
"""
from pydantic import ValidationError

from app.agents.notes_agent import generate_notes_content
from app.agents.notes_verifier_agent import verify_notes
from app.config import get_settings
from app.schemas.notes import NoteContent, NotesRequest


async def generate_verified_notes(request: NotesRequest) -> NoteContent:
    """A generated JSON payload can fail in two independent ways: it can be
    mathematically/stylistically wrong (verify_notes' job), or it can simply
    not match NoteContent's required shape (e.g. a missing field on one
    worked-example step) — Pydantic raises on that, and an uncaught raise
    here used to crash the whole request with a 500 instead of retrying
    like any other verification failure. Both failure modes now feed the
    same generate -> revise loop, bounded by the same retry budget.
    """
    settings = get_settings()

    content = await generate_notes_content(request.topic, request.subtopic, request.curriculum.value, request.level)
    verification = await verify_notes(request.subtopic, content)

    attempts = 0
    while attempts < settings.max_verification_revisions:
        note, schema_error = _try_build(content, request, verification)
        if note is not None and verification.get("is_correct", True):
            return note

        attempts += 1
        issues = list(verification.get("issues", []))
        if schema_error:
            issues.append(schema_error)
        content = await generate_notes_content(
            request.topic,
            request.subtopic,
            request.curriculum.value,
            request.level,
            revision_note="; ".join(issues),
        )
        verification = await verify_notes(request.subtopic, content)

    note, schema_error = _try_build(content, request, verification)
    if note is None:
        raise RuntimeError(
            f"Notes generation for {request.subtopic!r} kept failing schema validation after "
            f"{settings.max_verification_revisions} revision(s): {schema_error}"
        )
    return note


def _try_build(content: dict, request: NotesRequest, verification: dict) -> tuple[NoteContent | None, str | None]:
    try:
        note = NoteContent(
            **content,
            topic=request.topic,
            curriculum=request.curriculum.value,
            level=request.level,
            verified=verification.get("is_correct", True),
            verification_notes=verification.get("issues", []),
        )
        return note, None
    except ValidationError as exc:
        return None, f"Generated content did not match the required schema: {exc}"
