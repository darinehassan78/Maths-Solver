"""Fourteenth notes topic, part of a batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (user request: finish the remaining
Numbers & Algebra topics in one pass rather than one-by-one approval).
Authored directly (see quadratic_formula_and_discriminant.py's docstring
for the free-tier-quota reasoning), every number independently re-checked
with plain arithmetic in tests/test_notes_content.py — standard form
calculations don't need SymPy's symbolic machinery, just correct arithmetic
recomputed rather than trusted.

Rewritten 2026-10-21 as a compact two-page sheet (short explanations, six
worked examples from converting to an IB-style context question).
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Standard form/scientific notation is explicit GCSE/IGCSE Foundation+Higher
# content and American pre-algebra/Algebra 1 content. A-Level, IB, and
# Edexcel IAL all assume it as prior knowledge rather than teaching it as
# new syllabus content (same reasoning as completing_the_square.py's list).
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.AMERICAN.value,
    # IB SL 1.1 (AA and AI): operations with numbers in the form a × 10^k
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
]

STANDARD_FORM = NoteContent(
    topic_title="Standard Form",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Foundation",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    compact=True,
    why_it_matters=(
        "A short, exact way to write very big or very small numbers, and to calculate with them."
    ),
    key_ideas=[
        "Standard form is $a\\times10^n$, where $1\\le a<10$ and $n$ is a whole number.",
        "Positive $n$: a big number. Negative $n$: a number between 0 and 1.",
        "Multiply: ADD the powers. Divide: SUBTRACT the powers. Add or subtract: change to "
        "ordinary numbers first.",
    ],
    formulas=[
        r"$$a\times10^n, \quad 1\le a<10$$",
        r"$$(a\times10^m)\times(b\times10^n) = ab\times10^{m+n}$$",
        r"$$(a\times10^m)\div(b\times10^n) = \tfrac{a}{b}\times10^{m-n}$$",
    ],
    visual_explanation=(
        "In $a\\times10^n$, $a$ must sit in the bar: 1 is allowed, 10 is not. 1.28 and 3.2 are fine; "
        "12.8 is too big."
    ),
    graph=None,
    worked_example={
        "prompt": "Write $45\\,000$ in standard form.",
        "steps": [
            {"step_number": 1, "work": "$a=4.5$", "explanation": "One digit before the point."},
            {"step_number": 2, "work": "$4.5\\to45\\,000$ is 4 places", "explanation": "Count the moves."},
        ],
        "result": "$$4.5\\times10^4$$",
    },
    extra_worked_examples=[
        {
            "prompt": "Write $0.000\\,72$ in standard form.",
            "steps": [
                {"step_number": 1, "work": "$a=7.2$", "explanation": "One digit before the point."},
                {"step_number": 2, "work": "$7.2\\to0.000\\,72$ is 4 places left", "explanation": "Small, so negative."},
            ],
            "result": "$$7.2\\times10^{-4}$$",
        },
        {
            "prompt": "Work out $(3.2\\times10^5)\\times(4\\times10^{-2})$.",
            "steps": [
                {"step_number": 1, "work": "$3.2\\times4=12.8$", "explanation": "Multiply the numbers."},
                {"step_number": 2, "work": "$10^5\\times10^{-2}=10^3$", "explanation": "Add the powers."},
                {"step_number": 3, "work": "$12.8\\times10^3=1.28\\times10^4$", "explanation": "Fix $a$ to $<10$."},
            ],
            "result": "$$1.28\\times10^4$$",
        },
        {
            "prompt": "Work out $(6\\times10^8)\\div(1.5\\times10^3)$.",
            "steps": [
                {"step_number": 1, "work": "$6\\div1.5=4$", "explanation": "Divide the numbers."},
                {"step_number": 2, "work": "$10^8\\div10^3=10^5$", "explanation": "Subtract the powers."},
            ],
            "result": "$$4\\times10^5$$",
        },
        {
            "prompt": "Work out $(4.2\\times10^5)+(3.6\\times10^4)$.",
            "steps": [
                {"step_number": 1, "work": "$420\\,000+36\\,000$", "explanation": "Ordinary numbers."},
                {"step_number": 2, "work": "$=456\\,000$", "explanation": "Add."},
                {"step_number": 3, "work": "$=4.56\\times10^5$", "explanation": "Back to standard form."},
            ],
            "result": "$$4.56\\times10^5$$",
        },
        {
            "prompt": (
                "Light travels at $3.00\\times10^8$ m/s. The Sun is $1.50\\times10^{11}$ m away. How "
                "long does its light take to reach us? Give your answer in standard form."
            ),
            "steps": [
                {"step_number": 1, "work": "$t=\\dfrac{1.50\\times10^{11}}{3.00\\times10^8}$", "explanation": "Time = distance ÷ speed."},
                {"step_number": 2, "work": "$=0.5\\times10^3$", "explanation": "Divide; subtract powers."},
                {"step_number": 3, "work": "$=5.00\\times10^2$", "explanation": "Fix $a$; 3 s.f."},
            ],
            "result": "$$5.00\\times10^2\\text{ s}$$",
        },
    ],
    why_the_method_works=(
        "Powers of ten obey $10^m\\times10^n=10^{m+n}$, so the numbers and the powers can be "
        "dealt with separately."
    ),
    common_mistakes=[
        "Leaving $a$ outside $1\\le a<10$, e.g. $12.8\\times10^3$ instead of $1.28\\times10^4$.",
        "Adding the powers when ADDING numbers. That rule is only for multiplying.",
        "Getting the sign of $n$ wrong: $0.0072$ has a NEGATIVE power.",
    ],
    exam_tips=[
        "Check $1\\le a<10$ before you write your final answer. It is often its own mark.",
        "On a GDC, 3.2E5 means $3.2\\times10^5$. Never write E in your answer.",
        "IB: give answers exactly or to 3 significant figures.",
    ],
    calculator_guidance=None,
    memory_trick=(
        "\"One digit, then the point.\" Big number: positive power. Small number: negative power."
    ),
    quick_practice={
        "prompt": "Work out $(2.5\\times10^{-3})\\times(6\\times10^{4})$ in standard form.",
        "answer": "$$1.5\\times10^2$$",
    },
    challenge_question={
        "prompt": "Work out $(8\\times10^{-3})-(5\\times10^{-4})$ in standard form.",
        "answer": "$$0.008-0.0005=7.5\\times10^{-3}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with plain arithmetic: 45000=4.5e4; 0.00072=7.2e-4; "
        "(3.2e5)*(4e-2)=12800=1.28e4; (6e8)/(1.5e3)=4e5; 4.2e5+3.6e4=456000=4.56e5; "
        "1.5e11/3e8=500=5.00e2. Quick practice: (2.5e-3)*(6e4)=150=1.5e2. Challenge: "
        "8e-3-5e-4=0.0075=7.5e-3 (see tests/test_notes_content.py).",
    ],
)
