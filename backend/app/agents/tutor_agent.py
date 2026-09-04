import json

from app.agents.prompts import (
    TUTOR_INTRO_NEW_PROBLEM_ADDENDUM,
    TUTOR_INTRO_REVISION_ADDENDUM,
    TUTOR_INTRO_TOPIC_ADDENDUM,
    TUTOR_SYSTEM_PROMPT,
)
from app.assessments.schemas import MarkResult
from app.assessments.schemas import Question as RevisionQuestion
from app.core.curriculum_data import TutorMode
from app.providers.factory import AgentRole, get_llm_provider
from app.schemas.notes import NoteContent
from app.schemas.solve import SolveResponse
from app.schemas.tutor import TurnIntent, TutorTurn
from app.utils.json_utils import extract_json_object


def _build_user_prompt(
    conversation: list[TutorTurn],
    student_message: str,
    mode: TutorMode,
    curriculum: str,
    level: str | None,
    turn_intent: TurnIntent,
    active_problem: SolveResponse | None,
    active_notes: NoteContent | None,
    active_question: RevisionQuestion | None,
    mark_result: MarkResult | None,
    revealed_step_index: int,
) -> str:
    parts = [
        f"Curriculum: {curriculum}",
        f"Level: {level or 'unspecified'}",
        f"mode: {mode.value}",
        f"revealed_step_index so far: {revealed_step_index}",
    ]

    if conversation:
        transcript = "\n".join(f"{t.role}: {t.text}" for t in conversation)
        parts.append(f"Conversation so far:\n{transcript}")

    if active_problem is not None:
        parts.append(
            "verified_solution (from Logic — the ONLY source of truth for this problem, "
            "do not compute anything beyond it):\n"
            + json.dumps(active_problem.model_dump(), ensure_ascii=False)
        )
    if active_notes is not None:
        parts.append(
            "verified_notes (from Newton — the ONLY source of truth for this topic, "
            "do not add facts beyond it):\n"
            + json.dumps(active_notes.model_dump(), ensure_ascii=False)
        )
    if active_question is not None:
        parts.append(
            "verified_question (a real question from the verified GCSE Edexcel question bank — the "
            "ONLY source of truth for this quiz question; present its 'question' field in your own "
            "words, but never change the maths or substitute a different question):\n"
            + json.dumps(active_question.model_dump(), ensure_ascii=False)
        )
    if mark_result is not None:
        parts.append(
            "objective_mark_result (computed deterministically against the student's last message, "
            "not by you — trust this over your own judgement of whether they were right):\n"
            + json.dumps(mark_result.model_dump(), ensure_ascii=False)
        )

    if turn_intent == "new_problem":
        parts.append(TUTOR_INTRO_NEW_PROBLEM_ADDENDUM)
    elif turn_intent == "teach_topic":
        parts.append(TUTOR_INTRO_TOPIC_ADDENDUM)
    elif turn_intent == "start_revision":
        parts.append(TUTOR_INTRO_REVISION_ADDENDUM)

    parts.append(f"Student just said:\n{student_message}")
    return "\n\n".join(parts)


async def generate_tutor_turn(
    conversation: list[TutorTurn],
    student_message: str,
    mode: TutorMode,
    curriculum: str,
    level: str | None,
    turn_intent: TurnIntent,
    active_problem: SolveResponse | None,
    active_notes: NoteContent | None,
    active_question: RevisionQuestion | None,
    mark_result: MarkResult | None,
    revealed_step_index: int,
) -> dict:
    """Ada's single teaching call: given whatever ground truth Logic/Newton/
    the question bank already produced (or none, for a pure follow-up),
    decide what to say and show next. Same one-call, structured-JSON shape
    as solve_question/generate_notes_content — see those for the pattern
    this mirrors.
    """
    provider = get_llm_provider(AgentRole.TUTOR)
    user_prompt = _build_user_prompt(
        conversation,
        student_message,
        mode,
        curriculum,
        level,
        turn_intent,
        active_problem,
        active_notes,
        active_question,
        mark_result,
        revealed_step_index,
    )
    raw = await provider.complete(
        system=TUTOR_SYSTEM_PROMPT, user_prompt=user_prompt, max_tokens=2048, temperature=0.5
    )
    return extract_json_object(raw)
