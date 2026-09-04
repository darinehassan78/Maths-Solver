"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Geometry ->
Pythagoras' Theorem and Right-Angled Trigonometry. Part of the ongoing
expansion of the Assessments & Revision question bank. Every numeric
answer below was independently re-derived with Python's math module
before being hardcoded here -- see tests/test_assessments.py.

This subtopic also fills a real gap: "Right-angled trigonometry
(SOHCAHTOA)" has been listed as a prerequisite for Sine and Cosine Rule
since that topic was first built, but until now no subtopic in the bank
actually carried that skill tag -- so a diagnostic assessment on Sine and
Cosine Rule had no real prerequisite-probe questions to draw on. It does
now.

Original questions written for this app; not copied from any past paper
or the project's DARINE/IGCSE resource folder (used only to confirm
authentic Edexcel command-word/mark-scheme style).
"""
from app.assessments.schemas import DiagramSpec, MarkSchemePoint, Question, WorkedSolutionStep

_CURRICULUM = "GCSE / IGCSE"
_EXAM_BOARD = "Edexcel"
_QUALIFICATION = "IGCSE Mathematics A"
_YEAR = "Year 10"
_COURSE = "Higher"
_TOPIC = "Geometry"
_SUBTOPIC = "Pythagoras' Theorem and Right-Angled Trigonometry"

_PREREQS = ["Squares and square roots", "Rearranging formulae", "Rounding to significant figures / decimal places"]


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


GEOMETRY_PYTHAGORAS_AND_TRIGONOMETRY: list[Question] = [
    _q(
        id="gcse-edexcel-y10-geo-pyth-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=3,
        skills=["Finding the hypotenuse with Pythagoras' theorem"],
        prerequisites=_PREREQS,
        question=r"A right-angled triangle has two shorter sides of length $6\text{ cm}$ and $8\text{ cm}$. Find the length of the hypotenuse.",
        answer="10", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 6, "b": 8}, "angle_deg": {}, "labels": ["A", "B", "C"], "note": "right angle at B"}, caption="Right-angled triangle with legs 6 cm and 8 cm, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$c^2=6^2+8^2=36+64=100$", explanation="Pythagoras' theorem: the square of the hypotenuse equals the sum of the squares of the other two sides."),
            WorkedSolutionStep(step_number=2, work=r"$c=\sqrt{100}=10\text{ cm}$", explanation="Square root both sides."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into Pythagoras' theorem"),
            MarkSchemePoint(code="A1", marks=1, description="10 cm"),
        ],
        common_mistakes=["Subtracting the squares instead of adding when finding the hypotenuse.", "Forgetting to square-root at the end and giving 100 as the final answer."],
        teacher_notes="A 6-8-10 Pythagorean triple (scaled 3-4-5) keeps the arithmetic clean for a first question.",
        verification_notes=["sqrt(6**2+8**2) = sqrt(100) = 10."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Finding a shorter side with Pythagoras' theorem"],
        prerequisites=_PREREQS,
        question=r"A right-angled triangle has a hypotenuse of length $13\text{ cm}$ and one shorter side of length $5\text{ cm}$. Find the length of the other shorter side.",
        answer="12", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"c": 13, "a": 5}, "angle_deg": {}, "labels": ["A", "B", "C"], "note": "c is the hypotenuse"}, caption="Right-angled triangle with hypotenuse 13 cm and one leg 5 cm, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$b^2=13^2-5^2=169-25=144$", explanation="Rearranged Pythagoras' theorem: to find a shorter side, subtract the known square from the hypotenuse's square."),
            WorkedSolutionStep(step_number=2, work=r"$b=\sqrt{144}=12\text{ cm}$", explanation="Square root both sides."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct rearrangement: subtracting, not adding"),
            MarkSchemePoint(code="A1", marks=1, description="144 obtained"),
            MarkSchemePoint(code="A1", marks=1, description="12 cm"),
        ],
        common_mistakes=["Adding the squares instead of subtracting -- this only works when finding the hypotenuse, not a shorter side.", "Subtracting the wrong way round (25-169), giving a negative number under the root."],
        teacher_notes="The essential counterpart to Q1 -- tests whether students know to subtract (not add) when the hypotenuse is already known.",
        verification_notes=["sqrt(13**2-5**2) = sqrt(144) = 12."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-03",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Using SOHCAHTOA to find a missing side"],
        prerequisites=_PREREQS,
        question=r"In a right-angled triangle, the hypotenuse is $10\text{ cm}$ and one angle is $30^\circ$. Find the length of the side opposite the $30^\circ$ angle.",
        answer="5", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"hyp": 10}, "angle_deg": {"A": 30}, "labels": ["A", "B", "C"], "note": "right angle at B"}, caption="Right-angled triangle, hypotenuse 10 cm, angle 30 degrees, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\sin(30^\circ)=\dfrac{\text{opposite}}{\text{hypotenuse}}$", explanation="SOHCAHTOA: use sine, since opposite and hypotenuse are the two sides involved."),
            WorkedSolutionStep(step_number=2, work=r"$\text{opposite}=10\times\sin(30^\circ)=10\times0.5=5\text{ cm}$", explanation="Rearrange and substitute."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies sine as the relevant ratio"),
            MarkSchemePoint(code="M1", marks=1, description="Correct rearrangement: opposite = hyp x sin(angle)"),
            MarkSchemePoint(code="A1", marks=1, description="5 cm"),
        ],
        common_mistakes=["Using cosine instead of sine (mixing up which side is opposite vs adjacent to the given angle).", "Dividing by sin(30) instead of multiplying."],
        teacher_notes="sin(30 degrees)=0.5 exactly, keeping the first SOHCAHTOA question in the set calculator-independent in spirit even though a calculator is allowed.",
        verification_notes=["10*sin(30 deg) = 10*0.5 = 5."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-04",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Using SOHCAHTOA to find a missing side"],
        prerequisites=_PREREQS,
        question=r"In a right-angled triangle, the hypotenuse is $20\text{ cm}$ and one angle is $60^\circ$. Find the length of the side adjacent to the $60^\circ$ angle.",
        answer="10", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"hyp": 20}, "angle_deg": {"A": 60}, "labels": ["A", "B", "C"], "note": "right angle at B"}, caption="Right-angled triangle, hypotenuse 20 cm, angle 60 degrees, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\cos(60^\circ)=\dfrac{\text{adjacent}}{\text{hypotenuse}}$", explanation="SOHCAHTOA: use cosine, since adjacent and hypotenuse are the two sides involved."),
            WorkedSolutionStep(step_number=2, work=r"$\text{adjacent}=20\times\cos(60^\circ)=20\times0.5=10\text{ cm}$", explanation="Rearrange and substitute."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies cosine as the relevant ratio"),
            MarkSchemePoint(code="M1", marks=1, description="Correct rearrangement: adjacent = hyp x cos(angle)"),
            MarkSchemePoint(code="A1", marks=1, description="10 cm"),
        ],
        common_mistakes=["Using sine instead of cosine.", "Confusing which side is 'adjacent' to the given angle versus the right angle."],
        teacher_notes="Mirrors Q3 but with cosine -- cos(60 degrees)=0.5 exactly, another clean value.",
        verification_notes=["20*cos(60 deg) = 20*0.5 = 10."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-05",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Using SOHCAHTOA to find a missing angle"],
        prerequisites=_PREREQS,
        question=r"In a right-angled triangle, the side opposite an angle $\theta$ is $7\text{ cm}$ and the side adjacent to it is $9\text{ cm}$. Find $\theta$, to 1 decimal place.",
        answer="37.9", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"opp": 7, "adj": 9}, "angle_deg": {}, "labels": ["A", "B", "C"], "note": "theta at A, right angle at B"}, caption="Right-angled triangle with opposite side 7 cm and adjacent side 9 cm to angle theta, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\tan\theta=\dfrac{\text{opposite}}{\text{adjacent}}=\dfrac{7}{9}$", explanation="SOHCAHTOA: use tangent, since opposite and adjacent are the two known sides."),
            WorkedSolutionStep(step_number=2, work=r"$\theta=\tan^{-1}\left(\dfrac{7}{9}\right)=37.9^\circ\ (1\text{dp})$", explanation="Take the inverse tangent."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies tangent as the relevant ratio"),
            MarkSchemePoint(code="M1", marks=1, description="Correct ratio 7/9 formed"),
            MarkSchemePoint(code="A1", marks=1, description="37.9 degrees (1dp)"),
        ],
        common_mistakes=["Forming the ratio upside down (9/7 instead of 7/9).", "Forgetting to use the inverse tangent function, and giving 7/9=0.778 as the final angle."],
        teacher_notes="First 'find the angle' SOHCAHTOA question -- tangent, since no hypotenuse is given.",
        verification_notes=["degrees(atan(7/9)) = 37.8750 -> 37.9 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-06",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding the hypotenuse with Pythagoras' theorem"],
        prerequisites=_PREREQS,
        question=r"A triangle has sides of length $9\text{ cm}$, $12\text{ cm}$ and $15\text{ cm}$. Determine, with working, whether the triangle is right-angled.",
        answer="yes, right-angled", answer_type="multiple_valid",
        accepted_equivalents=["yes", "right angled", "right-angled"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$9^2+12^2=81+144=225$", explanation="Check whether the sum of the squares of the two shorter sides equals the square of the longest side."),
            WorkedSolutionStep(step_number=2, work=r"$15^2=225$", explanation="Square the longest side."),
            WorkedSolutionStep(step_number=3, work=r"\text{Since } 9^2+12^2=15^2\text{, the triangle IS right-angled (the converse of Pythagoras' theorem).}", explanation="Both sides of the equation match, confirming the right angle."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds 9^2+12^2=225"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly finds 15^2=225 and compares"),
            MarkSchemePoint(code="C1", marks=1, description="Correct conclusion with reasoning: right-angled, since the values match (converse of Pythagoras)"),
        ],
        common_mistakes=["Only computing one side of the comparison and assuming right-angled without checking both.", "Squaring the wrong pair of sides (e.g. 9 and 15, rather than the two SHORTEST sides)."],
        teacher_notes="Tests the CONVERSE of Pythagoras' theorem -- using the relationship to test a property, not just to find a missing length. A 9-12-15 Pythagorean triple (3x the 3-4-5 triple).",
        verification_notes=["9**2+12**2 = 225 = 15**2."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="word_problem", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Angles of elevation and depression"],
        prerequisites=_PREREQS,
        question=r"A person stands $50\text{ m}$ from the base of a tower. The angle of elevation to the top of the tower is $35^\circ$. Find the height of the tower, to 3 significant figures.",
        answer="35.0", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"adj": 50}, "angle_deg": {"elevation": 35}, "labels": ["ground", "tower foot", "tower top"], "note": "right angle at the tower's foot"}, caption="Right-angled triangle: horizontal distance 50 m, angle of elevation 35 degrees, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\tan(35^\circ)=\dfrac{\text{height}}{50}$", explanation="The angle of elevation, the horizontal distance, and the tower's height form a right-angled triangle -- use tangent."),
            WorkedSolutionStep(step_number=2, work=r"$\text{height}=50\times\tan(35^\circ)=35.0\text{ m}\ (3\text{sf})$", explanation="Rearrange and substitute."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies tangent as the relevant ratio"),
            MarkSchemePoint(code="M1", marks=1, description="Correct rearrangement: height = 50 x tan(35 degrees)"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 35.0104... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="35.0 m (3sf)"),
        ],
        common_mistakes=["Using sine or cosine instead of tangent (there is no hypotenuse given in this problem).", "Rounding to 35 without showing the required 3sf precision (e.g. writing 35.01 or just 35)."],
        teacher_notes="First angle-of-elevation word problem -- height happens to come out numerically close to the angle itself (35.0), a coincidence worth flagging so students don't assume a pattern.",
        verification_notes=["50*tan(35 deg) = 35.0104 -> 35.0 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="multi_step", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Finding the hypotenuse with Pythagoras' theorem", "Using SOHCAHTOA to find a missing angle"],
        prerequisites=_PREREQS,
        question=(
            r"A right-angled triangle has shorter sides of length $5\text{ cm}$ and $12\text{ cm}$. "
            r"(a) Find the hypotenuse. (b) Find the angle opposite the $5\text{ cm}$ side, to 1 decimal place."
        ),
        answer="hypotenuse=13, angle=22.6", answer_type="multiple_valid",
        accepted_equivalents=["13 and 22.6", "13, 22.6"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$c=\sqrt{5^2+12^2}=\sqrt{169}=13\text{ cm}$", explanation="(a) Pythagoras' theorem."),
            WorkedSolutionStep(step_number=2, work=r"$\sin\theta=\dfrac{5}{13}$", explanation="(b) Now use SOHCAHTOA -- sine, since 5 is opposite the required angle and 13 is the hypotenuse."),
            WorkedSolutionStep(step_number=3, work=r"$\theta=\sin^{-1}\left(\dfrac{5}{13}\right)=22.6^\circ\ (1\text{dp})$", explanation="Take the inverse sine."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct use of Pythagoras' theorem"),
            MarkSchemePoint(code="A1", marks=1, description="Hypotenuse = 13 cm"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly identifies sine using the side and hypotenuse from part (a)"),
            MarkSchemePoint(code="A1", marks=1, description="22.6 degrees (1dp)"),
        ],
        common_mistakes=["In part (b), using tangent (7/9-style) with the two SHORT sides instead of sine with the newly-found hypotenuse.", "Finding the angle opposite the 12 cm side (67.4 degrees) instead of the 5 cm side as asked."],
        teacher_notes="Combines Pythagoras and SOHCAHTOA in one question -- the classic 'use your part (a) answer' Higher-tier structure, using the well-known 5-12-13 triple.",
        verification_notes=["sqrt(5**2+12**2) = 13; degrees(asin(5/13)) = 22.6199 -> 22.6 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Finding the hypotenuse with Pythagoras' theorem"],
        prerequisites=_PREREQS + ["Visualising 3D shapes"],
        question=r"A cuboid has length $3\text{ cm}$, width $4\text{ cm}$ and height $12\text{ cm}$. Find the length of the longest diagonal inside the cuboid.",
        answer="13", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$d=\sqrt{3^2+4^2+12^2}$", explanation="The 3D diagonal of a cuboid satisfies d^2 = length^2 + width^2 + height^2, applying Pythagoras' theorem twice (once for the base diagonal, once for the 3D diagonal) in a single formula."),
            WorkedSolutionStep(step_number=2, work=r"$d=\sqrt{9+16+144}=\sqrt{169}=13\text{ cm}$", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct 3D Pythagoras setup, squaring all three dimensions"),
            MarkSchemePoint(code="A1", marks=1, description="169 obtained under the root"),
            MarkSchemePoint(code="A1", marks=1, description="13 cm"),
            MarkSchemePoint(code="B1", marks=1, description="Recognises this as an extension of 2D Pythagoras to three dimensions"),
        ],
        common_mistakes=["Only using two of the three dimensions (treating it as a 2D problem).", "Adding the three lengths directly instead of their squares."],
        teacher_notes="3D Pythagoras -- a genuine Higher-tier extension of the 2D theorem, using a well-disguised 5-12-13 triple (3-4-5 combined with 5-12-13).",
        verification_notes=["sqrt(3**2+4**2+12**2) = sqrt(169) = 13."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Angles of elevation and depression"],
        prerequisites=_PREREQS,
        question=(
            r"From the top of a vertical cliff $80\text{ m}$ high, the angle of depression of a boat out at sea is $20^\circ$. "
            r"Find the horizontal distance from the base of the cliff to the boat, to 3 significant figures."
        ),
        answer="220", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"opp": 80}, "angle_deg": {"depression": 20}, "labels": ["cliff top", "cliff base", "boat"], "note": "angle of depression at the cliff top equals angle of elevation from the boat (alternate angles)"}, caption="Right-angled triangle: cliff height 80 m, angle of depression 20 degrees, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{The angle of depression from the cliff equals the angle of elevation from the boat (alternate angles, since the sightline and horizontal are parallel).}", explanation="This is the key fact linking angles of elevation and depression."),
            WorkedSolutionStep(step_number=2, work=r"$\tan(20^\circ)=\dfrac{80}{\text{distance}}$", explanation="Set up SOHCAHTOA in the right-angled triangle formed by the cliff, sea level, and the line of sight."),
            WorkedSolutionStep(step_number=3, work=r"$\text{distance}=\dfrac{80}{\tan(20^\circ)}=220\text{ m}\ (3\text{sf})$", explanation="Rearrange and evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies the angle of elevation from the boat also equals 20 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Correct tangent equation set up"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 219.8 obtained"),
            MarkSchemePoint(code="A1", marks=1, description="220 m (3sf)"),
        ],
        common_mistakes=["Using the angle of depression directly at the WRONG vertex of the triangle (the angle inside the triangle at the boat, not at the cliff top, is the one that matches the horizontal-distance/height ratio via tangent without adjustment).", "Multiplying by tan(20) instead of dividing."],
        teacher_notes="Angle of depression companion to Q7's angle of elevation -- the alternate-angles fact is the one genuinely new idea.",
        verification_notes=["80/tan(20 deg) = 219.798 -> 220 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Finding the hypotenuse with Pythagoras' theorem"],
        prerequisites=_PREREQS + ["Area of a triangle"],
        question=(
            r"An isosceles triangle has a base of $16\text{ cm}$ and two equal sides of length $17\text{ cm}$ each. "
            r"(a) Find the height of the triangle (perpendicular to the base). (b) Find the area of the triangle."
        ),
        answer="height=15, area=120", answer_type="multiple_valid",
        accepted_equivalents=["15 and 120", "15, 120"],
        diagram=DiagramSpec(kind="triangle", data={"sides": {"base": 16, "equal_side": 17}, "angle_deg": {}, "labels": ["A", "B", "C"], "note": "isosceles, AB=AC=17, BC=16"}, caption="Isosceles triangle, base 16 cm, equal sides 17 cm, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{The perpendicular height from the apex bisects the base, giving two right-angled triangles with base } 8\text{ cm and hypotenuse } 17\text{ cm}.", explanation="(a) Splitting an isosceles triangle down its line of symmetry always creates two congruent right-angled triangles."),
            WorkedSolutionStep(step_number=2, work=r"$h=\sqrt{17^2-8^2}=\sqrt{289-64}=\sqrt{225}=15\text{ cm}$", explanation="Apply Pythagoras' theorem to one of the right-angled halves."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Area}=\tfrac12\times16\times15=120\text{ cm}^2$", explanation="(b) Area = half x base x height, using the full base (16) and the height just found."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Recognises the base is bisected, giving a right-angled triangle with base 8"),
            MarkSchemePoint(code="M1", marks=1, description="Correct use of Pythagoras' theorem"),
            MarkSchemePoint(code="A1", marks=1, description="Height = 15 cm"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct area formula set up with the FULL base (16, not 8)"),
            MarkSchemePoint(code="A1", marks=1, description="120 cm^2"),
            MarkSchemePoint(code="B1", marks=1, description="Correct units, cm^2, given for an area"),
        ],
        common_mistakes=["Using half the base (8) instead of the full base (16) in the final area formula, after correctly using 8 to find the height.", "Not recognising the isosceles triangle needs to be split into two right-angled triangles to apply Pythagoras at all."],
        teacher_notes="Classic 'split the isosceles triangle' construction -- the 8-15-17 Pythagorean triple appears, and part (b) specifically tests whether students correctly switch back to the FULL base after using the half-base in part (a).",
        verification_notes=["sqrt(17**2-8**2) = sqrt(225) = 15; area = 0.5*16*15 = 120."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-pyth-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Finding the hypotenuse with Pythagoras' theorem", "Using SOHCAHTOA to find a missing angle"],
        prerequisites=_PREREQS,
        question=(
            r"A ladder of length $6.5\text{ m}$ leans against a vertical wall, reaching $6\text{ m}$ up the wall. "
            r"(a) Find the distance of the foot of the ladder from the wall. (b) Find the angle the ladder makes with the ground, to 1 decimal place."
        ),
        answer="distance=2.5, angle=67.4", answer_type="multiple_valid",
        accepted_equivalents=["2.5 and 67.4", "2.5, 67.4"],
        diagram=DiagramSpec(kind="triangle", data={"sides": {"hyp": 6.5, "vertical": 6}, "angle_deg": {}, "labels": ["foot", "wall base", "top"], "note": "right angle where wall meets ground"}, caption="Ladder (hypotenuse 6.5 m) against a wall, reaching 6 m up, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{distance}=\sqrt{6.5^2-6^2}=\sqrt{42.25-36}=\sqrt{6.25}=2.5\text{ m}$", explanation="(a) The ladder (hypotenuse), the wall (vertical side), and the ground (horizontal side) form a right-angled triangle -- use Pythagoras."),
            WorkedSolutionStep(step_number=2, work=r"$\tan\theta=\dfrac{6}{2.5}=2.4$", explanation="(b) The angle with the GROUND is opposite the wall height (6) and adjacent to the ground distance (2.5) -- use tangent."),
            WorkedSolutionStep(step_number=3, work=r"$\theta=\tan^{-1}(2.4)=67.4^\circ\ (1\text{dp})$", explanation="Take the inverse tangent."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct use of Pythagoras' theorem, subtracting to find a shorter side"),
            MarkSchemePoint(code="A1", marks=1, description="Distance = 2.5 m"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly identifies tangent, using the wall height as opposite and ground distance as adjacent to the ground angle"),
            MarkSchemePoint(code="A1", marks=1, description="Ratio 6/2.5 = 2.4 correctly formed"),
            MarkSchemePoint(code="A1", marks=1, description="67.4 degrees (1dp)"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly reuses the part (a) answer (2.5) rather than recalculating or rounding it further"),
        ],
        common_mistakes=["In part (b), finding the angle at the TOP of the ladder (with the wall) instead of at the ground as asked -- these are complementary, not equal (22.6 vs 67.4 degrees).", "Using a rounded value of the part (a) answer instead of the exact 2.5, though here it makes no practical difference since 2.5 is exact."],
        teacher_notes="Mastery-level: a genuinely unfamiliar real-world framing (a ladder problem) that requires the student to correctly identify which angle is 'with the ground' versus 'with the wall' -- a common Higher-tier source of lost marks even when the calculation itself is done correctly.",
        verification_notes=["sqrt(6.5**2-6**2) = sqrt(6.25) = 2.5; degrees(atan(6/2.5)) = 67.3801 -> 67.4 (1dp)."],
    ),
]
