"""Forty-sixth notes topic overall, part of the batch finishing the
gap-analysis list (see standard_form.py's docstring for the general batch/
free-tier-quota reasoning). Every value below was computed with Python,
not by hand, and independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

COMPOUND_AND_SIMPLE_INTEREST = NoteContent(
    topic_title="Compound Interest, Simple Interest & Reverse Percentages",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Savings, loans, depreciation, and population growth all compound over time — the same "
        "multiplier method models every one of them, and reverse percentages let you work "
        "backwards from a final price to whatever it started as."
    ),
    key_ideas=[
        r"Simple interest adds the SAME fixed amount every year: $I=\dfrac{Prt}{100}$ "
        "($P$=principal, $r$=rate %, $t$=years).",
        r"Compound interest multiplies by $\left(1+\dfrac{r}{100}\right)$ each year, since "
        r"interest itself earns interest: $A=P\left(1+\dfrac{r}{100}\right)^t$.",
        "For a reverse percentage (finding the ORIGINAL value before a percentage change), "
        "divide by the multiplier — never just add or subtract the percentage from the final "
        "value.",
        "Repeated percentage change (growth or decay) uses the exact same multiplier method, "
        "applied once per time period.",
    ],
    formulas=[
        r"$$A=P\left(1+\dfrac{r}{100}\right)^t \quad (\text{compound})$$",
        r"$$I=\dfrac{Prt}{100} \quad (\text{simple})$$",
    ],
    visual_explanation=(
        "Simple interest grows in a straight line — the same fixed amount added every year. "
        "Compound interest grows along a curve that gets steeper over time, because each year's "
        "interest is calculated on a slightly bigger amount than the year before (the original "
        "principal PLUS all the interest already earned) — that's the entire difference between "
        "the two."
    ),
    graph=None,
    worked_example={
        "prompt": "\\$2000 is invested at 4% compound interest per year. Find its value after 5 years, to the nearest cent.",
        "steps": [
            {
                "step_number": 1,
                "work": "$P=2000,\\ r=4,\\ t=5$",
                "explanation": "Identify the values from the question.",
            },
            {
                "step_number": 2,
                "work": "$A=2000\\left(1+\\dfrac{4}{100}\\right)^5=2000(1.04)^5$",
                "explanation": "Substitute into the compound interest formula.",
            },
            {
                "step_number": 3,
                "work": "$(1.04)^5\\approx1.21665\\ldots$",
                "explanation": "Evaluate the multiplier raised to the power of 5.",
            },
            {
                "step_number": 4,
                "work": "$A\\approx\\$2433.31$",
                "explanation": "Multiply by the principal and round to the nearest cent.",
            },
        ],
        "result": "$$A\\approx\\$2433.31$$",
    },
    why_the_method_works=(
        r"Each year's balance is $(1+\tfrac{r}{100})$ times the PREVIOUS year's balance, since "
        "the new balance is the old one plus $r\\%$ of itself. Applying that same multiplier "
        "repeatedly, $t$ times in a row, is exactly what raising it to the power $t$ achieves — "
        "the compound interest formula is simple interest's fixed-amount idea replaced with a "
        "fixed MULTIPLIER, applied over and over."
    ),
    common_mistakes=[
        r"For a reverse percentage, subtracting the percentage from the final value instead of "
        r"dividing by the correct multiplier — e.g. treating a 15% decrease to \$102 as "
        r"\$102+15 instead of $102\div0.85$.",
        "Using the wrong multiplier — e.g. using 1.15 for a 15% DECREASE instead of 0.85, or "
        "vice versa for an increase.",
        r"Applying the simple interest formula (adding a fixed amount) when the question "
        "actually describes compound growth, or the reverse.",
        "Forgetting that the power in the compound interest formula is the number of TIME "
        "PERIODS, not the interest rate.",
    ],
    exam_tips=[
        "For compound interest and repeated percentage change, always identify the correct "
        "multiplier FIRST (e.g. 1.04 for a 4% increase, 0.88 for a 12% decrease) before writing "
        "any formula.",
        "For reverse percentage questions, write the given final value as (original) $\\times$ "
        "(multiplier) $=$ (final value), then divide to isolate the original — this avoids "
        "guessing whether to add or subtract.",
        "Round only at the very final step — keep full calculator precision through every "
        "intermediate calculation.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: use the power ($x^y$ or $\\wedge$) key directly for the compound "
        "interest multiplier raised to the number of years — there's no dedicated finance mode, "
        "so the formula itself is the fastest route."
    ),
    memory_trick=(
        "\"Multiply to grow, divide to reverse\" — compound growth multiplies by the same "
        "factor repeatedly; undoing a percentage change always means dividing by that factor, "
        "never subtracting the percentage."
    ),
    quick_practice={
        "prompt": "After a 15% decrease, a jacket costs \\$102. Find the original price.",
        "answer": "$$\\$120$$",
    },
    challenge_question={
        "prompt": "A car depreciates by 12% each year. If it was bought for \\$18\\,000, find its value after 3 years, to the nearest dollar.",
        "answer": "$$\\$12\\,266$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: 2000*(1.04)**5=2433.3058..., rounds to $2433.31. Quick "
        "practice: 102/0.85=120.0 exactly. Challenge: 18000*(0.88)**3=12266.496, rounds to "
        "$12,266.",
    ],
)
