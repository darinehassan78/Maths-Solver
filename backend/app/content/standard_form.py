"""Fourteenth notes topic, part of a batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (user request: finish the remaining
Numbers & Algebra topics in one pass rather than one-by-one approval).
Authored directly (see quadratic_formula_and_discriminant.py's docstring
for the free-tier-quota reasoning), every number independently re-checked
with plain arithmetic in tests/test_notes_content.py — standard form
calculations don't need SymPy's symbolic machinery, just correct arithmetic
recomputed rather than trusted.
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
]

STANDARD_FORM = NoteContent(
    topic_title="Standard Form",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Foundation",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    why_it_matters=(
        "Standard form writes very large numbers (like the distance to the Sun) or very small "
        "ones (like the mass of an atom) in a compact, consistent way that's actually EASIER to "
        "calculate with than the full number written out — and it's tested on every non-calculator "
        "and calculator paper alike."
    ),
    key_ideas=[
        r"A number in standard form is written as $a\times10^n$ where $1\le a<10$ and $n$ is an "
        "integer.",
        "Positive powers of 10 mean the number is 10 or bigger; negative powers mean it's between "
        "0 and 1.",
        "To multiply: multiply the $a$-parts and ADD the powers of 10. To divide: divide the "
        r"$a$-parts and SUBTRACT the powers.",
        "To add or subtract, first convert both numbers to the same power of 10 (or to ordinary "
        "numbers) — the shortcut for multiplying/dividing powers does NOT work for addition.",
    ],
    formulas=[
        r"$$a\times10^n, \quad 1\le a<10,\ n\in\mathbb{Z}$$",
        r"$$(a\times10^m)\times(b\times10^n) = (a\times b)\times10^{m+n}$$",
        r"$$(a\times10^m)\div(b\times10^n) = (a\div b)\times10^{m-n}$$",
    ],
    visual_explanation=(
        "Think of the power of 10 as a dial that shifts the decimal point: each +1 to the power "
        "shifts it one place right (the number gets 10 times bigger), each -1 shifts it one place "
        "left (10 times smaller). $3.2\\times10^5$ and $3.2\\times10^{-2}$ have the exact same "
        "digits, 3.2 — only the dial position differs, giving $320\\,000$ versus $0.032$."
    ),
    graph=None,
    worked_example={
        "prompt": "Calculate $(3.2\\times10^5)\\times(4\\times10^{-2})$, giving your answer in standard form.",
        "steps": [
            {
                "step_number": 1,
                "work": "$3.2\\times4=12.8$",
                "explanation": "Multiply the two $a$-parts together.",
            },
            {
                "step_number": 2,
                "work": "$10^5\\times10^{-2}=10^{3}$",
                "explanation": "Add the powers of 10: $5+(-2)=3$.",
            },
            {
                "step_number": 3,
                "work": "$12.8\\times10^3$",
                "explanation": "Combine the two results — but $12.8$ is not between 1 and 10, so this isn't standard form yet.",
            },
            {
                "step_number": 4,
                "work": "$12.8\\times10^3 = 1.28\\times10^4$",
                "explanation": "Rewrite $12.8$ as $1.28\\times10$, then combine that extra $\\times10$ with the existing $10^3$ to get $10^4$.",
            },
        ],
        "result": "$$1.28\\times10^4$$",
    },
    why_the_method_works=(
        "Standard form separates a number's \"size\" (the power of 10) from its significant "
        "figures (the $a$-part), and multiplication of powers of the same base always obeys "
        r"$10^m\times10^n=10^{m+n}$ — one of the basic laws of indices. Multiplying two standard-"
        "form numbers is really just regrouping: (digits $\\times$ digits) $\\times$ (power of ten "
        "$\\times$ power of ten), and the law of indices handles the second bracket automatically."
    ),
    common_mistakes=[
        "Forgetting to renormalise when the $a$-part ends up $\\ge10$ or $<1$ after a calculation "
        "(leaving $12.8\\times10^3$ instead of converting to $1.28\\times10^4$).",
        "Adding the powers of 10 directly for ADDITION/SUBTRACTION questions — that shortcut only "
        "applies to multiplication and division.",
        "Sign errors with negative powers, e.g. treating $10^{-2}$ as bigger than $10^{2}$.",
        "Miscounting how many places the decimal point shifts when converting to or from ordinary "
        "number form.",
    ],
    exam_tips=[
        "Always check the final $a$-part is within $1\\le a<10$ before writing your final answer — "
        "this is very often its own mark, separate from the arithmetic.",
        "For addition/subtraction, converting both numbers to ordinary form first is usually faster "
        "and safer than trying to align powers of ten in your head.",
        "Calculator papers: use the calculator's $\\times10^x$ key to enter standard form directly, "
        "but still write out your working algebraically for method marks.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the $\\times10^x$ key enters standard form directly, and the "
        "calculator can be set to always display answers in standard (Sci) form via SET UP — handy "
        "for checking, but exams still expect the manual method shown."
    ),
    memory_trick=(
        "\"One friend, ten enemies\" — remember $1\\le a<10$: the $a$-part must have exactly one "
        "digit before the decimal point, and must never reach as high as 10."
    ),
    quick_practice={
        "prompt": "Calculate $(2.5\\times10^{-3})\\times(6\\times10^{4})$, giving your answer in standard form.",
        "answer": "$$1.5\\times10^2$$",
    },
    challenge_question={
        "prompt": "Calculate $(3\\times10^4)+(5\\times10^3)$, giving your answer in standard form.",
        "answer": "$$3.5\\times10^4$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with plain arithmetic: (3.2e5)*(4e-2)=12800=1.28e4. Quick "
        "practice: (2.5e-3)*(6e4)=150=1.5e2. Challenge: (3e4)+(5e3)=35000=3.5e4 "
        "(see tests/test_notes_content.py).",
    ],
)
