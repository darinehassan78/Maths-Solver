"""Forty-ninth notes topic overall, and the third in the Trigonometry
bucket (after right_angled_trigonometry.py and sine_cosine_rule.py). Part
of the batch finishing the gap-analysis list (see standard_form.py's
docstring for the general batch/free-tier-quota reasoning) — heavily
resourced in the user's own IB folders. Every value below is
independently recomputed in tests/test_notes_content.py directly from the
amplitude/principal-axis/period relationships.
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
    Curriculum.GCSE_IGCSE.value,
    Curriculum.AMERICAN.value,
]

SINUSOIDAL_FUNCTIONS = NoteContent(
    topic_title="Sinusoidal Functions & Trig Graphs",
    topic="Trigonometry",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Anything that repeats in a smooth wave pattern — tides, Ferris wheel height, "
        "temperature over a year, sound waves — is modelled by a sinusoidal function. Reading "
        "off amplitude, period, and midline from a real-world description is what turns a word "
        "problem into an equation you can actually use."
    ),
    key_ideas=[
        r"A sinusoidal function has the form $y=a\sin(b(x-c))+d$ (or cosine): $a$ = amplitude, "
        "$b$ affects the period, $c$ = horizontal shift, $d$ = the principal axis (midline).",
        r"Amplitude $a=\dfrac{\text{max}-\text{min}}{2}$ — half the vertical distance between "
        "the highest and lowest points.",
        r"Principal axis (midline) $d=\dfrac{\text{max}+\text{min}}{2}$ — the horizontal line "
        "exactly halfway between the max and min.",
        r"Period $=\dfrac{360°}{b}$ (or $\dfrac{2\pi}{b}$ in radians) — $b$ controls how many "
        "full cycles fit into the standard $360°$.",
    ],
    formulas=[
        r"$$y=a\sin(b(x-c))+d$$",
        r"$$a=\dfrac{\text{max}-\text{min}}{2}, \quad d=\dfrac{\text{max}+\text{min}}{2}, \quad "
        r"\text{period}=\dfrac{360°}{b}$$",
    ],
    visual_explanation=(
        "Picture a Ferris wheel seen from the side: as it turns, a rider's height above the "
        "ground rises and falls smoothly between a maximum (top) and minimum (bottom), tracing "
        "out exactly a sine wave over time. The wave's midline sits at the wheel's centre "
        "height, its amplitude is the wheel's radius, and its period is the time for one "
        "complete rotation — every feature of the graph has a direct physical meaning."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "A Ferris wheel's height above ground, $h$ metres, after $t$ minutes is modelled by "
            "$h(t)=15\\sin(30(t-5))+17$. Find the maximum height, the minimum height, and the "
            "period of the model."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$a=15,\\ d=17$",
                "explanation": "Read the amplitude and principal axis directly from the equation's coefficients.",
            },
            {
                "step_number": 2,
                "work": "$\\text{max}=d+a=17+15=32, \\quad \\text{min}=d-a=17-15=2$",
                "explanation": "The maximum is the midline plus the amplitude; the minimum is the midline minus the amplitude.",
            },
            {
                "step_number": 3,
                "work": "$b=30$",
                "explanation": "Read $b$ directly from the equation.",
            },
            {
                "step_number": 4,
                "work": "$\\text{period}=\\dfrac{360°}{30}=12$",
                "explanation": "Apply the period formula.",
            },
        ],
        "result": "$$\\text{max}=32\\text{ m}, \\quad \\text{min}=2\\text{ m}, \\quad \\text{period}=12\\text{ min}$$",
    },
    why_the_method_works=(
        r"Since $\sin$ oscillates between exactly $-1$ and $1$, multiplying by $a$ makes it "
        r"oscillate between $-a$ and $a$, and adding $d$ shifts that whole range up by $d$ — "
        "landing exactly between $d-a$ (minimum) and $d+a$ (maximum). The coefficient $b$ "
        r"controls the period because $\sin$ naturally completes one full cycle every $360°$; "
        r"scaling the input by $b$ means the SAME cycle is completed $b$ times faster, in "
        r"$\tfrac{360°}{b}$ instead."
    ),
    common_mistakes=[
        r"Reading $b$ itself as the period, instead of computing $\dfrac{360°}{b}$.",
        "Mixing up which value is the amplitude and which is the principal axis when working "
        "backwards from a max/min description.",
        r"Forgetting the principal axis shift $d$ entirely, and assuming the graph oscillates "
        "around $y=0$.",
        "Using degree-based reasoning on a model given in radians (or vice versa) without "
        "converting consistently.",
    ],
    exam_tips=[
        "In a real-world context question, always state clearly what each parameter ($a$, $b$, "
        "$c$, $d$) represents in the situation — this is often its own mark.",
        r"To find max/min from an equation, use $d\pm a$ directly — there's no need to "
        "differentiate or solve anything.",
        "When building a model FROM a description, find $a$ and $d$ from the max/min first, "
        "then find $b$ from the period — trying to find all three at once is more error-prone.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: plot the function in the Graph app (checking degree/radian mode "
        "matches the question) to visually confirm the amplitude, midline, and period read off "
        "algebraically."
    ),
    memory_trick=(
        "\"Amplitude and axis from max and min, period from $360$ over $b$\" — the entire model-"
        "building method in one sentence."
    ),
    quick_practice={
        "prompt": "A sinusoidal function has amplitude 4 and principal axis $y=6$. Find its maximum and minimum values.",
        "answer": "$$\\text{max}=10, \\quad \\text{min}=2$$",
    },
    challenge_question={
        "prompt": (
            "A sinusoidal model has maximum value 24, minimum value 8, and completes one cycle "
            "every 40 seconds. Find the values of $a$, $d$, and $b$."
        ),
        "answer": "$$a=8, \\quad d=16, \\quad b=9$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed directly from the amplitude/axis/period relationships: "
        "d+a=17+15=32, d-a=17-15=2, 360/30=12 (worked example). Quick practice: 6+4=10, 6-4=2. "
        "Challenge: (24-8)/2=8, (24+8)/2=16, 360/40=9 (see tests/test_notes_content.py).",
    ],
)
