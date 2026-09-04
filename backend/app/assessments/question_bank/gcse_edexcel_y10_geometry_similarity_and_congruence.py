"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Geometry ->
Similarity and Congruence. Part of the ongoing expansion of the
Assessments & Revision question bank. Every answer below was
independently re-derived with SymPy before being hardcoded here -- see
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
_SUBTOPIC = "Similarity and Congruence"

_PREREQS = ["Solving linear equations", "Area, Volume and Surface Area basics"]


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


GEOMETRY_SIMILARITY_AND_CONGRUENCE: list[Question] = [
    _q(
        id="gcse-edexcel-y10-geo-sim-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=1, estimated_minutes=1,
        skills=["Finding a linear scale factor"],
        prerequisites=_PREREQS,
        question=r"Triangle $A$ has sides $3\text{ cm}, 4\text{ cm}, 5\text{ cm}$. Triangle $B$ is similar to triangle $A$, and the side corresponding to $3\text{ cm}$ is $6\text{ cm}$. Find the linear scale factor from $A$ to $B$.",
        answer="2", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Scale factor}=\dfrac{6}{3}", explanation="Divide the new (corresponding) length by the original length."),
            WorkedSolutionStep(step_number=2, work=r"=2", explanation="Evaluate."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="2")],
        common_mistakes=["Dividing the wrong way round (3/6 instead of 6/3), giving a fraction less than 1 for an enlargement.", "Subtracting instead of dividing (6-3=3)."],
        teacher_notes="Simplest possible linear scale factor question, from a pair of corresponding sides.",
        verification_notes=["6/3 = 2."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Finding a missing length using a scale factor"],
        prerequisites=_PREREQS,
        question=r"Using the same similar triangles as before (scale factor 2, from $A$ to $B$), find the length in triangle $B$ corresponding to the $4\text{ cm}$ side in triangle $A$.",
        answer="8", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$4\times2=8\text{ cm}$", explanation="Multiply the original length by the linear scale factor."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly multiplies by the scale factor 2"),
            MarkSchemePoint(code="A1", marks=1, description="8 cm"),
        ],
        common_mistakes=["Dividing by the scale factor instead of multiplying (since B is larger than A, every length should increase).", "Using the wrong scale factor by re-deriving it incorrectly from the wrong pair of sides."],
        teacher_notes="Direct application of the scale factor found in Q1.",
        verification_notes=["4*2 = 8."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Area scale factor for similar shapes"],
        prerequisites=_PREREQS,
        question=r"Two similar shapes have a linear scale factor of $3$. The area of the smaller shape is $8\text{ cm}^2$. Find the area of the larger shape.",
        answer="72", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Area scale factor}=3^2=9", explanation="For similar shapes, the area scale factor is always the SQUARE of the linear scale factor."),
            WorkedSolutionStep(step_number=2, work=r"$8\times9=72\text{ cm}^2$", explanation="Multiply the smaller area by the area scale factor."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly squares the linear scale factor to get the area scale factor, 9"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly multiplies 8 by 9"),
            MarkSchemePoint(code="A1", marks=1, description="72 cm^2"),
        ],
        common_mistakes=["Using the linear scale factor (3) directly on the area instead of squaring it first (a very common Higher-tier error).", "Squaring the area itself instead of the scale factor."],
        teacher_notes="THE key similarity rule -- area scales with the SQUARE of the linear scale factor, not the scale factor itself.",
        verification_notes=["8*3**2 = 72."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-04",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Volume scale factor for similar solids"],
        prerequisites=_PREREQS,
        question=r"Two similar solids have a linear scale factor of $2$. The volume of the smaller solid is $15\text{ cm}^3$. Find the volume of the larger solid.",
        answer="120", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Volume scale factor}=2^3=8", explanation="For similar solids, the volume scale factor is always the CUBE of the linear scale factor."),
            WorkedSolutionStep(step_number=2, work=r"$15\times8=120\text{ cm}^3$", explanation="Multiply the smaller volume by the volume scale factor."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly cubes the linear scale factor to get the volume scale factor, 8"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly multiplies 15 by 8"),
            MarkSchemePoint(code="A1", marks=1, description="120 cm^3"),
        ],
        common_mistakes=["Squaring instead of cubing the linear scale factor (confusing the area rule with the volume rule).", "Using the linear scale factor directly without any power at all."],
        teacher_notes="The volume counterpart to Q3's area rule -- cube, not square, for volume.",
        verification_notes=["15*2**3 = 120."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-05",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Volume scale factor for similar solids"],
        prerequisites=_PREREQS,
        question=r"Two similar cylinders have volumes $8\text{ cm}^3$ and $64\text{ cm}^3$. Find the linear scale factor between them.",
        answer="2", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Volume scale factor}=\dfrac{64}{8}=8", explanation="Find the ratio of the two volumes first."),
            WorkedSolutionStep(step_number=2, work=r"\text{Linear scale factor}=\sqrt[3]{8}=2", explanation="Since volume scale factor = (linear scale factor)^3, take the CUBE ROOT to reverse it."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the volume ratio, 8"),
            MarkSchemePoint(code="M1", marks=1, description="Recognises the cube root is needed to reverse the volume-scaling rule"),
            MarkSchemePoint(code="A1", marks=1, description="2"),
        ],
        common_mistakes=["Taking the square root instead of the cube root (confusing this with the area-reversal rule).", "Using the DIFFERENCE of the volumes (64-8=56) instead of their ratio."],
        teacher_notes="'Reverse' volume-scale-factor question -- students must recognise a cube root reverses cubing, the same logic as Q6's square-root reversal for area.",
        verification_notes=["Rational(64,8)=8; cbrt(8)=2."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-06",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Area scale factor for similar shapes"],
        prerequisites=_PREREQS,
        question=r"Two similar shapes have areas $20\text{ cm}^2$ and $45\text{ cm}^2$. Find the linear scale factor between them.",
        answer="1.5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Area scale factor}=\dfrac{45}{20}=2.25", explanation="Find the ratio of the two areas first."),
            WorkedSolutionStep(step_number=2, work=r"\text{Linear scale factor}=\sqrt{2.25}=1.5", explanation="Since area scale factor = (linear scale factor)^2, take the SQUARE ROOT to reverse it."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the area ratio, 2.25"),
            MarkSchemePoint(code="M1", marks=1, description="Recognises the square root is needed to reverse the area-scaling rule"),
            MarkSchemePoint(code="A1", marks=1, description="1.5"),
        ],
        common_mistakes=["Squaring the ratio instead of square-rooting it.", "Not recognising a non-integer linear scale factor (1.5) is a perfectly valid answer."],
        teacher_notes="Area counterpart to Q5's volume-reversal question -- deliberately gives a non-integer result to test the method is understood, not just memorised for 'nice' numbers.",
        verification_notes=["Rational(45,20)=9/4; sqrt(9/4)=3/2=1.5."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Finding a missing length using a scale factor"],
        prerequisites=_PREREQS,
        question=(
            r"Triangle $PQR$ is similar to triangle $XYZ$ (with $P\leftrightarrow X$, $Q\leftrightarrow Y$, $R\leftrightarrow Z$). "
            r"$PQ=6\text{ cm}$, $QR=8\text{ cm}$, $PR=10\text{ cm}$, and $XY=9\text{ cm}$. Find $YZ$ and $XZ$."
        ),
        answer="YZ=12, XZ=15", answer_type="multiple_valid",
        accepted_equivalents=["12 and 15", "YZ=12 XZ=15"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Scale factor}=\dfrac{XY}{PQ}=\dfrac{9}{6}=1.5", explanation="Find the scale factor from the one known corresponding pair, PQ and XY."),
            WorkedSolutionStep(step_number=2, work=r"$YZ=QR\times1.5=8\times1.5=12\text{ cm}$", explanation="Apply the scale factor to the corresponding side QR."),
            WorkedSolutionStep(step_number=3, work=r"$XZ=PR\times1.5=10\times1.5=15\text{ cm}$", explanation="Apply the scale factor to the corresponding side PR."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct scale factor found, 1.5"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly applies the scale factor to find YZ"),
            MarkSchemePoint(code="A1", marks=1, description="YZ=12 cm"),
            MarkSchemePoint(code="A1", marks=1, description="XZ=15 cm"),
        ],
        common_mistakes=["Mismatching the correspondence (e.g. pairing QR with XY instead of the correctly labelled PQ with XY).", "Using the scale factor upside down (6/9 instead of 9/6), shrinking instead of enlarging."],
        teacher_notes="Tests careful use of vertex correspondence (P<->X, Q<->Y, R<->Z) to identify which sides actually correspond -- a common source of error when letter order isn't tracked carefully.",
        verification_notes=["scale=Rational(9,6)=1.5; YZ=8*1.5=12; XZ=10*1.5=15."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Congruence criteria (SSS, SAS, ASA, RHS)"],
        prerequisites=_PREREQS,
        question=(
            r"Triangle $ABC$ has $AB=5\text{ cm}$, $BC=7\text{ cm}$, angle $B=60^\circ$. Triangle $DEF$ has $DE=5\text{ cm}$, "
            r"$EF=7\text{ cm}$, angle $E=60^\circ$. State the condition that proves the two triangles are congruent."
        ),
        answer="SAS", answer_type="multiple_valid",
        accepted_equivalents=["sas", "side angle side"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Two sides and the INCLUDED angle (the angle between them) match in both triangles.}", explanation="AB=DE, BC=EF, and angle B=angle E is the angle directly between sides AB and BC (and similarly for DE, EF)."),
            WorkedSolutionStep(step_number=2, work=r"\text{This satisfies the SAS (Side-Angle-Side) congruence condition.}", explanation="SAS requires the matching angle to be the one INCLUDED between the two matching sides, which it is here."),
        ],
        mark_scheme=[MarkSchemePoint(code="B2", marks=2, description="SAS, with correct identification that the angle is included between the two matching sides")],
        common_mistakes=["Naming SSS, not noticing only two sides (not three) are given.", "Naming SAS correctly by luck without checking the angle is actually the INCLUDED one between the two given sides (an angle NOT between the two known sides would not guarantee congruence)."],
        teacher_notes="Tests recognition of the SAS congruence condition -- the angle must be the one physically between the two given sides, not just any angle in the triangle.",
        verification_notes=["Two sides (AB=DE, BC=EF) and the included angle (B=E) match -- this is exactly the SAS congruence condition."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="word_problem", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Area scale factor for similar shapes"],
        prerequisites=_PREREQS,
        question=r"A model boat is built at a scale of $1:20$ (model : real). If the model's hull area is $0.05\text{ m}^2$, find the real boat's hull area.",
        answer="20", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Linear scale factor (model to real)}=20", explanation="A scale of 1:20 means every real length is 20 times the model's length."),
            WorkedSolutionStep(step_number=2, work=r"\text{Area scale factor}=20^2=400", explanation="Square the linear scale factor for area."),
            WorkedSolutionStep(step_number=3, work=r"$0.05\times400=20\text{ m}^2$", explanation="Multiply the model's area by the area scale factor."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly squares the linear scale factor, 400"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly multiplies 0.05 by 400"),
            MarkSchemePoint(code="A1", marks=1, description="20 m^2"),
        ],
        common_mistakes=["Using the scale factor 20 directly on the area instead of squaring it (0.05x20=1, a common but wrong shortcut).", "Dividing instead of multiplying (going from model to real should INCREASE the area)."],
        teacher_notes="Real-world scale-model context for the area-scale-factor rule -- the same Q3 skill, dressed in a genuinely different (map/model scale) framing.",
        verification_notes=["0.05*20**2 = 20."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Finding a missing length using a scale factor"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=(
            r"Two similar triangles have corresponding sides: in the smaller triangle, $(x+1)\text{ cm}$ and $(x+4)\text{ cm}$; "
            r"in the larger triangle, the corresponding sides are $12\text{ cm}$ and $18\text{ cm}$. "
            r"(a) Find the value of $x$. (b) Given the third side of the smaller triangle is $(x-2)\text{ cm}$, find the length of the corresponding side in the larger triangle."
        ),
        answer="x=5, third side=6", answer_type="multiple_valid",
        accepted_equivalents=["5 and 6", "x=5, 6"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\dfrac{x+1}{12}=\dfrac{x+4}{18}$", explanation="(a) Since the triangles are similar, the ratio of corresponding sides must be the SAME for both pairs -- this gives an equation."),
            WorkedSolutionStep(step_number=2, work=r"$18(x+1)=12(x+4)$", explanation="Cross-multiply to clear the fractions."),
            WorkedSolutionStep(step_number=3, work=r"$18x+18=12x+48 \Rightarrow 6x=30 \Rightarrow x=5$", explanation="Expand, collect terms, and solve."),
            WorkedSolutionStep(step_number=4, work=r"\text{Third side of smaller triangle} = x-2=3\text{ cm}", explanation="(b) Substitute x=5 into the third side's expression."),
            WorkedSolutionStep(step_number=5, work=r"\text{Scale factor}=\dfrac{12}{x+1}=\dfrac{12}{6}=2 \Rightarrow \text{corresponding side}=3\times2=6\text{ cm}", explanation="Find the scale factor from either completed pair, then apply it to the third side."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct equation formed, comparing ratios of corresponding sides"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly cross-multiplied and expanded"),
            MarkSchemePoint(code="A1", marks=1, description="x=5"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly finds the scale factor and applies it to the third side"),
            MarkSchemePoint(code="A1", marks=1, description="6 cm"),
        ],
        common_mistakes=["Setting the two SMALL-triangle expressions equal to each other ((x+1)=(x+4)) instead of comparing each to its OWN corresponding large-triangle side.", "In part (b), forgetting to substitute x=5 into (x-2) first before scaling up."],
        teacher_notes="Algebra/similarity crossover -- forming an equation from the requirement that similar-triangle side ratios must match, then a genuine multi-step follow-through in part (b).",
        verification_notes=["sympy.solve(Eq(18*(x+1), 12*(x+4)), x) -> [5]; third side (5-2)*2 = 6."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Volume scale factor for similar solids", "Area scale factor for similar shapes"],
        prerequisites=_PREREQS,
        question=(
            r"Two similar solids have volumes $27\text{ cm}^3$ and $216\text{ cm}^3$. "
            r"(a) Find the linear scale factor between them. (b) Given the surface area of the smaller solid is $18\text{ cm}^2$, find the surface area of the larger solid."
        ),
        answer="scale factor=2, surface area=72", answer_type="multiple_valid",
        accepted_equivalents=["2 and 72", "scale=2, SA=72"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Volume ratio}=\dfrac{216}{27}=8", explanation="(a) Find the ratio of the two volumes."),
            WorkedSolutionStep(step_number=2, work=r"\text{Linear scale factor}=\sqrt[3]{8}=2", explanation="Cube-root the volume ratio to find the linear scale factor."),
            WorkedSolutionStep(step_number=3, work=r"\text{Area scale factor}=2^2=4", explanation="(b) Square the linear scale factor (found in part (a)) to get the area scale factor."),
            WorkedSolutionStep(step_number=4, work=r"$18\times4=72\text{ cm}^2$", explanation="Apply the area scale factor to the smaller solid's surface area."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct volume ratio, 8"),
            MarkSchemePoint(code="A1", marks=1, description="Linear scale factor = 2"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly squares the part (a) scale factor to get the area scale factor, 4"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly multiplies 18 by 4"),
            MarkSchemePoint(code="A1", marks=1, description="72 cm^2"),
        ],
        common_mistakes=["In part (b), cubing the scale factor again (as if finding another volume) instead of squaring it for area.", "In part (a), square-rooting the volume ratio instead of cube-rooting it."],
        teacher_notes="Chains a volume-reversal (Q5's skill) into an area-forward calculation (Q3's skill) within one exam-style question -- requires correctly recognising which power applies to which part.",
        verification_notes=["Rational(216,27)=8; cbrt(8)=2; area factor=2**2=4; 18*4=72."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-sim-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=9,
        skills=["Volume scale factor for similar solids"],
        prerequisites=_PREREQS,
        question=(
            r"A cone of height $10\text{ cm}$ and volume $250\text{ cm}^3$ is cut by a plane parallel to its base, "
            r"creating a smaller similar cone of height $4\text{ cm}$ on top, and a frustum below. "
            r"Find (a) the volume of the small cone, and (b) the volume of the frustum."
        ),
        answer="small cone=16, frustum=234", answer_type="multiple_valid",
        accepted_equivalents=["16 and 234", "16, 234"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Linear scale factor}=\dfrac{4}{10}=0.4", explanation="(a) The small cone is similar to the original, with heights in the ratio 4:10."),
            WorkedSolutionStep(step_number=2, work=r"\text{Volume scale factor}=0.4^3=0.064", explanation="Cube the linear scale factor for volume."),
            WorkedSolutionStep(step_number=3, work=r"$250\times0.064=16\text{ cm}^3$", explanation="Apply the volume scale factor to the original cone's volume."),
            WorkedSolutionStep(step_number=4, work=r"\text{(b) Frustum volume} = 250-16=234\text{ cm}^3", explanation="The frustum is what remains of the original cone after the small cone is removed."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct linear scale factor, 0.4"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly cubes the scale factor, 0.064"),
            MarkSchemePoint(code="A1", marks=1, description="Small cone volume = 16 cm^3"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Recognises the frustum is the original volume minus the small cone's volume"),
            MarkSchemePoint(code="A1", marks=1, description="234 cm^3"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies the small cone (not the frustum) as similar to the original cone"),
        ],
        common_mistakes=["Assuming the FRUSTUM is similar to the original cone and trying to scale it directly -- only the small CUT-OFF cone is similar to the original; the frustum is not itself a cone.", "Using the height ratio (4:10) directly as the volume ratio without cubing it."],
        teacher_notes="Mastery-level: a genuinely unfamiliar solid (a frustum) that requires recognising WHICH part of the composite solid is actually similar to the original (the small cone, not the frustum itself), then using subtraction for the part that isn't -- connects similarity reasoning with volume decomposition.",
        verification_notes=["linear=Rational(4,10)=0.4; vol factor=0.4**3=0.064; small=250*0.064=16; frustum=250-16=234."],
    ),
]
