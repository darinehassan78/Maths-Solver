import asyncio
from unittest.mock import AsyncMock, patch

from app.agents.solver_agent import solve_question
from app.core.curriculum_data import TeachingMode


class TestSolverAgentTokenBudget:
    @patch("app.agents.solver_agent.get_llm_provider")
    def test_max_tokens_is_generous_enough_for_a_multi_part_answer(self, mock_get_provider):
        # Regression: this is the most token-hungry JSON schema in the
        # codebase (full step-by-step working, alternative methods,
        # calculator notes, optional graph spec, ...). At the old cap of
        # 4096, a genuinely realistic multi-part question (e.g. a 4-part
        # calculus question) got cut off mid-JSON-string on Claude Sonnet 5
        # (whose default explanations run noticeably longer than Gemini's
        # for the same prompt), surfacing as a confusing raw
        # "Unterminated string" / "Expecting ',' delimiter" JSON parse
        # error instead of a real answer. Assert a generous floor rather
        # than the exact value so future tuning isn't pinned too tightly.
        mock_provider = AsyncMock()
        mock_provider.complete.return_value = (
            '{"given": "g", "find": "f", "method_chosen": "m", "method_rationale": "r", '
            '"steps": [], "calculation_check": "c", "final_answer": "a", '
            '"why_method_works": "w"}'
        )
        mock_get_provider.return_value = mock_provider

        asyncio.run(
            solve_question(
                question_text="A multi-part question",
                curriculum="IB Mathematics AA SL",
                level="SL",
                topic="Differentiation",
                teaching_mode=TeachingMode.TEACH_ME,
                knowledge_context=[],
            )
        )

        _, kwargs = mock_provider.complete.call_args
        assert kwargs["max_tokens"] >= 8000
