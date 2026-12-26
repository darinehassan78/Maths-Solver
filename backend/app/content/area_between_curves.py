"""Area under and between curves (IB AI SL 5.5, AA SL 5.11, A-Level,
Edexcel IAL P2, AP Calculus). Written directly as a compact two-page sheet
(2026-10-29, user request), following the "Areas" section of Christos
Nikolaidis's [MAI 5.10-5.13] Basic Integrals - Areas exercises, with our own
numbers. Four worked examples (an even number, so the two-column sheet prints
on 2 pages): a curve and the x-axis, a curve crossing the axis, a curve and a
line, and two curves. Every area is recomputed with SymPy in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Every course that teaches definite integrals uses them for areas.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AP_CALCULUS.value,
    Curriculum.AMERICAN.value,
]

AREA_BETWEEN_CURVES = NoteContent(
    topic_title="Area Between Curves",
    topic="Integration",
    curriculum=Curriculum.IB_AI_SL.value,
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    compact=True,
    why_it_matters=(
        "Definite integrals find the exact area of a curved region: under a curve, or trapped between "
        "two curves."
    ),
    key_ideas=[
        r"Curve above the $x$-axis from $a$ to $b$: area $=\int_a^b y\,dx$.",
        "Below the axis the integral is negative, so take its size. If the curve crosses the axis, "
        "split at the root and add the areas.",
        "Between two curves: integrate (top curve $-$ bottom curve) between the $x$-values where "
        "they meet. This works even below the $x$-axis.",
        "IB AI SL names the area between a curve and the $x$-axis; two-curve regions are AA SL/HL, "
        "A-Level and Edexcel content, and good AI practice. On the GDC, use $\\int|f(x)|\\,dx$.",
    ],
    formulas=[
        r"$$A=\int_a^b y\,dx \quad (y\ge0) \qquad A=\int_a^b\big|f(x)\big|\,dx$$",
        r"$$A=\int_a^b\big(f(x)-g(x)\big)\,dx \quad (f\text{ above }g)$$",
    ],
    visual_explanation=(
        r"The shaded region is trapped between $y=6x-x^2$ (top) and $y=x$ (bottom). They meet at "
        r"$x=0$ and $x=5$, so its area is $\int_0^5(5x-x^2)\,dx=\tfrac{125}{6}$."
    ),
    graph=None,
    worked_example={
        "prompt": r"Find the area enclosed by $y=4x-x^2$ and the $x$-axis.",
        "steps": [
            {"step_number": 1, "work": r"$x(4-x)=0 \Rightarrow x=0,\ 4$", "explanation": "Limits: where it meets the axis."},
            {"step_number": 2, "work": r"$\Big[2x^2-\dfrac{x^3}{3}\Big]_0^4$", "explanation": "Curve is above the axis."},
            {"step_number": 3, "work": r"$=32-\dfrac{64}{3}-0$", "explanation": "Top minus bottom."},
        ],
        "result": r"$$\dfrac{32}{3}\approx10.7$$",
    },
    extra_worked_examples=[
        {
            "prompt": r"Find the area between $y=x^2-4$, the $x$-axis, $x=0$ and $x=3$.",
            "steps": [
                {"step_number": 1, "work": r"$x^2-4=0 \Rightarrow x=2$", "explanation": "It crosses the axis at 2: split there."},
                {"step_number": 2, "work": r"$\int_0^2(x^2-4)\,dx=-\dfrac{16}{3}$", "explanation": "Below the axis: area $\\tfrac{16}{3}$."},
                {"step_number": 3, "work": r"$\int_2^3(x^2-4)\,dx=\dfrac{7}{3}$", "explanation": "Above the axis."},
                {"step_number": 4, "work": r"$\dfrac{16}{3}+\dfrac{7}{3}$", "explanation": r"Add the sizes. ($\int_0^3=-3$ is wrong.)"},
            ],
            "result": r"$$\dfrac{23}{3}\approx7.67$$",
        },
        {
            "prompt": r"Find the area enclosed by $y=6x-x^2$ and $y=x$.",
            "steps": [
                {"step_number": 1, "work": r"$6x-x^2=x \Rightarrow x(5-x)=0$", "explanation": "They meet at $x=0$ and $x=5$."},
                {"step_number": 2, "work": r"$\int_0^5\big((6x-x^2)-x\big)\,dx$", "explanation": "Curve is on top (try $x=1$: $5>1$)."},
                {"step_number": 3, "work": r"$\Big[\dfrac{5x^2}{2}-\dfrac{x^3}{3}\Big]_0^5=\dfrac{125}{2}-\dfrac{125}{3}$", "explanation": "Integrate $5x-x^2$."},
            ],
            "result": r"$$\dfrac{125}{6}\approx20.8$$",
        },
        {
            "prompt": r"Find the area enclosed by $y=4-x^2$ and $y=x^2-2x$.",
            "steps": [
                {"step_number": 1, "work": r"$4-x^2=x^2-2x \Rightarrow x^2-x-2=0$", "explanation": "Meet at $x=-1$ and $x=2$."},
                {"step_number": 2, "work": r"$\int_{-1}^{2}(4+2x-2x^2)\,dx$", "explanation": "$4-x^2$ is on top (at $x=0$: $4>0$)."},
                {"step_number": 3, "work": r"$\Big[4x+x^2-\dfrac{2x^3}{3}\Big]_{-1}^{2}=\dfrac{20}{3}-\left(-\dfrac73\right)$", "explanation": "Top minus bottom limit."},
            ],
            "result": r"$$9$$",
        },
    ],
    why_the_method_works=(
        "Cut the region into thin vertical strips of width $dx$ and height (top $-$ bottom). The "
        "integral adds up all the strips. Below the $x$-axis, $y$ is negative, so a plain "
        "$\\int y\\,dx$ counts that part as negative area."
    ),
    common_mistakes=[
        "Integrating straight across a root, so areas above and below the axis cancel.",
        "Bottom curve minus top curve, giving a negative area.",
        "Using limits that aren't the intersection points of the two curves.",
        "Leaving a negative answer: an area is never negative.",
    ],
    exam_tips=[
        "Sketch first (or use the GDC graph) to see which curve is on top and where the curve "
        "crosses the axis.",
        '"Write down an expression": the integral with its limits is enough, e.g. '
        r"$\int_0^4(4x-x^2)\,dx$.",
        r"fx-CG50: find meeting points in GRAPH with G-Solv, ISCT. For the area, use "
        r"$\int dx$ on $|f(x)-g(x)|$ (Abs is in OPTN, NUM).",
        "IB: 3 s.f. unless told otherwise.",
    ],
    calculator_guidance=None,
    memory_trick="\"Top minus bottom, left to right\": top curve minus bottom curve, left limit to right limit.",
    quick_practice={
        "prompt": r"Find the area between $y=x^2$, the $x$-axis, $x=1$ and $x=3$.",
        "answer": r"$$\Big[\dfrac{x^3}{3}\Big]_1^3=9-\dfrac13=\dfrac{26}{3}\approx8.67$$",
    },
    challenge_question={
        "prompt": r"Find the total area enclosed by $y=x^3-3x$ and $y=x$.",
        "answer": (
            r"$$x^3-4x=0 \Rightarrow x=-2,0,2;\ \ 2\int_0^2(4x-x^3)\,dx=2(8-4)=8$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Independently recomputed with SymPy: int_0^4 (4x-x^2) = 32/3; |int_0^2 (x^2-4)| + "
        "int_2^3 (x^2-4) = 16/3 + 7/3 = 23/3; y=6x-x^2 and y=x meet at 0, 5, area 125/6; "
        "y=4-x^2 and y=x^2-2x meet at -1, 2, area 9. Quick practice 26/3; challenge "
        "int_-2^2 |x^3-4x| = 8 (see tests/test_notes_content.py).",
    ],
)
