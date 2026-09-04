"""Thirty-eighth notes topic overall, and the first in the Further
Mathematics bucket (previously empty — distinct from the Further
Mathematics CURRICULUM, which already had content via
introduction_to_complex_numbers.py, matrix_basics.py, and
proof_by_induction.py; this is the first topic filed under the
topic="Further Mathematics" taxonomy bucket itself). Authored directly
(see quadratic_formula_and_discriminant.py's docstring for the
free-tier-quota reasoning). Every claimed root-based value below is
independently cross-checked in tests/test_notes_content.py against the
polynomial's actual roots (found by factorising with SymPy), not just the
symmetric-function shortcut alone.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.FURTHER_MATHS.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.IB_AA_HL.value,
]

ROOTS_OF_POLYNOMIALS = NoteContent(
    topic_title="Roots of Polynomials: Sum and Product of Roots",
    topic="Further Mathematics",
    curriculum="Further Mathematics",
    level="Core Pure",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "A polynomial's coefficients secretly encode combinations of its roots — their sum, their "
        "product, and more — without ever needing to solve the equation. That shortcut (Vieta's "
        "formulas) turns questions that look like they need the individual roots into quick "
        "coefficient arithmetic instead."
    ),
    key_ideas=[
        r"For a quadratic $ax^2+bx+c=0$ with roots $\alpha,\beta$: $\alpha+\beta=-\dfrac{b}{a}$ "
        r"and $\alpha\beta=\dfrac{c}{a}$ — found directly from the coefficients.",
        r"For a cubic $ax^3+bx^2+cx+d=0$ with roots $\alpha,\beta,\gamma$: "
        r"$\alpha+\beta+\gamma=-\dfrac{b}{a}$, $\alpha\beta+\beta\gamma+\gamma\alpha=\dfrac{c}{a}$, "
        r"and $\alpha\beta\gamma=-\dfrac{d}{a}$.",
        r"These relationships let you find expressions like $\alpha^2+\beta^2$ without ever "
        "finding $\\alpha$ and $\\beta$ individually — rewrite the target expression in terms of "
        "the sum and product first, using standard algebraic identities.",
        "Working backwards: given the sum and product of the roots, you can construct the "
        "original polynomial's coefficients directly.",
    ],
    formulas=[
        r"$$ax^2+bx+c=0: \quad \alpha+\beta=-\dfrac{b}{a}, \quad \alpha\beta=\dfrac{c}{a}$$",
        r"$$ax^3+bx^2+cx+d=0: \quad \alpha+\beta+\gamma=-\dfrac{b}{a}, \quad "
        r"\alpha\beta+\beta\gamma+\gamma\alpha=\dfrac{c}{a}, \quad \alpha\beta\gamma=-\dfrac{d}{a}$$",
    ],
    visual_explanation=(
        "Expand $(x-\\alpha)(x-\\beta)$ and you get $x^2-(\\alpha+\\beta)x+\\alpha\\beta$ — "
        "comparing this directly to $x^2+\\tfrac{b}{a}x+\\tfrac{c}{a}$ (the monic version of the "
        "original quadratic) is exactly where the sum and product formulas come from. Every "
        "coefficient of an expanded polynomial is secretly built from a specific symmetric "
        "combination of its roots; the sum and product are just the simplest two."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "The quadratic $2x^2-7x+3=0$ has roots $\\alpha$ and $\\beta$. Find the value of "
            "$\\alpha^2+\\beta^2$ without solving for $\\alpha$ and $\\beta$ individually."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\alpha+\\beta=\\dfrac{7}{2}, \\quad \\alpha\\beta=\\dfrac{3}{2}$",
                "explanation": "Read the sum and product directly from the coefficients.",
            },
            {
                "step_number": 2,
                "work": "$\\alpha^2+\\beta^2=(\\alpha+\\beta)^2-2\\alpha\\beta$",
                "explanation": "Rewrite the target expression using this standard identity, which only needs the sum and product.",
            },
            {
                "step_number": 3,
                "work": "$\\alpha^2+\\beta^2=\\left(\\dfrac{7}{2}\\right)^2-2\\left(\\dfrac{3}{2}\\right)$",
                "explanation": "Substitute the values found in step 1.",
            },
            {
                "step_number": 4,
                "work": "$\\alpha^2+\\beta^2=\\dfrac{49}{4}-3=\\dfrac{37}{4}$",
                "explanation": "Simplify: $\\dfrac{49}{4}-\\dfrac{12}{4}=\\dfrac{37}{4}$.",
            },
        ],
        "result": "$$\\alpha^2+\\beta^2=\\dfrac{37}{4}$$",
    },
    why_the_method_works=(
        r"Any expression that's SYMMETRIC in $\alpha$ and $\beta$ (unchanged if you swap them, "
        r"like $\alpha^2+\beta^2$ or $\alpha^3+\beta^3$) can always be rewritten purely in terms "
        r"of $\alpha+\beta$ and $\alpha\beta$, because those two quantities are themselves the "
        "fundamental symmetric building blocks — this is a general algebraic fact, not a "
        "coincidence for this particular identity, which is why the technique keeps working for "
        "higher powers and for cubics with three roots too."
    ),
    common_mistakes=[
        r"Sign errors reading off the sum of roots — it's $-\dfrac{b}{a}$, with a MINUS sign, not "
        r"$+\dfrac{b}{a}$.",
        r"Trying to actually solve for $\alpha$ and $\beta$ individually when the question "
        "explicitly says not to — this defeats the purpose and is usually far slower.",
        r"Using the wrong identity to rewrite a target expression — $\alpha^2+\beta^2\neq"
        r"(\alpha+\beta)^2$ on its own; the $-2\alpha\beta$ correction term is essential.",
        r"For cubics, mixing up which symmetric sum matches which coefficient — always compare "
        "carefully against the expanded $(x-\\alpha)(x-\\beta)(x-\\gamma)$ pattern.",
    ],
    exam_tips=[
        r"Always find and write down $\alpha+\beta$ (and $\alpha\beta$, or the cubic "
        "equivalents) as your very first step — nearly every question in this topic starts here.",
        "Learn the standard rewriting identities "
        r"($\alpha^2+\beta^2=(\alpha+\beta)^2-2\alpha\beta$, "
        r"$\alpha^3+\beta^3=(\alpha+\beta)^3-3\alpha\beta(\alpha+\beta)$) — they're reused "
        "constantly across this topic.",
        "If a question gives you the sum and product and asks for the ORIGINAL equation, just "
        r"build $x^2-(\text{sum})x+(\text{product})=0$ directly.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Equation app's polynomial solver can find the actual roots "
        "numerically as an independent check of a sum/product answer — useful for verifying "
        "work, but exams expect the symmetric-function method shown algebraically."
    ),
    memory_trick=(
        "\"Sum flips sign, product doesn't\" — the sum of roots always carries a minus sign from "
        "the coefficients, the product never does (for a quadratic)."
    ),
    quick_practice={
        "prompt": (
            "The quadratic $x^2-5x+6=0$ has roots $\\alpha$ and $\\beta$. Find $\\alpha^3+\\beta^3$."
        ),
        "answer": "$$\\alpha^3+\\beta^3=35$$",
    },
    challenge_question={
        "prompt": (
            "The cubic $x^3-6x^2+11x-6=0$ has roots $\\alpha,\\beta,\\gamma$. Find "
            "$\\alpha^2+\\beta^2+\\gamma^2$."
        ),
        "answer": "$$\\alpha^2+\\beta^2+\\gamma^2=14$$",
    },
    verified=True,
    verification_notes=[
        "Independently cross-checked against the actual roots (found by factorising with SymPy), "
        "not just the symmetric-function shortcut: 2x^2-7x+3 factors to (x-3)(2x-1), roots 3 and "
        "0.5, and 3**2+0.5**2=9.25=37/4 exactly, matching the shortcut. Quick practice: "
        "x^2-5x+6=(x-2)(x-3), roots 2,3, and 2**3+3**3=35, matching (alpha+beta)^3-3*alpha*beta*"
        "(alpha+beta)=125-90=35. Challenge: x^3-6x^2+11x-6=(x-1)(x-2)(x-3), roots 1,2,3, and "
        "1+4+9=14, matching (alpha+beta+gamma)^2-2(alphabeta+betagamma+gammaalpha)=36-22=14 "
        "(see tests/test_notes_content.py).",
    ],
)
