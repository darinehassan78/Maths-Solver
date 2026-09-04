"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Geometry -> Area,
Volume and Surface Area. Part of the ongoing expansion of the Assessments
& Revision question bank. Every numeric answer below was independently
re-derived with Python's math module before being hardcoded here -- see
tests/test_assessments.py.

Original questions written for this app; not copied from any past paper
or the project's DARINE/IGCSE resource folder (used only to confirm
authentic Edexcel command-word/mark-scheme style).
"""
from app.assessments.schemas import MarkSchemePoint, Question, WorkedSolutionStep

_CURRICULUM = "GCSE / IGCSE"
_EXAM_BOARD = "Edexcel"
_QUALIFICATION = "IGCSE Mathematics A"
_YEAR = "Year 10"
_COURSE = "Higher"
_TOPIC = "Geometry"
_SUBTOPIC = "Area, Volume and Surface Area"

_PREREQS = ["Substituting into a formula", "Rounding to significant figures / decimal places"]


def _q(**kwargs) -> Question:
    return Question(
        curriculum=_CURRICULUM,
        exam_board=_EXAM_BOARD,
        qualification=_QUALIFICATION,
        year_grade=_YEAR,
        course=_COURSE,
        topic=_TOPIC,
        subtopic=_SUBTOPIC,
        curriculum_validated=True,
        year_validated=True,
        math_validated=True,
        exam_style_validated=True,
        **kwargs,
    )


GEOMETRY_AREA_VOLUME_AND_SURFACE_AREA: list[Question] = [
    _q(
        id="gcse-edexcel-y10-geo-vol-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=1, estimated_minutes=1,
        skills=["Area of compound shapes"],
        prerequisites=_PREREQS,
        question=r"Find the area of a rectangle with length $8\text{ cm}$ and width $5\text{ cm}$.",
        answer="40", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Area}=8\times5=40\text{ cm}^2$", explanation="Area of a rectangle = length x width."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="40 cm^2")],
        common_mistakes=["Adding the length and width instead of multiplying (finding half the perimeter instead of the area).", "Forgetting the units cm^2."],
        teacher_notes="Baseline area recall before the more complex shapes later in this set.",
        verification_notes=["8*5 = 40."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Area and circumference of a circle"],
        prerequisites=_PREREQS,
        question=r"Find the area of a circle with radius $7\text{ cm}$, to 3 significant figures.",
        answer="154", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Area}=\pi r^2=\pi\times7^2$", explanation="Area of a circle formula."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Area}=49\pi=154\text{ cm}^2\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into pi*r^2"),
            MarkSchemePoint(code="A1", marks=1, description="154 cm^2 (3sf)"),
        ],
        common_mistakes=["Using the diameter (14) instead of the radius (7) in the formula.", "Confusing area (pi r^2) with circumference (2 pi r)."],
        teacher_notes="First circle question in this set -- pairs with Q3's circumference to reinforce which formula is which.",
        verification_notes=["pi*49 = 153.938 -> 154 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Area and circumference of a circle"],
        prerequisites=_PREREQS,
        question=r"Find the circumference of a circle with radius $5\text{ cm}$, to 3 significant figures.",
        answer="31.4", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$C=2\pi r=2\times\pi\times5$", explanation="Circumference of a circle formula."),
            WorkedSolutionStep(step_number=2, work=r"$C=10\pi=31.4\text{ cm}\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into 2*pi*r"),
            MarkSchemePoint(code="A1", marks=1, description="31.4 cm (3sf)"),
        ],
        common_mistakes=["Using the area formula (pi r^2) instead of circumference (2 pi r).", "Doubling the radius to get the diameter but then forgetting to also multiply by pi."],
        teacher_notes="Deliberately paired with Q2 (same-style circle question, different formula) to reinforce area vs circumference.",
        verification_notes=["2*pi*5 = 31.4159 -> 31.4 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-04",
        difficulty=2, difficulty_label="Standard",
        question_type="multi_step", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Area of compound shapes"],
        prerequisites=_PREREQS,
        question=(
            r"A compound shape is made from a rectangle measuring $10\text{ cm}$ by $6\text{ cm}$, with a right-angled "
            r"triangle of base $6\text{ cm}$ and height $4\text{ cm}$ attached to one side. Find the total area of the shape."
        ),
        answer="72", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Rectangle area}=10\times6=60\text{ cm}^2$", explanation="Area of the rectangular part."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Triangle area}=\tfrac12\times6\times4=12\text{ cm}^2$", explanation="Area of the triangular part."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Total}=60+12=72\text{ cm}^2$", explanation="Add the two parts together."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct rectangle area, 60"),
            MarkSchemePoint(code="M1", marks=1, description="Correct triangle area, 12"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly adds the two parts"),
            MarkSchemePoint(code="A1", marks=1, description="72 cm^2"),
        ],
        common_mistakes=["Forgetting the 1/2 in the triangle area formula.", "Subtracting the triangle area instead of adding it (misreading the shape as having a triangle removed rather than attached)."],
        teacher_notes="First 'split into simpler shapes and add' compound-area question -- the fundamental strategy for every later compound shape.",
        verification_notes=["10*6 + 0.5*6*4 = 60+12 = 72."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-05",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=1, estimated_minutes=1,
        skills=["Volume of a prism"],
        prerequisites=_PREREQS,
        question=r"Find the volume of a cuboid with length $5\text{ cm}$, width $4\text{ cm}$ and height $3\text{ cm}$.",
        answer="60", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V=5\times4\times3=60\text{ cm}^3$", explanation="Volume of a cuboid = length x width x height."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="60 cm^3")],
        common_mistakes=["Using cm^2 instead of cm^3 for the units of a volume.", "Only multiplying two of the three dimensions."],
        teacher_notes="Baseline cuboid volume recall before cylinders and prisms.",
        verification_notes=["5*4*3 = 60."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Volume of a cylinder"],
        prerequisites=_PREREQS,
        question=r"Find the volume of a cylinder with radius $4\text{ cm}$ and height $7\text{ cm}$, to 3 significant figures.",
        answer="352", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V=\pi r^2 h=\pi\times4^2\times7$", explanation="Volume of a cylinder = pi x radius squared x height."),
            WorkedSolutionStep(step_number=2, work=r"$V=112\pi=352\text{ cm}^3\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into pi*r^2*h"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 351.86... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="352 cm^3 (3sf)"),
        ],
        common_mistakes=["Using the diameter instead of the radius.", "Forgetting to square the radius (using pi*r*h instead of pi*r^2*h)."],
        teacher_notes="First 3D volume-with-pi question -- combines the circle-area formula (Q2) with a third dimension.",
        verification_notes=["pi*16*7 = 351.858 -> 352 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="multi_step", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Volume of a prism"],
        prerequisites=_PREREQS,
        question=(
            r"A triangular prism has a cross-section that is a right-angled triangle with base $8\text{ cm}$ and height $5\text{ cm}$. "
            r"The prism is $12\text{ cm}$ long. Find the volume of the prism."
        ),
        answer="240", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Cross-sectional area}=\tfrac12\times8\times5=20\text{ cm}^2$", explanation="Area of the triangular cross-section."),
            WorkedSolutionStep(step_number=2, work=r"$V=\text{cross-sectional area}\times\text{length}=20\times12=240\text{ cm}^3$", explanation="Volume of any prism = cross-sectional area x length."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct cross-sectional (triangle) area, 20"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly uses 'area x length' as the general prism-volume method"),
            MarkSchemePoint(code="A1", marks=1, description="Correct substitution 20x12"),
            MarkSchemePoint(code="A1", marks=1, description="240 cm^3"),
        ],
        common_mistakes=["Forgetting the 1/2 when finding the triangular cross-sectional area.", "Treating the prism as a cuboid and multiplying all three given numbers together directly (8x5x12) without first halving for the triangle."],
        teacher_notes="Generalises 'volume = cross-sectional area x length' beyond the cylinder case -- the same principle underlies every prism, not just cylinders and cuboids.",
        verification_notes=["0.5*8*5*12 = 240."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Surface area of a cuboid"],
        prerequisites=_PREREQS,
        question=r"Find the total surface area of a cuboid with length $4\text{ cm}$, width $3\text{ cm}$ and height $2\text{ cm}$.",
        answer="52", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Three pairs of faces: } 4\times3,\ 4\times2,\ 3\times2", explanation="A cuboid has 3 pairs of identical rectangular faces."),
            WorkedSolutionStep(step_number=2, work=r"$12+8+6=26$", explanation="Add the area of one of each pair."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Total surface area}=2\times26=52\text{ cm}^2$", explanation="Double, since each face has an identical opposite face."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="All three distinct face areas correctly found (12, 8, 6)"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly adds the three distinct areas"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly doubles the sum to account for opposite faces"),
            MarkSchemePoint(code="A1", marks=1, description="52 cm^2"),
        ],
        common_mistakes=["Forgetting to double, and giving 26 as the final answer (only counting one of each pair of faces).", "Missing one of the three distinct face pairs."],
        teacher_notes="First surface-area (rather than volume) question -- 'a cuboid has 3 PAIRS of faces, not 6 different ones' is the key structural insight.",
        verification_notes=["2*(4*3+4*2+3*2) = 2*26 = 52."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Volume of a cone or pyramid"],
        prerequisites=_PREREQS,
        question=r"Find the volume of a cone with radius $4\text{ cm}$ and height $9\text{ cm}$, to 3 significant figures.",
        answer="151", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V=\tfrac13\pi r^2h=\tfrac13\times\pi\times4^2\times9$", explanation="Volume of a cone formula."),
            WorkedSolutionStep(step_number=2, work=r"$V=48\pi=151\text{ cm}^3\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into 1/3 pi r^2 h"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 150.8... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="151 cm^3 (3sf)"),
        ],
        common_mistakes=["Forgetting the 1/3 factor, effectively calculating a cylinder's volume instead.", "Squaring the height instead of the radius."],
        teacher_notes="Requires the cone volume formula to be recalled correctly, including the often-forgotten 1/3.",
        verification_notes=["(1/3)*pi*16*9 = 150.796 -> 151 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Volume of a cylinder", "Volume of a sphere or hemisphere"],
        prerequisites=_PREREQS,
        question=(
            r"A capsule-shaped solid is made from a cylinder of radius $3\text{ cm}$ and height $8\text{ cm}$, "
            r"with a hemisphere of radius $3\text{ cm}$ attached to one end. Find the total volume of the solid, to 3 significant figures."
        ),
        answer="283", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V_{\text{cylinder}}=\pi r^2h=\pi\times3^2\times8=72\pi$", explanation="Volume of the cylindrical part."),
            WorkedSolutionStep(step_number=2, work=r"$V_{\text{hemisphere}}=\tfrac12\times\tfrac43\pi r^3=\tfrac23\pi\times3^3=18\pi$", explanation="Volume of the hemisphere -- half of a full sphere's volume, using the SAME radius as the cylinder."),
            WorkedSolutionStep(step_number=3, work=r"$V_{\text{total}}=72\pi+18\pi=90\pi=283\text{ cm}^3\ (3\text{sf})$", explanation="Add the two parts together."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct cylinder volume, 72*pi"),
            MarkSchemePoint(code="M1", marks=1, description="Correct hemisphere volume, 18*pi (half of the full sphere formula)"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly adds the two parts"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 282.7... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="283 cm^3 (3sf)"),
        ],
        common_mistakes=["Using the full sphere volume formula for the hemisphere instead of halving it.", "Using a different radius for the hemisphere than the cylinder, when the question implies they must match to fit together."],
        teacher_notes="Composite-solid exam-style question -- combining two volume formulas is the standard Higher-tier extension beyond a single named shape.",
        verification_notes=["pi*9*8 + (2/3)*pi*27 = 72pi+18pi = 90pi = 282.743 -> 283 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Volume of a sphere or hemisphere"],
        prerequisites=_PREREQS,
        question=r"A sphere has radius $6\text{ cm}$. (a) Find its volume, to 3 significant figures. (b) Find its surface area, to 3 significant figures.",
        answer="volume=905, surface area=452", answer_type="multiple_valid",
        accepted_equivalents=["905 and 452", "905, 452"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V=\tfrac43\pi r^3=\tfrac43\times\pi\times6^3$", explanation="(a) Volume of a sphere formula."),
            WorkedSolutionStep(step_number=2, work=r"$V=288\pi=905\text{ cm}^3\ (3\text{sf})$", explanation="Evaluate and round."),
            WorkedSolutionStep(step_number=3, work=r"$A=4\pi r^2=4\times\pi\times6^2=144\pi=452\text{ cm}^2\ (3\text{sf})$", explanation="(b) Surface area of a sphere formula, evaluated and rounded."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct substitution into 4/3 pi r^3"),
            MarkSchemePoint(code="A1", marks=1, description="905 cm^3 (3sf)"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct substitution into 4 pi r^2"),
            MarkSchemePoint(code="A1", marks=1, description="452 cm^2 (3sf)"),
            MarkSchemePoint(code="B1", marks=1, description="Correct units used throughout: cm^3 for volume, cm^2 for surface area"),
        ],
        common_mistakes=["Mixing up the two sphere formulas (using 4 pi r^2 for volume or 4/3 pi r^3 for surface area).", "Cubing the radius for the surface area formula, or squaring it for the volume formula."],
        teacher_notes="Both key sphere formulas tested together in one question, deliberately, since confusing them is the single most common Higher-tier sphere error.",
        verification_notes=["(4/3)*pi*216 = 904.779 -> 905 (3sf); 4*pi*36 = 452.389 -> 452 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-vol-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Volume of a cylinder"],
        prerequisites=_PREREQS + ["Rearranging formulae"],
        question=r"A cylindrical water tank has radius $5\text{ cm}$ and a volume of $500\text{ cm}^3$. Find the height of the tank, to 3 significant figures.",
        answer="6.37", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$V=\pi r^2h \Rightarrow h=\dfrac{V}{\pi r^2}$", explanation="Rearrange the cylinder volume formula to make height the subject."),
            WorkedSolutionStep(step_number=2, work=r"$h=\dfrac{500}{\pi\times5^2}=\dfrac{500}{25\pi}$", explanation="Substitute the known volume and radius."),
            WorkedSolutionStep(step_number=3, work=r"$h=6.37\text{ cm}\ (3\text{sf})$", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranges the formula to make h the subject"),
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of V=500 and r=5"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 6.366... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="6.37 cm (3sf)"),
        ],
        common_mistakes=["Substituting into the formula in its original form (solving for V instead of h) and getting stuck.", "Forgetting to square the radius when rearranging, dividing by pi*r instead of pi*r^2."],
        teacher_notes="Mastery-level: a 'reverse' volume problem requiring the formula to be rearranged BEFORE substituting, rather than substituting directly into a formula already solved for the unknown -- a genuinely different skill from every other question in this set.",
        verification_notes=["500/(pi*25) = 6.3662 -> 6.37 (3sf)."],
    ),
]
