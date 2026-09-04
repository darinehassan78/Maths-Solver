"""Forty-eighth notes topic overall, and the second in the Functions
bucket (after composite_and_inverse_functions.py). Part of the batch
finishing the gap-analysis list (see standard_form.py's docstring for the
general batch/free-tier-quota reasoning). Every transformed coordinate
below is independently recomputed in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.AMERICAN.value,
]

GRAPH_TRANSFORMATIONS = NoteContent(
    topic_title="Graph Transformations",
    topic="Functions",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Once you know one graph's shape, transformations let you sketch dozens of related "
        "graphs instantly — shifted, stretched, or reflected — without plotting a single new "
        "point. It's also how a single known point tracks predictably onto a transformed curve."
    ),
    key_ideas=[
        r"$y=f(x)+a$ shifts the graph UP by $a$ (a vertical translation).",
        r"$y=f(x+a)$ shifts the graph LEFT by $a$ (a horizontal translation) — the sign inside "
        "the brackets works opposite to intuition.",
        r"$y=af(x)$ stretches the graph VERTICALLY by scale factor $a$.",
        r"$y=f(ax)$ stretches the graph HORIZONTALLY by scale factor $\dfrac{1}{a}$.",
        r"$y=-f(x)$ reflects in the $x$-axis; $y=f(-x)$ reflects in the $y$-axis.",
    ],
    formulas=[
        r"$$y=f(x)+a: \text{ up } a \qquad y=f(x+a): \text{ left } a$$",
        r"$$y=af(x): \text{ vertical} \times a \qquad y=f(ax): \text{ horizontal} \times \tfrac1a$$",
    ],
    visual_explanation=(
        "Picture $y=f(x)$ as a fixed curve traced on tracing paper. Adding $a$ outside the "
        "function slides the whole tracing paper straight up; adding $a$ INSIDE slides it "
        "sideways, but in the opposite direction you'd guess — because to get the same output "
        "as before, $x$ now has to be $a$ smaller to compensate. Multiplying outside stretches "
        "the paper vertically like pulling it taller; multiplying inside squeezes it "
        "horizontally, since each $x$-value now needs to be reached 'faster'."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "The graph of $y=f(x)$ has a minimum point at $(3,-2)$. Find the coordinates of the "
            "minimum point on the graph of $y=f(x-2)+5$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$(3,-2)$",
                "explanation": "Start from the given minimum point on the original graph.",
            },
            {
                "step_number": 2,
                "work": "$f(x-2): (3+2,\\ -2)=(5,-2)$",
                "explanation": "$f(x-2)$ shifts the graph RIGHT by 2 (opposite sign to what's inside the brackets), so add 2 to the $x$-coordinate.",
            },
            {
                "step_number": 3,
                "work": "$+5: (5,\\ -2+5)=(5,3)$",
                "explanation": "The $+5$ outside shifts the graph UP by 5, so add 5 to the $y$-coordinate.",
            },
            {
                "step_number": 4,
                "work": "$(5,3)$",
                "explanation": "Combine both transformations to get the new minimum point.",
            },
        ],
        "result": "$$(5,3)$$",
    },
    why_the_method_works=(
        r"A transformation changes WHERE each point of the graph is drawn, but the underlying "
        r"input-output rule of $f$ never changes — tracking one known point through each "
        "transformation, one step at a time, is valid precisely because every other point on "
        "the curve is being moved by that exact same rule simultaneously. Applying the "
        "transformations in the correct order (matching how they're nested in the function "
        "notation) guarantees the tracked point lands in the right place."
    ),
    common_mistakes=[
        r"Shifting $y=f(x+a)$ in the wrong direction — it moves LEFT for a positive $a$, not "
        "right.",
        r"Applying transformations in the wrong order when there's more than one, e.g. shifting "
        "before stretching when the notation requires the opposite order.",
        r"Confusing a vertical stretch $y=af(x)$ with a horizontal one $y=f(ax)$ — one multiplies "
        r"the $y$-coordinate, the other divides the $x$-coordinate by $a$.",
        r"Forgetting that $y=-f(x)$ and $y=f(-x)$ are different reflections (in the $x$-axis and "
        r"$y$-axis respectively).",
    ],
    exam_tips=[
        "Track a single known point (an intercept, turning point, or given coordinate) through "
        "each transformation one at a time, writing out every intermediate step.",
        r"Read the transformation from the OUTSIDE in when a function has several layers, e.g. "
        r"for $2f(x-1)+3$, deal with the $-1$ shift first (it's closest to $x$), then the "
        r"$\times2$ stretch, then the $+3$ shift.",
        "Sketch a rough before-and-after picture even for a purely algebraic question — it "
        "catches direction errors that pure symbol manipulation can miss.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: graph both the original and transformed function in the Graph app "
        "to visually confirm a transformation's direction and size — a fast way to check an "
        "answer, though exams still expect the algebraic point-tracking method shown."
    ),
    memory_trick=(
        "\"Inside is backwards, outside is normal\" — a change INSIDE the brackets (with $x$) "
        "moves opposite to what you'd expect; a change OUTSIDE behaves exactly as it looks."
    ),
    quick_practice={
        "prompt": "The graph of $y=f(x)$ passes through $(4,7)$. Find the corresponding point on $y=2f(x)$.",
        "answer": "$$(4,14)$$",
    },
    challenge_question={
        "prompt": "The graph of $y=f(x)$ has a maximum point at $(-1,6)$. Find the maximum point on $y=-f(x+3)$.",
        "answer": "$$(-4,-6)$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: (3,-2) under f(x-2)+5 gives (3+2,-2+5)=(5,3). Quick practice: "
        "(4,7) under 2f(x) gives (4,2*7)=(4,14). Challenge: (-1,6) under f(x+3) gives "
        "(-1-3,6)=(-4,6), then under -f(...) gives (-4,-6) (see tests/test_notes_content.py).",
    ],
)
