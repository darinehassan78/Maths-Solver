"""Student feedback data structure (Rule 11). Pure function: given the
questions a student attempted plus which they got right, produce a
StudentFeedback — no persistence, no side effects, so it's trivial to call
from a route or a future teacher-facing report.
"""
from app.assessments.question_bank import QUESTIONS_BY_ID
from app.assessments.schemas import DiagnosticFinding, MarkResult, Question, StudentFeedback

_STRONG_THRESHOLD = 0.7


def build_feedback(mark_results: list[MarkResult]) -> StudentFeedback:
    questions: list[Question] = [QUESTIONS_BY_ID[r.question_id] for r in mark_results if r.question_id in QUESTIONS_BY_ID]
    results_by_id = {r.question_id: r for r in mark_results}

    by_subtopic: dict[str, list[Question]] = {}
    for q in questions:
        by_subtopic.setdefault(q.subtopic, []).append(q)

    strong_areas: list[str] = []
    needs_revision: list[str] = []
    prerequisite_weaknesses: set[str] = set()
    diagnostic_findings: list[DiagnosticFinding] = []

    for subtopic, qs in by_subtopic.items():
        correct = sum(1 for q in qs if results_by_id[q.id].correct)
        rate = correct / len(qs) if qs else 0.0
        if rate >= _STRONG_THRESHOLD:
            strong_areas.append(subtopic)
            diagnostic_findings.append(DiagnosticFinding(subtopic=subtopic, status="secure"))
        else:
            needs_revision.append(subtopic)
            gaps = set()
            for q in qs:
                if not results_by_id[q.id].correct:
                    gaps.update(q.prerequisites)
            prerequisite_weaknesses.update(gaps)
            diagnostic_findings.append(
                DiagnosticFinding(subtopic=subtopic, status="prerequisite_gap" if gaps else "needs_revision", likely_prerequisite_gaps=sorted(gaps))
            )

    # Recommend prerequisites first (fix the foundation), then the
    # struggling subtopics themselves.
    recommended_next_revision = sorted(prerequisite_weaknesses) + needs_revision

    score = sum(r.marks_awarded for r in mark_results)
    total_marks = sum(r.marks_available for r in mark_results)

    return StudentFeedback(
        score=score,
        total_marks=total_marks,
        percentage=round(100 * score / total_marks, 1) if total_marks else 0.0,
        strong_areas=sorted(strong_areas),
        needs_revision=sorted(needs_revision),
        prerequisite_weaknesses=sorted(prerequisite_weaknesses),
        recommended_next_revision=recommended_next_revision,
        diagnostic_findings=diagnostic_findings,
    )
