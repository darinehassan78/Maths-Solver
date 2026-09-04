"""Twenty-fifth notes topic overall, and the first in the Differentiation
bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every derivative and gradient value below is independently
re-checked with SymPy in tests/test_notes_content.py
(check_derivative/numeric substitution), not just asserted here.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Differentiation isn't explicit GCSE/IGCSE syllabus content (it's an
# A-Level/IB/AP topic), so GCSE_IGCSE is deliberately excluded here, unlike
# most other pages so far — same "assumed prior knowledge vs new content"
# reasoning used throughout this content library, just landing on the
# other side of the line for this particular topic.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AP_CALCULUS.value,
    Curriculum.AMERICAN.value,
]

DIFFERENTIATION_POWER_RULE = NoteContent(
    topic_title="Differentiation: The Power Rule & Gradients",
    topic="Differentiation",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Differentiation finds the exact gradient of a curve at any single point — not just the "
        "average slope between two points, but the instant-by-instant rate of change. It's the "
        "gateway skill for stationary points, optimisation, kinematics, and every calculus topic "
        "that follows."
    ),
    key_ideas=[
        r"$\dfrac{dy}{dx}$ gives the gradient of the tangent to a curve at any point — the "
        "instantaneous rate of change, not an average.",
        r"Power rule: if $y=ax^n$, then $\dfrac{dy}{dx}=anx^{n-1}$ — multiply by the old power, "
        "then reduce the power by 1.",
        "Differentiate term by term across a whole expression; the derivative of a constant term "
        "is always 0, since a constant never changes.",
        "The gradient of the curve AT a specific point $x=a$ is found by substituting $a$ into "
        r"$\dfrac{dy}{dx}$, never into the original $y$.",
    ],
    formulas=[
        r"$$\dfrac{d}{dx}(ax^n)=anx^{n-1}$$",
    ],
    visual_explanation=(
        "Picture zooming in closer and closer on a curve at one point, until it looks almost "
        "perfectly straight — that straight line is the tangent, and its gradient is "
        r"$\dfrac{dy}{dx}$ at that point. Differentiating the whole function produces a NEW "
        "function that tells you this tangent gradient at every single $x$-value at once, rather "
        "than having to zoom in by hand each time."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Find $\\dfrac{dy}{dx}$ for $y=3x^4-5x^2+7x-2$, and hence find the gradient of the "
            "curve at $x=1$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\dfrac{d}{dx}(3x^4)=12x^3$",
                "explanation": "Power rule on the first term: $3\\times4=12$, power drops from 4 to 3.",
            },
            {
                "step_number": 2,
                "work": "$\\dfrac{d}{dx}(-5x^2)=-10x, \\quad \\dfrac{d}{dx}(7x)=7, \\quad \\dfrac{d}{dx}(-2)=0$",
                "explanation": "Apply the power rule to each remaining term; a constant differentiates to 0.",
            },
            {
                "step_number": 3,
                "work": "$\\dfrac{dy}{dx}=12x^3-10x+7$",
                "explanation": "Combine every term's derivative.",
            },
            {
                "step_number": 4,
                "work": "$\\dfrac{dy}{dx}\\Big|_{x=1}=12(1)^3-10(1)+7=9$",
                "explanation": "Substitute $x=1$ into the DERIVATIVE, not the original function.",
            },
        ],
        "result": "$$\\dfrac{dy}{dx}=12x^3-10x+7, \\quad \\text{gradient at } x=1 \\text{ is } 9$$",
    },
    why_the_method_works=(
        r"The power rule falls out of the formal limit definition $\dfrac{dy}{dx}=\lim_{h\to0}"
        r"\dfrac{f(x+h)-f(x)}{h}$: expanding $(x+h)^n$ with the binomial theorem and letting $h$ "
        "shrink to 0 leaves exactly $nx^{n-1}$, with every other term vanishing. Differentiating "
        "term by term is valid because the limit of a sum is the sum of the limits — each piece "
        "of the expression can genuinely be handled independently."
    ),
    common_mistakes=[
        "Forgetting to reduce the power by 1 — e.g. differentiating $3x^4$ as $12x^4$ instead of "
        "$12x^3$.",
        "Treating a constant term as if it differentiates to itself instead of 0 — a constant has "
        "zero gradient everywhere.",
        r"Substituting the $x$-value into the ORIGINAL function $y$ instead of into "
        r"$\dfrac{dy}{dx}$ when asked for a gradient.",
        "Losing a negative sign when differentiating a term that's already negative, e.g. "
        "$-5x^2 \\to -10x$, not $10x$.",
    ],
    exam_tips=[
        "Differentiate term by term methodically, writing each term's result underneath before "
        "combining — it's easy to drop a sign or a term rushing through in one line.",
        "'Gradient at a point' always means: differentiate first, THEN substitute — never the "
        "other way round.",
        "If a term has no visible power (like $7x$), remember it's $x^1$, so it differentiates to "
        "just its coefficient; a lone constant is $x^0$ and differentiates to 0.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Graph app's derivative tool (SHIFT + F4/dy-dx while tracing) "
        "gives a numeric gradient at a specific point — good for checking a substituted answer, "
        "but exams still expect the differentiated expression shown algebraically."
    ),
    memory_trick=(
        "\"Multiply down, drop by one\" — multiply by the old power, then knock the power down by "
        "one. Say it for every term, every time."
    ),
    quick_practice={
        "prompt": "Find $\\dfrac{dy}{dx}$ for $y=x^5-4x^3+6$, and the gradient of the curve at $x=-1$.",
        "answer": "$$\\dfrac{dy}{dx}=5x^4-12x^2, \\quad \\text{gradient at } x=-1 \\text{ is } -7$$",
    },
    challenge_question={
        "prompt": "Find the $x$-coordinate(s) where the gradient of $y=x^3-6x^2+9x$ is zero.",
        "answer": "$$x=1 \\quad \\text{or} \\quad x=3$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: d/dx(3x^4-5x^2+7x-2)=12x^3-10x+7 exactly, and this "
        "evaluates to 9 at x=1. Quick practice: d/dx(x^5-4x^3+6)=5x^4-12x^2, evaluating to -7 at "
        "x=-1. Challenge: d/dx(x^3-6x^2+9x)=3x^2-12x+9=3(x-1)(x-3), zero exactly at x=1 and x=3 "
        "(see tests/test_notes_content.py).",
    ],
)
