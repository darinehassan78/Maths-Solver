"""Sixth approved notes topic, part of the Algebra batch. Generated via
app/services/notes_service.py — the main worked example was correct, but
BOTH the quick-practice and challenge answers were mathematically wrong
(independently caught with SymPy; the AI verifier missed both, and there's
no deterministic check for partial fractions yet, unlike the equivalence/
equation-solving families already covered). Rather than patch the wrong
answers onto the same questions, new practice/challenge questions were
authored with clean, independently-verified answers — see
tests/test_notes_content.py for the exact SymPy checks.

Curriculum list widened by hand: partial fractions is explicit IB AA SL/HL
content (Number & Algebra), which the generation missed.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
]

ALGEBRAIC_FRACTIONS = NoteContent(
    topic_title="Algebraic Fractions & Partial Fractions",
    topic="Algebra",
    curriculum="Edexcel International A-Level",
    level="Pure 2",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Partial fractions turn one intimidating rational expression into a sum of simple terms "
        "you can actually integrate, differentiate, or expand with the binomial series — most of "
        "Pure 2/3/4's harder calculus questions on rational functions start with this step."
    ),
    key_ideas=[
        "The numerator's degree must be strictly less than the denominator's — if not, divide "
        "first (polynomial long division) before splitting into partial fractions.",
        "A linear factor $(x-a)$ in the denominator gets a single constant numerator: "
        "$\\dfrac{A}{x-a}$.",
        "A repeated linear factor $(x-a)^2$ needs a term for every power up to $2$: "
        "$\\dfrac{A}{x-a}+\\dfrac{B}{(x-a)^2}$.",
        "An irreducible quadratic factor $(x^2+px+q)$ needs a linear numerator: "
        "$\\dfrac{Bx+C}{x^2+px+q}$, not just a constant.",
    ],
    formulas=[
        r"$$\dfrac{f(x)}{(x-a)(x-b)} \equiv \dfrac{A}{x-a}+\dfrac{B}{x-b}$$",
        r"$$\dfrac{f(x)}{(x-a)^2(x-b)} \equiv \dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}+\dfrac{C}{x-b}$$",
        r"$$\dfrac{f(x)}{(x-a)(x^2+px+q)} \equiv \dfrac{A}{x-a}+\dfrac{Bx+C}{x^2+px+q}$$",
    ],
    visual_explanation=(
        "Picture a single, tangled rational function splitting into two or three independent, "
        "simpler pieces stacked on top of each other — same total value everywhere, just written "
        "as a sum instead of one fraction. Each linear factor in the original denominator becomes "
        "a vertical asymptote shared by exactly one of the new simple fractions."
    ),
    graph=None,
    worked_example={
        "prompt": "Express $\\dfrac{5x-3}{(x-3)(x+1)}$ in partial fractions.",
        "steps": [
            {
                "step_number": 1,
                "work": "$$\\dfrac{5x-3}{(x-3)(x+1)} \\equiv \\dfrac{A}{x-3}+\\dfrac{B}{x+1}$$",
                "explanation": "Set up the identity with unknown constants over each linear factor.",
            },
            {
                "step_number": 2,
                "work": "$$5x-3 \\equiv A(x+1)+B(x-3)$$",
                "explanation": "Multiply both sides by the common denominator to clear the fractions.",
            },
            {
                "step_number": 3,
                "work": "$$x=3: \\ \\ 12=4A \\implies A=3$$",
                "explanation": "Substitute $x=3$ so the $B$ term vanishes, leaving a direct equation for $A$.",
            },
            {
                "step_number": 4,
                "work": "$$x=-1: \\ \\ -8=-4B \\implies B=2$$",
                "explanation": "Substitute $x=-1$ so the $A$ term vanishes, leaving a direct equation for $B$.",
            },
        ],
        "result": "$$\\dfrac{3}{x-3}+\\dfrac{2}{x+1}$$",
    },
    why_the_method_works=(
        "Two rational expressions that are identically equal for every valid $x$ must have "
        "matching coefficients once denominators are cleared — that's what the $\\equiv$ sign "
        "means. Substituting $x=a$ (a root of one factor) makes every OTHER term vanish, so each "
        "constant can be isolated on its own instead of solving a system simultaneously."
    ),
    common_mistakes=[
        "Skipping polynomial long division when the numerator's degree is greater than or equal "
        "to the denominator's — partial fractions only applies to a genuinely \"proper\" fraction.",
        "Using a single constant over a repeated or quadratic factor, e.g. writing "
        "$\\dfrac{A}{x^2+1}$ instead of $\\dfrac{Ax+B}{x^2+1}$.",
        "Writing $=$ instead of $\\equiv$ when setting up the identity — a small notational slip "
        "that examiners do check for.",
    ],
    exam_tips=[
        "Check the degrees FIRST: if numerator's degree $\\ge$ denominator's degree, divide "
        "before splitting into partial fractions.",
        "Substituting the roots of each linear factor is faster than equating coefficients — but "
        "equating coefficients for one power is a quick way to double-check your constants.",
        "For a repeated factor, after using the obvious root substitution, equate coefficients of "
        "the highest power of $x$ to find any constant that substitution alone can't isolate.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: define the original expression and your partial-fraction answer as "
        "two functions in the Table app and confirm they agree at several $x$-values (e.g. "
        "$x=0,5,10$) — a quick sanity check, not a substitute for showing the algebra."
    ),
    memory_trick=(
        "“Linear gets a letter, quadratic needs two” — a linear factor's numerator is a single "
        "constant $A$; an irreducible quadratic factor's numerator needs $Bx+C$."
    ),
    quick_practice={
        "prompt": "Express $\\dfrac{7x+8}{(x+2)(x-1)}$ in partial fractions.",
        "answer": "$$\\dfrac{2}{x+2}+\\dfrac{5}{x-1}$$",
    },
    challenge_question={
        "prompt": "Find constants $A$, $B$, $C$ such that $\\dfrac{3x^2+4x+7}{(x+1)(x^2+2)} "
        "\\equiv \\dfrac{A}{x+1}+\\dfrac{Bx+C}{x^2+2}$.",
        "answer": "$$A=2,\\ B=1,\\ C=3$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: 3/(x-3)+2/(x+1) simplifies back to (5x-3)/((x-3)(x+1)) "
        "(exact match). Quick-practice and challenge questions were authored fresh (the generated "
        "originals were mathematically wrong) and independently verified: "
        "2/(x+2)+5/(x-1) = (7x+8)/((x+2)(x-1)); 2/(x+1)+(x+3)/(x^2+2) = (3x^2+4x+7)/((x+1)(x^2+2)) "
        "(see tests/test_notes_content.py).",
    ],
)
