"""Fifty-first notes topic overall, part of the batch finishing the
gap-analysis list (see standard_form.py's docstring for the general batch/
free-tier-quota reasoning). Every bound below is independently
recomputed with plain arithmetic in tests/test_notes_content.py.

Rewritten 2026-10-21 as a compact two-page sheet: short explanations and
four worked examples (easy to hard) instead of long paragraphs.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
    # IB AI SL 1.6 (so HL too): upper and lower bounds of rounded numbers
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
]

UPPER_AND_LOWER_BOUNDS = NoteContent(
    topic_title="Upper & Lower Bounds",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    compact=True,
    why_it_matters=(
        "A rounded measurement hides the true value somewhere in a range. Bounds give the "
        "smallest and largest it could be."
    ),
    key_ideas=[
        "To the nearest $u$: the bounds are the value $\\pm\\,\\tfrac{u}{2}$ (half the unit either side).",
        "$\\text{LB}\\le x<\\text{UB}$: the upper bound is never actually reached.",
        "In a calculation, pick the bounds that make the answer as big (or small) as possible. "
        "For the minimum, swap every U and L.",
    ],
    formulas=[
        r"$$\text{bound} = \text{value} \pm \tfrac{1}{2}\times\text{unit}$$",
        r"$$\max(a+b)=a_U+b_U \qquad \max(a-b)=a_U-b_L$$",
        r"$$\max(a\times b)=a_U\times b_U \qquad \max(a\div b)=\dfrac{a_U}{b_L}$$",
        r"$U$ = upper bound, $L$ = lower bound.",
    ],
    visual_explanation=(
        "Every length in the bar rounds to 8.4 cm. 8.35 is included (filled dot); 8.45 is not "
        "(hollow dot), because it would round up to 8.5."
    ),
    graph=None,
    worked_example={
        "prompt": "A length is 8.4 cm, to the nearest 0.1 cm. Find the bounds.",
        "steps": [
            {"step_number": 1, "work": "$0.1\\div 2=0.05$", "explanation": "Half the unit."},
            {"step_number": 2, "work": "$\\text{LB}=8.4-0.05=8.35$", "explanation": "Subtract."},
            {"step_number": 3, "work": "$\\text{UB}=8.4+0.05=8.45$", "explanation": "Add."},
        ],
        "result": "$$8.35\\le l<8.45\\text{ cm}$$",
        "print_keep_together": True,
    },
    extra_worked_examples=[
        {
            "prompt": "A mass is 350 g, to the nearest 10 g. Find the bounds.",
            "steps": [
                {"step_number": 1, "work": "$10\\div 2=5$", "explanation": "Half the unit."},
                {"step_number": 2, "work": "$\\text{LB}=350-5=345$", "explanation": "Subtract."},
                {"step_number": 3, "work": "$\\text{UB}=350+5=355$", "explanation": "Add."},
            ],
            "result": "$$345\\le m<355\\text{ g}$$",
        },
        {
            "prompt": "A number is 2400, to 2 significant figures. Find the bounds.",
            "steps": [
                {"step_number": 1, "work": "$\\text{unit}=100$", "explanation": "2nd s.f. is the hundreds."},
                {"step_number": 2, "work": "$100\\div 2=50$", "explanation": "Half the unit."},
                {"step_number": 3, "work": "$2400\\pm50$", "explanation": "Subtract and add."},
            ],
            "result": "$$2350\\le x<2450$$",
        },
        {
            "prompt": (
                "A square has sides of 6 cm, to the nearest cm. Find the lower bound of its area."
            ),
            "steps": [
                {"step_number": 1, "work": "$\\text{LB of side}=6-0.5=5.5$", "explanation": "Smallest side."},
                {"step_number": 2, "work": "$5.5^2=30.25$", "explanation": "Small times small."},
            ],
            "result": "$$30.25\\text{ cm}^2$$",
        },
        {
            "prompt": (
                "A rope is 9 m long. A 4 m piece is cut off. Both are to the nearest metre. "
                "Find the shortest possible length left."
            ),
            "steps": [
                {"step_number": 1, "work": "$9\\to 8.5,\\ 9.5 \\qquad 4\\to 3.5,\\ 4.5$", "explanation": "Bounds of each."},
                {"step_number": 2, "work": "$\\min(a-b)=a_L-b_U$", "explanation": "Small minus big."},
                {"step_number": 3, "work": "$8.5-4.5=4$", "explanation": "Calculate."},
            ],
            "result": "$$4\\text{ m}$$",
        },
        {
            "prompt": (
                "A car travels 120 km (nearest 5 km) in 2.5 hours (nearest 0.1 h). Find the "
                "maximum average speed."
            ),
            "steps": [
                {"step_number": 1, "work": "$\\max(d\\div t)=d_U\\div t_L$", "explanation": "Big top, small bottom."},
                {"step_number": 2, "work": "$d_U=120+2.5=122.5$", "explanation": "Biggest distance."},
                {"step_number": 3, "work": "$t_L=2.5-0.05=2.45$", "explanation": "Smallest time."},
                {"step_number": 4, "work": "$122.5\\div 2.45=50$", "explanation": "Calculate."},
            ],
            "result": "$$50\\text{ km/h}$$",
        },
    ],
    why_the_method_works=(
        "A value rounds to the displayed number only while it is less than half a unit away from it."
    ),
    common_mistakes=[
        "Using the whole unit instead of half: 8.4 to the nearest 0.1 is NOT 8.3 to 8.5.",
        "Dividing by the upper bound to get a maximum. Divide by the LOWER bound.",
        "Writing $\\le$ at the upper bound. It is always $<$.",
    ],
    exam_tips=[
        "Write the LB and UB of every value before you calculate anything.",
        "Ask: does making this number bigger make my answer bigger or smaller?",
        "Round only your final answer.",
    ],
    calculator_guidance=None,
    memory_trick=(
        "\"Half the gap, either side.\" To make a fraction big: big top, small bottom."
    ),
    quick_practice={
        "prompt": (
            "A rectangle is 12 cm by 5 cm, both to the nearest cm. Find the maximum possible area."
        ),
        "answer": "$$12.5\\times5.5=68.75\\text{ cm}^2$$",
    },
    challenge_question={
        "prompt": (
            "A block has mass 64 g (nearest g) and volume 8 cm³ (nearest cm³). Find the minimum "
            "possible density, to 2 decimal places."
        ),
        "answer": "$$63.5\\div8.5=7.47\\text{ g/cm}^3$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 8.4±0.05 = 8.35, 8.45; 350±5 = 345, 355; 2400±50 = 2350, "
        "2450; square LB area 5.5^2 = 30.25; rope 8.5-4.5 = 4; "
        "speed 122.5/2.45 = 50; quick practice 12.5*5.5 = 68.75; challenge (min density uses LB "
        "mass, UB volume) 63.5/8.5 = 7.47 (see tests/test_notes_content.py).",
    ],
)
