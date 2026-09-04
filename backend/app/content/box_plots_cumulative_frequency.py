"""Forty-fifth notes topic overall, and the third in the Statistics
bucket (after mean_median_mode_spread.py and histograms.py). Deliberately
built on top of mean_median_mode_spread.py's median/IQR foundations rather
than re-deriving them — this page's job is estimating those same
quantities from GROUPED data via a cumulative frequency curve, and reading
them back off a box plot. Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every interpolated value below was computed with Python, not
by hand, and independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.AMERICAN.value,
]

BOX_PLOTS_CUMULATIVE_FREQUENCY = NoteContent(
    topic_title="Box Plots & Cumulative Frequency",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Raw grouped data is hard to compare at a glance — a cumulative frequency curve turns it "
        "into a smooth running total you can read a median and quartiles off directly, and a box "
        "plot compresses that whole five-number summary into a single, instantly comparable "
        "picture."
    ),
    key_ideas=[
        "A box plot summarises a dataset with five values: minimum, lower quartile ($Q_1$), "
        "median ($Q_2$), upper quartile ($Q_3$), and maximum.",
        r"Interquartile range $\text{IQR}=Q_3-Q_1$ — the width of the box, covering the middle "
        "50% of the data, and resistant to outliers unlike the full range.",
        "A cumulative frequency graph plots running totals against the UPPER boundary of each "
        "class; reading across from $\\tfrac{n}{2}$ (or $\\tfrac{n}{4}$, $\\tfrac{3n}{4}$) "
        "estimates the median (and quartiles) for grouped data.",
        "For grouped data, estimate a value inside a class by LINEAR INTERPOLATION: assume the "
        "data is spread evenly across that one class.",
    ],
    formulas=[
        r"$$\text{IQR}=Q_3-Q_1$$",
        r"$$\text{estimate} = \text{lower boundary} + \left(\dfrac{\text{target position}-"
        r"\text{cf before class}}{\text{class frequency}}\right)\times\text{class width}$$",
    ],
    visual_explanation=(
        "A cumulative frequency curve always climbs (or stays flat), never falls, since each "
        "point adds on a new, non-negative chunk of frequency. To estimate the median, draw a "
        "horizontal line across from $\\tfrac{n}{2}$ on the vertical axis to the curve, then "
        "drop straight down to the horizontal axis — that landing point is the median estimate. "
        "A box plot is essentially that same five-number summary redrawn as a single strip: a "
        "box from $Q_1$ to $Q_3$ with a line at the median, and whiskers reaching out to the "
        "minimum and maximum."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "80 students' times (minutes) to complete a task are grouped as: $0<t\\le10$ "
            "(freq 8), $10<t\\le20$ (freq 14), $20<t\\le30$ (freq 30), $30<t\\le40$ (freq 18), "
            "$40<t\\le50$ (freq 10). Estimate the median."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\text{cf: } 8,\\ 22,\\ 52,\\ 70,\\ 80$",
                "explanation": "Build the running (cumulative) total, adding each class's frequency to the previous total.",
            },
            {
                "step_number": 2,
                "work": "$\\dfrac{n}{2}=\\dfrac{80}{2}=40\\text{th value}$",
                "explanation": "The median sits at the halfway position out of all 80 values.",
            },
            {
                "step_number": 3,
                "work": "$40 \\text{ falls in } 20<t\\le30 \\text{ (cf goes } 22\\to52\\text{)}$",
                "explanation": "Find which class contains the 40th value by comparing to the cumulative frequencies.",
            },
            {
                "step_number": 4,
                "work": "$\\text{median}\\approx20+\\left(\\dfrac{40-22}{30}\\right)\\times10=26$",
                "explanation": "Interpolate: 18 of the 30 values in this class are needed to reach position 40, so move 18/30 of the way across the class width.",
            },
        ],
        "result": "$$\\text{median}\\approx26\\text{ minutes}$$",
    },
    why_the_method_works=(
        "Linear interpolation works because, without more detailed data, the most reasonable "
        "assumption is that the 30 values inside the $20<t\\le30$ class are spread evenly across "
        "that 10-minute width — so reaching 18 of those 30 values (to get from position 22 to "
        "position 40) should correspond to covering $\\tfrac{18}{30}$ of the class's width. This "
        "gives an ESTIMATE, not an exact value, precisely because the true individual data points "
        "inside each class were never recorded."
    ),
    common_mistakes=[
        "Using the class's lower boundary as the interpolated answer instead of actually "
        "interpolating across it.",
        r"Finding the wrong target position — using $n$ instead of $\tfrac{n}{2}$ for the "
        "median, or mixing up which position corresponds to $Q_1$ versus $Q_3$.",
        "Forgetting to subtract the cumulative frequency BEFORE the class (not the class's own "
        "frequency alone) when working out how far into the class to interpolate.",
        r"Computing IQR as $Q_1-Q_3$ instead of $Q_3-Q_1$, giving a negative spread.",
    ],
    exam_tips=[
        "Build the full cumulative frequency column first, clearly, before attempting to "
        "identify which class contains the median or a quartile.",
        r"For $Q_1$ use target position $\tfrac{n}{4}$, and for $Q_3$ use $\tfrac{3n}{4}$ — the "
        "same interpolation method as the median, just a different target position.",
        "When comparing two datasets using box plots, always compare BOTH the median (typical "
        "value) AND the IQR (spread) — a full comparison needs both, not just one.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app can plot cumulative frequency directly once class "
        "boundaries and frequencies are entered — useful for a visual check, but exams still "
        "expect the interpolation formula shown algebraically."
    ),
    memory_trick=(
        "\"Half for the median, quarter and three-quarters for the quartiles\" — the exact same "
        "interpolation recipe, just aimed at three different target positions."
    ),
    quick_practice={
        "prompt": (
            "A box plot has minimum 5, $Q_1=12$, median 18, $Q_3=25$, maximum 30. Find the IQR, "
            "and state whether a value of 27 would count as an outlier using the rule 'more than "
            "$1.5\\times\\text{IQR}$ above $Q_3$'."
        ),
        "answer": r"$$\text{IQR}=13, \quad 27<Q_3+1.5\times\text{IQR}=44.5 \implies \text{not an outlier}$$",
    },
    challenge_question={
        "prompt": (
            "100 students' exam marks are grouped as: $0<m\\le20$ (freq 12), $20<m\\le40$ "
            "(freq 28), $40<m\\le60$ (freq 34), $60<m\\le80$ (freq 21), $80<m\\le100$ (freq 5). "
            "Estimate the upper quartile $Q_3$, to 1 decimal place."
        ),
        "answer": "$$Q_3\\approx61.0$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: cumulative frequencies 8,22,52,70,80 (sum=80), median "
        "position 40 interpolated in the 20-30 class gives 20+(18/30)*10=26.0 exactly. Quick "
        "practice: IQR=25-12=13, fence=25+1.5*13=44.5, and 27<44.5 so not an outlier. Challenge: "
        "cumulative frequencies 12,40,74,95,100 (sum=100), Q3 position 75 interpolated in the "
        "60-80 class gives 60+(1/21)*20=60.952..., rounds to 61.0.",
    ],
)
