"""The one hand-verified sample topic for the Maths Notes Creator agent.

This is a STATIC content file, not a live agent call: it's the guaranteed-
correct sample the user approves before any further topics are built. Every
formula, worked-example step, and answer here has been independently
checked with SymPy (see tests/test_notes_content.py) rather than trusted
from a single AI generation pass — matching the "never copy generated
answers blindly, independently check every step" requirement.

Future approved topics should follow the same path this one did: generate
via app/services/notes_service.py (which runs the same deterministic +
independent-AI verification), review, then freeze the reviewed JSON here
(or, once there are enough topics, into the database instead of a Python
file — see the note in app/schemas/notes.py).
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Curricula whose own syllabus explicitly includes completing the square as
# content (not just assumed prior knowledge). Excludes Further Mathematics
# and AP Calculus: both assume it as a prerequisite skill rather than
# listing it as new syllabus content in their own specifications.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.GCSE_IGCSE.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

COMPLETING_THE_SQUARE = NoteContent(
    topic_title="Completing the Square",
    topic="Quadratics",
    curriculum="IB Mathematics AA HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Completing the square is the master key of quadratics: it's how you find a "
        "parabola's vertex without calculus, how the quadratic formula itself is proved, "
        "and how circle equations get rearranged into $(x-a)^2+(y-b)^2=r^2$. Get comfortable "
        "here and three other IB topics get noticeably easier."
    ),
    key_ideas=[
        "Any quadratic $ax^2+bx+c$ can be rewritten as $a(x-h)^2+k$ — same parabola, different outfit.",
        "$(h,k)$ is the vertex, straight away — no differentiation required to find the turning point.",
        "The trick: halve the coefficient of $x$, square it, then add it AND subtract it.",
        "If $a\\neq 1$, factor $a$ out of the $x^2$ and $x$ terms first — halve the coefficient inside the bracket.",
    ],
    formulas=[
        r"$$x^2+bx = \left(x+\dfrac{b}{2}\right)^2-\left(\dfrac{b}{2}\right)^2$$",
        r"$$ax^2+bx+c = a\left(x+\dfrac{b}{2a}\right)^2 + c - \dfrac{b^2}{4a}$$",
        r"$$y=a(x-h)^2+k \implies \text{vertex } (h,\,k)$$",
    ],
    visual_explanation=(
        "Sketch $y=x^2+6x+5$ as an upward parabola. Mark the $y$-intercept at $(0,5)$ and the "
        "roots at $x=-1$ and $x=-5$ (from the factorisation $(x+1)(x+5)$). Draw a dashed vertical "
        "line through $x=-3$ — the axis of symmetry — with the lowest point $(-3,-4)$ labelled "
        "'VERTEX' and a big arrow pointing at it. Shade the left and right halves of the curve in "
        "two different colours to show they're mirror images across that dashed line."
    ),
    graph={
        "a": 1, "b": 6, "c": 5,
        "x_min": -6.5, "x_max": 1.5, "y_min": -5.5, "y_max": 14,
        "vertex": {"x": -3, "y": -4, "label": "VERTEX (-3, -4)"},
        "roots": [
            {"x": -5, "y": 0, "label": "x = -5"},
            {"x": -1, "y": 0, "label": "x = -1"},
        ],
        "y_intercept": {"x": 0, "y": 5, "label": "(0, 5)"},
        "axis_of_symmetry_x": -3,
    },
    worked_example={
        "prompt": "Rewrite $x^2+6x+5$ in vertex form, and state the coordinates of the vertex.",
        "steps": [
            {
                "step_number": 1,
                "work": "$x^2+6x+5$",
                "explanation": "Start in standard form $ax^2+bx+c$: here $a=1$, $b=6$, $c=5$.",
            },
            {
                "step_number": 2,
                "work": "$x^2+6x = (x+3)^2 - 9$",
                "explanation": (
                    "Halve $b=6$ to get $3$, then write $(x+3)^2$. Expanding $(x+3)^2$ actually gives "
                    "$x^2+6x+9$ — nine more than we started with — so we subtract that same $9$ "
                    "straight back off to keep the expression unchanged."
                ),
            },
            {
                "step_number": 3,
                "work": "$x^2+6x+5 = (x+3)^2 - 9 + 5$",
                "explanation": "Substitute the completed-square form back in, keeping the original $+5$.",
            },
            {
                "step_number": 4,
                "work": "$(x+3)^2 - 9 + 5 = (x+3)^2 - 4$",
                "explanation": "Simplify the constants: $-9+5=-4$.",
            },
        ],
        "result": "$$x^2+6x+5=(x+3)^2-4$$\n$$\\text{vertex } = (-3,\\,-4)$$",
    },
    why_the_method_works=(
        "Expanding $(x+p)^2$ always gives $x^2+2px+p^2$, so matching $2p=b$ forces $p=b/2$ — that's "
        "the only value that reproduces your original $bx$ term. Since a real number squared is "
        "never negative, $(x-h)^2\\ge 0$ for every $x$, so $y=a(x-h)^2+k$ hits its minimum (if "
        "$a>0$) or maximum (if $a<0$) exactly when the squared part is zero, i.e. at $x=h$. The "
        "vertex isn't a coincidence — it's forced by the algebra."
    ),
    common_mistakes=[
        "Forgetting to subtract the square you added: writing $x^2+6x+5=(x+3)^2+5$ (missing the "
        "$-9$) is the single most common error on this topic.",
        "Sign-flipping the vertex: from $(x+3)^2-4$ the vertex is $(-3,-4)$, NOT $(3,-4)$ — the "
        "vertex $x$-coordinate is the opposite sign of the number inside the brackets.",
        "When $a\\neq1$: halving the coefficient before factoring $a$ out, instead of after — "
        "this scales the whole correction term wrong.",
    ],
    exam_tips=[
        "IB loves 'show that' questions on this — write every intermediate line, including "
        "$x^2+6x=(x+3)^2-9$ on its own, since method marks are awarded line by line.",
        "If a later part asks for the minimum value of the function, you've already found it in "
        "the last line — no differentiation needed.",
        "Always sanity-check by mentally expanding your vertex form back out and confirming you "
        "land back on the original expression.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: graph $y=x^2+6x+5$ in the Graph app, then use G-Solv → MIN to find "
        "the turning point numerically and confirm it matches $(-3,-4)$. Good for checking your "
        "work — but IB still expects the algebraic method shown for 'show that' questions."
    ),
    memory_trick=(
        "“Halve it, square it, same again” — halve the $x$-coefficient, square that "
        "number, then add AND subtract it. Picture a seesaw: whatever weight you add to one side "
        "you must remove from the other, or the equation stops balancing."
    ),
    quick_practice={
        "prompt": "Rewrite $x^2-8x+7$ in vertex form and state the vertex.",
        "answer": "$$x^2-8x+7=(x-4)^2-9$$\n$$\\text{vertex } = (4,\\,-9)$$",
    },
    challenge_question={
        "prompt": "Rewrite $2x^2-12x+7$ in vertex form (harder: $a\\neq 1$) and state the vertex.",
        "answer": "$$2x^2-12x+7=2(x-3)^2-11$$\n$$\\text{vertex } = (3,\\,-11)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (x+3)**2-4 expands to x**2+6*x+5 (exact match); "
        "f(-3)=-4 confirms the vertex. Quick-practice and challenge answers checked the same way "
        "(see tests/test_notes_content.py).",
    ],
)
