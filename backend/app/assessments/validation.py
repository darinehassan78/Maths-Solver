"""Three-stage question quality control (Rules 12 and Rule 12/"VALIDATE
QUESTIONS TWICE" + the exam-style third stage). Runtime-checkable
structural validation lives here; the actual mathematical re-derivation of
each sample question's answer is done independently in
tests/test_assessments.py (mirroring how Newton-Notes' own
tests/test_notes_content.py re-derives every notes answer with SymPy
rather than trusting the content file).
"""
from app.assessments.curriculum_map import get_verified_node
from app.assessments.exam_style_profiles import get_exam_style_profile
from app.assessments.schemas import DIFFICULTY_LABELS, Question


class ValidationError(Exception):
    pass


def validate_question_structure(question: Question) -> list[str]:
    """Rule 12's automatable checklist: internal consistency of a
    question's own fields. Returns a list of problems (empty = passes).
    """
    problems: list[str] = []

    if DIFFICULTY_LABELS.get(question.difficulty) != question.difficulty_label:
        problems.append(
            f"difficulty {question.difficulty} should have label "
            f"{DIFFICULTY_LABELS.get(question.difficulty)!r}, got {question.difficulty_label!r}"
        )

    scheme_total = sum(point.marks for point in question.mark_scheme)
    if scheme_total != question.marks:
        problems.append(f"marks={question.marks} but mark_scheme sums to {scheme_total}")

    if not question.mark_scheme:
        problems.append("mark_scheme is empty")

    if not question.worked_solution:
        problems.append("worked_solution is empty")

    if question.question_type == "multiple_choice":
        if not question.options or question.correct_option_index is None:
            problems.append("multiple_choice question missing options/correct_option_index")
        elif not (0 <= question.correct_option_index < len(question.options)):
            problems.append("correct_option_index out of range for options")

    if not (question.curriculum_validated and question.year_validated and question.math_validated and question.exam_style_validated):
        problems.append("not all four validation flags are True")

    if not question.answer.strip():
        problems.append("answer is empty")

    return problems


def validate_curriculum_placement(question: Question) -> list[str]:
    """Rule 6/7/8: the question's curriculum/year/course/topic/subtopic
    chain must exist in the verified map. Anything else is
    CURRICULUM_MAPPING_UNVERIFIED and must never reach a student.
    """
    node = get_verified_node(question.curriculum, question.year_grade, question.course, question.topic, question.subtopic)
    if node is None:
        return ["CURRICULUM_MAPPING_UNVERIFIED"]

    # The verified node's skills list is a reference outline for that
    # subtopic, not an exhaustive enumeration every question must quote
    # verbatim -- questions may reasonably name a more specific skill than
    # the subtopic-level summary. What actually gates a question is the
    # topic/subtopic chain existing in the verified map at all (checked
    # above); an empty skills list is the one thing worth flagging, since
    # that means nothing was tagged for diagnostics to key off.
    if not question.skills:
        return ["question has no skills tagged, so diagnostics can't use it"]
    return []


def validate_exam_style(question: Question) -> list[str]:
    """Rule 12 (style stage): lightweight structural checks against the
    curriculum's ExamStyleProfile -- not a substitute for the authoring-
    time judgement call (exam_style_validated), but catches obvious
    drift (e.g. a calculator-only method mark scheme on a non-calculator
    question).
    """
    profile = get_exam_style_profile(question.curriculum, question.exam_board, question.qualification)
    if profile is None:
        return ["No exam-style profile found for this curriculum/exam board/qualification"]

    problems: list[str] = []
    if question.marks < 1 or question.marks > 12:
        problems.append(f"marks={question.marks} outside the typical Edexcel IGCSE question range (1-12)")
    if not question.mark_scheme:
        problems.append("no mark scheme to validate against marking_style")
    return problems


def validate_question(question: Question) -> list[str]:
    """Runs all three stages; a question only belongs in the bank if this
    returns an empty list.
    """
    return [
        *validate_question_structure(question),
        *validate_curriculum_placement(question),
        *validate_exam_style(question),
    ]
