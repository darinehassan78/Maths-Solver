"""Tests for Ada's turn-routing logic (app/services/tutor_service.py).

Ada must never bypass Logic/Newton for a genuinely new problem/topic, but
must ALSO never re-call them for an ordinary conversational follow-up (see
the module docstring on tutor_service.py for why that matters for LLM-call
cost). These tests mock out the three things a turn can call — run_pipeline,
generate_verified_notes, generate_tutor_turn — and assert exactly the right
one(s) fire for each turn_intent.
"""
import asyncio
from unittest.mock import AsyncMock, patch

from app.core.curriculum_data import Curriculum, TutorMode
from app.schemas.notes import (
    NoteContent,
    PracticeQuestion,
    WorkedExample,
    WorkedExampleStep,
)
from app.schemas.solve import Classification, SolutionStep, SolveResponse, VerificationResult
from app.schemas.tutor import TutorMessageRequest
from app.services.tutor_service import handle_turn


def _fake_solve_response() -> SolveResponse:
    return SolveResponse(
        classification=Classification(curriculum="GCSE / IGCSE", topic="Algebra"),
        given="3x + 5 = 17",
        find="x",
        method_chosen="Balance both sides",
        method_rationale="Isolate x.",
        steps=[SolutionStep(step_number=1, work="$3x=12$", explanation="Subtract 5.")],
        calculation_check="ok",
        final_answer="$x=4$",
        why_method_works="Inverse operations.",
        verification=VerificationResult(is_correct=True),
        teaching_mode="teach_me",
    )


def _fake_note_content() -> NoteContent:
    step = WorkedExampleStep(step_number=1, work="$x^2$", explanation="square it")
    example = WorkedExample(prompt="Complete the square", steps=[step], result="$(x+1)^2$")
    practice = PracticeQuestion(prompt="Try one", answer="$1$")
    return NoteContent(
        topic_title="Completing the Square",
        curriculum="GCSE / IGCSE",
        level="",
        difficulty="standard",
        why_it_matters="Useful.",
        key_ideas=["idea"],
        formulas=["$$x^2$$"],
        visual_explanation="A picture.",
        worked_example=example,
        why_the_method_works="Because algebra.",
        common_mistakes=["mistake"],
        exam_tips=["tip"],
        memory_trick="trick",
        quick_practice=practice,
        challenge_question=practice,
    )


_FAKE_TUTOR_TURN = {
    "speech": "Let's take a look.",
    "whiteboard": [],
    "revealed_step_index": 1,
    "mode": "guided",
    "awaiting_student": False,
    "quick_replies": [],
    "intent": "continue",
}


def _run(coro):
    return asyncio.run(coro)


@patch("app.services.tutor_service.generate_tutor_turn", new_callable=AsyncMock)
@patch("app.services.tutor_service.generate_verified_notes", new_callable=AsyncMock)
@patch("app.services.tutor_service.run_pipeline", new_callable=AsyncMock)
def test_new_problem_calls_logic_not_newton(mock_pipeline, mock_notes, mock_turn):
    mock_pipeline.return_value = _fake_solve_response()
    mock_turn.return_value = dict(_FAKE_TUTOR_TURN)

    request = TutorMessageRequest(
        student_message="Solve 3x + 5 = 17",
        curriculum=Curriculum.GCSE_IGCSE,
        mode=TutorMode.GUIDED,
        turn_intent="new_problem",
    )
    response = _run(handle_turn(db=None, request=request))

    mock_pipeline.assert_awaited_once()
    mock_notes.assert_not_awaited()
    mock_turn.assert_awaited_once()
    assert response.active_problem is not None
    assert response.active_problem.final_answer == "$x=4$"
    assert response.active_notes is None


@patch("app.services.tutor_service.generate_tutor_turn", new_callable=AsyncMock)
@patch("app.services.tutor_service.generate_verified_notes", new_callable=AsyncMock)
@patch("app.services.tutor_service.run_pipeline", new_callable=AsyncMock)
def test_teach_topic_uses_static_notes_when_slug_known(mock_pipeline, mock_notes, mock_turn):
    mock_turn.return_value = dict(_FAKE_TUTOR_TURN)

    request = TutorMessageRequest(
        student_message="Teach me completing the square",
        curriculum=Curriculum.GCSE_IGCSE,
        turn_intent="teach_topic",
        notes_slug="completing-the-square",
    )
    response = _run(handle_turn(db=None, request=request))

    mock_pipeline.assert_not_awaited()
    mock_notes.assert_not_awaited()  # slug is in the static, approved library — no live generation
    mock_turn.assert_awaited_once()
    assert response.active_notes is not None
    assert response.active_notes.topic_title == "Completing the Square"


@patch("app.services.tutor_service.generate_tutor_turn", new_callable=AsyncMock)
@patch("app.services.tutor_service.generate_verified_notes", new_callable=AsyncMock)
@patch("app.services.tutor_service.run_pipeline", new_callable=AsyncMock)
def test_teach_topic_falls_back_to_live_generation_for_unknown_slug(mock_pipeline, mock_notes, mock_turn):
    mock_notes.return_value = _fake_note_content()
    mock_turn.return_value = dict(_FAKE_TUTOR_TURN)

    request = TutorMessageRequest(
        student_message="Teach me something new",
        curriculum=Curriculum.GCSE_IGCSE,
        turn_intent="teach_topic",
        topic="Algebra",
        subtopic="Some Unreleased Topic",
    )
    response = _run(handle_turn(db=None, request=request))

    mock_pipeline.assert_not_awaited()
    mock_notes.assert_awaited_once()
    mock_turn.assert_awaited_once()
    assert response.active_notes is not None


@patch("app.services.tutor_service.generate_tutor_turn", new_callable=AsyncMock)
@patch("app.services.tutor_service.generate_verified_notes", new_callable=AsyncMock)
@patch("app.services.tutor_service.run_pipeline", new_callable=AsyncMock)
def test_continue_calls_neither_logic_nor_newton(mock_pipeline, mock_notes, mock_turn):
    mock_turn.return_value = dict(_FAKE_TUTOR_TURN)

    request = TutorMessageRequest(
        student_message="Why did you subtract 5?",
        curriculum=Curriculum.GCSE_IGCSE,
        turn_intent="continue",
        active_problem=_fake_solve_response(),
        revealed_step_index=1,
    )
    response = _run(handle_turn(db=None, request=request))

    mock_pipeline.assert_not_awaited()
    mock_notes.assert_not_awaited()
    mock_turn.assert_awaited_once()
    # a "continue" turn never re-echoes active_problem/active_notes — the
    # frontend already has them cached from the turn that created them.
    assert response.active_problem is None
    assert response.active_notes is None
