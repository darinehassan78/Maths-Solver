"""Twenty-seventh notes topic overall, and the first in the Integration
bucket (previously empty). Deliberately paired with
differentiation_power_rule.py — same pitch curriculum and audience, since
integration is introduced as differentiation's reverse process. Authored
directly (see quadratic_formula_and_discriminant.py's docstring for the
free-tier-quota reasoning). Every claimed antiderivative below is
independently re-checked in tests/test_notes_content.py by differentiating
it back and confirming the original integrand is recovered exactly
(check_integral).
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Same "assumed prior knowledge vs new content" reasoning as
# differentiation_power_rule.py: integration isn't GCSE/IGCSE syllabus
# content, so GCSE_IGCSE is deliberately excluded here.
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

INTEGRATION_POWER_RULE = NoteContent(
    topic_title="Integration: The Power Rule (Indefinite Integrals)",
    topic="Integration",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Integration reverses differentiation — instead of finding a gradient function, you're "
        "reconstructing a function from ITS gradient function. That reversal is what makes areas "
        "under curves, displacement from velocity, and a huge share of applied calculus possible."
    ),
    key_ideas=[
        "Integration is the reverse process of differentiation: given a derivative, integration "
        "finds a function it could have come from.",
        r"Power rule: $\displaystyle\int ax^n\,dx=\dfrac{ax^{n+1}}{n+1}+C$ for $n\neq-1$ — raise "
        "the power by 1, then divide by the new power.",
        r"Always add the constant of integration $C$ for an indefinite integral — every function "
        "$F(x)+C$ has exactly the same derivative, so without more information the constant is "
        "genuinely unknown.",
        "Integrate term by term, exactly the same way you'd differentiate term by term.",
    ],
    formulas=[
        r"$$\int ax^n\,dx=\dfrac{ax^{n+1}}{n+1}+C \quad (n\neq-1)$$",
    ],
    visual_explanation=(
        "If differentiation is 'what's the gradient function of this curve?', integration asks "
        "the opposite question: 'which curve has THIS gradient function?'. Infinitely many curves "
        "share the same gradient function — they're all vertical translations of each other, "
        "since shifting a curve straight up or down never changes its steepness at any "
        r"$x$-value — and that whole family is captured by the single $+C$."
    ),
    graph=None,
    worked_example={
        "prompt": "Find $\\displaystyle\\int(6x^2-4x+5)\\,dx$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\displaystyle\\int6x^2\\,dx=\\dfrac{6x^3}{3}=2x^3$",
                "explanation": "Power rule on the first term: raise the power to 3, divide by the new power 3.",
            },
            {
                "step_number": 2,
                "work": "$\\displaystyle\\int-4x\\,dx=\\dfrac{-4x^2}{2}=-2x^2, \\quad \\int5\\,dx=5x$",
                "explanation": "Apply the power rule to each remaining term ($x=x^1$, and a constant is $x^0$).",
            },
            {
                "step_number": 3,
                "work": "$2x^3-2x^2+5x$",
                "explanation": "Combine every term's result.",
            },
            {
                "step_number": 4,
                "work": "$2x^3-2x^2+5x+C$",
                "explanation": "Add the constant of integration — this is an INDEFINITE integral, so $C$ is required.",
            },
        ],
        "result": "$$\\int(6x^2-4x+5)\\,dx=2x^3-2x^2+5x+C$$",
    },
    why_the_method_works=(
        r"Differentiating $2x^3-2x^2+5x+C$ term by term with the power rule gives back exactly "
        r"$6x^2-4x+5$ — the constant $C$ vanishes since its derivative is 0, which is precisely "
        "why any value of $C$ works equally well and why an indefinite integral can never pin "
        "down a single answer without extra information, like a point the curve passes through."
    ),
    common_mistakes=[
        "Forgetting the $+C$ entirely on an indefinite integral — a very easy, very costly mark "
        "to drop.",
        r"Dividing by the OLD power instead of the new one — e.g. writing $\int 6x^2\,dx$ as "
        r"$\dfrac{6x^3}{2}$ (dividing by 2) instead of $\dfrac{6x^3}{3}$.",
        "Trying to apply the power rule directly to $n=-1$ (i.e. $\\int x^{-1}\\,dx$), which would "
        "divide by zero — that case needs logarithms instead, not covered by this rule.",
        "Confusing integration with differentiation and reducing the power instead of raising it.",
    ],
    exam_tips=[
        "Always check your answer by differentiating it back — if you don't recover the original "
        "integrand exactly, something went wrong.",
        r"When a point on the curve is given, substitute it in AFTER integrating to solve for "
        r"$C$ — never before.",
        "Write $C$ once at the very end of the whole expression, not after every individual term.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Graph app can plot a numerical indefinite integral via the "
        "$\\int dx$ tool at a specific interval, but it can't produce the general $+C$ result "
        "algebraically — exams expect the power rule shown by hand."
    ),
    memory_trick=(
        "\"Raise then divide\" for integrating (opposite of differentiation's \"multiply then "
        "lower\"), and \"never forget the +C\" — say both every single time."
    ),
    quick_practice={
        "prompt": "Find $\\displaystyle\\int(3x^4-2x+1)\\,dx$.",
        "answer": "$$\\dfrac{3x^5}{5}-x^2+x+C$$",
    },
    challenge_question={
        "prompt": (
            "A curve has $\\dfrac{dy}{dx}=4x^3-6x^2+2$ and passes through $(1,3)$. Find $y$ in "
            "terms of $x$."
        ),
        "answer": "$$y=x^4-2x^3+2x+2$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy by differentiating each claimed antiderivative back: "
        "d/dx(2x^3-2x^2+5x)=6x^2-4x+5 exactly. Quick practice: "
        "d/dx(3x^5/5-x^2+x)=3x^4-2x+1 exactly. Challenge: d/dx(x^4-2x^3+2x+2)=4x^3-6x^2+2 exactly, "
        "and substituting x=1 gives y=3, matching the given point "
        "(see tests/test_notes_content.py).",
    ],
)
