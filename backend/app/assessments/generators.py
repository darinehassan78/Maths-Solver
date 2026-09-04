"""Revision, assessment and diagnostic generators (Rules 6/7/8 of the
spec). Every generator filters strictly through the verified curriculum
map first (validate_curriculum_placement) -- an unverified question is
excluded, never guessed into place.
"""
import random

from app.assessments.curriculum_map import is_verified
from app.assessments.question_bank import ALL_QUESTIONS
from app.assessments.schemas import (
    DEFAULT_DIFFICULTY_WEIGHTS,
    AssessmentSpec,
    GeneratedAssessment,
    Question,
    RevisionSpec,
)
from app.assessments.validation import validate_question


def _verified_pool(curriculum: str, year_grade: str, course: str) -> list[Question]:
    """Every question in the bank whose curriculum/year/course chain is
    verified AND whose own structural/style validation passes -- the
    only pool any generator is allowed to draw from.
    """
    pool = []
    for q in ALL_QUESTIONS:
        if q.curriculum != curriculum or q.year_grade != year_grade or q.course != course:
            continue
        if not is_verified(q.curriculum, q.year_grade, q.course, q.topic, q.subtopic):
            continue
        if validate_question(q):
            continue
        pool.append(q)
    return pool


def generate_revision_session(spec: RevisionSpec) -> list[Question]:
    pool = _verified_pool(spec.curriculum, spec.year_grade, spec.course)

    if spec.topic:
        pool = [q for q in pool if q.topic == spec.topic]
    if spec.subtopic:
        pool = [q for q in pool if q.subtopic == spec.subtopic]
    if spec.difficulties:
        pool = [q for q in pool if q.difficulty in spec.difficulties]
    if spec.calculator_allowed is not None:
        pool = [q for q in pool if q.calculator_allowed == spec.calculator_allowed]
    if spec.question_types:
        pool = [q for q in pool if q.question_type in spec.question_types]
    pool = [q for q in pool if q.id not in spec.exclude_ids]

    random.shuffle(pool)
    return pool[: spec.count]


def _target_counts(pool: list[Question], target_marks: int, weights: dict[int, float]) -> dict[int, int]:
    """How many marks' worth of each difficulty level to aim for, capped
    by what the pool actually has available at that level.
    """
    available_marks = {d: sum(q.marks for q in pool if q.difficulty == d) for d in range(1, 6)}
    return {d: min(round(target_marks * weights.get(d, 0)), available_marks.get(d, 0)) for d in range(1, 6)}


def _select_for_marks(candidates: list[Question], marks_budget: int) -> list[Question]:
    random.shuffle(candidates)
    selected: list[Question] = []
    running = 0
    for q in candidates:
        if running >= marks_budget:
            break
        selected.append(q)
        running += q.marks
    return selected


def generate_assessment(spec: AssessmentSpec) -> GeneratedAssessment:
    pool = _verified_pool(spec.curriculum, spec.year_grade, spec.course)

    requested_topics = set(spec.topics) if spec.topics else {q.topic for q in pool}
    unverified_topics_excluded = sorted(t for t in spec.topics if t not in {q.topic for q in pool})

    pool = [q for q in pool if q.topic in requested_topics]
    if spec.subtopics:
        pool = [q for q in pool if q.subtopic in spec.subtopics]
    if spec.calculator_allowed is not None:
        pool = [q for q in pool if q.calculator_allowed == spec.calculator_allowed]
    pool = [q for q in pool if q.id not in spec.exclude_ids]

    if spec.assessment_type == "diagnostic_assessment":
        # Bias heavily towards Foundation/Standard so gaps surface early.
        weights = {1: 0.35, 2: 0.35, 3: 0.20, 4: 0.10, 5: 0.0}
    elif spec.assessment_type == "challenge_assessment":
        weights = {1: 0.0, 2: 0.10, 3: 0.30, 4: 0.35, 5: 0.25}
    else:
        weights = spec.difficulty_weights or DEFAULT_DIFFICULTY_WEIGHTS

    target_counts = _target_counts(pool, spec.target_marks, weights)
    selected: list[Question] = []
    for difficulty, marks_budget in target_counts.items():
        candidates = [q for q in pool if q.difficulty == difficulty and q not in selected]
        selected.extend(_select_for_marks(candidates, marks_budget))

    # If weighting under-filled the paper (small sample bank), top up with
    # whatever's left rather than short-changing the requested length.
    remaining_budget = spec.target_marks - sum(q.marks for q in selected)
    if remaining_budget > 0:
        leftover = [q for q in pool if q not in selected]
        selected.extend(_select_for_marks(leftover, remaining_budget))

    # _select_for_marks can overshoot its budget by up to one question's
    # marks (it stops only AFTER crossing the budget) — and that overshoot
    # compounds independently across 5 difficulty tiers. With a small
    # sample bank's chunky per-question mark values (1-6 each), that has
    # produced papers well over double the requested length. Trim back
    # towards the requested target rather than silently handing back
    # something much longer than asked for (Rule 8: balanced, not random).
    max_total = max(spec.target_marks + 6, round(spec.target_marks * 1.3))
    if sum(q.marks for q in selected) > max_total:
        random.shuffle(selected)
        selected.sort(key=lambda q: q.marks, reverse=True)
        while len(selected) > 1 and sum(q.marks for q in selected) > max_total:
            selected.pop(0)

    random.shuffle(selected)

    difficulty_breakdown = {d: sum(1 for q in selected if q.difficulty == d) for d in range(1, 6)}
    topic_breakdown: dict[str, int] = {}
    for q in selected:
        topic_breakdown[q.topic] = topic_breakdown.get(q.topic, 0) + 1

    title_map = {
        "topic_test": "Topic Test",
        "mixed_topic_test": "Mixed Topic Test",
        "term_assessment": "Term Assessment",
        "end_of_year_assessment": "End-of-Year Assessment",
        "diagnostic_assessment": "Diagnostic Assessment",
        "challenge_assessment": "Challenge Assessment",
    }
    exam_board = pool[0].exam_board if pool else ""
    qualification = pool[0].qualification if pool else ""

    return GeneratedAssessment(
        title=f"{spec.course} {title_map.get(spec.assessment_type, spec.assessment_type)} — {spec.year_grade}",
        assessment_type=spec.assessment_type,
        curriculum=spec.curriculum,
        exam_board=exam_board,
        qualification=qualification,
        year_grade=spec.year_grade,
        course=spec.course,
        calculator_allowed=spec.calculator_allowed,
        total_marks=sum(q.marks for q in selected),
        estimated_minutes=sum(q.estimated_minutes for q in selected),
        questions=selected,
        difficulty_breakdown=difficulty_breakdown,
        topic_breakdown=topic_breakdown,
        unverified_topics_excluded=unverified_topics_excluded,
    )


def generate_diagnostic_for_subtopic(curriculum: str, year_grade: str, course: str, subtopic: str) -> list[Question]:
    """Rule 9: a diagnostic pulls questions tagged with the target
    subtopic's OWN prerequisite skills (from the verified curriculum map),
    not just the subtopic itself, so a student's wrong answers can be
    traced back towards a specific missing prerequisite.
    """
    pool = _verified_pool(curriculum, year_grade, course)
    target_questions = [q for q in pool if q.subtopic == subtopic]
    if not target_questions:
        return []

    prereq_names = set()
    for q in target_questions:
        prereq_names.update(q.prerequisites)

    foundation_on_target = [q for q in target_questions if q.difficulty <= 2]
    prereq_probes = [q for q in pool if q.subtopic != subtopic and set(q.skills) & prereq_names]

    return foundation_on_target + prereq_probes
