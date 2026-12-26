"""Regression tests for every agent's max_tokens ceiling.

Every one of these was originally sized for Gemini flash-lite's terser
output. After switching LLM_PROVIDER to Anthropic, several started
truncating mid-JSON-string on Claude Sonnet 5's more verbose responses to
the exact same prompts — json.loads() then raises a confusing raw
"Unterminated string" / "Expecting ',' delimiter" error instead of a real
answer. Reproduced live for solver_agent (2026-09-17) and verification_agent
(2026-09-28); the rest were bumped proactively since the same schemas /
failure mode apply. Assert a generous floor rather than the exact value so
future tuning isn't pinned too tightly — the point is "don't silently
shrink back toward the sizes that were proven too small."
"""
import asyncio
from unittest.mock import AsyncMock, patch

from app.agents.check_work_agent import check_student_work
from app.agents.notes_agent import generate_notes_content
from app.agents.similar_question_agent import generate_similar_question
from app.agents.tutor_agent import generate_tutor_turn
from app.agents.verification_agent import verify_solution
from app.core.curriculum_data import TutorMode

_MINIMAL_JSON = '{"a": 1}'


def _mock_provider(return_value: str = _MINIMAL_JSON) -> AsyncMock:
    provider = AsyncMock()
    provider.complete.return_value = return_value
    provider.complete_vision.return_value = return_value
    return provider


class TestAgentTokenBudgets:
    @patch("app.agents.check_work_agent.get_llm_provider")
    def test_check_work_agent(self, mock_get_provider):
        mock_get_provider.return_value = _mock_provider(
            '{"student_approach_summary": "s", "is_fully_correct": true, "overall_feedback": "f"}'
        )
        asyncio.run(check_student_work("question", "student work", None))
        _, kwargs = mock_get_provider.return_value.complete.call_args
        assert kwargs["max_tokens"] >= 4000

    @patch("app.agents.notes_agent.get_llm_provider")
    def test_notes_agent(self, mock_get_provider):
        mock_get_provider.return_value = _mock_provider()
        asyncio.run(generate_notes_content("Algebra", "Linear equations", "GCSE / IGCSE", ""))
        _, kwargs = mock_get_provider.return_value.complete.call_args
        assert kwargs["max_tokens"] >= 8000

    @patch("app.agents.similar_question_agent.get_llm_provider")
    def test_similar_question_agent(self, mock_get_provider):
        mock_get_provider.return_value = _mock_provider(
            '{"new_question": "q", "topic": "t", "tests_concept": "c", "difficulty": "d"}'
        )
        asyncio.run(generate_similar_question("original question", "GCSE / IGCSE", "", "Algebra"))
        _, kwargs = mock_get_provider.return_value.complete.call_args
        assert kwargs["max_tokens"] >= 1500

    @patch("app.agents.tutor_agent.get_llm_provider")
    def test_tutor_agent(self, mock_get_provider):
        mock_get_provider.return_value = _mock_provider(
            '{"speech": "s", "whiteboard": [], "revealed_step_index": 0, "mode": "guided", '
            '"awaiting_student": true, "quick_replies": [], "intent": "continue"}'
        )
        asyncio.run(
            generate_tutor_turn(
                conversation=[],
                student_message="Solve 2x = 4",
                mode=TutorMode.GUIDED,
                curriculum="GCSE / IGCSE",
                level="",
                turn_intent="new_problem",
                active_problem=None,
                active_notes=None,
                active_question=None,
                mark_result=None,
                revealed_step_index=0,
            )
        )
        _, kwargs = mock_get_provider.return_value.complete.call_args
        assert kwargs["max_tokens"] >= 4000

    @patch("app.agents.verification_agent.get_llm_provider")
    @patch("app.agents.verification_agent.run_deterministic_verification", new_callable=AsyncMock)
    def test_verification_agent(self, mock_deterministic, mock_get_provider):
        mock_deterministic.return_value = []
        mock_get_provider.return_value = _mock_provider('{"is_correct": true}')
        asyncio.run(verify_solution("question", {"final_answer": "x=4"}))
        _, kwargs = mock_get_provider.return_value.complete.call_args
        assert kwargs["max_tokens"] >= 4000
