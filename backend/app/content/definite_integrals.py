"""The definite integral (IB AI SL 5.5, AA SL 5.5, A-Level, Edexcel IAL P2,
AP Calculus). Written directly as a compact two-page sheet (2026-10-29, user
request), following the "Definite integrals" and "Properties of definite
integrals" sections of Christos Nikolaidis's [MAI 5.10-5.13] Basic Integrals -
Areas exercises, with our own numbers. Four worked examples run from a plain
polynomial to an unknown limit and the properties (an even number, so the
two-column sheet prints on 2 pages); the negative-limit case is the quick
practice and a GDC-only integral is in the exam tips. Every
answer is recomputed with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Every course that teaches integration teaches definite integrals; GCSE
# doesn't teach integration at all.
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

DEFINITE_INTEGRALS = NoteContent(
    topic_title="The Definite Integral",
    topic="Integration",
    curriculum=Curriculum.IB_AI_SL.value,
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    compact=True,
    why_it_matters=(
        "A definite integral gives a number: the area under a curve, a distance from a speed, or a "
        "total from a rate."
    ),
    key_ideas=[
        r"$\int_a^b f(x)\,dx$ has a lower limit $a$ and an upper limit $b$. The answer is a NUMBER, "
        "not a function.",
        "Integrate, write the result in square brackets, then work out top minus bottom. No $+C$: "
        "it would cancel.",
        r"If $f(x)\ge0$ between $a$ and $b$, the integral is the area under the curve. Where the "
        "curve is below the $x$-axis, the integral is negative.",
        "IB AI SL/HL: the GDC may be used for definite integrals. Work by hand when a question says "
        "\"analytically\" or \"show that\". The properties below are mainly AI HL, AA SL/HL, A-Level "
        "and Edexcel.",
    ],
    formulas=[
        r"$$\int_a^b f(x)\,dx=\Big[F(x)\Big]_a^b=F(b)-F(a)$$",
        r"$$\int_b^a f(x)\,dx=-\int_a^b f(x)\,dx \qquad \int_a^b f\,dx+\int_b^c f\,dx=\int_a^c f\,dx$$",
        r"$$\int_a^b kf(x)\,dx=k\int_a^b f(x)\,dx \qquad \int_a^b k\,dx=k(b-a)$$",
    ],
    visual_explanation=(
        r"The shaded region lies under $y=3x^2-2x+1$ from $x=1$ to $x=3$. Its area is "
        r"$\int_1^3(3x^2-2x+1)\,dx=20$."
    ),
    graph=None,
    worked_example={
        "prompt": r"Find $\displaystyle\int_1^3(3x^2-2x+1)\,dx$.",
        "steps": [
            {"step_number": 1, "work": r"$\Big[x^3-x^2+x\Big]_1^3$", "explanation": "Integrate. No $+C$."},
            {"step_number": 2, "work": r"$(27-9+3)-(1-1+1)$", "explanation": "Top limit minus bottom limit."},
            {"step_number": 3, "work": r"$=21-1$", "explanation": "Work out each bracket."},
        ],
        "result": r"$$20$$",
    },
    extra_worked_examples=[
        {
            "prompt": r"Find $\displaystyle\int_1^2\left(6x^2+\dfrac{4}{x^3}\right)dx$.",
            "steps": [
                {"step_number": 1, "work": r"$\int_1^2(6x^2+4x^{-3})\,dx$", "explanation": "Write as powers of $x$ first."},
                {"step_number": 2, "work": r"$\Big[2x^3-2x^{-2}\Big]_1^2$", "explanation": r"$\dfrac{4x^{-2}}{-2}=-2x^{-2}$."},
                {"step_number": 3, "work": r"$\left(16-\tfrac12\right)-(2-2)$", "explanation": "Top minus bottom."},
            ],
            "result": r"$$15.5$$",
        },
        {
            "prompt": r"Given $k>1$ and $\displaystyle\int_1^k\left(1+\dfrac{2}{x^2}\right)dx=2$, find $k$.",
            "steps": [
                {"step_number": 1, "work": r"$\Big[x-2x^{-1}\Big]_1^k=\left(k-\dfrac2k\right)-(1-2)$", "explanation": "Integrate, then use the limits $k$ and 1."},
                {"step_number": 2, "work": r"$k-\dfrac2k+1=2 \Rightarrow k^2-k-2=0$", "explanation": "Set equal to 2, multiply by $k$."},
                {"step_number": 3, "work": r"$(k-2)(k+1)=0$", "explanation": "$k>1$, so reject $k=-1$."},
            ],
            "result": r"$$k=2$$",
        },
        {
            "prompt": (
                r"$\int_2^6 f(x)\,dx=9$ and $\int_2^6 g(x)\,dx=4$. Find (a) $\int_6^2 f(x)\,dx$ "
                r"(b) $\int_2^6\big(2f(x)-3g(x)+1\big)\,dx$."
            ),
            "steps": [
                {"step_number": 1, "work": r"(a) $\int_6^2 f(x)\,dx=-9$", "explanation": "Swapping the limits changes the sign."},
                {"step_number": 2, "work": r"(b) $2(9)-3(4)+\int_2^6 1\,dx$", "explanation": "Split it up; constants come out."},
                {"step_number": 3, "work": r"$=18-12+(6-2)$", "explanation": r"$\int_a^b 1\,dx=b-a$."},
            ],
            "result": r"$$\text{(a) }-9 \qquad \text{(b) }10$$",
        },
    ],
    why_the_method_works=(
        r"If $F'(x)=f(x)$, then $F(b)-F(a)$ adds up every small change in $F$ from $a$ to $b$, and that "
        "total is the area under $f$ (the Fundamental Theorem of Calculus). A $+C$ would appear in both "
        "$F(b)$ and $F(a)$ and cancel."
    ),
    common_mistakes=[
        "Bottom minus top. It is always $F(\\text{top})-F(\\text{bottom})$.",
        "No brackets with a negative limit: $(-3)^2=9$, but $-3^2=-9$.",
        r"Integrating $4/x^3$ without rewriting it as $4x^{-3}$ first.",
        "Rounding $F(b)$ and $F(a)$ before subtracting.",
    ],
    exam_tips=[
        r"Always write the bracket line $\big[F(x)\big]_a^b$: it earns a method mark.",
        r"fx-CG50: RUN-MAT, OPTN, F4 (CALC), F4 ($\int dx$). Type $f(x)$, lower limit, upper limit, EXE. "
        r"Use it when there is no rule to integrate by hand, e.g. $\int_1^3\ln x\,dx=1.30$ (3 s.f.).",
        "Unknown limit $k$: solve, then check which root fits (e.g. $k>1$).",
        "IB: 3 s.f. unless told otherwise; exact if it is a whole number or a fraction.",
    ],
    calculator_guidance=None,
    memory_trick="\"Top minus bottom, brackets round everything.\" No $+C$.",
    quick_practice={
        "prompt": r"Find $\displaystyle\int_{-3}^{1}(2x+5)\,dx$.",
        "answer": r"$$\Big[x^2+5x\Big]_{-3}^{1}=6-\big((-3)^2+5(-3)\big)=6-(-6)=12$$",
    },
    challenge_question={
        "prompt": (
            r"$\int_1^4 2f(x)\,dx=10$. Find (a) $\int_4^1 f(x)\,dx$ (b) "
            r"$\int_1^2\big(x+f(x)\big)\,dx+\int_2^4\big(x+f(x)\big)\,dx$."
        ),
        "answer": r"$$\text{(a) }-5 \qquad \text{(b) }\int_1^4 x\,dx+5=7.5+5=12.5$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed with SymPy: int_1^3 (3x^2-2x+1) = 20; int_1^2 (6x^2+4x^-3) = 31/2; "
        "int_1^k (1+2/x^2) = 2 gives k = 2 (k > 1); 2(9)-3(4)+4 = 10; "
        "int_1^3 ln x = 3ln3-2 = 1.2958. Quick practice int_-3^1 (2x+5) = 12; challenge "
        "int_1^4 f = 5 so -5, and int_1^4 x + 5 = 12.5 (see tests/test_notes_content.py).",
    ],
)
