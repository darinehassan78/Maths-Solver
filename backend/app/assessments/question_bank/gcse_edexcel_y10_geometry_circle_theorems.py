"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Geometry ->
Circle Theorems. Part of the ongoing expansion of the Assessments &
Revision question bank. Every numeric answer below was independently
re-derived by direct calculation before being hardcoded here -- see
tests/test_assessments.py.

Original questions written for this app; not copied from any past paper
or the project's DARINE/IGCSE resource folder (used only to confirm
authentic Edexcel command-word/mark-scheme/diagram-labelling style).
"""
from app.assessments.schemas import DiagramSpec, MarkSchemePoint, Question, WorkedSolutionStep

_CURRICULUM = "GCSE / IGCSE"
_EXAM_BOARD = "Edexcel"
_QUALIFICATION = "IGCSE Mathematics A"
_YEAR = "Year 10"
_COURSE = "Higher"
_TOPIC = "Geometry"
_SUBTOPIC = "Circle Theorems"

_PREREQS = ["Angle facts (angles on a line, angles in a triangle)", "Pythagoras' theorem", "Isosceles triangle properties"]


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


GEOMETRY_CIRCLE_THEOREMS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-geo-circle-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="geometry", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Angle in a semicircle is 90 degrees"],
        prerequisites=_PREREQS,
        question=r"$AB$ is a diameter of a circle and $C$ is a point on the circumference. Angle $BAC=40^\circ$. Find angle $ABC$.",
        answer="50", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"BAC": 40}, "labels": ["A", "B", "C"], "note": "AB is a diameter"}, caption="Circle with diameter AB and point C on the circumference, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } ACB=90^\circ$", explanation="The angle in a semicircle is always 90 degrees, since AB is a diameter."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } ABC=180^\circ-90^\circ-40^\circ=50^\circ$", explanation="Angle sum of triangle ABC."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Uses angle ACB=90 degrees (angle in a semicircle)"),
            MarkSchemePoint(code="A1", marks=1, description="50 degrees"),
        ],
        common_mistakes=["Forgetting that AB being a diameter forces angle ACB=90 degrees, and trying to angle-sum without it.", "Miscalculating 180-90-40."],
        teacher_notes="The foundational circle theorem every later question in this set assumes as background.",
        verification_notes=["180-90-40 = 50."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="geometry", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Angle at the centre is twice the angle at the circumference"],
        prerequisites=_PREREQS,
        question=r"$A$, $B$ and $C$ lie on a circle with centre $O$. Angle $AOC=100^\circ$ (the angle at the centre). Find angle $ABC$ (the angle at the circumference, standing on the same arc $AC$).",
        answer="50", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"AOC": 100}, "labels": ["A", "O", "C"], "note": "B is on the circumference, on the major arc"}, caption="Circle with centre O; angle AOC=100 degrees at the centre, angle ABC at the circumference on the same arc."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Angle at the centre} = 2 \times \text{angle at the circumference}", explanation="Both angles stand on the same arc AC."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } ABC = 100^\circ \div 2 = 50^\circ$", explanation="Rearrange the theorem to find the circumference angle."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Uses angle at centre = 2 x angle at circumference"),
            MarkSchemePoint(code="A1", marks=1, description="50 degrees"),
        ],
        common_mistakes=["Doubling instead of halving (finding the centre angle from the circumference angle instead of the reverse).", "Confusing which angle is at the centre and which is at the circumference."],
        teacher_notes="Direct application of the centre/circumference theorem with no extra angle-sum step.",
        verification_notes=["100/2 = 50."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-03",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Tangent is perpendicular to the radius"],
        prerequisites=_PREREQS,
        question=r"$TP$ is a tangent to a circle at point $P$. $O$ is the centre, $OP=5\text{ cm}$ (a radius) and $OT=13\text{ cm}$. Find the length $TP$.",
        answer="12", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"OP": 5, "OT": 13}, "angle_deg": {"OPT": 90}, "labels": ["O", "P", "T"]}, caption="Right-angled triangle OPT, with the right angle at P since a tangent is perpendicular to the radius, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } OPT=90^\circ$", explanation="A tangent is always perpendicular to the radius drawn to the point of contact."),
            WorkedSolutionStep(step_number=2, work=r"$TP=\sqrt{OT^2-OP^2}=\sqrt{13^2-5^2}$", explanation="Apply Pythagoras' theorem to right-angled triangle OPT."),
            WorkedSolutionStep(step_number=3, work=r"$TP=\sqrt{169-25}=\sqrt{144}=12\text{ cm}$", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises angle OPT=90 degrees (tangent-radius property)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct use of Pythagoras' theorem"),
            MarkSchemePoint(code="A1", marks=1, description="TP=12 cm"),
        ],
        common_mistakes=["Adding the squares instead of subtracting (treating OT as a leg rather than the hypotenuse).", "Not recognising the tangent-radius right angle, and being unable to start."],
        teacher_notes="Combines a circle theorem with Pythagoras -- deliberately uses the 5-12-13 Pythagorean triple so the root simplifies to a whole number.",
        verification_notes=["sqrt(13**2-5**2) = sqrt(144) = 12."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-04",
        difficulty=2, difficulty_label="Standard",
        question_type="geometry", calculator_allowed=False,
        marks=3, estimated_minutes=3,
        skills=["Angles in the same segment are equal"],
        prerequisites=_PREREQS,
        question=r"$A$, $B$, $C$, $D$ lie on a circle. Angle $ACB=38^\circ$. Angle $ADB$ is subtended by the same arc $AB$, from the same side. Find angle $ADB$.",
        answer="38", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"ACB": 38}, "labels": ["A", "C", "B"], "note": "D lies on the same arc as C, subtending AB"}, caption="Circle with A, B, C, D on the circumference; angles ACB and ADB stand on the same arc AB."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Angles in the same segment (standing on the same arc) are equal.}", explanation="C and D are both on the same side of chord AB, subtending the same arc."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } ADB = \text{Angle } ACB = 38^\circ$", explanation="Apply the theorem directly."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="States or uses 'angles in the same segment are equal'"),
            MarkSchemePoint(code="A1", marks=1, description="38 degrees"),
            MarkSchemePoint(code="C1", marks=1, description="Correctly identifies that C and D are on the same arc/segment relative to AB"),
        ],
        common_mistakes=["Assuming the angles must be different because they're at different points, without checking they're in the same segment.", "Confusing this with the angle-at-centre theorem and halving/doubling unnecessarily."],
        teacher_notes="Purely theorem-recall question with no calculation -- the answer equals the given value, which some students find counter-intuitively 'too easy' and second-guess.",
        verification_notes=["Direct application of the same-segment theorem: 38 degrees."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-05",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Opposite angles in a cyclic quadrilateral sum to 180 degrees"],
        prerequisites=_PREREQS,
        question=r"$ABCD$ is a cyclic quadrilateral. Angle $A=85^\circ$. Find angle $C$.",
        answer="95", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"A": 85}, "labels": ["A", "B", "C", "D"], "note": "cyclic quadrilateral ABCD"}, caption="Cyclic quadrilateral ABCD inscribed in a circle, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Opposite angles in a cyclic quadrilateral sum to } 180^\circ.", explanation="A and C are opposite angles of ABCD."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } C=180^\circ-85^\circ=95^\circ$", explanation="Subtract from 180."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Uses opposite angles of a cyclic quadrilateral sum to 180 degrees"),
            MarkSchemePoint(code="A1", marks=1, description="95 degrees"),
        ],
        common_mistakes=["Using adjacent angles instead of opposite ones (angle A pairs with angle C, not angle B).", "Subtracting the wrong way round, e.g. 85-180."],
        teacher_notes="First cyclic-quadrilateral question -- a single direct application.",
        verification_notes=["180-85 = 95."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-06",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Opposite angles in a cyclic quadrilateral sum to 180 degrees"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=r"$ABCD$ is a cyclic quadrilateral. Angle $A=(2x+10)^\circ$ and angle $C=(x+50)^\circ$. Find the value of $x$, and hence find angle $A$.",
        answer="90", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(2x+10)+(x+50)=180$", explanation="Angle A and angle C are opposite angles of a cyclic quadrilateral, so they sum to 180 degrees."),
            WorkedSolutionStep(step_number=2, work=r"$3x+60=180 \Rightarrow x=40$", explanation="Collect like terms and solve for x."),
            WorkedSolutionStep(step_number=3, work=r"\text{Angle } A = 2(40)+10=90^\circ", explanation="Substitute x=40 back into the expression for angle A."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct equation (2x+10)+(x+50)=180 formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly solved to x=40"),
            MarkSchemePoint(code="A1", marks=1, description="Substitutes back to find angle A"),
            MarkSchemePoint(code="A1", marks=1, description="Angle A = 90 degrees"),
        ],
        common_mistakes=["Setting the two expressions EQUAL to each other instead of summing them to 180.", "Finding x but forgetting the question also asks for angle A, and stopping there."],
        teacher_notes="Combines the cyclic-quadrilateral theorem with forming and solving a linear equation -- a genuine Higher-tier algebra/geometry crossover.",
        verification_notes=["sympy.solve(Eq((2*x+10)+(x+50),180), x) -> [40]; angle A = 2*40+10 = 90."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Tangent is perpendicular to the radius", "Angle at the centre is twice the angle at the circumference"],
        prerequisites=_PREREQS,
        question=r"$TP$ and $TQ$ are tangents to a circle with centre $O$, touching at $P$ and $Q$. Angle $POQ=130^\circ$. Find angle $PTQ$.",
        answer="50", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"POQ": 130}, "labels": ["P", "O", "Q", "T"], "note": "TP and TQ are tangents; OPTQ is a kite"}, caption="Two tangents TP, TQ from external point T, with centre O; OPTQ forms a kite, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } OPT = \text{Angle } OQT = 90^\circ$", explanation="Each tangent is perpendicular to the radius at its point of contact."),
            WorkedSolutionStep(step_number=2, work=r"\text{Angles of quadrilateral } OPTQ \text{ sum to } 360^\circ.", explanation="OPTQ is a (kite-shaped) quadrilateral."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Angle } PTQ = 360^\circ-90^\circ-90^\circ-130^\circ=50^\circ$", explanation="Subtract the three known angles from 360."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises both tangent-radius angles are 90 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Uses angle sum of quadrilateral OPTQ = 360 degrees"),
            MarkSchemePoint(code="A1", marks=1, description="Correct subtraction set up: 360-90-90-130"),
            MarkSchemePoint(code="A1", marks=1, description="50 degrees"),
        ],
        common_mistakes=["Forgetting one of the two 90-degree tangent angles.", "Using a triangle angle sum (180) instead of the quadrilateral's 360."],
        teacher_notes="Classic 'kite formed by two tangents' question -- tests whether students see OPTQ as a 4-sided shape, not two separate triangles.",
        verification_notes=["360-90-90-130 = 50."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Two tangents from an external point are equal in length"],
        prerequisites=_PREREQS,
        question=r"Two tangents are drawn from an external point $T$ to a circle, touching the circle at $P$ and $Q$. Given $TP=8\text{ cm}$, find $TQ$, giving a reason for your answer.",
        answer="8", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Two tangents drawn from the same external point are equal in length.}", explanation="This is a standard circle theorem."),
            WorkedSolutionStep(step_number=2, work=r"$TQ=TP=8\text{ cm}$", explanation="Apply the theorem directly."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="TQ=8 cm"),
            MarkSchemePoint(code="C1", marks=2, description="Correct reason given: tangents from an external point are equal in length"),
        ],
        common_mistakes=["Giving the correct length but no reason, losing the communication marks.", "Assuming TQ must be found by calculation (e.g. via Pythagoras) rather than recognising the direct theorem."],
        teacher_notes="Tests whether a student recognises a theorem can be applied directly without any calculation at all -- a 'reason' question, not a 'working' question.",
        verification_notes=["Direct application of the equal-tangents theorem: TQ=8."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="geometry", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Alternate segment theorem"],
        prerequisites=_PREREQS,
        question=r"$PT$ is a tangent to a circle at $P$, and $PQ$ is a chord. The angle between the tangent $PT$ and the chord $PQ$ is $50^\circ$. Find the angle in the alternate segment (the angle $PRQ$, where $R$ is a point on the major arc).",
        answer="50", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"TPQ": 50}, "labels": ["T", "P", "Q", "R"], "note": "PT tangent at P; PQ chord; R on the major arc"}, caption="Tangent PT, chord PQ, and point R in the alternate segment, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Alternate segment theorem: the tangent-chord angle equals the angle in the alternate segment.}", explanation="The angle between a tangent and a chord equals the angle subtended by that chord in the segment on the other side."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } PRQ = 50^\circ$", explanation="Apply the theorem directly."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="States or uses the alternate segment theorem"),
            MarkSchemePoint(code="A1", marks=1, description="50 degrees"),
            MarkSchemePoint(code="C1", marks=1, description="Correctly identifies R is in the alternate (opposite) segment to the tangent-chord angle"),
        ],
        common_mistakes=["Confusing 'alternate segment' with the same segment as the tangent-chord angle, and giving 180-50=130 instead.", "Not recognising the configuration as an alternate segment theorem question at all."],
        teacher_notes="The most commonly mis-recognised Higher-tier circle theorem -- students often can apply it once they're told which theorem to use, but struggle to spot the configuration unprompted.",
        verification_notes=["Direct application of the alternate segment theorem: 50 degrees."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Angle at the centre is twice the angle at the circumference", "Opposite angles in a cyclic quadrilateral sum to 180 degrees"],
        prerequisites=_PREREQS,
        question=(
            r"$A$, $B$, $C$, $D$ lie on a circle with centre $O$. Angle $BOD=140^\circ$ (the non-reflex angle at the centre, standing on arc $BD$ not containing $A$ or $C$). "
            r"(a) Find angle $BAD$ (the angle at the circumference on the same arc). "
            r"(b) Given that $ABCD$ is a cyclic quadrilateral, find angle $BCD$."
        ),
        answer="BAD=70, BCD=110", answer_type="multiple_valid",
        accepted_equivalents=["70 and 110", "70, 110"],
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"BOD": 140}, "labels": ["A", "B", "C", "D", "O"], "note": "cyclic quadrilateral ABCD, centre O"}, caption="Circle centre O with cyclic quadrilateral ABCD; angle BOD=140 degrees at the centre, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } BAD = 140^\circ \div 2 = 70^\circ$", explanation="(a) Angle at the centre is twice the angle at the circumference, both standing on arc BD."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } BCD = 180^\circ-70^\circ=110^\circ$", explanation="(b) Angle BAD and angle BCD are opposite angles of the cyclic quadrilateral, so they sum to 180 degrees."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Uses angle at centre = 2 x angle at circumference"),
            MarkSchemePoint(code="A1", marks=1, description="Angle BAD = 70 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Uses opposite angles of a cyclic quadrilateral sum to 180 degrees"),
            MarkSchemePoint(code="A1", marks=1, description="Angle BCD = 110 degrees, using the angle BAD found in (a)"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies angle BAD and angle BCD as the opposite pair (not BAD and ABC)"),
        ],
        common_mistakes=["In part (b), pairing angle BAD with the wrong angle of the quadrilateral (ABC and ADC are the OTHER opposite pair).", "Using the reflex angle at O by mistake instead of the given 140 degrees."],
        teacher_notes="Classic two-theorem-in-one Higher-tier exam question -- chains the centre/circumference theorem into the cyclic-quadrilateral theorem, exactly the multi-part structure real Edexcel circle-theorem questions use.",
        verification_notes=["140/2 = 70; 180-70 = 110."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Tangent is perpendicular to the radius"],
        prerequisites=_PREREQS,
        question=r"$TA$ and $TB$ are tangents to a circle with centre $O$, touching at $A$ and $B$. Angle $ATB=44^\circ$. Find angle $OAB$.",
        answer="22", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {}, "angle_deg": {"ATB": 44}, "labels": ["O", "A", "B", "T"], "note": "OATB is a kite; triangle OAB is isosceles since OA=OB"}, caption="Two tangents TA, TB from external point T, with centre O, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } OAT = \text{Angle } OBT = 90^\circ$", explanation="Each tangent is perpendicular to the radius at its point of contact."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Angle } AOB = 360^\circ-90^\circ-90^\circ-44^\circ=136^\circ$", explanation="Angle sum of quadrilateral OATB."),
            WorkedSolutionStep(step_number=3, work=r"\text{Triangle } OAB \text{ is isosceles, since } OA=OB \text{ (both radii)}.", explanation="This means angle OAB = angle OBA."),
            WorkedSolutionStep(step_number=4, work=r"$\text{Angle } OAB=\dfrac{180^\circ-136^\circ}{2}=22^\circ$", explanation="Angle sum of triangle OAB, split equally between the two equal base angles."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises both tangent-radius angles are 90 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds angle AOB = 136 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Recognises triangle OAB is isosceles (OA=OB, radii)"),
            MarkSchemePoint(code="A1", marks=1, description="Correct method to split the remaining angle equally"),
            MarkSchemePoint(code="A1", marks=1, description="22 degrees"),
        ],
        common_mistakes=["Stopping after finding angle AOB=136 without going on to use the isosceles triangle property.", "Splitting 136 (instead of 180-136) equally between the two base angles."],
        teacher_notes="Chains the tangent-radius theorem with an isosceles-triangle argument -- the kind of 'combine two facts' reasoning Higher-tier papers reward with structured marks even without a single named 'the' theorem to quote.",
        verification_notes=["360-90-90-44 = 136; (180-136)/2 = 22."],
    ),
    _q(
        id="gcse-edexcel-y10-geo-circle-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=9,
        skills=["Tangent is perpendicular to the radius"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=(
            r"$TA$ and $TB$ are tangents to a circle with centre $O$, touching at $A$ and $B$, where angle $ATB=(3x-10)^\circ$ "
            r"and angle $AOB=(2x+40)^\circ$. Find the value of $x$, and hence find angle $ATB$."
        ),
        answer="x=30, angle ATB=80", answer_type="multiple_valid",
        accepted_equivalents=["30 and 80", "x=30, ATB=80"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Angle } OAT = \text{Angle } OBT = 90^\circ$", explanation="Each tangent is perpendicular to the radius at its point of contact."),
            WorkedSolutionStep(step_number=2, work=r"$90+90+(2x+40)+(3x-10)=360$", explanation="Angle sum of quadrilateral OATB equals 360 degrees."),
            WorkedSolutionStep(step_number=3, work=r"$5x+210=360 \Rightarrow x=30$", explanation="Collect like terms and solve the linear equation for x."),
            WorkedSolutionStep(step_number=4, work=r"\text{Angle } ATB = 3(30)-10=80^\circ", explanation="Substitute x=30 back into the expression for angle ATB."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises both tangent-radius angles are 90 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Correct equation formed using the 360-degree angle sum of OATB"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly collects terms to 5x+210=360 (or equivalent)"),
            MarkSchemePoint(code="A1", marks=1, description="x=30"),
            MarkSchemePoint(code="A1", marks=1, description="Substitutes back correctly"),
            MarkSchemePoint(code="A1", marks=1, description="Angle ATB = 80 degrees"),
        ],
        common_mistakes=["Forgetting one of the two 90-degree angles when forming the total-360 equation.", "Finding x but forgetting to go on and find angle ATB, which is what the question actually asks for."],
        teacher_notes="Mastery-level: combines the tangent-radius circle theorem with forming and solving a linear equation from two algebraic angle expressions -- a genuine two-topic connection, not just a harder version of a single theorem.",
        verification_notes=["sympy.solve(Eq(90+90+(2*x+40)+(3*x-10),360), x) -> [30]; angle ATB = 3*30-10 = 80."],
    ),
]
