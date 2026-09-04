"""Twenty-ninth notes topic overall, and the first in the Statistics
bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every statistic below is independently recomputed from the
raw data list in tests/test_notes_content.py, not just asserted.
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

MEAN_MEDIAN_MODE_SPREAD = NoteContent(
    topic_title="Mean, Median, Mode & Measures of Spread",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A single 'average' can hide a lot — three very different-looking datasets can share the "
        "same mean. Knowing all three averages, plus how spread out the data actually is, is what "
        "lets you describe a dataset honestly instead of misleadingly."
    ),
    key_ideas=[
        "Mean = (sum of all values) ÷ (number of values) — uses every data point, but is easily "
        "dragged by one extreme outlier.",
        "Median = the middle value once the data is ordered (average the two middle values if "
        "there's an even count) — resistant to outliers, since it only cares about position.",
        "Mode = the most frequently occurring value(s) — the only one of the three that also "
        "works for non-numeric (categorical) data.",
        "Range = largest value − smallest value — a quick spread measure, but entirely determined "
        "by just the two most extreme points.",
        r"Interquartile range (IQR) $=Q_3-Q_1$ — the range of the middle 50% of the data, which "
        "deliberately ignores outliers at either end.",
    ],
    formulas=[
        r"$$\text{mean}=\dfrac{\sum x}{n}$$",
        r"$$\text{range}=\text{max}-\text{min}, \qquad \text{IQR}=Q_3-Q_1$$",
    ],
    visual_explanation=(
        "Picture the data plotted on a number line: the mean is where the data would 'balance' "
        "if each value were a weight, the median is the point with exactly half the data on each "
        "side, and the mode is wherever points are most densely clustered. The range spans the "
        "whole line from lowest to highest point, while the IQR is a narrower box around just the "
        "middle half — much less disturbed by a single far-away point."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the mean, median, and range of: 4, 7, 7, 9, 12, 15, 22.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\text{mean}=\\dfrac{4+7+7+9+12+15+22}{7}=\\dfrac{76}{7}\\approx10.857$",
                "explanation": "Sum every value and divide by how many values there are.",
            },
            {
                "step_number": 2,
                "work": "$\\text{median}=9$",
                "explanation": "The data is already ordered with 7 values, so the median is the 4th (middle) value.",
            },
            {
                "step_number": 3,
                "work": "$\\text{range}=22-4=18$",
                "explanation": "Subtract the smallest value from the largest.",
            },
        ],
        "result": "$$\\text{mean}\\approx10.857, \\quad \\text{median}=9, \\quad \\text{range}=18$$",
    },
    why_the_method_works=(
        "Each average answers a genuinely different question: the mean asks 'what value would "
        "make every data point equal, if the total were shared out evenly?'; the median asks "
        "'what's the middle position, regardless of how big the extremes are?'; the mode asks "
        "'what happens most often?'. Because they measure different things, they can legitimately "
        "give different answers on the same dataset — that's not a contradiction, it's the whole "
        "point of having three of them."
    ),
    common_mistakes=[
        "Forgetting to order the data before finding the median — an unordered 'middle value' is "
        "meaningless.",
        "For an even number of values, giving one of the two middle numbers instead of their "
        "average as the median.",
        r"Computing IQR as $Q_1-Q_3$ (the wrong way round), which gives a negative spread instead "
        "of a positive one.",
        "Assuming a dataset can only have one mode — it's possible to have two (bimodal), several, "
        "or none at all if every value is unique.",
    ],
    exam_tips=[
        "State which average you're using explicitly in your final answer — 'the average is 9' is "
        "ambiguous; 'the median is 9' isn't.",
        "For large or grouped data, compare the mean and median: if they're very different, that's "
        "a sign of skew or an outlier worth mentioning in a written comparison.",
        "When comparing two datasets, always compare BOTH a measure of average (mean/median) AND "
        "a measure of spread (range/IQR) — a full comparison needs both.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app computes the mean and other summary statistics "
        "directly from a list of entered data — much faster than hand-summing for large datasets, "
        "though median/mode/IQR are still worth being able to find by hand for small lists."
    ),
    memory_trick=(
        "\"Mean: share it out. Median: middle spot. Mode: most often.\" — three short phrases, "
        "one per average, in that order."
    ),
    quick_practice={
        "prompt": "Find the mode and interquartile range of: 2, 3, 3, 5, 6, 8, 8, 8, 10.",
        "answer": "$$\\text{mode}=8, \\quad \\text{IQR}=8-3=5$$",
    },
    challenge_question={
        "prompt": "The mean of 5 numbers is 12. Four of the numbers are 8, 10, 15, 18. Find the fifth number.",
        "answer": "$$9$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed from the raw data in tests/test_notes_content.py: sum of "
        "4,7,7,9,12,15,22 is 76, mean=76/7=10.857..., sorted data's 4th value is 9, range=22-4=18. "
        "Quick practice: 8 appears three times (more than any other value); Q1=3 (median of "
        "2,3,3,5), Q3=8 (median of 8,8,8,10), IQR=5. Challenge: 5*12 minus (8+10+15+18) = 60-51=9.",
    ],
)
