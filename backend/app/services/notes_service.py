"""Orchestrates the Maths Notes Creator agent: generate -> verify -> revise
if needed, bounded to MAX_VERIFICATION_REVISIONS retries — the same shape
as app/services/pipeline.py's solve flow, reused deliberately rather than
inventing a different pattern for the second agent.
"""
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.agents.notes_agent import generate_diagrams_for_notes, generate_notes_content
from app.agents.notes_verifier_agent import verify_notes, verify_picture
from app.config import get_settings
from app.knowledge.vector_store import retrieve_relevant_knowledge
from app.services.note_diagrams import DRAWING_CONVENTIONS, DiagramError, build_note_diagrams, describe_diagram
from app.schemas.notes import NoteContent, NotesRequest


async def generate_verified_notes(
    request: NotesRequest, db: Session | None = None, extra_instructions: str | None = None
) -> NoteContent:
    """A generated JSON payload can fail in two independent ways: it can be
    mathematically/stylistically wrong (verify_notes' job), or it can simply
    not match NoteContent's required shape (e.g. a missing field on one
    worked-example step) — Pydantic raises on that, and an uncaught raise
    here used to crash the whole request with a 500 instead of retrying
    like any other verification failure. Both failure modes now feed the
    same generate -> revise loop, bounded by the same retry budget.

    With a `db` session, Newton is grounded on stored knowledge notes for
    the same curriculum + topic (retrieval only — unlike Logic, no live web
    research is triggered when nothing matches).
    """
    settings = get_settings()

    reference_notes = None
    if db is not None:
        reference_notes = await retrieve_relevant_knowledge(
            db,
            f"{request.topic}: {request.subtopic}",
            curriculum=request.curriculum.value,
            topic=request.topic,
            top_k=4,
            min_similarity=0.6,
        )

    content = await generate_notes_content(
        request.topic,
        request.subtopic,
        request.curriculum.value,
        request.level,
        reference_notes=reference_notes,
        extra_instructions=extra_instructions,
    )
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
            reference_notes=reference_notes,
            extra_instructions=extra_instructions,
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
    # Every Newton page must have at least one accurate diagram for
    # "Picture it"; every number on it is computed here, not by the LLM.
    if not content.get("diagrams"):
        return None, 'Missing "diagrams": every page needs at least one accurate diagram for "Picture it".'
    try:
        diagrams = build_note_diagrams(content["diagrams"])
    except DiagramError as exc:
        return None, f"Diagram could not be drawn: {exc}"
    try:
        note = NoteContent(
            **{**content, "diagrams": diagrams},
            topic=request.topic,
            curriculum=request.curriculum.value,
            level=request.level,
            verified=verification.get("is_correct", True),
            verification_notes=verification.get("issues", []),
        )
        return note, None
    except ValidationError as exc:
        return None, f"Generated content did not match the required schema: {exc}"


async def check_picture(note: NoteContent) -> list[str]:
    """Issues where the "Picture it" text disagrees with what was drawn."""
    result = await verify_picture(note.visual_explanation, [describe_diagram(d) for d in note.diagrams], DRAWING_CONVENTIONS)
    if result.get("is_correct", False) and not result.get("issues"):
        return []
    return list(result.get("issues") or ["unspecified mismatch"])


async def ensure_accurate_picture(note: NoteContent, extra_instructions: str | None = None) -> NoteContent:
    """Keeps the page if its picture text matches the drawn diagrams;
    otherwise redoes just the "Picture it" section (add_diagrams)."""
    issues = await check_picture(note)
    if not issues:
        return note
    return await add_diagrams(note, first_issue="; ".join(issues), extra_instructions=extra_instructions)


async def add_diagrams(
    note: NoteContent, attempts: int = 4, first_issue: str | None = None, extra_instructions: str | None = None
) -> NoteContent:
    """Adds accurate "Picture it" diagrams to an existing page without
    touching its other (verified) sections. Retries when a requested
    diagram can't be drawn, or when the explanation text disagrees with
    what was actually drawn (checked independently)."""
    issue = first_issue
    for _ in range(attempts):
        result = await generate_diagrams_for_notes(
            note.model_dump(), revision_note=issue, extra_instructions=extra_instructions
        )
        if not result.get("diagrams"):
            issue = 'No "diagrams" were given; at least one is required.'
            continue
        try:
            diagrams = build_note_diagrams(result["diagrams"])
        except DiagramError as exc:
            issue = str(exc)
            continue
        candidate = note.model_copy(
            update={"diagrams": diagrams, "visual_explanation": result.get("visual_explanation") or note.visual_explanation}
        )
        problems = await check_picture(candidate)
        if not problems:
            return candidate
        issue = "The explanation text disagrees with the drawn diagrams: " + "; ".join(problems)
    raise RuntimeError(f"Could not add diagrams to {note.topic_title!r}: {issue}")
