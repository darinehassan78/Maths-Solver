"""Percentage error (IB Mathematics AI SL 1.6: approximation, upper and
lower bounds, percentage errors, estimation). Written directly as a compact
two-page sheet (2026-10-21, user request), with six worked examples from a
basic calculation to finding the exact value from a given error. Every
number is recomputed with plain arithmetic in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Percentage error is named syllabus content only in IB AI (SL 1.6, so HL
# too); GCSE, A-Level and IB AA don't teach it as its own topic.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
]

PERCENTAGE_ERROR = NoteContent(
    topic_title="Percentage Error",
    topic="Algebra",
    curriculum=Curriculum.IB_AI_SL.value,
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    compact=True,
    why_it_matters=(
        "Percentage error shows how good an estimate or a rounded value is, compared with the "
        "exact value."
    ),
    key_ideas=[
        "Error $=$ the difference between the approximate value $v_A$ and the exact value $v_E$.",
        "Divide the error by the EXACT value, then $\\times100\\%$.",
        "Percentage error is never negative: use the size of the difference (the absolute value).",
    ],
    formulas=[
        r"$$\varepsilon=\left|\dfrac{v_A-v_E}{v_E}\right|\times100\%$$",
        r"$$v_A=\text{approximate value} \qquad v_E=\text{exact value}$$",
    ],
    visual_explanation=(
        "The exact value 4.8 and the approximation 5 are 0.2 apart. As a percentage of the exact "
        "value: $0.2\\div4.8\\times100\\%\\approx4.17\\%$."
    ),
    graph=None,
    worked_example={
        "prompt": "The exact value is 4.8 and an estimate is 5. Find the percentage error.",
        "steps": [
            {"step_number": 1, "work": "$|5-4.8|=0.2$", "explanation": "Find the error."},
            {"step_number": 2, "work": "$\\dfrac{0.2}{4.8}\\times100\\%$", "explanation": "Divide by the exact value."},
            {"step_number": 3, "work": "$=4.1666\\ldots\\%$", "explanation": "Calculate."},
        ],
        "result": "$$4.17\\%\\text{ (3 s.f.)}$$",
    },
    extra_worked_examples=[
        {
            "prompt": "Find the percentage error when $\\pi$ is approximated by 3.14.",
            "steps": [
                {"step_number": 1, "work": "$\\left|\\dfrac{3.14-\\pi}{\\pi}\\right|\\times100\\%$", "explanation": "Exact value is $\\pi$."},
                {"step_number": 2, "work": "$=0.050\\,69\\ldots\\%$", "explanation": "Use the GDC's $\\pi$."},
            ],
            "result": "$$0.0507\\%\\text{ (3 s.f.)}$$",
        },
        {
            "prompt": (
                "A length of 23.68 cm is rounded to the nearest cm. Find the percentage error."
            ),
            "steps": [
                {"step_number": 1, "work": "$v_A=24,\\ v_E=23.68$", "explanation": "The rounded value is $v_A$."},
                {"step_number": 2, "work": "$\\dfrac{0.32}{23.68}\\times100\\%$", "explanation": "Error over exact."},
                {"step_number": 3, "work": "$=1.3513\\ldots\\%$", "explanation": "Calculate."},
            ],
            "result": "$$1.35\\%$$",
        },
        {
            "prompt": "Ana estimates that 1200 people came to a concert. 1350 actually came. Find the percentage error.",
            "steps": [
                {"step_number": 1, "work": "$|1200-1350|=150$", "explanation": "Size of the error."},
                {"step_number": 2, "work": "$\\dfrac{150}{1350}\\times100\\%$", "explanation": "Divide by 1350, the exact value."},
            ],
            "result": "$$11.1\\%$$",
        },
        {
            "prompt": (
                "A circle has radius 6.4 cm. Sam uses $r=6$ cm to find its area. Find the percentage "
                "error in Sam's area."
            ),
            "steps": [
                {"step_number": 1, "work": "$v_E=\\pi(6.4)^2=40.96\\pi$", "explanation": "Exact area."},
                {"step_number": 2, "work": "$v_A=\\pi(6)^2=36\\pi$", "explanation": "Sam's area."},
                {"step_number": 3, "work": "$\\dfrac{4.96\\pi}{40.96\\pi}\\times100\\%=12.109\\ldots\\%$", "explanation": "$\\pi$ cancels."},
            ],
            "result": "$$12.1\\%$$",
        },
        {
            "prompt": (
                "An estimate of 60 has a percentage error of 20%. The exact value is bigger than 60. "
                "Find the exact value."
            ),
            "steps": [
                {"step_number": 1, "work": "$\\dfrac{v_E-60}{v_E}=0.2$", "explanation": "Exact is bigger."},
                {"step_number": 2, "work": "$v_E-60=0.2v_E$", "explanation": "Multiply by $v_E$."},
                {"step_number": 3, "work": "$0.8v_E=60 \\Rightarrow v_E=75$", "explanation": "Solve."},
            ],
            "result": "$$v_E=75$$",
        },
    ],
    why_the_method_works=(
        "Dividing by the exact value compares the error with the true size of the quantity, so "
        "errors in big and small quantities can be compared fairly."
    ),
    common_mistakes=[
        "Dividing by the approximate value instead of the EXACT value.",
        "Forgetting to $\\times100\\%$, e.g. writing 0.0417 instead of 4.17%.",
        "Rounding in the middle of the working. Keep full values on the GDC and round at the end.",
    ],
    exam_tips=[
        "Write the formula with your numbers in it first. This gets method marks.",
        "IB: give your answer to 3 significant figures unless told otherwise.",
        "Decide which value is exact before you start. The rounded or estimated one is $v_A$.",
    ],
    calculator_guidance=None,
    memory_trick=(
        "\"Error over Exact\": both start with E, and the Exact always goes on the bottom."
    ),
    quick_practice={
        "prompt": "The exact value is 250 and the approximation is 240. Find the percentage error.",
        "answer": "$$\\dfrac{10}{250}\\times100\\%=4\\%$$",
    },
    challenge_question={
        "prompt": (
            "A square's side is 5 cm, but it is measured as 5.2 cm. Find the percentage error in "
            "the area calculated from the measurement."
        ),
        "answer": "$$\\dfrac{27.04-25}{25}\\times100\\%=8.16\\%$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 0.2/4.8 = 4.17%; |3.14-pi|/pi = 0.0507%; 0.32/23.68 = 1.35%; "
        "150/1350 = 11.1%; (40.96-36)/40.96 = 12.1%; 0.8v = 60 gives v = 75. Quick practice "
        "10/250 = 4%; challenge (27.04-25)/25 = 8.16% (see tests/test_notes_content.py).",
    ],
)
