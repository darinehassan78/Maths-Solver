import asyncio
import json
import logging

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.auth.context import current_user_var
from app.auth.dependencies import get_current_user_for_ai  # noqa: F401
from app.billing.access import count_solve, require_solver_access
from app.db.session import SessionLocal, get_db
from app.schemas.solve import (
    CheckWorkRequest,
    CheckWorkResponse,
    ExtractImageRequest,
    ExtractImageResponse,
    PdfExtractRequest,
    PdfExtractResponse,
    PdfQuestionResult,
    SimilarQuestionRequest,
    SimilarQuestionResponse,
    SolvePdfRequest,
    SolvePdfResponse,
    SolveRequest,
    SolveResponse,
)
from app.services.check_work_service import run_check_work
from app.services.pdf_service import extract_text_from_pdf, split_into_questions
from app.services.pipeline import run_pipeline
from app.services.similar_question_service import run_similar_question
from app.services.vision_service import extract_problem_from_image

router = APIRouter(prefix="/api", tags=["solve"])
logger = logging.getLogger(__name__)

# Questions in a PDF batch are solved concurrently up to this many at once
# rather than one-at-a-time — see pdf_service._VISION_CONCURRENCY for the
# same rationale (a fully sequential batch was taking 10+ minutes).
_SOLVE_PDF_CONCURRENCY = 4


@router.post("/solve", response_model=SolveResponse)
async def solve(request: SolveRequest, db: Session = Depends(get_db), _user=Depends(count_solve)):
    if not request.question_text and not request.image:
        raise HTTPException(400, "Provide question_text and/or an image.")
    try:
        return await run_pipeline(db, request)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/solve/stream")
async def solve_stream(request: SolveRequest, user=Depends(count_solve)):
    """Same as /api/solve, but streamed as newline-delimited JSON so the page
    can show progress and Logic's steps while they are written:
    {"type": "stage", ...} / {"type": "partial", ...} lines, then exactly one
    {"type": "result", "data": <SolveResponse>} or {"type": "error", "detail": ...}.
    """
    if not request.question_text and not request.image:
        raise HTTPException(400, "Provide question_text and/or an image.")
    queue: asyncio.Queue = asyncio.Queue()

    async def run() -> None:
        # The body streams after the route returns, outside the request's own
        # context, so the user is set again here and the task opens its own
        # database session (the request's one may already be closed).
        current_user_var.set(user)
        db = SessionLocal()
        try:
            response = await run_pipeline(db, request, on_event=queue.put)
            await queue.put({"type": "result", "data": response.model_dump(mode="json")})
        except ValueError as exc:
            await queue.put({"type": "error", "detail": str(exc)})
        except Exception:  # noqa: BLE001 - always end the stream with a message
            logger.exception("Streaming solve failed")
            await queue.put({"type": "error", "detail": "Something went wrong while solving. Please try again."})
        finally:
            db.close()
            await queue.put(None)

    async def lines():
        task = asyncio.create_task(run())
        try:
            while (event := await queue.get()) is not None:
                yield json.dumps(event) + "\n"
        finally:
            if not task.done():  # the student left the page: stop solving
                task.cancel()

    return StreamingResponse(
        lines(),
        media_type="application/x-ndjson",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@router.post("/extract-image", response_model=ExtractImageResponse)
async def extract_image(request: ExtractImageRequest, _user=Depends(require_solver_access)):
    try:
        return await extract_problem_from_image(request.image)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/check-work", response_model=CheckWorkResponse)
async def check_work(request: CheckWorkRequest, _user=Depends(require_solver_access)):
    if not request.student_work_text and not request.student_work_image:
        raise HTTPException(400, "Provide student_work_text and/or student_work_image.")
    try:
        return await run_check_work(request)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/similar-question", response_model=SimilarQuestionResponse)
async def similar_question(request: SimilarQuestionRequest, _user=Depends(require_solver_access)):
    try:
        return await run_similar_question(request)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/extract-pdf", response_model=PdfExtractResponse)
async def extract_pdf(request: PdfExtractRequest, _user=Depends(require_solver_access)):
    """Preview step: splits an uploaded PDF into its individual questions
    without solving them yet, so the frontend can show a count/list and let
    the student confirm before spending LLM calls on every one.
    """
    try:
        text = await extract_text_from_pdf(request.pdf)
        questions, total_found = await split_into_questions(text)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    return PdfExtractResponse(questions=questions, total_questions_found=total_found)


@router.post("/solve-pdf", response_model=SolvePdfResponse)
async def solve_pdf(request: SolvePdfRequest, _user=Depends(count_solve)):
    """Solves every question extracted from an uploaded PDF worksheet. Runs
    up to `_SOLVE_PDF_CONCURRENCY` pipelines at once — one bad/failing
    question shouldn't take the rest down, so each result still carries its
    own error instead of the whole request failing.
    """
    try:
        text = await extract_text_from_pdf(request.pdf)
        questions, total_found = await split_into_questions(text)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc

    semaphore = asyncio.Semaphore(_SOLVE_PDF_CONCURRENCY)

    async def _solve_one(i: int, question_text: str) -> PdfQuestionResult:
        async with semaphore:
            # session creation itself is inside the try (not just the
            # run_pipeline call) so a failure opening it degrades to this
            # one question's error rather than raising out of
            # asyncio.gather and failing the whole batch, discarding every
            # other question's already-completed solution.
            session = None
            try:
                # A fresh session per concurrent task — SQLAlchemy's Session
                # isn't safe to share across interleaved coroutines, and
                # run_pipeline both reads and writes through it (knowledge
                # retrieval + storing newly-researched notes).
                session = SessionLocal()
                solution = await run_pipeline(
                    session,
                    SolveRequest(
                        question_text=question_text,
                        curriculum=request.curriculum,
                        level=request.level,
                        topic=request.topic,
                        teaching_mode=request.teaching_mode,
                    ),
                )
                return PdfQuestionResult(question_number=i, question_text=question_text, solution=solution)
            except Exception as exc:
                return PdfQuestionResult(question_number=i, question_text=question_text, error=str(exc))
            finally:
                if session is not None:
                    session.close()

    results = await asyncio.gather(*(_solve_one(i, q) for i, q in enumerate(questions, start=1)))

    return SolvePdfResponse(questions_found=len(questions), total_questions_found=total_found, results=list(results))
