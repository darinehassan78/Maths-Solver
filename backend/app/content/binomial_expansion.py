"""Ninth approved notes topic — completes the Algebra bucket (8/8). Generated
via app/services/notes_service.py, then hand-reviewed: the main worked
example was correct (independently re-derived with SymPy's own series()),
but both practice questions were wrong — quick practice claimed a
coefficient of $2/3$ for $x^2$ where the correct value is $2$, and the
challenge claimed a coefficient of $80$ for $x^3$ where the correct value
is $108$ (SymPy's series() gives 108*x**3+40*x**2+13*x+3 for the full
expansion). A stray literal dollar-sign typo inside one LaTeX step's
bracket grouping was also fixed — a different bug class from the
"unwrapped command" pattern check_latex_wrapping catches, since the
backslash itself was there, just misplaced.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_HL.value,
]

BINOMIAL_EXPANSION = NoteContent(
    topic_title="Binomial Expansion for Rational and Negative Powers",
    topic="Algebra",
    curriculum="Edexcel International A-Level",
    level="Pure 4",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "When the power isn't a positive integer, Pascal's triangle and $\\binom{n}{r}$ break "
        "down — the generalised binomial series takes over instead, letting you approximate "
        "functions like $\\sqrt{1-x}$ or $\\dfrac{1}{1+x}$ as polynomials, which is exactly how "
        "calculators and computers evaluate them internally."
    ),
    key_ideas=[
        "Works for ANY rational index $n\\in\\mathbb{Q}$, not just positive integers.",
        "Unlike the integer case, the expansion never terminates — it's an infinite series, "
        "valid only when $|x|<1$ (or $|bx|<1$ after a substitution).",
        "The formula requires the bracket to start with $1$: factor out any leading coefficient "
        "first, e.g. $(4-2x)^n = 4^n\\left(1-\\tfrac12x\\right)^n$.",
        "Later terms shrink rapidly within the valid range, which is exactly what makes "
        "truncating to a few terms a good approximation.",
    ],
    formulas=[
        r"$$(1+x)^n = 1+nx+\dfrac{n(n-1)}{2!}x^2+\dfrac{n(n-1)(n-2)}{3!}x^3+\cdots \quad (|x|<1)$$",
        r"$$(1+bx)^n = 1+n(bx)+\dfrac{n(n-1)}{2!}(bx)^2+\cdots \quad (|bx|<1)$$",
    ],
    visual_explanation=(
        "Picture the curve $f(x)=(1+x)^{-1/2}$. Truncating the binomial series after one, two, "
        "then three terms gives a straight line, then a parabola, then a cubic — each one "
        "hugging the true curve more closely near $x=0$, but only inside the window "
        "$-1<x<1$. Outside that window the series doesn't approximate the curve at all; it "
        "diverges."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the first four terms of $\\dfrac{1}{\\sqrt{4-2x}}$ in ascending powers "
        "of $x$, and state the range of validity.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\dfrac{1}{\\sqrt{4-2x}} = (4-2x)^{-1/2}$",
                "explanation": "Rewrite using a negative fractional exponent.",
            },
            {
                "step_number": 2,
                "work": "$(4-2x)^{-1/2} = \\left[4\\left(1-\\tfrac12x\\right)\\right]^{-1/2} = \\tfrac12\\left(1-\\tfrac12x\\right)^{-1/2}$",
                "explanation": "Factor $4$ out of the bracket so it starts with $1$, as the formula requires; $4^{-1/2}=\\tfrac12$.",
            },
            {
                "step_number": 3,
                "work": "$\\left(1-\\tfrac12x\\right)^{-1/2} = 1+\\left(-\\tfrac12\\right)\\left(-\\tfrac12x\\right)+\\dfrac{\\left(-\\frac12\\right)\\left(-\\frac32\\right)}{2!}\\left(-\\tfrac12x\\right)^2+\\cdots$",
                "explanation": "Apply the generalised binomial formula with $n=-\\tfrac12$ and $X=-\\tfrac12x$.",
            },
            {
                "step_number": 4,
                "work": "$= 1+\\tfrac14x+\\tfrac{3}{32}x^2+\\tfrac{5}{128}x^3+\\cdots$",
                "explanation": "Simplify each coefficient in turn.",
            },
            {
                "step_number": 5,
                "work": "$\\tfrac12\\left(1+\\tfrac14x+\\tfrac{3}{32}x^2+\\tfrac{5}{128}x^3\\right) = \\tfrac12+\\tfrac18x+\\tfrac{3}{64}x^2+\\tfrac{5}{256}x^3$",
                "explanation": "Multiply through by the $\\tfrac12$ factored out in Step 2.",
            },
            {
                "step_number": 6,
                "work": "$\\left|-\\tfrac12x\\right|<1 \\implies |x|<2$",
                "explanation": "The validity condition applies to the substituted term $X$, not $x$ directly.",
            },
        ],
        "result": "$$\\tfrac12+\\tfrac18x+\\tfrac{3}{64}x^2+\\tfrac{5}{256}x^3+\\cdots \\quad \\text{for } |x|<2$$",
    },
    why_the_method_works=(
        "When $n$ is a positive integer, the factor $(n-r+1)$ eventually hits zero and the "
        "series terminates — that's the familiar Pascal's-triangle case. For a negative or "
        "fractional $n$, that factor never reaches zero, so the series runs forever; whether it "
        "settles down to a finite value depends on $x$ being small enough, which is exactly the "
        "$|x|<1$ condition."
    ),
    common_mistakes=[
        "Expanding $(4-2x)^n$ directly without factoring out the $4$ first — the formula only "
        "applies to a bracket starting with $1$.",
        "Applying $|x|<1$ to the original variable when a substitution like $bx$ was used, "
        "instead of solving $|bx|<1$ for the actual range.",
        "Losing track of signs inside the coefficients — $n(n-1)$ with a negative $n$ produces a "
        "positive number, which is easy to drop a sign on.",
    ],
    exam_tips=[
        "Check exactly how many terms or which power of $x$ the question asks for — expanding "
        "further than needed wastes time for no extra marks.",
        "To use an expansion for a decimal approximation (e.g. $\\frac{1}{\\sqrt{3.8}}$), set "
        "your substitution term equal to the small gap from $1$ (e.g. $-\\tfrac12x=-0.05$) and "
        "solve for $x$ before substituting into your polynomial.",
        "State the range of validity explicitly, even if not asked — it's often a separate mark.",
    ],
    calculator_guidance=(
        "On a GDC: substitute a small value of $x$ (e.g. $x=0.1$) into both the original "
        "function and your expanded polynomial and confirm they agree to several decimal places "
        "— a strong check that your coefficients are right."
    ),
    memory_trick=(
        "Denominators count up as factorials ($1,2!,3!,\\ldots$); numerators count down from $n$ "
        "one integer at a time ($n,\\ n-1,\\ n-2,\\ldots$) — the two patterns run independently."
    ),
    quick_practice={
        "prompt": "Find the first three terms of $(1-3x)^{-1/3}$ in ascending powers of $x$, "
        "and state the range of validity.",
        "answer": "$$1+x+2x^2+\\cdots \\quad \\text{for } |x|<\\dfrac13$$",
    },
    challenge_question={
        "prompt": "Find the coefficient of $x^3$ in the expansion of $\\dfrac{3+x}{(1-2x)^2}$ "
        "in ascending powers of $x$, stating the range of validity.",
        "answer": "$$\\text{Coefficient of } x^3 = 108 \\quad \\text{for } |x|<\\dfrac12$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-derived every series with SymPy's series(): (4-2x)^(-1/2) gives "
        "1/2+x/8+3x^2/64+5x^3/256 (matches). (1-3x)^(-1/3) gives 1+x+2x^2 — the generated answer "
        "claimed 2/3 for the x^2 coefficient, which was wrong; corrected to 2. "
        "(3+x)/(1-2x)^2 gives 3+13x+40x^2+108x^3 — the generated answer claimed 80 for the x^3 "
        "coefficient, which was wrong; corrected to 108 (see tests/test_notes_content.py).",
    ],
)
