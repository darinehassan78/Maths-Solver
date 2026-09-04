"""Forty-second notes topic overall, and the second in the Geometry
bucket (after circle_theorems.py). This topic covers the single largest
resource cluster found in the user's own library during the gap-analysis
pass this session (15+ files on cylinders/cones/spheres/prisms/pyramids/
frustums). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every numeric answer below was computed with Python, not by
hand, and independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

SURFACE_AREA_AND_VOLUME = NoteContent(
    topic_title="Surface Area & Volume of 3D Shapes",
    topic="Geometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Every container, building, and manufactured object is a 3D shape whose capacity and "
        "material cost depend directly on volume and surface area — these formulas turn a "
        "measurement of size into the two numbers that actually matter practically."
    ),
    key_ideas=[
        r"Volume of a prism = cross-sectional area $\times$ length; a cylinder is just a prism "
        "with a circular cross-section, so $V=\\pi r^2h$.",
        r"Volume of a cone $=\tfrac13\pi r^2h$; volume of a sphere $=\tfrac43\pi r^3$; volume of "
        "a pyramid $=\\tfrac13\\times\\text{base area}\\times\\text{height}$ — each is exactly "
        "$\\tfrac13$ (or $\\tfrac43$ for the sphere) of the 'straightforward' prism/cylinder "
        "version.",
        r"Curved surface area: cylinder $=2\pi rh$, cone $=\pi rl$ (using the SLANT height $l$, "
        r"not the vertical height), sphere $=4\pi r^2$ — add flat circular ends separately for a "
        "total surface area.",
        "A frustum is a cone with its tip sliced off — find its volume or surface area by "
        "working out the COMPLETE cone and the small REMOVED cone separately, then subtracting.",
    ],
    formulas=[
        r"$$V_{\text{cylinder}}=\pi r^2h, \quad V_{\text{cone}}=\tfrac13\pi r^2h, \quad "
        r"V_{\text{sphere}}=\tfrac43\pi r^3$$",
        r"$$\text{CSA}_{\text{cylinder}}=2\pi rh, \quad \text{CSA}_{\text{cone}}=\pi rl, \quad "
        r"\text{SA}_{\text{sphere}}=4\pi r^2$$",
    ],
    visual_explanation=(
        "Imagine unrolling a cylinder's curved surface flat: it becomes a rectangle with one "
        "side equal to the cylinder's height and the other equal to the circle's circumference "
        "$2\\pi r$ — multiplying those two side lengths together is exactly the curved surface "
        "area formula. A cone's curved surface unrolls into a sector of a larger circle with "
        "radius $l$ (the slant height), which is why the cone's curved surface area formula uses "
        "$l$ rather than the vertical height $h$."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the volume of a cone with radius 6 cm and height 10 cm, to 3 significant figures.",
        "steps": [
            {
                "step_number": 1,
                "work": "$r=6,\\ h=10$",
                "explanation": "Identify the given values.",
            },
            {
                "step_number": 2,
                "work": "$V=\\tfrac13\\pi r^2h=\\tfrac13\\pi(6)^2(10)$",
                "explanation": "Substitute into the cone volume formula.",
            },
            {
                "step_number": 3,
                "work": "$V=\\tfrac13\\pi(36)(10)=120\\pi$",
                "explanation": "Simplify inside the formula before multiplying by $\\pi$.",
            },
            {
                "step_number": 4,
                "work": "$V\\approx376.991\\ldots\\approx377\\text{ cm}^3$",
                "explanation": "Evaluate numerically and round to 3 significant figures.",
            },
        ],
        "result": "$$V\\approx377\\text{ cm}^3\\text{ (3 s.f.)}$$",
    },
    why_the_method_works=(
        r"The $\tfrac13$ factor in the cone and pyramid volume formulas isn't arbitrary — it "
        "comes from a genuine calculus/geometric result: a cone (or pyramid) fits exactly three "
        "times inside a cylinder (or prism) with the same base and height, a fact that can be "
        "shown rigorously with integration, or demonstrated physically by pouring sand between "
        "matching cone and cylinder containers."
    ),
    common_mistakes=[
        r"Using the vertical height $h$ instead of the slant height $l$ in the cone's curved "
        "surface area formula.",
        r"Forgetting the $\tfrac13$ (or $\tfrac43$ for a sphere) factor and using the "
        "prism/cylinder-style formula directly for a cone, pyramid, or sphere.",
        "For a frustum, forgetting to subtract the small removed cone and instead using the "
        "large cone's volume/surface area directly.",
        "Forgetting to add the flat circular end(s) when a question asks for TOTAL surface area "
        "rather than just the curved part.",
    ],
    exam_tips=[
        "Write down which formula you're using before substituting — with so many similar "
        "formulas in this topic, this single habit catches most mix-ups immediately.",
        "For a frustum, always compute the full (uncut) cone first, then the small removed cone, "
        "clearly labelling each — trying to shortcut this step is the most common source of "
        "errors.",
        "Leave $\\pi$ in your answer (exact form) unless the question specifically asks for a "
        "decimal or a given number of significant figures.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: use the $\\pi$ button directly rather than a decimal approximation "
        "to keep full precision until the final rounding step, and store intermediate results "
        "(like a large cone's volume in a frustum question) using the calculator's memory to "
        "avoid re-typing long decimals."
    ),
    memory_trick=(
        "\"Cone and pyramid: a third of the box. Sphere: four-thirds of $\\pi r^3$.\" — say the "
        "fractions out loud alongside the shape name until they're automatic."
    ),
    quick_practice={
        "prompt": "Find the total surface area of a cylinder with radius 4 cm and height 9 cm, to 3 significant figures.",
        "answer": "$$\\text{SA}\\approx327\\text{ cm}^2\\text{ (3 s.f.)}$$",
    },
    challenge_question={
        "prompt": (
            "A frustum is formed by removing a small cone (radius 3 cm, height 4 cm) from the "
            "top of a larger, similar cone (radius 9 cm, height 12 cm). Find the volume of the "
            "frustum, to 3 significant figures."
        ),
        "answer": "$$V\\approx980\\text{ cm}^3\\text{ (3 s.f.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: (1/3)*pi*6**2*10=376.991..., rounds to 377. Quick "
        "practice: 2*pi*4*(4+9)=326.7256..., rounds to 327. Challenge: full cone "
        "(1/3)*pi*9**2*12=324*pi, small cone (1/3)*pi*3**2*4=12*pi, difference=312*pi=980.177..., "
        "rounds to 980.",
    ],
)
