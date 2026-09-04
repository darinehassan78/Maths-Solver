"""API routes for the Assessments & Revision feature. Entirely separate
router/prefix from solve.py (Logic-Solve) and notes.py (Newton-Notes) —
neither of those files is imported here, and this router only needs one
line added to app/main.py to be wired in.
"""
from fastapi import APIRouter, HTTPException

from app.assessments.analytics import build_feedback
from app.assessments.curriculum_map import list_verified_tree
from app.assessments.generators import (
    generate_assessment,
    generate_diagnostic_for_subtopic,
    generate_revision_session,
)
from app.assessments.marking import mark_question
from app.assessments.question_bank import QUESTIONS_BY_ID
from app.assessments.schemas import (
    ASSESSMENT_TYPES,
    AssessmentSpec,
    GeneratedAssessment,
    MarkResult,
    Question,
    RevisionSpec,
    StudentFeedback,
    StudentResponse,
)

router = APIRouter(prefix="/api/assessments", tags=["assessments"])


@router.get("/curriculum-map")
def get_curriculum_map():
    """The verified Curriculum -> Year/Grade -> Course -> Topic ->
    [Subtopics] tree — the ONLY choices the frontend selector should ever
    offer. Anything not in this tree is CURRICULUM_MAPPING_UNVERIFIED.
    """
    return list_verified_tree()


@router.post("/revision", response_model=list[Question])
def start_revision(spec: RevisionSpec):
    questions = generate_revision_session(spec)
    if not questions:
        raise HTTPException(
            404,
            "No verified questions match this selection yet — this curriculum/year/topic combination "
            "may still be CURRICULUM_MAPPING_UNVERIFIED, or outside the current small sample.",
        )
    return questions


@router.post("/assessment", response_model=GeneratedAssessment)
def create_assessment(spec: AssessmentSpec):
    if spec.assessment_type not in ASSESSMENT_TYPES:
        raise HTTPException(400, f"Unknown assessment_type {spec.assessment_type!r}. Must be one of {sorted(ASSESSMENT_TYPES)}.")
    result = generate_assessment(spec)
    if not result.questions:
        raise HTTPException(
            404,
            "No verified questions match this selection yet — this curriculum/year/topic combination "
            "may still be CURRICULUM_MAPPING_UNVERIFIED, or outside the current small sample.",
        )
    return result


@router.get("/diagnostic")
def get_diagnostic(curriculum: str, year_grade: str, course: str, subtopic: str):
    questions = generate_diagnostic_for_subtopic(curriculum, year_grade, course, subtopic)
    if not questions:
        raise HTTPException(404, "No verified diagnostic questions available for this subtopic yet.")
    return questions


@router.post("/mark", response_model=MarkResult)
def mark_answer(response: StudentResponse):
    question = QUESTIONS_BY_ID.get(response.question_id)
    if question is None:
        raise HTTPException(404, f"No question with id {response.question_id!r}.")
    return mark_question(question, response.student_answer)


@router.post("/feedback", response_model=StudentFeedback)
def get_feedback(responses: list[StudentResponse]):
    results: list[MarkResult] = []
    for r in responses:
        question = QUESTIONS_BY_ID.get(r.question_id)
        if question is None:
            raise HTTPException(404, f"No question with id {r.question_id!r}.")
        results.append(mark_question(question, r.student_answer))
    return build_feedback(results)
