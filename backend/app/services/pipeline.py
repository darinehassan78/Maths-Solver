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
from app.services.classification_service import classify_question
from app.services.research_service import get_knowledge_context
from app.services.vision_service import extract_problem_from_image


async def run_pipeline(db: Session, request: SolveRequest) -> SolveResponse:
    extracted: ExtractImageResponse | None = None
    question_text = request.question_text or ""

    if request.image is not None:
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

    classification = await classify_question(question_text, request.curriculum, request.level, request.topic)

    knowledge_context = await get_knowledge_context(
        db, question_text, classification.curriculum, classification.topic
    )

    candidate = await solve_question(
        question_text,
        classification.curriculum,
        classification.level,
        classification.topic,
        request.teaching_mode,
        knowledge_context,
    )

    verification, revised = await _verify_and_revise(db, question_text, candidate, request, classification, knowledge_context)

    return _build_response(candidate, classification, verification, revised, knowledge_context, request.teaching_mode, extracted)


async def _verify_and_revise(
    db: Session,
    question_text: str,
    candidate: dict,
    request: SolveRequest,
    classification: Classification,
    knowledge_context: list[dict],
) -> tuple[dict, bool]:
    settings = get_settings()
    revised = False

    # Hint mode intentionally withholds the answer; skip full verification
    # since there is no final answer yet to verify.
    if request.teaching_mode == TeachingMode.HINT:
        return {"is_correct": True, "issues": [], "independent_final_answer": None,
                "corrected_final_answer": None, "deterministic_checks": []}, revised

    verification = await verify_solution(question_text, candidate)

    attempts = 0
    while not verification.get("is_correct", True) and attempts < settings.max_verification_revisions:
        attempts += 1
        issues = "; ".join(verification.get("issues", []))
        revision_note = f"{issues}. Independent check suggests: {verification.get('independent_final_answer')}"
        candidate.clear()
        candidate.update(
            await solve_question(
                question_text,
                classification.curriculum,
                classification.level,
                classification.topic,
                request.teaching_mode,
                knowledge_context,
                revision_note=revision_note,
            )
        )
        verification = await verify_solution(question_text, candidate)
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
    )
