"""Question-bank data schema for the Assessments & Revision feature.

Deliberately a flat, JSON-serialisable shape (mirrors the metadata example
in the feature spec) so the frontend can consume it directly. Kept in its
own module rather than reusing app/schemas/notes.py because a question and
a page of revision notes are structurally different things — this schema
has no dependency on notes.py and notes.py is never imported here.
"""
from pydantic import BaseModel, Field

DIFFICULTY_LABELS: dict[int, str] = {
    1: "Foundation",
    2: "Standard",
    3: "Challenging",
    4: "Exam Style",
    5: "Mastery",
}


class WorkedSolutionStep(BaseModel):
    step_number: int
    work: str  # LaTeX-wrapped, same convention as Newton-Notes' WorkedExampleStep
    explanation: str


class MarkSchemePoint(BaseModel):
    """One line of an exam-style mark scheme, using real Edexcel-style
    codes so the marking feels authentic rather than a generic rubric.
    """

    code: str  # e.g. "M1", "A1", "B1", "C1", "M1dep"
    marks: int
    description: str


class DiagramSpec(BaseModel):
    """Structured, re-renderable diagram data (never a flat image) — same
    principle as NoteContent.graph/area_model_grid in Newton-Notes: exact
    numeric data the frontend can draw precisely, not prose.
    """

    kind: str  # "triangle" | "circle" | "bar_chart" | "coordinate_grid" | "cuboid" | ...
    data: dict
    caption: str | None = None


class Question(BaseModel):
    id: str

    # Curriculum context — every field required, nothing inferred.
    curriculum: str
    exam_board: str
    qualification: str
    year_grade: str
    course: str
    topic: str
    subtopic: str

    difficulty: int = Field(ge=1, le=5)
    difficulty_label: str
    question_type: str
    calculator_allowed: bool
    marks: int
    estimated_minutes: int

    skills: list[str]
    prerequisites: list[str]

    question: str
    answer: str
    answer_type: str  # see marking.AnswerType
    accepted_equivalents: list[str] = []

    worked_solution: list[WorkedSolutionStep]
    mark_scheme: list[MarkSchemePoint]
    common_mistakes: list[str]
    teacher_notes: str = ""

    diagram: DiagramSpec | None = None
    options: list[str] | None = None  # multiple-choice only
    correct_option_index: int | None = None

    # Three-stage validation record (Rule 12 of the spec) — a question is
    # only ever registered in the bank once all four are True; see
    # tests/test_assessments.py for the checks behind each flag.
    curriculum_validated: bool
    year_validated: bool
    math_validated: bool
    exam_style_validated: bool

    verification_notes: list[str] = []


class ExamStyleProfile(BaseModel):
    """What "authentic style" means for one curriculum/exam-board/
    qualification combination. Populated from known, real assessment
    conventions for that board (never invented) — see exam_style_profiles.py.
    """

    curriculum: str
    exam_board: str
    qualification: str
    level: str | None = None

    command_terms: list[str]
    common_question_structures: list[str]
    marking_style: str
    calculator_rules: str
    reasoning_expectations: str
    problem_solving_expectations: str
    typical_question_length: str
    multi_part_question_style: str
    diagram_usage: str
    graph_usage: str
    expected_working: str


class RevisionSpec(BaseModel):
    curriculum: str
    year_grade: str
    course: str
    topic: str | None = None
    subtopic: str | None = None
    difficulties: list[int] | None = None  # None = any
    count: int = 10
    calculator_allowed: bool | None = None  # None = either
    question_types: list[str] | None = None
    exclude_ids: list[str] = []


ASSESSMENT_TYPES = {
    "topic_test",
    "mixed_topic_test",
    "term_assessment",
    "end_of_year_assessment",
    "diagnostic_assessment",
    "challenge_assessment",
}

# Rule 8's default weighting (20/35/25/15/5) keyed by difficulty 1..5.
DEFAULT_DIFFICULTY_WEIGHTS: dict[int, float] = {1: 0.20, 2: 0.35, 3: 0.25, 4: 0.15, 5: 0.05}


class AssessmentSpec(BaseModel):
    assessment_type: str
    curriculum: str
    year_grade: str
    course: str
    topics: list[str] = []  # empty = all verified topics for this curriculum/year/course
    subtopics: list[str] = []
    target_marks: int = 40
    difficulty_weights: dict[int, float] | None = None  # None = DEFAULT_DIFFICULTY_WEIGHTS
    calculator_allowed: bool | None = None
    exclude_ids: list[str] = []


class GeneratedAssessment(BaseModel):
    title: str
    assessment_type: str
    curriculum: str
    exam_board: str
    qualification: str
    year_grade: str
    course: str
    calculator_allowed: bool | None
    total_marks: int
    estimated_minutes: int
    questions: list[Question]
    difficulty_breakdown: dict[int, int]
    topic_breakdown: dict[str, int]
    unverified_topics_excluded: list[str] = []


class StudentResponse(BaseModel):
    question_id: str
    student_answer: str


class MarkResult(BaseModel):
    question_id: str
    correct: bool
    marks_awarded: int
    marks_available: int
    feedback: str


class DiagnosticFinding(BaseModel):
    subtopic: str
    status: str  # "secure" | "needs_revision" | "prerequisite_gap"
    likely_prerequisite_gaps: list[str] = []


class StudentFeedback(BaseModel):
    score: int
    total_marks: int
    percentage: float
    strong_areas: list[str]
    needs_revision: list[str]
    prerequisite_weaknesses: list[str]
    recommended_next_revision: list[str]
    diagnostic_findings: list[DiagnosticFinding] = []
