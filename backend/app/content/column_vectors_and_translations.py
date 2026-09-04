"""Fifty-third notes topic overall, and the second in the Vectors bucket
(after vector_basics.py). Deliberately distinct focus: this page covers
the GCSE-style skill of translating a SHAPE by a column vector, not
magnitude/position vectors (already covered in vector_basics.py). Part of
the batch finishing the gap-analysis list (see standard_form.py's
docstring for the general batch/free-tier-quota reasoning). Every
transformed coordinate below is independently recomputed in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

COLUMN_VECTORS_AND_TRANSLATIONS = NoteContent(
    topic_title="Column Vectors & Translations",
    topic="Vectors",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A translation is the simplest of the four standard geometric transformations — sliding "
        "a shape without turning, flipping, or resizing it — and a column vector is exactly the "
        "compact instruction for describing that slide precisely."
    ),
    key_ideas=[
        r"A translation moves EVERY point of a shape by the same column vector "
        r"$\binom{x}{y}$: $x$ is how far right (negative means left), $y$ is how far up "
        "(negative means down).",
        "To translate a single point, add the vector's components directly to that point's "
        "coordinates.",
        "The SAME vector describes the move for every point on the shape — that's exactly what "
        "makes it a translation, and why the shape's size, angles, and orientation never change.",
        "Combining two translations one after another is identical to a single translation by "
        "the SUM of the two vectors.",
    ],
    formulas=[
        r"$$(x,y) \to (x+a,\ y+b) \quad \text{under translation by } \binom{a}{b}$$",
    ],
    visual_explanation=(
        "Picture a shape drawn on tracing paper, then sliding that whole sheet sideways and up "
        "or down without rotating or flipping it at all — every point on the shape moves the "
        "exact same distance in the exact same direction, which is precisely what a single "
        "column vector captures in two numbers."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Triangle $ABC$ has vertices $A(1,2)$, $B(4,2)$, $C(1,6)$. Find the coordinates of "
            "the image after a translation by $\\binom{3}{-2}$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$A'=(1+3,\\ 2-2)=(4,0)$",
                "explanation": "Add the vector's components (3, -2) to point A's coordinates.",
            },
            {
                "step_number": 2,
                "work": "$B'=(4+3,\\ 2-2)=(7,0)$",
                "explanation": "Repeat for point B, using the SAME vector.",
            },
            {
                "step_number": 3,
                "work": "$C'=(1+3,\\ 6-2)=(4,4)$",
                "explanation": "Repeat for point C.",
            },
            {
                "step_number": 4,
                "work": "$A'(4,0),\\ B'(7,0),\\ C'(4,4)$",
                "explanation": "Collect all three translated vertices.",
            },
        ],
        "result": "$$A'(4,0), \\quad B'(7,0), \\quad C'(4,4)$$",
    },
    why_the_method_works=(
        "Adding the same vector to every point's coordinates preserves every distance and angle "
        "between points exactly, since the DIFFERENCE between any two translated points equals "
        "the difference between the two original points (the added vector cancels out in the "
        "subtraction) — this is exactly why a translation never changes a shape's size or shape, "
        "only its position."
    ),
    common_mistakes=[
        "Adding the vector's components to only some vertices, or using a different vector for "
        "different points.",
        "Reading a column vector's top and bottom entries backwards, e.g. using the $y$-component "
        "for horizontal movement.",
        "Sign errors with negative components — subtracting when the vector's entry is negative "
        "still means ADDING a negative number, not switching to subtraction.",
        "Confusing a translation with a different transformation (rotation, reflection, or "
        "enlargement), which use entirely different rules.",
    ],
    exam_tips=[
        "Translate one vertex at a time, writing out the addition explicitly for each — this "
        "avoids losing track partway through a multi-point shape.",
        "For 'describe the translation' questions (working backwards from two shapes), pick any "
        "one matching pair of vertices and subtract original from image to find the vector.",
        "State a translation vector as a single column vector, not as two separate 'right "
        "then up' sentences — that's the notation exam mark schemes expect.",
    ],
    calculator_guidance=(
        "No calculator method replaces adding coordinates directly — this is straightforward "
        "arithmetic, so accuracy comes from careful, methodical working rather than any tool."
    ),
    memory_trick=(
        "\"Same vector, every point\" — the entire definition of a translation in four words."
    ),
    quick_practice={
        "prompt": (
            "Point $P(-3,5)$ is translated by $\\binom{-2}{4}$ and then by $\\binom{5}{-1}$. "
            "Find the final coordinates of $P$."
        ),
        "answer": "$$(0,8)$$",
    },
    challenge_question={
        "prompt": (
            "A shape is translated by $\\binom{a}{b}$ so that the point $(2,-3)$ maps to "
            "$(-1,4)$. Find $a$ and $b$, and hence find the image of the point $(5,1)$ under the "
            "same translation."
        ),
        "answer": "$$a=-3, \\quad b=7, \\quad \\text{image of } (5,1) = (2,8)$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: A(1,2)->(4,0), B(4,2)->(7,0), C(1,6)->(4,4) under (3,-2). "
        "Quick practice: combined vector (-2+5,4-1)=(3,3), so (-3,5)->(-3+3,5+3)=(0,8). "
        "Challenge: a=-1-2=-3, b=4-(-3)=7, and (5,1)->(5-3,1+7)=(2,8) "
        "(see tests/test_notes_content.py).",
    ],
)
