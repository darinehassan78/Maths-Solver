"""Forty-first notes topic overall, and the first in the newly-added
Geometry bucket (see curriculum_data.TOPICS — added this session after a
gap-analysis pass over the user's own resource library found circle
theorems, angle facts, and surface-area/volume content had nowhere to file
under the previous 22-bucket taxonomy). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every claimed angle below is independently re-derived from the
underlying circle-geometry facts in tests/test_notes_content.py, not just
asserted.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Circle theorems (as a named, examined set of results) are GCSE/IGCSE
# Higher-tier content specifically — IB and A-Level assume general circle
# geometry as prior knowledge rather than re-teaching this exact theorem
# list, so this page is deliberately narrower in applicable_curricula than
# most others in this batch.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

CIRCLE_THEOREMS = NoteContent(
    topic_title="Circle Theorems",
    topic="Geometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Circle theorems let you find unknown angles using pure logic and a handful of fixed "
        "facts, no measuring or calculation required. They're also a favourite for 'give reasons "
        "for your answer' exam questions, testing whether you truly understand WHY an angle rule "
        "holds, not just that it does."
    ),
    key_ideas=[
        "The angle at the CENTRE of a circle is twice the angle at the CIRCUMFERENCE, when both "
        "are subtended by the same arc.",
        "The angle in a SEMICIRCLE (subtended by the diameter) is always exactly $90°$.",
        "Angles in the SAME segment, subtended by the same arc, are equal to each other.",
        "Opposite angles in a CYCLIC quadrilateral (one with all four vertices on the circle) "
        "sum to $180°$.",
        "A tangent is always perpendicular to the radius at the point of contact, and two "
        "tangents drawn from the same external point are always equal in length.",
    ],
    formulas=[
        r"$$\angle\text{(centre)} = 2\times\angle\text{(circumference)} \text{ (same arc)}$$",
        r"$$\angle\text{(semicircle)} = 90°$$",
        r"$$\angle A + \angle C = 180° \text{ (opposite angles, cyclic quadrilateral)}$$",
    ],
    visual_explanation=(
        "Draw a circle with centre $O$, and mark two points $A$, $B$ on the circumference plus a "
        "third point $C$ also on the circumference, on the major arc. The angle $\\angle AOB$ "
        "(at the centre) and the angle $\\angle ACB$ (at the circumference) both 'look at' the "
        "same arc $AB$ — the centre angle is always exactly double the circumference angle, no "
        "matter where $C$ sits on that major arc."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Points $A$, $B$, $C$ lie on a circle with centre $O$. The angle at the centre "
            "$\\angle AOB=130°$, and $C$ lies on the major arc. Find the angle $\\angle ACB$ at "
            "the circumference."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\angle AOB=130°$",
                "explanation": "This is the angle at the centre, subtended by arc $AB$.",
            },
            {
                "step_number": 2,
                "work": "$\\angle ACB$ is at the circumference, subtended by the SAME arc $AB$",
                "explanation": "$C$ is on the major arc, so $\\angle ACB$ and $\\angle AOB$ both look at the same chord $AB$.",
            },
            {
                "step_number": 3,
                "work": "$\\angle ACB=\\dfrac{1}{2}\\times130°$",
                "explanation": "Apply the centre-circumference theorem: the centre angle is double the circumference angle.",
            },
            {
                "step_number": 4,
                "work": "$\\angle ACB=65°$",
                "explanation": "Evaluate.",
            },
        ],
        "result": "$$\\angle ACB=65°$$",
    },
    why_the_method_works=(
        "Every circle theorem is really a consequence of the isosceles triangles you can draw "
        "using two radii — since all radii are equal length, any triangle formed by two radii "
        "and a chord is isosceles, giving two equal base angles. The centre-circumference "
        "theorem specifically comes from splitting the triangle $OAC$ (isosceles, since $OA=OC$) "
        "and $OBC$ this way and adding the resulting angle relationships together."
    ),
    common_mistakes=[
        "Doubling the circumference angle to find the centre angle when the reverse relationship "
        "was needed, or vice versa.",
        "Forgetting that the 'same arc' condition matters — angles subtended by DIFFERENT arcs "
        "aren't related by these theorems at all.",
        "Assuming a quadrilateral is cyclic (all four vertices on the circle) when the question "
        "hasn't actually stated this.",
        "Not writing a reason (naming the theorem used) when a question explicitly asks for one "
        "— GCSE mark schemes award marks for this separately from the numeric answer.",
    ],
    exam_tips=[
        "Always name the theorem you're using as part of your answer when a question says 'give "
        "reasons' — e.g. 'angle at the centre is twice the angle at the circumference'.",
        "Mark every radius on the diagram with a tick — spotting the isosceles triangles they "
        "create is often the key first step to an otherwise hard-looking angle problem.",
        "Look for a semicircle hiding inside a more complex diagram — a $90°$ angle it reveals "
        "can unlock the rest of the problem via ordinary angle facts.",
    ],
    calculator_guidance=(
        "No calculator method replaces the logical reasoning here — circle theorem questions are "
        "assessed on the geometric argument, not a numeric computation, so there's nothing to "
        "compute beyond simple angle arithmetic once the right theorem is identified."
    ),
    memory_trick=(
        "\"Centre is double, semicircle is square\" — the centre angle is double the "
        "circumference angle, and the angle in a semicircle is a right angle (like a square's "
        "corner)."
    ),
    quick_practice={
        "prompt": "$ABCD$ is a cyclic quadrilateral with $\\angle A=85°$. Find $\\angle C$.",
        "answer": "$$\\angle C=95°$$",
    },
    challenge_question={
        "prompt": (
            "In cyclic quadrilateral $ABCD$, $\\angle A=(3x+10)°$ and $\\angle C=(2x+30)°$. Find "
            "$x$ and the size of $\\angle A$."
        ),
        "answer": "$$x=28, \\quad \\angle A=94°$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-derived: 130/2=65 (centre-circumference theorem, worked example). "
        "Quick practice: 180-85=95 (cyclic quadrilateral opposite angles). Challenge: "
        "(3x+10)+(2x+30)=180 gives 5x+40=180, x=28, and angle A=3*28+10=94 "
        "(see tests/test_notes_content.py).",
    ],
)
