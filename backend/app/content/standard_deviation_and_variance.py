"""Fifty-sixth notes topic overall, and the sixth in the Statistics
bucket. Deliberately built to extend mean_median_mode_spread.py's range/
IQR spread measures with a more precise, every-point-counted alternative,
rather than repeating them. Part of the batch finishing the gap-analysis
list (see standard_form.py's docstring for the general batch/free-tier-
quota reasoning). Every value below was computed with Python, not by
hand, and independently re-verified with BOTH formulas in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.AMERICAN.value,
]

STANDARD_DEVIATION_AND_VARIANCE = NoteContent(
    topic_title="Standard Deviation & Variance",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Range and IQR only look at a handful of positions in the data — standard deviation "
        "uses EVERY single value, giving a far more precise and widely-used measure of how "
        "spread out a dataset really is, and it's the foundation every later statistics topic "
        "(normal distribution, hypothesis testing) builds on."
    ),
    key_ideas=[
        "Variance measures the average SQUARED distance of each data point from the mean; "
        "standard deviation is its square root, bringing the units back to match the original "
        "data.",
        r"$\sigma^2=\dfrac{\sum(x-\bar{x})^2}{n}$ — find the mean first, then the squared "
        "deviation of every point from it, then average those.",
        r"A computationally faster equivalent: $\sigma^2=\dfrac{\sum x^2}{n}-\bar{x}^2$ ('mean "
        "of the squares minus the square of the mean') — avoids computing every individual "
        "deviation by hand.",
        "A LARGER standard deviation means the data is more spread out from the mean; a SMALLER "
        "one means the data is more tightly clustered around it.",
    ],
    formulas=[
        r"$$\sigma=\sqrt{\dfrac{\sum(x-\bar{x})^2}{n}}=\sqrt{\dfrac{\sum x^2}{n}-\bar{x}^2}$$",
    ],
    visual_explanation=(
        "Picture every data point's distance from the mean drawn as a short line segment. "
        "Squaring each of those distances (so negative and positive deviations don't cancel "
        "out when added), averaging the squares, then square-rooting the result brings "
        "everything back to the ORIGINAL units — standard deviation is essentially a "
        "'typical distance from the mean', built carefully so it can't accidentally come out as "
        "zero just because deviations point in opposite directions."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the mean and standard deviation of: 4, 6, 8, 10, 12.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\bar{x}=\\dfrac{4+6+8+10+12}{5}=8$",
                "explanation": "Find the mean first.",
            },
            {
                "step_number": 2,
                "work": "$(-4)^2,(-2)^2,0^2,2^2,4^2=16,4,0,4,16$",
                "explanation": "Find the deviation of each value from the mean, then square each one.",
            },
            {
                "step_number": 3,
                "work": "$\\sigma^2=\\dfrac{16+4+0+4+16}{5}=\\dfrac{40}{5}=8$",
                "explanation": "Average the squared deviations to get the variance.",
            },
            {
                "step_number": 4,
                "work": "$\\sigma=\\sqrt{8}\\approx2.828$",
                "explanation": "Square-root the variance to get the standard deviation.",
            },
        ],
        "result": "$$\\bar{x}=8, \\quad \\sigma\\approx2.828$$",
    },
    why_the_method_works=(
        r"Squaring each deviation before averaging is essential because deviations from the "
        "mean always sum to exactly zero (some positive, some negative, cancelling out) — "
        "squaring removes the sign so every deviation contributes positively to the spread "
        "measure, regardless of direction. The 'shortcut' formula is just algebra: expanding "
        r"$\sum(x-\bar{x})^2$ and simplifying always produces $\sum x^2-n\bar{x}^2$, which "
        "divided by $n$ gives exactly the mean-of-squares-minus-square-of-mean version."
    ),
    common_mistakes=[
        "Forgetting to square the deviations before averaging, which would just give an average "
        "deviation of zero every time.",
        "Forgetting to take the final square root, giving the variance instead of the standard "
        "deviation (or vice versa when a question asks for the other one).",
        r"In the shortcut formula, computing $\left(\sum x\right)^2$ (sum then square) instead "
        r"of $\sum x^2$ (square then sum) — these give completely different results.",
        "Dividing by $n-1$ instead of $n$ (or vice versa) when the question specifies which "
        "version — population versus sample standard deviation use different divisors.",
    ],
    exam_tips=[
        "For a small dataset, the direct deviations-from-the-mean method is usually clearest; "
        "for a large or awkward dataset, the shortcut formula avoids computing every individual "
        "deviation.",
        "State the mean explicitly as your first line — every later step depends on it being "
        "correct.",
        "When comparing two datasets, compare BOTH the means (typical value) AND the standard "
        "deviations (spread) — a full comparison always needs both.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app computes the mean and standard deviation "
        "directly from an entered data list — much faster than either formula by hand for "
        "larger datasets, though understanding both formulas is still expected in working."
    ),
    memory_trick=(
        "\"Square it, average it, root it\" — the three steps of standard deviation, in order, "
        "every time."
    ),
    quick_practice={
        "prompt": "Find the standard deviation of: 2, 4, 4, 4, 5, 5, 7, 9, using the shortcut formula.",
        "answer": "$$\\sigma=2$$",
    },
    challenge_question={
        "prompt": (
            "Find the standard deviation of: 10, 12, 14, 16, 18, using BOTH formulas, and "
            "confirm they agree."
        ),
        "answer": "$$\\sigma=2\\sqrt2\\approx2.828 \\text{ (both formulas agree)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: mean of 4,6,8,10,12 is 8, sum of squared deviations is "
        "40, variance=8, sd=sqrt(8)=2.828. Quick practice: mean=5, shortcut formula gives "
        "232/8-25=4, sd=2. Challenge: both formulas independently give variance=8 for "
        "10,12,14,16,18, confirming they agree exactly.",
    ],
)
