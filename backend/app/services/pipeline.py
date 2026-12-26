"""Top-level orchestrator implementing the flow from spec section 11:

Student Question
  -> image/OCR/vision extraction if needed
  -> classify curriculum/topic
  -> retrieve relevant knowledge (researching on demand if thin)
  -> solve problem
  -> mathematical tool verification (SymPy)
  -> second AI verification (independent re-derivation)
  -> revise if verification fails (bounded retries)
  -> generate student-friendly explanation (mode-specific, handled by the
     solver agent's own mode addenda)
  -> final answer
"""
import asyncio
from typing import Awaitable, Callable

from sqlalchemy.orm import Session

from app.agents.solver_agent import solve_question
from app.agents.verification_agent import verify_solution
from app.config import get_settings
from app.core.curriculum_data import TeachingMode
from app.providers.base import ImagePayload
from app.schemas.solve import (
    Classification,
    ExtractImageResponse,
    KnowledgeCitation,
    SolutionStep,
    SolveRequest,
    SolveResponse,
    VerificationResult,
)
from app.services.graph_service import build_function_graphs
from app.services.research_service import get_knowledge_context
from app.services.vision_service import extract_problem_from_image


EventCallback = Callable[[dict], Awaitable[None]]


async def run_pipeline(db: Session, request: SolveRequest, on_event: EventCallback | None = None) -> SolveResponse:
    """`on_event`, if given, receives progress for the live view on the
    Solve page (POST /api/solve/stream): {"type": "stage", "stage": ...} as
    each stage starts, and {"type": "partial", "solution": {...}} with the
    finished part of the answer while it is being written."""

    async def stage(name: str) -> None:
        if on_event is not None:
            await on_event({"type": "stage", "stage": name})

    on_partial = None
    if on_event is not None:
        async def on_partial(partial: dict) -> None:
            await on_event({"type": "partial", "solution": partial})

    extracted: ExtractImageResponse | None = None
    question_text = request.question_text or ""

    if request.image is not None:
        await stage("reading")
        extracted = await extract_problem_from_image(request.image)
        pieces = [extracted.extracted_question_text]
        if extracted.diagram_description:
            pieces.append(f"Diagram: {extracted.diagram_description}")
        if extracted.table_markdown:
            pieces.append(f"Table:\n{extracted.table_markdown}")
        image_derived_text = "\n\n".join(pieces)
        question_text = f"{question_text}\n\n{image_derived_text}".strip() if question_text else image_derived_text

    if not question_text.strip():
        raise ValueError("No question text provided or extracted from image.")

    await stage("classifying")
    # No separate AI call to classify the question first (it cost ~5 s before
    # anything appeared): the student's chosen topic is used as given, and on
    # "Other / Auto-detect" Logic works the topic, subtopic and difficulty out
    # itself in its answer (those are what the page shows). The notes lookup
    # then matches the question by meaning across the whole curriculum.
    # Logic's prompt and working are unchanged.
    classification = _classification_from_request(request)

    knowledge_context = await get_knowledge_context(
        db, question_text, classification.curriculum, classification.topic or None
    )

    await stage("writing")
    candidate, early_check = await _solve_and_start_check(
        question_text, request, classification, knowledge_context, on_partial
    )
    if on_event is not None:
        await on_event({"type": "partial", "solution": candidate})

    verification, revised = await _verify_and_revise(
        question_text, candidate, request, classification, knowledge_context, stage, on_partial, early_check
    )

    return _build_response(candidate, classification, verification, revised, knowledge_context, request.teaching_mode, extracted)


def _classification_from_request(request: SolveRequest) -> Classification:
    """The student's own choices; topic is "" when they left it on Auto-detect."""
    topic = request.topic if request.topic and request.topic != "Other / Auto-detect" else ""
    return Classification(
        curriculum=request.curriculum.value,
        level=request.level or "",
        topic=topic,
        subtopic="",
        difficulty="standard",
    )


async def _solve_and_start_check(
    question_text: str,
    request: SolveRequest,
    classification: Classification,
    knowledge_context: list[dict],
    on_partial: Callable[[dict], Awaitable[None]] | None,
    revision_note: str | None = None,
) -> tuple[dict, "asyncio.Task[dict] | None"]:
    """Writes the solution and starts checking it EARLY: the check needs only
    the working and the final answer, which Logic writes before "why this
    method works", the alternative methods, the calculator notes and the graph.
    So the check starts the moment the final answer is finished and runs while
    those last sections are still being written (they were ~25-40% of the
    writing time, and the check used to wait for them). The check itself and
    the working are unchanged. If the finished solution's working or answer
    differ from what was checked (e.g. streaming failed and the solve was
    redone), that early check is dropped and the caller checks again."""
    check_task: asyncio.Task | None = None
    checked: dict | None = None
    hint_mode = request.teaching_mode == TeachingMode.HINT

    async def watch(partial: dict) -> None:
        nonlocal check_task, checked
        if check_task is None and not hint_mode and partial.get("steps") and "final_answer" in partial:
            checked = dict(partial)
            check_task = asyncio.create_task(verify_solution(question_text, checked))
        if on_partial is not None:
            await on_partial(partial)

    try:
        candidate = await solve_question(
            question_text,
            classification.curriculum,
            classification.level,
            classification.topic,
            request.teaching_mode,
            knowledge_context,
            revision_note=revision_note,
            on_partial=watch,
        )
    except BaseException:
        if check_task is not None:
            check_task.cancel()
        raise

    if check_task is not None and not _same_working(checked, candidate):
        check_task.cancel()
        check_task = None
    return candidate, check_task


def _same_working(checked: dict | None, final: dict) -> bool:
    """True when the early-checked part matches the finished solution."""
    if not checked:
        return False
    return all(checked.get(k) == final.get(k) for k in ("steps", "final_answer", "topic", "given", "find"))


async def _verify_and_revise(
    question_text: str,
    candidate: dict,
    request: SolveRequest,
    classification: Classification,
    knowledge_context: list[dict],
    stage: Callable[[str], Awaitable[None]],
    on_partial: Callable[[dict], Awaitable[None]] | None,
    early_check: "asyncio.Task[dict] | None" = None,
) -> tuple[dict, bool]:
    settings = get_settings()
    revised = False

    # Hint mode intentionally withholds the answer; skip full verification
    # since there is no final answer yet to verify.
    if request.teaching_mode == TeachingMode.HINT:
        if early_check is not None:
            early_check.cancel()
        return {"is_correct": True, "issues": [], "independent_final_answer": None,
                "corrected_final_answer": None, "deterministic_checks": []}, revised

    await stage("checking")
    verification = await (early_check if early_check is not None else verify_solution(question_text, candidate))

    attempts = 0
    while not verification.get("is_correct", True) and attempts < settings.max_verification_revisions:
        attempts += 1
        issues = "; ".join(verification.get("issues", []))
        revision_note = f"{issues}. Independent check suggests: {verification.get('independent_final_answer')}"
        await stage("revising")
        new_candidate, early_check = await _solve_and_start_check(
            question_text, request, classification, knowledge_context, on_partial, revision_note=revision_note
        )
        candidate.clear()
        candidate.update(new_candidate)
        await stage("checking")
        verification = await (early_check if early_check is not None else verify_solution(question_text, candidate))
        revised = True

    return verification, revised


def _build_response(
    candidate: dict,
    classification: Classification,
    verification: dict,
    revised: bool,
    knowledge_context: list[dict],
    teaching_mode: TeachingMode,
    extracted: ExtractImageResponse | None,
) -> SolveResponse:
    steps = [SolutionStep(**s) for s in candidate.get("steps", [])]
    return SolveResponse(
        classification=Classification(
            curriculum=classification.curriculum,
            level=classification.level,
            topic=candidate.get("topic", classification.topic),
            subtopic=candidate.get("subtopic", classification.subtopic),
            difficulty=candidate.get("difficulty", classification.difficulty),
        ),
        given=candidate.get("given", ""),
        find=candidate.get("find", ""),
        method_chosen=candidate.get("method_chosen", ""),
        method_rationale=candidate.get("method_rationale", ""),
        command_term=candidate.get("command_term"),
        steps=steps,
        calculation_check=candidate.get("calculation_check", ""),
        final_answer=candidate.get("final_answer", ""),
        why_method_works=candidate.get("why_method_works", ""),
        alternative_methods=candidate.get("alternative_methods", []),
        calculator_notes=candidate.get("calculator_notes"),
        uncertainty_notes=candidate.get("uncertainty_notes"),
        verification=VerificationResult(
            is_correct=verification.get("is_correct", True),
            issues=verification.get("issues", []),
            independent_final_answer=verification.get("independent_final_answer"),
            corrected_final_answer=verification.get("corrected_final_answer"),
            deterministic_checks=verification.get("deterministic_checks", []),
            revised=revised,
        ),
        knowledge_citations=[
            KnowledgeCitation(source_title=c["source_title"], source_url=c["source_url"], similarity=c["similarity"])
            for c in knowledge_context
        ],
        teaching_mode=teaching_mode,
        extracted_from_image=extracted.model_dump() if extracted else None,
        graph=build_function_graphs(candidate.get("graphs"), candidate.get("graph_variable")),
    )
