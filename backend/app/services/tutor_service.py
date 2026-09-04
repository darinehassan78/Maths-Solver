"""Orchestrates Ada, the AI Maths Tutor: a conversational layer ON TOP of
Logic (solving) and Newton (notes) — never a replacement for either. See
app/agents/tutor_agent.py for the single teaching call this makes, and the
implementation plan for the full "why" behind this shape.

Deliberately stateless like the rest of this backend: the frontend holds the
conversation transcript plus whichever of `active_problem`/`active_notes`
Logic/Newton already produced earlier in the SAME conversation, and sends
them back every turn. That keeps ordinary back-and-forth ("why did you do
that?", "I don't get it", a student's attempted answer) to exactly ONE LLM
call — Logic/Newton are only invoked again when the student actually starts
a new problem or a new topic.
"""
from sqlalchemy.orm import Session

from app.agents.tutor_agent import generate_tutor_turn
from app.api.routes.notes import _AVAILABLE_TOPICS
from app.assessments.generators import generate_revision_session
from app.assessments.marking import mark_question
from app.assessments.schemas import Question as RevisionQuestion
from app.assessments.schemas import RevisionSpec
from app.core.curriculum_data import Curriculum, TeachingMode, TutorMode
from app.schemas.notes import NoteContent, NotesRequest
from app.schemas.solve import SolveRequest
from app.schemas.tutor import TutorMessageRequest, TutorMessageResponse, WhiteboardBlock
from app.services.notes_service import generate_verified_notes
from app.services.pipeline import run_pipeline

# The verified curriculum map (app/assessments/curriculum_map.py) currently
# only has ONE fully-verified combination — Edexcel IGCSE Mathematics A,
# Year 10, Higher tier — everything else is intentionally unpopulated
# (start-small scope, see that module's own docstring). Revision mode only
# pulls real bank questions for that exact combination; any other
# curriculum falls back to Ada improvising a quiz question herself (the
# pre-existing behaviour) rather than querying a pool that's empty anyway.
_REVISION_YEAR_GRADE = "Year 10"
_REVISION_COURSE = "Higher"


async def handle_turn(db: Session, request: TutorMessageRequest) -> TutorMessageResponse:
    active_problem = request.active_problem
    active_notes = request.active_notes
    active_question = request.active_question

    if request.turn_intent == "new_problem":
        solve_request = SolveRequest(
            question_text=request.student_message or None,
            image=request.image,
            curriculum=request.curriculum,
            level=request.level,
            teaching_mode=TeachingMode.TEACH_ME,  # Ada paces the reveal herself, not Logic
        )
        active_problem = await run_pipeline(db, solve_request)
        active_notes = None
        active_question = None
    elif request.turn_intent == "teach_topic":
        active_notes = await _resolve_notes(request)
        active_problem = None
        active_question = None
    elif request.turn_intent == "start_revision":
        active_question = _resolve_revision_question(request)
        active_problem = None
        active_notes = None

    # Deterministic, LLM-free grading against the bank's own answer key —
    # computed on every ordinary reply while a revision question is active,
    # so Ada is always handed an objective verdict rather than guessing
    # correctness herself (see prompts.py's revision-mode rules).
    mark_result = None
    if active_question is not None and request.turn_intent == "continue" and request.student_message:
        mark_result = mark_question(active_question, request.student_message)

    turn = await generate_tutor_turn(
        conversation=request.conversation,
        student_message=request.student_message,
        mode=request.mode,
        curriculum=request.curriculum.value,
        level=request.level,
        turn_intent=request.turn_intent,
        active_problem=active_problem,
        active_notes=active_notes,
        active_question=active_question,
        mark_result=mark_result,
        revealed_step_index=request.revealed_step_index,
    )

    # Ada asks for the next bank question via her own JSON output rather
    # than the backend deciding on its behalf (e.g. "make it harder" is a
    # judgement call about the conversation, not something to hardcode
    # here) — see the revision-mode rules in prompts.py.
    if active_question is not None and turn.get("intent") == "next_question":
        next_question = _resolve_revision_question(request, exclude_ids=[active_question.id])
        active_question = next_question or active_question

    return _build_response(turn, request, active_problem, active_notes, active_question)


def _resolve_revision_question(
    request: TutorMessageRequest, exclude_ids: list[str] | None = None
) -> RevisionQuestion | None:
    if request.curriculum != Curriculum.GCSE_IGCSE:
        return None
    pool = generate_revision_session(
        RevisionSpec(
            curriculum=request.curriculum.value,
            year_grade=_REVISION_YEAR_GRADE,
            course=_REVISION_COURSE,
            topic=request.topic,
            subtopic=request.subtopic,
            count=1,
            exclude_ids=exclude_ids or [],
        )
    )
    return pool[0] if pool else None


async def _resolve_notes(request: TutorMessageRequest) -> NoteContent:
    if request.notes_slug:
        content = _AVAILABLE_TOPICS.get(request.notes_slug)
        if content is not None:
            return content

    if not request.topic or not request.subtopic:
        raise ValueError("teach_topic requires either a known notes_slug or a topic + subtopic.")

    return await generate_verified_notes(
        NotesRequest(
            topic=request.topic,
            subtopic=request.subtopic,
            curriculum=request.curriculum,
            level=request.level or "",
        )
    )


def _build_response(
    turn: dict,
    request: TutorMessageRequest,
    active_problem,
    active_notes,
    active_question,
) -> TutorMessageResponse:
    try:
        mode = TutorMode(turn.get("mode"))
    except ValueError:
        mode = request.mode

    whiteboard = [WhiteboardBlock(**b) for b in turn.get("whiteboard", [])]

    return TutorMessageResponse(
        speech=turn.get("speech", ""),
        whiteboard=whiteboard,
        revealed_step_index=turn.get("revealed_step_index", request.revealed_step_index),
        mode=mode,
        awaiting_student=turn.get("awaiting_student", False),
        quick_replies=turn.get("quick_replies", []),
        intent=turn.get("intent", request.turn_intent),
        # Only echoed back when THIS turn produced them, so the frontend
        # knows to cache a freshly-created problem/notes; a "continue" turn
        # leaves these None and the frontend keeps using what it already has.
        active_problem=active_problem if request.turn_intent == "new_problem" else None,
        active_notes=active_notes if request.turn_intent == "teach_topic" else None,
        # Unlike the two above, always echoed — see TutorMessageResponse's
        # docstring for why (it can change mid-conversation, on a plain
        # "continue" turn, not just on the turn that first created it).
        active_question=active_question,
    )
