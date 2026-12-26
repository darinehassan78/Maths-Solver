from fastapi.testclient import TestClient

from app.api.routes import solve as solve_routes
from app.auth.dependencies import get_current_user_optional
from app.main import app
from app.schemas.solve import Classification, SolveResponse, TeachingMode, VerificationResult


def _fake_solution(question_text: str) -> SolveResponse:
    return SolveResponse(
        classification=Classification(curriculum="IB Mathematics AA SL", level="SL", topic="Algebra", subtopic="", difficulty="foundation"),
        given=question_text,
        find="x",
        method_chosen="Direct calculation",
        method_rationale="",
        steps=[],
        calculation_check="",
        verification=VerificationResult(is_correct=True),
        final_answer="42",
        why_method_works="",
        alternative_methods=[],
        calculator_notes=None,
        uncertainty_notes=None,
        knowledge_citations=[],
        teaching_mode=TeachingMode.TEACH_ME,
        extracted_from_image=None,
        graph=None,
    )


class TestSolvePdfBatchResilience:
    def test_one_bad_session_does_not_sink_the_whole_batch(self, monkeypatch):
        # Regression: SessionLocal() used to be called before the per-task
        # try/except, so a failure opening a DB session for one concurrent
        # question propagated out of asyncio.gather (default
        # return_exceptions=False) and 500'd the entire /api/solve-pdf
        # request, discarding every other question's already-completed
        # solution — contradicting the route's own "one bad question
        # shouldn't take the rest down" comment.
        app.dependency_overrides[get_current_user_optional] = lambda: None

        async def fake_extract_text_from_pdf(pdf):
            return "raw pdf text"

        async def fake_split_into_questions(text):
            return (["Question one", "Question two", "Question three"], 3)

        call_count = {"n": 0}

        def flaky_session_local():
            call_count["n"] += 1
            if call_count["n"] == 2:
                raise RuntimeError("simulated DB connection failure")
            return real_session_local()

        async def fake_run_pipeline(session, request):
            return _fake_solution(request.question_text)

        real_session_local = solve_routes.SessionLocal
        monkeypatch.setattr(solve_routes, "extract_text_from_pdf", fake_extract_text_from_pdf)
        monkeypatch.setattr(solve_routes, "split_into_questions", fake_split_into_questions)
        monkeypatch.setattr(solve_routes, "SessionLocal", flaky_session_local)
        monkeypatch.setattr(solve_routes, "run_pipeline", fake_run_pipeline)

        try:
            response = TestClient(app).post(
                "/api/solve-pdf",
                json={
                    "pdf": {"base64_data": "ZmFrZQ=="},
                    "curriculum": "IB Mathematics AA SL",
                },
            )
        finally:
            app.dependency_overrides.pop(get_current_user_optional, None)

        assert response.status_code == 200
        body = response.json()
        assert body["questions_found"] == 3
        results = body["results"]
        assert len(results) == 3
        errored = [r for r in results if r["error"]]
        solved = [r for r in results if r["solution"]]
        assert len(errored) == 1
        assert "simulated DB connection failure" in errored[0]["error"]
        assert len(solved) == 2
