"""Thirty-seventh notes topic overall, and the first in the Regression
bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every sum, gradient, and intercept below was computed with
NumPy, not by hand, and independently re-verified in
tests/test_notes_content.py.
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

LEAST_SQUARES_REGRESSION = NoteContent(
    topic_title="Linear Regression: The Least-Squares Regression Line",
    topic="Regression",
    curriculum="IB Mathematics AI SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Real data never lines up perfectly on a straight line, but the least-squares regression "
        "line finds the single best straight-line summary of the relationship anyway — the "
        "foundation for prediction in fields from economics to medicine to sports analytics."
    ),
    key_ideas=[
        "The least-squares regression line $y=a+bx$ is the straight line that minimises the sum "
        "of the SQUARED vertical distances between the line and every data point.",
        r"Gradient: $b=\dfrac{S_{xy}}{S_{xx}}$, where $S_{xy}=\sum xy-\dfrac{(\sum x)(\sum y)}{n}$ "
        r"and $S_{xx}=\sum x^2-\dfrac{(\sum x)^2}{n}$.",
        r"The regression line always passes through $(\bar{x},\bar{y})$, the mean point of the "
        r"data — once $b$ is known, the intercept follows directly: $a=\bar{y}-b\bar{x}$.",
        "Only use the regression line to predict $y$ within (or close to) the range of the "
        "original $x$-data — extrapolating far beyond it is unreliable, since there's no evidence "
        "the same trend continues.",
    ],
    formulas=[
        r"$$b=\dfrac{S_{xy}}{S_{xx}}, \quad a=\bar{y}-b\bar{x}$$",
    ],
    visual_explanation=(
        "Picture a scatter plot with points roughly following a trend, and try several candidate "
        "straight lines through it — for each one, measure the vertical gap between the line and "
        "every point, square each gap (so positive and negative gaps don't cancel out), and add "
        "them all up. The least-squares line is whichever single line makes that total as small "
        "as possible — the formulas for $a$ and $b$ are simply the shortcut that finds it "
        "directly, without testing every possible line."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Find the equation of the least-squares regression line for the data: "
            "$x$: 1, 2, 3, 4, 5; $y$: 3, 5, 4, 6, 8."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\sum x=15,\\ \\sum y=26,\\ \\sum xy=89,\\ \\sum x^2=55$",
                "explanation": "Compute the four sums needed, from the raw data.",
            },
            {
                "step_number": 2,
                "work": "$S_{xy}=89-\\dfrac{(15)(26)}{5}=11, \\quad S_{xx}=55-\\dfrac{15^2}{5}=10$",
                "explanation": "Substitute into the $S_{xy}$ and $S_{xx}$ formulas.",
            },
            {
                "step_number": 3,
                "work": "$b=\\dfrac{11}{10}=1.1$",
                "explanation": "Compute the gradient.",
            },
            {
                "step_number": 4,
                "work": "$\\bar{x}=3,\\ \\bar{y}=5.2 \\implies a=5.2-(1.1)(3)=1.9$",
                "explanation": "Find the mean point, then compute the intercept.",
            },
        ],
        "result": "$$y=1.9+1.1x$$",
    },
    why_the_method_works=(
        r"Minimising the sum of SQUARED vertical distances (rather than, say, the distances "
        "themselves) makes the minimisation problem solvable with ordinary calculus: setting the "
        "derivatives of the total squared error with respect to $a$ and $b$ to zero produces "
        r"exactly the $S_{xy}/S_{xx}$ formulas above. Squaring also has the practical benefit of "
        "penalising large errors more heavily than small ones, and guarantees a single unique "
        "best-fit line rather than several equally good candidates."
    ),
    common_mistakes=[
        r"Mixing up $S_{xy}$ and $S_{xx}$ in the gradient formula — the numerator uses BOTH "
        "variables, the denominator uses only $x$.",
        "Rounding intermediate sums too early, which can shift the final gradient and intercept "
        "noticeably — keep full precision until the final answer.",
        r"Using the regression line to predict $y$ from an $x$-value far outside the original "
        "data range and treating that prediction as reliable.",
        r"Forgetting the regression line must pass through $(\bar{x},\bar{y})$ — a quick way to "
        "sanity-check a computed line.",
    ],
    exam_tips=[
        "Use your calculator's built-in linear regression function for the arithmetic once the "
        "data is entered — computing $S_{xy}$ and $S_{xx}$ by hand is for understanding the "
        "formula, not for finding the final answer under time pressure.",
        r"Always substitute $\bar{x}$ back into the final regression equation as a check — it "
        r"should return exactly $\bar{y}$.",
        "State clearly whether a prediction is interpolation (within the data range, reliable) "
        "or extrapolation (outside it, unreliable) when asked to comment on it.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app's regression tool (STAT → CALC → Regression → "
        "ax+b) computes $a$ and $b$ directly from entered data pairs — always use this for the "
        "final answer rather than the hand formulas, which are for understanding only."
    ),
    memory_trick=(
        "\"Gradient from the sums, intercept from the means\" — find $b$ from $S_{xy}/S_{xx}$ "
        "first, then use the mean point to finish with $a$."
    ),
    quick_practice={
        "prompt": "Using the worked example's regression line $y=1.9+1.1x$, predict $y$ when $x=6$.",
        "answer": "$$y=8.5$$",
    },
    challenge_question={
        "prompt": (
            "Find the equation of the least-squares regression line for the data: "
            "$x$: 2, 4, 6, 8, 10; $y$: 1, 3, 5, 6, 9."
        ),
        "answer": "$$y=-0.9+0.95x$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with NumPy (not by hand) and re-verified in "
        "tests/test_notes_content.py: for x=[1,2,3,4,5], y=[3,5,4,6,8], Sxy=11, Sxx=10, b=1.1, "
        "a=1.9 exactly, and the line passes through the mean point (3,5.2). Quick practice: "
        "1.9+1.1*6=8.5. Challenge: for x=[2,4,6,8,10], y=[1,3,5,6,9], b=0.95, a=-0.9 exactly.",
    ],
)
