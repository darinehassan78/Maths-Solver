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
import json
import logging
import re

from sqlalchemy.orm import Session

from app.agents.tutor_agent import generate_tutor_turn
from app.api.routes.notes import library_page
from app.assessments.generators import generate_revision_session
from app.assessments.marking import mark_question
from app.assessments.schemas import Question as RevisionQuestion
from app.assessments.schemas import RevisionSpec
from app.core.curriculum_data import Curriculum, TeachingMode, TutorMode
from app.schemas.notes import NoteContent, NotesRequest
from app.schemas.solve import SolveRequest
from app.schemas.tutor import TutorMessageRequest, TutorMessageResponse, WhiteboardBlock
from app.services.notes_service import generate_verified_notes
from app.knowledge.vector_store import retrieve_relevant_knowledge
from app.services.pipeline import run_pipeline
from app.tools.dispatch import run_deterministic_verification

log = logging.getLogger(__name__)
# A reply that contains some maths (a digit, an operator or a variable next
# to a number) is worth checking with Logic's tools; "ok", "why?" is not.
_HAS_MATHS = re.compile(r"\d|[=+\-*/^√]|\b[a-z]\s*[=<>]")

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

    # Logic's own SymPy/SciPy checks on the student's working, so Ada can
    # say "that step is right" from a computed fact, not a guess.
    work_check = None
    if (
        request.turn_intent == "continue"
        and active_problem is not None
        and active_question is None
        and _HAS_MATHS.search(request.student_message or "")
    ):
        work_check = await _check_student_work(active_problem, request.student_message)

    # The same stored textbook knowledge Newton is grounded on.
    reference_knowledge = await _retrieve_knowledge(db, request, active_problem, active_notes, active_question)

    async def teach(intent, problem):
        return await generate_tutor_turn(
            conversation=request.conversation,
            student_message=request.student_message,
            mode=request.mode,
            curriculum=request.curriculum.value,
            level=request.level,
            turn_intent=intent,
            active_problem=problem,
            active_notes=active_notes if problem is active_problem else None,
            active_question=active_question if problem is active_problem else None,
            mark_result=mark_result if problem is active_problem else None,
            revealed_step_index=request.revealed_step_index if problem is active_problem else 0,
            reference_knowledge=reference_knowledge,
            student_work_check=work_check if problem is active_problem else None,
        )

    turn = await teach(request.turn_intent, active_problem)

    # A brand-new question typed mid-chat: Ada hands it to Logic instead of
    # improvising, then teaches from the verified solution.
    new_text = (turn.get("new_problem_text") or "").strip()
    if turn.get("intent") == "solve_new_problem" and new_text and request.turn_intent == "continue":
        try:
            solved = await run_pipeline(db, SolveRequest(
                question_text=new_text,
                curriculum=request.curriculum,
                level=request.level,
                teaching_mode=TeachingMode.TEACH_ME,
            ))
            active_problem, active_notes, active_question = solved, None, None
            turn = await teach("new_problem", solved)
            return _build_response(turn, request, active_problem, None, None, new_problem=True)
        except Exception:  # noqa: BLE001 - fall back to Ada's own reply
            log.exception("Ada's mid-chat Logic call failed")

    # Ada asks for the next bank question via her own JSON output rather
    # than the backend deciding on its behalf (e.g. "make it harder" is a
    # judgement call about the conversation, not something to hardcode
    # here) — see the revision-mode rules in prompts.py.
    if active_question is not None and turn.get("intent") == "next_question":
        next_question = _resolve_revision_question(request, exclude_ids=[active_question.id])
        active_question = next_question or active_question

    return _build_response(turn, request, active_problem, active_notes, active_question)


async def _check_student_work(problem, student_message: str) -> list[dict] | None:
    question = (
        f"Original problem: given {problem.given}; find {problem.find}.\n"
        f"Verified steps: " + json.dumps([s.model_dump() for s in problem.steps], ensure_ascii=False)
        + f"\nVerified final answer: {problem.final_answer}"
    )
    candidate = {"topic": problem.classification.topic, "final_answer": student_message,
                 "student_working": student_message}
    try:
        results = await run_deterministic_verification(question, candidate)
    except Exception:  # noqa: BLE001 - an optional cross-check, never fatal
        log.exception("student work check failed")
        return None
    results = [r for r in results if "result" in r]
    return results or None


async def _retrieve_knowledge(db, request, problem, notes, question) -> list[dict]:
    if problem is not None:
        topic, query = problem.classification.topic, f"{problem.classification.topic}: {problem.find}"
    elif notes is not None:
        topic, query = notes.topic or None, f"{notes.topic}: {notes.topic_title}"
    elif question is not None:
        topic, query = question.topic, f"{question.topic}: {question.subtopic}"
    else:
        topic, query = None, request.student_message
    if not query or not query.strip():
        return []
    try:
        hits = await retrieve_relevant_knowledge(
            db, query, curriculum=request.curriculum.value, topic=topic, top_k=3, min_similarity=0.6
        )
        if not hits:
            # The store is mostly Edexcel IAL textbook notes; the methods are
            # the same in GCSE/IB/American courses, so allow a strong match
            # from any curriculum.
            hits = await retrieve_relevant_knowledge(db, query, top_k=3, min_similarity=0.8)
    except Exception:  # noqa: BLE001 - e.g. embedding provider unavailable
        log.warning("Ada knowledge retrieval unavailable", exc_info=True)
        return []
    keep = ("topic", "subtopic", "rule_or_method", "worked_explanation", "source_title")
    return [{k: h.get(k) for k in keep} for h in hits]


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
        content = library_page(request.notes_slug)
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
    new_problem: bool = False,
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
        intent="new_problem" if new_problem else turn.get("intent", request.turn_intent),
        # Only echoed back when THIS turn produced them, so the frontend
        # knows to cache a freshly-created problem/notes; a "continue" turn
        # leaves these None and the frontend keeps using what it already has.
        active_problem=active_problem if (new_problem or request.turn_intent == "new_problem") else None,
        active_notes=active_notes if request.turn_intent == "teach_topic" else None,
        # Unlike the two above, always echoed — see TutorMessageResponse's
        # docstring for why (it can change mid-conversation, on a plain
        # "continue" turn, not just on the turn that first created it).
        active_question=active_question,
    )
