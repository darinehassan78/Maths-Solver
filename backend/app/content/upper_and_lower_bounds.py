"""Fifty-first notes topic overall, part of the batch finishing the
gap-analysis list (see standard_form.py's docstring for the general batch/
free-tier-quota reasoning). Every bound below is independently
recomputed with plain arithmetic in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

UPPER_AND_LOWER_BOUNDS = NoteContent(
    topic_title="Upper & Lower Bounds",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Every measurement is rounded to some precision, which means the TRUE value is never "
        "known exactly — bounds work out the full range that rounded figure could genuinely "
        "represent, essential whenever a calculation's accuracy actually matters."
    ),
    key_ideas=[
        "A rounded measurement could be anywhere within half a unit of the rounding precision on "
        "either side.",
        "Upper bound $=$ rounded value $+$ half the precision; lower bound $=$ rounded value "
        "$-$ half the precision.",
        "Lower bound $\\le$ true value $<$ upper bound — the upper bound itself is never quite "
        "reached, since reaching it would have rounded up to the next value instead.",
        "For a calculation combining bounded measurements, use whichever combination of bounds "
        "makes the RESULT as extreme as possible — the right pairing depends on the operation "
        "(addition, subtraction, multiplication, or division).",
    ],
    formulas=[
        r"$$\text{bound} = \text{rounded value} \pm \dfrac{1}{2}\times\text{precision}$$",
    ],
    visual_explanation=(
        "Picture a number line with the rounded value marked in the middle, and a shaded region "
        "extending half the rounding precision on each side — anywhere inside that shaded "
        "region would round to the same displayed value. The lower bound is the shaded region's "
        "left edge (included); the upper bound is its right edge (NOT included, since anything "
        "there would round up to the next value instead)."
    ),
    graph=None,
    worked_example={
        "prompt": "A length is measured as 8.4 cm, to the nearest 0.1 cm. Find the upper and lower bounds.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\text{precision}=0.1\\text{ cm}$",
                "explanation": "Identify the rounding precision from 'to the nearest 0.1 cm'.",
            },
            {
                "step_number": 2,
                "work": "$\\text{half precision}=0.05\\text{ cm}$",
                "explanation": "Halve the precision — this is how far the true value could sit on either side.",
            },
            {
                "step_number": 3,
                "work": "$\\text{lower bound}=8.4-0.05=8.35$",
                "explanation": "Subtract half the precision from the rounded value.",
            },
            {
                "step_number": 4,
                "work": "$\\text{upper bound}=8.4+0.05=8.45$",
                "explanation": "Add half the precision to the rounded value.",
            },
        ],
        "result": "$$8.35\\text{ cm}\\le\\text{true length}<8.45\\text{ cm}$$",
    },
    why_the_method_works=(
        "Rounding to a given precision means picking whichever 'allowed' value is closest to "
        "the true measurement — so the true value can drift away from the displayed rounded "
        "value by up to (but not including) half the rounding gap before it would round to a "
        "different displayed value instead. That's exactly the boundary the upper and lower "
        "bound formulas mark out."
    ),
    common_mistakes=[
        "Using the full rounding precision instead of HALF of it when finding a bound.",
        r"For a product or quotient of two bounded measurements, mixing up which combination "
        "(max/max, max/min, etc.) actually gives the maximum or minimum possible result.",
        "Including the upper bound as a value the true measurement could actually equal, rather "
        "than treating it as a limit that's approached but never reached.",
        "Forgetting to identify the correct rounding precision from context, e.g. reading "
        "'nearest 10' as precision 1 instead of 10.",
    ],
    exam_tips=[
        "Always state the rounding precision explicitly as your first line of working — it's "
        "easy to misread from the question's wording otherwise.",
        "For a maximum-result calculation, think about which individual bound (upper or lower) "
        "pushes the final answer higher for EACH measurement involved, one at a time.",
        "Round a final bounds-based answer sensibly for the context, but keep the bounds "
        "themselves exact through the working.",
    ],
    calculator_guidance=(
        "No calculator method replaces correctly identifying each measurement's bounds first — "
        "a calculator is only useful for the arithmetic once the right bounds have been chosen."
    ),
    memory_trick=(
        "\"Half the gap, either side\" — every bounds question is finding half the rounding "
        "precision and adding or subtracting it from the given value."
    ),
    quick_practice={
        "prompt": (
            "A rectangle has length 12 cm and width 5 cm, both measured to the nearest cm. Find "
            "the maximum possible area."
        ),
        "answer": "$$68.75\\text{ cm}^2$$",
    },
    challenge_question={
        "prompt": (
            "A car travels 250 km (to the nearest 10 km) in 4.5 hours (to the nearest 0.5 "
            "hours). Find the maximum possible average speed, to 1 decimal place."
        ),
        "answer": "$$60.0\\text{ km/h}$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 8.4-0.05=8.35, 8.4+0.05=8.45. Quick practice: max area uses "
        "upper bounds for both dimensions, 12.5*5.5=68.75. Challenge: max speed uses upper bound "
        "for distance (255) and LOWER bound for time (4.25), 255/4.25=60.0 "
        "(see tests/test_notes_content.py).",
    ],
)
