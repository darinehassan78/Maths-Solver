"""The trapezoidal rule (IB AI SL 5.8; the "trapezium rule" in A-Level and
Edexcel IAL P2; trapezoidal sums in AP Calculus). Written directly as a
compact two-page sheet (2026-10-29, user request), following the
"Trapezoidal rule" section of Christos Nikolaidis's [MAI 5.10-5.13] Basic
Integrals - Areas exercises, with our own numbers. Four worked examples (an
even number, so the two-column sheet prints on 2 pages): a function, a table
of data, a given strip width with percentage error, and a speed-time table.
Every estimate is recomputed in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Not in IB AA (numerical integration isn't in its syllabus) or GCSE.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AP_CALCULUS.value,
]

TRAPEZOIDAL_RULE = NoteContent(
    topic_title="The Trapezoidal Rule",
    topic="Integration",
    curriculum=Curriculum.IB_AI_SL.value,
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    compact=True,
    why_it_matters=(
        "The trapezoidal rule estimates an area under a curve when you can't integrate, or only have "
        "a table of measurements."
    ),
    key_ideas=[
        "Split $a\\le x\\le b$ into $n$ strips of equal width $h=\\dfrac{b-a}{n}$. $n$ strips need "
        "$n+1$ values $y_0,\\dots,y_n$.",
        "Each strip is treated as a trapezium. Add them: the end values count once, the middle "
        "values twice.",
        "Curve bending up ($\\cup$, concave up): overestimate. Bending down ($\\cap$): "
        "underestimate. More strips give a better estimate.",
        "IB calls it the trapezoidal rule (in the formula booklet); A-Level and Edexcel call it the "
        "trapezium rule.",
    ],
    formulas=[
        r"$$\int_a^b y\,dx\approx\dfrac{h}{2}\Big[y_0+y_n+2\big(y_1+y_2+\dots+y_{n-1}\big)\Big]$$",
        r"$$h=\dfrac{b-a}{n}$$",
    ],
    visual_explanation=(
        r"Four trapezia of width $0.5$ under $y=4x-x^2$ from $x=0$ to $x=2$. Their tops are straight "
        r"chords just below the curve, so the estimate $5.25$ is a little less than the exact "
        r"area $\tfrac{16}{3}\approx5.33$."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"Use the trapezoidal rule with $n=4$ to estimate $\displaystyle\int_0^2(4x-x^2)\,dx$. "
            "Is it an over- or underestimate?"
        ),
        "steps": [
            {"step_number": 1, "work": r"$h=\dfrac{2-0}{4}=0.5$", "explanation": "Strip width."},
            {
                "step_number": 2,
                "work": (
                    r"$\small\begin{array}{c|ccccc} x & 0 & 0.5 & 1 & 1.5 & 2 \\ \hline "
                    r"4x-x^2 & 0-0 & 2-0.25 & 4-1 & 6-2.25 & 8-4 \\ \hline "
                    r"y & 0 & 1.75 & 3 & 3.75 & 4 \end{array}$"
                ),
                "explanation": "Put each $x$ into $y=4x-x^2$.",
            },
            {"step_number": 3, "work": r"$\dfrac{0.5}{2}\big[0+4+2(1.75+3+3.75)\big]$", "explanation": "Ends once, middles twice."},
            {"step_number": 4, "work": r"$=0.25\times21$", "explanation": "Curve bends down ($\\cap$): underestimate."},
        ],
        "result": r"$$5.25\text{ (underestimate; exact }\tfrac{16}{3}\text{)}$$",
    },
    extra_worked_examples=[
        {
            "prompt": (
                "The depth $y$ m of a river is measured every 1 m across its 6 m width: "
                "3, 4.2, 5.1, 5.6, 5.4, 4.6, 3.2. Estimate the area of the cross-section."
            ),
            "steps": [
                {"step_number": 1, "work": r"$h=1,\ n=6$", "explanation": "7 values, so 6 strips."},
                {
                    "step_number": 2,
                    "work": (
                        r"$\begin{array}{c|ccccccc} x & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline "
                        r"y & 3 & 4.2 & 5.1 & 5.6 & 5.4 & 4.6 & 3.2 \end{array}$"
                    ),
                    "explanation": "$x$ = distance across (m). Each $y$ is read from the data.",
                },
                {"step_number": 3, "work": r"$\dfrac12\big[3+3.2+2(4.2+5.1+5.6+5.4+4.6)\big]$", "explanation": "First and last once."},
                {"step_number": 4, "work": r"$=\dfrac12(6.2+49.8)$", "explanation": "Middles add to 24.9."},
            ],
            "result": r"$$28\text{ m}^2$$",
        },
        {
            "prompt": (
                r"Estimate $\displaystyle\int_1^3\dfrac1x\,dx$ with $h=0.5$. The exact value is $\ln3$. "
                "Find the percentage error."
            ),
            "steps": [
                {"step_number": 1, "work": r"$n=\dfrac{3-1}{0.5}=4$", "explanation": "Number of strips."},
                {
                    "step_number": 2,
                    "work": (
                        r"${\def\arraystretch{1.9}\begin{array}{c|ccccc} x & 1 & 1.5 & 2 & 2.5 & 3 \\ \hline "
                        r"\dfrac1x & \dfrac11 & \dfrac1{1.5} & \dfrac12 & \dfrac1{2.5} & \dfrac13 \\[10pt] \hline "
                        r"y & 1 & \dfrac23 & 0.5 & 0.4 & \dfrac13 \end{array}}$"
                    ),
                    "explanation": r"Put each $x$ into $y=\frac1x$. Keep $\frac23$ and $\frac13$ exact.",
                },
                {"step_number": 3, "work": r"$0.25\Big[1+\tfrac13+2\big(\tfrac23+0.5+0.4\big)\Big]=1.1166\ldots$", "explanation": "Trapezoidal rule."},
                {"step_number": 4, "work": r"$\dfrac{1.1166\ldots-\ln3}{\ln3}\times100\%$", "explanation": "Error over exact."},
            ],
            "result": r"$$1.12;\ \ 1.64\%$$",
        },
        {
            "prompt": (
                "A car's speed $v$ m/s is recorded every 10 s: 0, 8, 14, 18, 20 (from $t=0$ to 40). "
                "Estimate the distance travelled."
            ),
            "steps": [
                {"step_number": 1, "work": r"$\text{distance}=\int_0^{40}v\,dt,\ \ h=10$", "explanation": "Area under a speed-time graph."},
                {
                    "step_number": 2,
                    "work": (
                        r"$\begin{array}{c|ccccc} t & 0 & 10 & 20 & 30 & 40 \\ \hline "
                        r"v & 0 & 8 & 14 & 18 & 20 \end{array}$"
                    ),
                    "explanation": "Here $t$ plays the part of $x$ and $v$ of $y$. Each $v$ is read from the data.",
                },
                {"step_number": 3, "work": r"$\dfrac{10}{2}\big[0+20+2(8+14+18)\big]$", "explanation": "Ends once, middles twice."},
                {"step_number": 4, "work": r"$=5\times100$", "explanation": "$20+80=100$."},
            ],
            "result": r"$$500\text{ m}$$",
        },
    ],
    why_the_method_works=(
        r"A trapezium with parallel sides $y_{i}$ and $y_{i+1}$ and width $h$ has area "
        r"$\tfrac h2(y_i+y_{i+1})$. Adding all $n$ of them, every middle value is a side of two "
        "trapezia, so it appears twice; the two end values appear once."
    ),
    common_mistakes=[
        "Counting the number of $y$-values as $n$. $n$ is the number of STRIPS.",
        "Doubling the end values, or forgetting to double the middle ones.",
        "Using $h$ instead of $\\tfrac h2$ in front of the bracket.",
        "Rounding the $y$-values early. Keep 4+ s.f. (or the GDC list) until the end.",
    ],
    exam_tips=[
        "Write a table of $x$ and $y$ first. It earns marks and avoids missing a value.",
        "Show the formula with your numbers in it before the final answer.",
        "\"Over or under?\" Look at how the curve bends, or compare with the exact value from the GDC.",
        "IB: 3 s.f. unless told otherwise. A percentage error question needs the exact value from the GDC.",
    ],
    calculator_guidance=None,
    memory_trick="\"Ends once, middles twice, then times half the width.\"",
    quick_practice={
        "prompt": r"Estimate $\displaystyle\int_0^3x^2\,dx$ with $n=3$.",
        "answer": r"$$\tfrac12\big[0+9+2(1+4)\big]=9.5$$",
    },
    challenge_question={
        "prompt": (
            r"Estimate $\displaystyle\int_0^2 2^x\,dx$ with $n=4$. The exact value is "
            r"$\dfrac{3}{\ln2}$. Find the percentage error."
        ),
        "answer": (
            r"$$0.25\big[1+4+2(\sqrt2+2+2\sqrt2)\big]=4.37;\ \ \text{error}=0.999\%$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: 0.25(0+4+2(8.5)) = 5.25 < 16/3; river 0.5(6.2+2(24.9)) = 28; "
        "int_1^3 1/x with h=0.5 gives 1.1167, error vs ln3 = 1.64%; speed 5(20+2(40)) = 500. "
        "Quick practice 0.5(9+10) = 9.5; challenge 4.3713 vs 3/ln2 = 4.3281, error 0.999% "
        "(see tests/test_notes_content.py).",
    ],
)
