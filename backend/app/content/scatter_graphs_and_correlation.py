"""Fifty-fifth notes topic overall, and the fifth in the Statistics
bucket. Deliberately distinct from least_squares_regression.py: this page
covers correlation TYPE and interpolation off a described trend
(the qualitative reading skill), not deriving an exact regression line
(the computational skill already covered on that page). Part of the batch
finishing the gap-analysis list (see standard_form.py's docstring for the
general batch/free-tier-quota reasoning). Every interpolated value and
correlation classification below is independently re-verified in
tests/test_notes_content.py by checking the underlying data is
monotonically increasing/decreasing/mixed.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.AMERICAN.value,
]

SCATTER_GRAPHS_AND_CORRELATION = NoteContent(
    topic_title="Scatter Graphs & Correlation",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Before fitting any exact line to data, you first need to know WHETHER a relationship "
        "even exists, and in which direction — scatter graphs answer that at a glance, and "
        "reading a trend by eye is often all a question actually needs."
    ),
    key_ideas=[
        "A scatter graph plots paired data to reveal whether a relationship (correlation) "
        "exists between two variables.",
        "POSITIVE correlation: as one variable increases, the other tends to increase too "
        "(points trend upward). NEGATIVE correlation: one increases as the other decreases "
        "(points trend downward). NO correlation: no clear pattern at all.",
        "Correlation describes the STRENGTH and DIRECTION of a relationship only — it never "
        "proves that one variable CAUSES the other to change.",
        "A line of best fit is drawn by eye through the middle of the data, with roughly equal "
        "points above and below it; use it to INTERPOLATE (predict within the data range), but "
        "never to extrapolate reliably far beyond it.",
    ],
    formulas=[
        r"$$\text{estimate} \approx y_1 + \left(\dfrac{x-x_1}{x_2-x_1}\right)\times(y_2-y_1) "
        r"\quad \text{(linear interpolation between two known points)}$$",
    ],
    visual_explanation=(
        "Picture a cloud of points on a scatter graph: if they roughly climb from bottom-left to "
        "top-right, that's positive correlation; if they roughly fall from top-left to "
        "bottom-right, that's negative correlation; if they're scattered with no visible "
        "trend at all, there's no correlation. A line of best fit is the single straight line "
        "that best captures whichever trend is actually there, useful only for reading off "
        "values WITHIN the range the data already covers."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "The table shows outdoor temperature (°C) and number of hot drinks sold: "
            "$(5,120), (10,95), (15,80), (20,55), (25,30)$. Describe the correlation, and "
            "estimate sales at 12°C using the trend."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$5\\to120,\\ 10\\to95,\\ 15\\to80,\\ 20\\to55,\\ 25\\to30$",
                "explanation": "As temperature increases, sales consistently decrease — this is negative correlation.",
            },
            {
                "step_number": 2,
                "work": "$12°C \\text{ lies between } 10°C\\ (95) \\text{ and } 15°C\\ (80)$",
                "explanation": "Identify the two nearest known data points surrounding the target value, for interpolation.",
            },
            {
                "step_number": 3,
                "work": "$\\text{estimate}=95+\\left(\\dfrac{12-10}{15-10}\\right)\\times(80-95)$",
                "explanation": "Apply linear interpolation between those two points.",
            },
            {
                "step_number": 4,
                "work": "$=95+(0.4)\\times(-15)=89$",
                "explanation": "Evaluate.",
            },
        ],
        "result": "$$\\text{negative correlation}, \\quad \\text{estimated sales at }12°C\\approx89$$",
    },
    why_the_method_works=(
        "Interpolation works because a line of best fit assumes the underlying relationship "
        "behaves smoothly and roughly linearly between nearby data points, so estimating a value "
        "somewhere between two known points by proportionally sliding along the straight segment "
        "connecting them is a reasonable approximation — this assumption breaks down further "
        "away from the actual observed data, which is exactly why extrapolation is unreliable."
    ),
    common_mistakes=[
        "Claiming correlation PROVES one variable causes the other — correlation only shows an "
        "association, never a cause-and-effect relationship.",
        "Extrapolating far beyond the range of the given data and treating the estimate as "
        "equally reliable as an interpolated one.",
        "Misreading which direction counts as 'positive' versus 'negative' correlation from the "
        "shape of the trend.",
        "Interpolating using the wrong pair of neighbouring points, instead of the two points "
        "that actually bracket the target value.",
    ],
    exam_tips=[
        "Describe correlation using both STRENGTH (strong/weak) and DIRECTION (positive/"
        "negative) when a question asks for a full description, not just one word.",
        "Always add a sentence noting that correlation doesn't imply causation when a question "
        "asks you to comment on or interpret a relationship — this is frequently its own mark.",
        "Sanity-check an interpolated estimate against the two bracketing data points — it "
        "should sit between their two values, never outside that range.",
    ],
    calculator_guidance=(
        "No calculator method replaces reading the trend correctly from the data or diagram — "
        "a calculator is only useful for the interpolation arithmetic once the right two "
        "bracketing points have been identified."
    ),
    memory_trick=(
        "\"Correlation is not causation\" — repeat this any time a question asks you to "
        "interpret what a correlation means in context."
    ),
    quick_practice={
        "prompt": (
            "The table shows hours of sunshine and ice cream sales (£): $(1,20), (3,45), "
            "(4,52), (6,78), (8,95)$. State the type of correlation and estimate sales for 5 "
            "hours of sunshine."
        ),
        "answer": "$$\\text{positive correlation}, \\quad \\text{estimated sales}\\approx£65$$",
    },
    challenge_question={
        "prompt": (
            "The table shows shoe size and maths test score: $(6,72), (7,65), (8,80), (9,58), "
            "(10,75)$. State the type of correlation shown, giving a reason."
        ),
        "answer": (
            "$$\\text{no clear correlation} — \\text{scores rise and fall with no consistent "
            "trend as shoe size increases}$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Independently re-verified in tests/test_notes_content.py: the worked example's sales "
        "values strictly decrease as temperature increases (all consecutive differences "
        "negative), confirming negative correlation; interpolated estimate "
        "95+((12-10)/(15-10))*(80-95)=89.0 exactly. Quick practice: sales strictly increase "
        "(all differences positive, positive correlation); interpolated estimate "
        "52+((5-4)/(6-4))*(78-52)=65.0 exactly. Challenge: consecutive score differences have "
        "mixed signs (both increases and decreases), confirming no consistent trend.",
    ],
)
