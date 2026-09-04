"""Thirty-fourth notes topic overall, and the first in the Normal
Distribution bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every probability and z-value below was computed with SciPy's
normal distribution functions, not by hand or from a printed table, and
independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

NORMAL_DISTRIBUTION = NoteContent(
    topic_title="The Normal Distribution",
    topic="Normal Distribution",
    curriculum="IB Mathematics AI SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Heights, exam scores, measurement errors, and countless other real-world quantities "
        "cluster symmetrically around an average in this exact bell-shaped pattern. The normal "
        "distribution turns 'how likely is a value in this range?' into a calculation, without "
        "ever needing to know the full underlying population."
    ),
    key_ideas=[
        r"$X\sim N(\mu,\sigma^2)$ describes a symmetric, bell-shaped continuous distribution with "
        r"mean $\mu$ and standard deviation $\sigma$.",
        r"Standardising converts any normal value into a $z$-score: $z=\dfrac{x-\mu}{\sigma}$, "
        "measuring how many standard deviations $x$ sits from the mean.",
        "Once standardised, every normal distribution has exactly the same shape — a calculator's "
        "normal-probability function uses this to find any probability directly.",
        "The empirical rule: roughly 68% of data lies within 1 standard deviation of the mean, "
        "95% within 2, and 99.7% within 3 — a fast sanity check on any answer.",
    ],
    formulas=[
        r"$$z=\dfrac{x-\mu}{\sigma}$$",
    ],
    visual_explanation=(
        "Picture the classic symmetric bell curve centred on the mean $\\mu$: tall and narrow "
        "for a small $\\sigma$, short and wide for a large one. A probability like $P(X<58)$ is "
        "the AREA under this curve to the left of 58 — standardising just relabels the horizontal "
        "axis in 'number of standard deviations from the mean' units, so every normal curve, "
        "however stretched, reduces to the same universal shape."
    ),
    graph=None,
    worked_example={
        "prompt": "$X\\sim N(50,8^2)$. Find $P(X<58)$, to 4 decimal places.",
        "steps": [
            {
                "step_number": 1,
                "work": "$z=\\dfrac{58-50}{8}=1$",
                "explanation": "Standardise: subtract the mean, divide by the standard deviation.",
            },
            {
                "step_number": 2,
                "work": "$P(X<58)=P(Z<1)$",
                "explanation": "The probability is unchanged by standardising — it's the same area, just relabelled.",
            },
            {
                "step_number": 3,
                "work": "$P(Z<1)\\approx0.8413$",
                "explanation": "Read this directly from a calculator's normal cumulative distribution function.",
            },
        ],
        "result": "$$P(X<58)\\approx0.8413$$",
    },
    why_the_method_works=(
        r"Every normal distribution $N(\mu,\sigma^2)$ is really the SAME bell curve, just shifted "
        r"by $\mu$ and stretched by $\sigma$ — standardising ($z=\frac{x-\mu}{\sigma}$) undoes "
        "exactly that shift and stretch, mapping every normal distribution back onto one single "
        "reference curve, $N(0,1)$. That's precisely why one standard normal calculation (or "
        "table) is enough to answer probability questions about ANY normal distribution."
    ),
    common_mistakes=[
        r"Subtracting $\mu$ from $x$ but forgetting to divide by $\sigma$ (or dividing by "
        r"$\sigma^2$ instead of $\sigma$) when standardising.",
        r"Confusing $P(X<x)$ with $P(X>x)$ — remember $P(X>x)=1-P(X<x)$, since the total area "
        "under the curve is exactly 1.",
        "Assuming the distribution is symmetric about a value it isn't — always use the ACTUAL "
        "given mean, not the midpoint of a range in the question.",
        "Rounding a $z$-score too early, which can shift the final probability noticeably — keep "
        "full precision until the very last step.",
    ],
    exam_tips=[
        "Sketch a quick bell curve and shade the region the question asks for — it makes choosing "
        "between $P(X<x)$, $P(X>x)$, and 'between two values' far less error-prone.",
        "Use your calculator's normal distribution function directly with the actual $\\mu$ and "
        "$\\sigma$ where possible — standardising by hand is for understanding, not for the final "
        "numeric answer.",
        "For 'find $x$ given a probability' questions (the reverse direction), use the inverse "
        "normal function — don't try to guess-and-check a $z$-value.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app's Distribution menu has Normal CD (cumulative "
        "probability, given $x$ or a range) and Inverse Normal (find $x$, given a probability) — "
        "enter $\\mu$ and $\\sigma$ directly rather than standardising by hand first."
    ),
    memory_trick=(
        "\"Subtract, then divide\" for standardising ($z=\\dfrac{x-\\mu}{\\sigma}$), and "
        "\"68, 95, 99.7\" for the empirical rule — both worth memorising as fixed phrases."
    ),
    quick_practice={
        "prompt": "$X\\sim N(100,15^2)$. Find $P(X>115)$, to 4 decimal places.",
        "answer": "$$P(X>115)\\approx0.1587$$",
    },
    challenge_question={
        "prompt": "$X\\sim N(60,10^2)$. Find the value of $k$ such that $P(X<k)=0.9$, to 1 decimal place.",
        "answer": "$$k\\approx72.8$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with SciPy's normal distribution functions (not by hand or a "
        "printed table) and re-verified in tests/test_notes_content.py: norm.cdf(58,50,8)="
        "0.8413447..., rounds to 0.8413. Quick practice: 1-norm.cdf(115,100,15)=0.1586552..., "
        "rounds to 0.1587. Challenge: 60+norm.ppf(0.9)*10=72.8155..., rounds to 72.8.",
    ],
)
