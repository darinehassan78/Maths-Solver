from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user_optional
from app.db.session import get_db
from app.schemas.solve import (
    CheckWorkRequest,
    CheckWorkResponse,
    ExtractImageRequest,
    ExtractImageResponse,
    SimilarQuestionRequest,
    SimilarQuestionResponse,
    SolveRequest,
    SolveResponse,
)
from app.services.check_work_service import run_check_work
from app.services.pipeline import run_pipeline
from app.services.similar_question_service import run_similar_question
from app.services.vision_service import extract_problem_from_image

router = APIRouter(prefix="/api", tags=["solve"])


@router.post("/solve", response_model=SolveResponse)
async def solve(request: SolveRequest, db: Session = Depends(get_db), _user=Depends(get_current_user_optional)):
    if not request.question_text and not request.image:
        raise HTTPException(400, "Provide question_text and/or an image.")
    try:
        return await run_pipeline(db, request)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@router.post("/extract-image", response_model=ExtractImageResponse)
async def extract_image(request: ExtractImageRequest, _user=Depends(get_current_user_optional)):
    return await extract_problem_from_image(request.image)


@router.post("/check-work", response_model=CheckWorkResponse)
async def check_work(request: CheckWorkRequest, _user=Depends(get_current_user_optional)):
    if not request.student_work_text and not request.student_work_image:
        raise HTTPException(400, "Provide student_work_text and/or student_work_image.")
    return await run_check_work(request)


@router.post("/similar-question", response_model=SimilarQuestionResponse)
async def similar_question(request: SimilarQuestionRequest, _user=Depends(get_current_user_optional)):
    return await run_similar_question(request)
