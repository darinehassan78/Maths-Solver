"""Forty-fourth notes topic overall, and the second in the Statistics
bucket (after mean_median_mode_spread.py). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every frequency density and frequency below is independently
recomputed in tests/test_notes_content.py, including a checksum against
the total sample size.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.AMERICAN.value,
]

HISTOGRAMS = NoteContent(
    topic_title="Histograms",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "An ordinary bar chart breaks down completely once class widths stop being equal — a "
        "wider bar automatically looks 'bigger' even with the same underlying frequency. "
        "Histograms fix this with frequency density, the one adjustment that makes bar AREA, not "
        "height, represent the true frequency."
    ),
    key_ideas=[
        "A histogram plots frequency DENSITY on the vertical axis, not frequency directly — this "
        "is essential whenever class widths are unequal.",
        r"Frequency density $=\dfrac{\text{frequency}}{\text{class width}}$.",
        "The AREA of each bar represents the frequency for that class, not its height — this is "
        "exactly why frequency density (not raw frequency) has to be used when widths differ.",
        "To find a class's frequency from a histogram, multiply its frequency density by its "
        "class width — i.e. read off the bar's area.",
    ],
    formulas=[
        r"$$\text{frequency density} = \dfrac{\text{frequency}}{\text{class width}}$$",
    ],
    visual_explanation=(
        "Picture two classes with the same frequency, 20, but different widths — one 5 units "
        "wide, one 20 units wide. Plotted by raw frequency, both bars would be the same height, "
        "hiding the fact that the narrow class is far more densely packed with data. Dividing by "
        "class width shrinks the wide bar's height and keeps the narrow one tall, so that equal "
        "AREAS (not equal heights) are what represent equal frequencies."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "The table shows the time (minutes) taken by 40 people to finish a race: "
            "$0<t\\le20$ (frequency 8), $20<t\\le30$ (frequency 15), $30<t\\le60$ (frequency 17). "
            "Find the frequency density for each class."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$0<t\\le20: \\text{ width}=20, \\text{ frequency}=8$",
                "explanation": "Identify the class width (upper boundary minus lower boundary) and frequency for the first class.",
            },
            {
                "step_number": 2,
                "work": "$\\text{FD}_1=\\dfrac{8}{20}=0.4$",
                "explanation": "Divide frequency by class width.",
            },
            {
                "step_number": 3,
                "work": "$\\text{FD}_2=\\dfrac{15}{10}=1.5, \\quad \\text{FD}_3=\\dfrac{17}{30}\\approx0.567$",
                "explanation": "Repeat for the remaining two classes (widths 10 and 30).",
            },
            {
                "step_number": 4,
                "work": "$8+15+17=40$",
                "explanation": "Check the frequencies sum to the total sample size, 40 — a quick way to catch a misread table.",
            },
        ],
        "result": (
            "$$\\text{FD}_1=0.4, \\quad \\text{FD}_2=1.5, \\quad \\text{FD}_3\\approx0.567$$"
        ),
    },
    why_the_method_works=(
        "Dividing by class width is exactly what's needed to make bar AREA (width $\\times$ "
        "height) come back out to the original frequency: "
        r"$\text{width}\times\text{frequency density}=\text{width}\times\dfrac{\text{frequency}}"
        r"{\text{width}}=\text{frequency}$. Since area, not height, is the quantity that stays "
        "proportional to frequency regardless of how wide or narrow a class is drawn, frequency "
        "density is the only choice of vertical axis that keeps a histogram honest."
    ),
    common_mistakes=[
        "Plotting or reading raw frequency instead of frequency density when class widths are "
        "unequal.",
        r"Computing frequency density as $\text{width}\div\text{frequency}$ (upside down) "
        "instead of frequency divided by width.",
        "Forgetting to multiply back by the class width when converting a frequency density "
        "value back into an actual frequency.",
        "Misreading a class boundary (using the wrong width) when the classes aren't all the "
        "same size.",
    ],
    exam_tips=[
        "Always compute the class width as (upper boundary $-$ lower boundary) explicitly — "
        "don't assume it from the numbers' appearance alone.",
        "If you're given some frequencies and told the total sample size, use that as a checksum "
        "— the frequencies (not the frequency densities) must add up to the stated total.",
        "To find a frequency from a histogram bar, read its height (frequency density) and "
        "width off the axes, then multiply — never read the height alone as the answer.",
    ],
    calculator_guidance=(
        "No calculator function computes frequency density directly — it's simple division, so "
        "a calculator is only useful for arithmetic accuracy, not for the method itself."
    ),
    memory_trick=(
        "\"Density is frequency over width, area IS the frequency\" — say both halves together "
        "and neither the formula nor its purpose gets forgotten."
    ),
    quick_practice={
        "prompt": (
            "A histogram bar has frequency density 3.5 over the class $20\\le x<26$. Find the "
            "frequency for this class."
        ),
        "answer": "$$\\text{frequency}=21$$",
    },
    challenge_question={
        "prompt": (
            "A histogram has a class starting at 15 with frequency 27 and frequency density "
            "4.5. Find the upper boundary of this class."
        ),
        "answer": "$$\\text{upper boundary}=21$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 8/20=0.4, 15/10=1.5, 17/30=0.5667, and 8+15+17=40 matches "
        "the stated total (worked example). Quick practice: 3.5*6=21 (class width 26-20=6). "
        "Challenge: width=27/4.5=6, so upper boundary=15+6=21 "
        "(see tests/test_notes_content.py).",
    ],
)
