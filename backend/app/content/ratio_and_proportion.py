"""Forty-seventh notes topic overall, part of the batch finishing the
gap-analysis list (see standard_form.py's docstring for the general batch/
free-tier-quota reasoning). Every value below is independently
recomputed with plain arithmetic in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

RATIO_AND_PROPORTION = NoteContent(
    topic_title="Ratio & Proportion",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Sharing a bill, scaling a recipe, mixing paint, comparing map distances to real ones — "
        "ratio and proportion are the everyday maths of 'how much of each' and 'how does this "
        "scale up or down', and the same one-part-at-a-time method solves every version of it."
    ),
    key_ideas=[
        "A ratio compares quantities of the same kind; simplify it by dividing every part by "
        "their highest common factor.",
        "To share an amount in a given ratio: find the TOTAL number of parts, divide the amount "
        "by that total to find the value of ONE part, then multiply by each ratio number.",
        "A ratio converts directly into fractions of the whole — a ratio of $2:3$ means "
        "$\\tfrac{2}{5}$ and $\\tfrac{3}{5}$ of the total.",
        "For scaling problems (recipes, maps, similar shapes), find the SCALE FACTOR between a "
        "known and required amount first, then apply that same factor to everything else.",
    ],
    formulas=[
        r"$$\text{value of one part} = \dfrac{\text{total amount}}{\text{total number of parts}}$$",
    ],
    visual_explanation=(
        "Picture a ratio as slices of the same cake: a $2:3:4$ split means cutting the cake into "
        "$2+3+4=9$ equal slices total, then giving 2 slices to the first share, 3 to the second, "
        "and 4 to the third. Finding 'one slice's worth' first (the total divided by 9) is what "
        "makes every other part of the problem just simple multiplication."
    ),
    graph=None,
    worked_example={
        "prompt": "Share \\$360 in the ratio $2:3:4$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$2+3+4=9\\text{ parts}$",
                "explanation": "Add the ratio numbers to find the total number of parts.",
            },
            {
                "step_number": 2,
                "work": "$1\\text{ part}=\\dfrac{360}{9}=40$",
                "explanation": "Divide the total amount by the number of parts.",
            },
            {
                "step_number": 3,
                "work": "$2\\times40=80,\\quad3\\times40=120,\\quad4\\times40=160$",
                "explanation": "Multiply the value of one part by each ratio number.",
            },
            {
                "step_number": 4,
                "work": "$80+120+160=360$",
                "explanation": "Check the three shares add back up to the original total.",
            },
        ],
        "result": "$$\\$80, \\quad \\$120, \\quad \\$160$$",
    },
    why_the_method_works=(
        "A ratio $2:3:4$ literally means the amounts are $2x$, $3x$, and $4x$ for some unknown "
        "'unit' size $x$ — adding them together gives $9x$, which is set equal to the actual "
        "total amount to solve for $x$ (the value of one part). Every individual share is then "
        "just that same $x$ multiplied by its own ratio number, which is exactly the method used "
        "above."
    ),
    common_mistakes=[
        "Dividing the total by the number of QUANTITIES being shared instead of the total "
        "number of PARTS in the ratio.",
        "Forgetting to check that the shares add back up to the original total — an easy way to "
        "catch an arithmetic slip.",
        "For scaling problems, adding or subtracting instead of multiplying by the scale factor.",
        "Simplifying a ratio incorrectly by dividing by a number that isn't a common factor of "
        "every part.",
    ],
    exam_tips=[
        "Always find the value of ONE part first, explicitly — trying to jump straight to the "
        "individual shares is where most ratio errors happen.",
        "For 'how much more/less' questions, find the DIFFERENCE in parts first, then convert "
        "that difference to an actual amount using the same one-part value.",
        "Write ratios in the same order as the quantities are named in the question — reversing "
        "the order is a common and easy-to-avoid mistake.",
    ],
    calculator_guidance=(
        "No calculator method replaces identifying the number of parts correctly — once that's "
        "done, a calculator is only needed for the division and multiplication steps."
    ),
    memory_trick=(
        "\"Find one part first\" — every ratio-sharing question, however it's dressed up, comes "
        "down to this single first step."
    ),
    quick_practice={
        "prompt": "A recipe for 4 people needs 300 g of flour. Find how much flour is needed for 10 people.",
        "answer": "$$750\\text{ g}$$",
    },
    challenge_question={
        "prompt": (
            "The ratio of boys to girls in a class is $3:5$. There are 12 more girls than boys. "
            "Find the total number of students in the class."
        ),
        "answer": "$$48$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 360/9=40, giving shares 80,120,160 which sum back to 360. "
        "Quick practice: scale factor 10/4=2.5, 300*2.5=750. Challenge: 5x-3x=12 gives x=6, so "
        "boys=18, girls=30, total=48 (see tests/test_notes_content.py).",
    ],
)
