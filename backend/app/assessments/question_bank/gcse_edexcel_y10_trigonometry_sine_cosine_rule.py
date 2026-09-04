"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Trigonometry ->
Sine and Cosine Rule. Part of the Assessments & Revision START-SMALL
sample. Every numeric answer was independently computed with Python's
math module (and cross-checked with SymPy for the exact cases) before
being hardcoded here -- see tests/test_assessments.py for the repeated,
independent re-derivation.

Original questions written for this app; not copied from any past paper
or the project's DARINE/IGCSE resource folder (used only to confirm
authentic Edexcel command-word/mark-scheme/bearings-question style).
"""
from app.assessments.schemas import DiagramSpec, MarkSchemePoint, Question, WorkedSolutionStep

_CURRICULUM = "GCSE / IGCSE"
_EXAM_BOARD = "Edexcel"
_QUALIFICATION = "IGCSE Mathematics A"
_YEAR = "Year 10"
_COURSE = "Higher"
_TOPIC = "Trigonometry"
_SUBTOPIC = "Sine and Cosine Rule"

_PREREQS = ["Right-angled trigonometry (SOHCAHTOA)", "Rearranging formulae", "Rounding to significant figures / decimal places"]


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


TRIGONOMETRY_SINE_COSINE_RULE: list[Question] = [
    _q(
        id="gcse-edexcel-y10-trig-sinecos-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=3,
        skills=["Finding the area of a triangle with 1/2 ab sin C"],
        prerequisites=_PREREQS,
        question=r"In triangle $ABC$, $a=8\text{ cm}$, $b=10\text{ cm}$, angle $C=50^\circ$. Find the area of the triangle, to 3 significant figures.",
        answer="30.6", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 8, "b": 10}, "included_angle_deg": {"C": 50}, "labels": ["A", "B", "C"]}, caption="Triangle ABC, not to scale, with sides a, b and included angle C marked."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Area}=\tfrac12 ab\sin C$", explanation="Use the area formula with the two given sides and the angle between them."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Area}=\tfrac12(8)(10)\sin 50^\circ = 40\sin 50^\circ$", explanation="Substitute the values."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Area}=30.6\text{ cm}^2\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into Area=1/2 ab sinC"),
            MarkSchemePoint(code="A1", marks=1, description="30.6 cm^2 (3sf)"),
        ],
        common_mistakes=["Using an angle that isn't the included angle between the two given sides.", "Forgetting units (cm^2, not cm) on the final answer."],
        teacher_notes="Entry-level application of the area formula, calculator paper.",
        verification_notes=["0.5*8*10*sin(50 deg) = 30.6418 -> 30.6 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Finding a missing side with the cosine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $PQR$, $q=7\text{ cm}$, $r=9\text{ cm}$, angle $P=60^\circ$. Use the cosine rule to find $p$, giving your answer to 3 significant figures.",
        answer="8.19", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"q": 7, "r": 9}, "included_angle_deg": {"P": 60}, "labels": ["P", "Q", "R"]}, caption="Triangle PQR, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$p^2=q^2+r^2-2qr\cos P$", explanation="Cosine rule for the side opposite the given angle."),
            WorkedSolutionStep(step_number=2, work=r"$p^2=49+81-2(7)(9)\cos 60^\circ = 130-63=67$", explanation="Substitute and simplify (cos 60 deg = 0.5)."),
            WorkedSolutionStep(step_number=3, work=r"$p=\sqrt{67}=8.19\text{ cm}\ (3\text{sf})$", explanation="Square root and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into the cosine rule"),
            MarkSchemePoint(code="A1", marks=1, description="p^2=67 obtained (unrounded)"),
            MarkSchemePoint(code="A1", marks=1, description="p=8.19 cm (3sf)"),
        ],
        common_mistakes=["Forgetting to square-root at the end and giving 67 as the final answer.", "Using +2qr cos P instead of -2qr cos P."],
        teacher_notes="Standard cosine-rule-for-a-side question with a clean cos60=0.5 to reduce arithmetic load at Foundation-of-topic level.",
        verification_notes=["sqrt(49+81-2*7*9*cos(60 deg)) = 8.1854 -> 8.19 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding a missing angle with the cosine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $ABC$, $a=6\text{ cm}$, $b=9\text{ cm}$, $c=11\text{ cm}$. Use the cosine rule to find angle $A$, to 1 decimal place.",
        answer="33.0", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 6, "b": 9, "c": 11}, "labels": ["A", "B", "C"]}, caption="Triangle ABC, not to scale, all three sides given."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\cos A=\dfrac{b^2+c^2-a^2}{2bc}$", explanation="Rearranged cosine rule for finding an angle from three sides."),
            WorkedSolutionStep(step_number=2, work=r"$\cos A=\dfrac{81+121-36}{2(9)(11)}=\dfrac{166}{198}=0.838\ldots$", explanation="Substitute the three side lengths."),
            WorkedSolutionStep(step_number=3, work=r"$A=\cos^{-1}(0.838\ldots)=33.0^\circ\ (1\text{dp})$", explanation="Take the inverse cosine."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into the rearranged cosine rule for an angle"),
            MarkSchemePoint(code="A1", marks=1, description="cos A = 166/198 (or 0.838 to 3sf)"),
            MarkSchemePoint(code="A1", marks=1, description="A = 33.0 degrees (1dp)"),
        ],
        common_mistakes=["Using the 'side' version of the cosine rule instead of rearranging it for an angle.", "Mixing up which side is a (opposite A) when substituting into the formula."],
        teacher_notes="First 'find the angle' cosine-rule question -- students often try to reuse the side formula unrearranged.",
        verification_notes=["cos_A = (81+121-36)/(2*9*11) = 0.838384; acos(0.838384) = 33.0302 deg -> 33.0 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-04",
        difficulty=3, difficulty_label="Challenging",
        question_type="multi_step", calculator_allowed=True,
        marks=5, estimated_minutes=6,
        skills=["The ambiguous case of the sine rule", "Finding a missing side/angle with the sine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $ABC$, angle $B=40^\circ$, $b=10\text{ cm}$, $a=13\text{ cm}$. Find the two possible values of angle $A$, to 1 decimal place.",
        answer="A=56.7 or A=123.3", answer_type="multiple_valid",
        accepted_equivalents=["A = 56.7, 123.3", "56.7 or 123.3"],
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 13, "b": 10}, "angle_deg": {"B": 40}, "labels": ["A", "B", "C"], "note": "ambiguous case: a>b"}, caption="Triangle ABC, not to scale -- since a>b, two triangles are possible."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\dfrac{\sin A}{a}=\dfrac{\sin B}{b} \Rightarrow \sin A=\dfrac{a\sin B}{b}$", explanation="Rearrange the sine rule for sin A."),
            WorkedSolutionStep(step_number=2, work=r"$\sin A=\dfrac{13\sin 40^\circ}{10}=0.8356\ldots$", explanation="Substitute the values."),
            WorkedSolutionStep(step_number=3, work=r"$A=\sin^{-1}(0.8356\ldots)=56.7^\circ\ (1\text{dp})$", explanation="First solution from the calculator's inverse sine."),
            WorkedSolutionStep(step_number=4, work=r"$A=180^\circ-56.7^\circ=123.3^\circ$", explanation="Since a>b, the obtuse angle is also a valid solution -- check: 40+123.3=163.3<180, so a valid triangle exists."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Sine rule correctly set up for angle A"),
            MarkSchemePoint(code="M1", marks=1, description="sin A = 0.836 (or equivalent unrounded value) found"),
            MarkSchemePoint(code="A1", marks=1, description="A = 56.7 degrees (1dp)"),
            MarkSchemePoint(code="M1", marks=1, description="Recognises and uses the second solution 180-A"),
            MarkSchemePoint(code="A1", marks=1, description="A = 123.3 degrees (1dp), with both values given"),
        ],
        common_mistakes=["Only giving the acute answer from the calculator and missing the obtuse second solution.", "Giving 180-A as a second answer even when a<b, where no second triangle actually exists."],
        teacher_notes="Deliberately set with a>b so BOTH solutions are geometrically valid -- tests whether students know when to check for the ambiguous case, not just apply it blindly.",
        verification_notes=["sinA = 13*sin(40deg)/10 = 0.835624; asin -> 56.6809 deg -> 56.7; 180-56.6809=123.3191 -> 123.3; both give valid angle sums (<180) with B=40."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-05",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding a missing side/angle with the sine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $ABC$, angle $A=35^\circ$, angle $B=75^\circ$, $a=6\text{ cm}$. Find the length of side $b$, to 3 significant figures.",
        answer="10.1", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 6}, "angle_deg": {"A": 35, "B": 75}, "labels": ["A", "B", "C"]}, caption="Triangle ABC, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\dfrac{b}{\sin B}=\dfrac{a}{\sin A}$", explanation="Sine rule, side over the sine of its opposite angle."),
            WorkedSolutionStep(step_number=2, work=r"$b=\dfrac{a\sin B}{\sin A}=\dfrac{6\sin 75^\circ}{\sin 35^\circ}$", explanation="Rearrange for b and substitute."),
            WorkedSolutionStep(step_number=3, work=r"$b=10.1\text{ cm}\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Sine rule correctly set up relating b, a, A, B"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranged and substituted"),
            MarkSchemePoint(code="A1", marks=1, description="b = 10.1 cm (3sf)"),
        ],
        common_mistakes=["Pairing b with sin A instead of sin B (mismatching a side with the wrong opposite angle).", "Rounding sin75 and sin35 too early, shifting the 3sf answer."],
        teacher_notes="Standard sine-rule-for-a-side question, no ambiguity since two angles are given directly.",
        verification_notes=["6*sin(75deg)/sin(35deg) = 10.1042 -> 10.1 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding the area of a triangle with 1/2 ab sin C"],
        prerequisites=_PREREQS,
        question=r"In triangle $XYZ$, $x=5\text{ cm}$, $y=7\text{ cm}$, angle $Z=110^\circ$. Find the area of the triangle, to 3 significant figures.",
        answer="16.4", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"x": 5, "y": 7}, "included_angle_deg": {"Z": 110}, "labels": ["X", "Y", "Z"]}, caption="Triangle XYZ, not to scale -- note the obtuse included angle."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\text{Area}=\tfrac12 xy\sin Z$", explanation="Area formula still applies with an obtuse included angle -- sin stays positive between 0 and 180 degrees."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Area}=\tfrac12(5)(7)\sin 110^\circ=17.5\sin 110^\circ$", explanation="Substitute the values."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Area}=16.4\text{ cm}^2\ (3\text{sf})$", explanation="Evaluate and round (sin110 deg is still positive, about 0.940)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into Area=1/2 xy sinZ"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 16.4446... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="16.4 cm^2 (3sf)"),
        ],
        common_mistakes=["Assuming an obtuse angle makes the formula invalid or needs 180-Z substituted instead.", "Calculator in the wrong angle mode (radians instead of degrees), giving a very different value."],
        teacher_notes="Deliberately uses an obtuse included angle to check students trust sin(110 deg) directly rather than 'correcting' it.",
        verification_notes=["0.5*5*7*sin(110deg) = 16.4446 -> 16.4 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="multi_step", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Finding a missing side with the cosine rule", "Finding a missing angle with the sine rule"],
        prerequisites=_PREREQS,
        question=(
            r"In triangle $ABC$, $AB=8\text{ cm}$, $BC=13\text{ cm}$, angle $ABC=95^\circ$. "
            r"(a) Find $AC$, to 3 significant figures. (b) Find angle $BAC$, to 1 decimal place."
        ),
        answer="AC=15.8, angle BAC=54.8", answer_type="multiple_valid",
        accepted_equivalents=["AC=15.8cm, BAC=54.8 degrees", "15.8 and 54.8"],
        diagram=DiagramSpec(kind="triangle", data={"sides": {"AB": 8, "BC": 13}, "included_angle_deg": {"ABC": 95}, "labels": ["A", "B", "C"]}, caption="Triangle ABC, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$AC^2=8^2+13^2-2(8)(13)\cos95^\circ=64+169-208\cos95^\circ$", explanation="(a) Cosine rule, since two sides and the included angle are known."),
            WorkedSolutionStep(step_number=2, work=r"$AC^2\approx251.1 \Rightarrow AC=15.8\text{ cm}\ (3\text{sf})$", explanation="cos95 deg is slightly negative, so this term adds to 233."),
            WorkedSolutionStep(step_number=3, work=r"$\dfrac{\sin(BAC)}{BC}=\dfrac{\sin95^\circ}{AC}$", explanation="(b) Now use the sine rule with the side AC just found."),
            WorkedSolutionStep(step_number=4, work=r"$\sin(BAC)=\dfrac{13\sin95^\circ}{15.8\ldots}=0.817\ldots \Rightarrow BAC=54.8^\circ\ (1\text{dp})$", explanation="Since angle ABC is already obtuse (95 degrees), the other two angles must both be acute, so the inverse sine gives the correct value directly (no ambiguous case here)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct substitution into the cosine rule"),
            MarkSchemePoint(code="A1", marks=1, description="AC^2 = 251 (or better, unrounded)"),
            MarkSchemePoint(code="A1", marks=1, description="AC = 15.8 cm (3sf)"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Sine rule correctly set up using the found value of AC"),
            MarkSchemePoint(code="A1", marks=1, description="angle BAC = 54.8 degrees (1dp)"),
        ],
        common_mistakes=["Using an early, rounded value of AC (e.g. 15.8 instead of the full calculator value) in part (b), causing the final angle to drift outside tolerance.", "Not recognising that since angle B is obtuse, no ambiguous-case check is needed in part (b)."],
        teacher_notes="Two-part cosine-rule-then-sine-rule question, the classic Higher-tier 'use your answer to part (a)' structure -- flag to students that they should carry full calculator precision between parts.",
        verification_notes=["AC = sqrt(64+169-2*8*13*cos(95deg)) = 15.8470 -> 15.8 (3sf); sin(BAC)=13*sin(95deg)/15.8470=0.81718; asin -> 54.8076 deg -> 54.8 (1dp); angle check: 95+54.8+29.9(approx C)=~179.7 within rounding."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="proof", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Finding a missing angle with the cosine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $ABC$, $a=7$, $b=8$, $c=13$. Show that angle $C=120^\circ$.",
        answer="120", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"a": 7, "b": 8, "c": 13}, "labels": ["A", "B", "C"]}, caption="Triangle ABC, not to scale, all three sides given."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$\cos C=\dfrac{a^2+b^2-c^2}{2ab}$", explanation="Rearranged cosine rule for angle C."),
            WorkedSolutionStep(step_number=2, work=r"$\cos C=\dfrac{49+64-169}{2(7)(8)}=\dfrac{-56}{112}=-0.5$", explanation="Substitute the three sides."),
            WorkedSolutionStep(step_number=3, work=r"$C=\cos^{-1}(-0.5)=120^\circ$, as required.", explanation=r"$\cos^{-1}(-0.5)$ is one of the exact-value inverse cosines a Higher-tier student should recognise, or can confirm on a calculator -- this is exact, not rounded."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into the rearranged cosine rule"),
            MarkSchemePoint(code="A1", marks=1, description="cos C = -0.5 obtained exactly"),
            MarkSchemePoint(code="A1", marks=1, description="C = 120 degrees stated, matching the given result"),
        ],
        common_mistakes=["Sign slip on c^2=169 leading to +56/112=0.5 and the wrong acute angle 60 degrees.", "Not recognising that a negative cosine must correspond to an obtuse angle, and 'correcting' the sign."],
        teacher_notes="Exact, non-calculator 'show that' cosine-rule question -- cos(120deg)=-0.5 is a well-known exact value, ideal for the non-calculator paper.",
        verification_notes=["(7**2+8**2-13**2)/(2*7*8) = -56/112 = -0.5 exactly; acos(-0.5) = 120 deg exactly."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-09",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Finding a missing side with the cosine rule"],
        prerequisites=_PREREQS + ["Three-figure bearings"],
        question=(
            r"A ship sails from port $A$ on a bearing of $060^\circ$ for $40\text{ km}$ to point $B$. "
            r"It then changes course and sails on a bearing of $150^\circ$ for $25\text{ km}$ to point $C$. "
            r"(a) Find angle $ABC$. (b) Find the distance $AC$, to 3 significant figures."
        ),
        answer="angle ABC=90, AC=47.2", answer_type="multiple_valid",
        accepted_equivalents=["90 degrees and 47.2km", "ABC=90, AC=47.2"],
        diagram=DiagramSpec(kind="bearings_triangle", data={"legs": {"AB": 40, "BC": 25}, "bearing_from_A_deg": 60, "bearing_from_B_deg": 150, "labels": ["A", "B", "C"]}, caption="Ship's route A to B to C, with bearings marked at A and B."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"The bearing of $A$ from $B$ is $060^\circ+180^\circ=240^\circ$.", explanation="Back-bearings differ from the forward bearing by 180 degrees."),
            WorkedSolutionStep(step_number=2, work=r"Angle $ABC=240^\circ-150^\circ=90^\circ$", explanation="(a) The angle at B, between BA and BC, is the difference between the back-bearing to A and the bearing to C."),
            WorkedSolutionStep(step_number=3, work=r"$AC^2=AB^2+BC^2-2(AB)(BC)\cos(90^\circ)=40^2+25^2-0$", explanation="(b) Apply the cosine rule with the now-known included angle; cos90 deg = 0, so this reduces to Pythagoras' theorem."),
            WorkedSolutionStep(step_number=4, work=r"$AC^2=1600+625=2225 \Rightarrow AC=47.2\text{ km}\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="Back-bearing of A from B correctly found as 240 degrees"),
            MarkSchemePoint(code="B1", marks=1, description="(a) Angle ABC = 90 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Cosine rule (or Pythagoras, having identified the right angle) correctly set up"),
            MarkSchemePoint(code="A1", marks=1, description="AC^2 = 2225 obtained"),
            MarkSchemePoint(code="A1", marks=1, description="AC = 47.2 km (3sf)"),
        ],
        common_mistakes=["Using the bearing 060 directly as the angle at B instead of finding the back-bearing first.", "Forgetting units (km) or mixing them up if distances were given in different units."],
        teacher_notes="Classic Higher-tier bearings + cosine-rule combination -- the included angle happening to be 90 degrees is a deliberate 'gotcha' students should still treat as a general cosine-rule question, not assume from the start.",
        verification_notes=["back-bearing 60+180=240; angle ABC=240-150=90; AC=sqrt(40**2+25**2)=sqrt(2225)=47.1699 -> 47.2 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Finding a missing side/angle with the sine rule", "Finding a missing side with the cosine rule"],
        prerequisites=_PREREQS,
        question=(
            r"In the diagram, $AB=9\text{ cm}$, angle $BAC=40^\circ$, angle $ABC=65^\circ$, and $CD=11\text{ cm}$, "
            r"angle $BCD=80^\circ$, where $B$, $C$ and $D$ form a second triangle sharing side $BC$ with triangle $ABC$. "
            r"(a) Find $BC$, to 3 significant figures. (b) Find $BD$, to 3 significant figures."
        ),
        answer="BC=5.99, BD=11.6", answer_type="multiple_valid",
        accepted_equivalents=["BC=5.99cm, BD=11.6cm", "5.99 and 11.6"],
        diagram=DiagramSpec(
            kind="composite_triangles",
            data={
                "triangle_1": {"sides": {"AB": 9}, "angles_deg": {"BAC": 40, "ABC": 65}, "labels": ["A", "B", "C"]},
                "triangle_2": {"sides": {"CD": 11}, "angle_deg": {"BCD": 80}, "labels": ["B", "C", "D"], "shared_side": "BC"},
            },
            caption="Two triangles ABC and BCD sharing side BC, not to scale.",
        ),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Angle $ACB=180^\circ-40^\circ-65^\circ=75^\circ$", explanation="(a) Angle sum of triangle ABC."),
            WorkedSolutionStep(step_number=2, work=r"$\dfrac{BC}{\sin(BAC)}=\dfrac{AB}{\sin(ACB)} \Rightarrow BC=\dfrac{9\sin40^\circ}{\sin75^\circ}$", explanation="Sine rule in triangle ABC."),
            WorkedSolutionStep(step_number=3, work=r"$BC=5.99\text{ cm}\ (3\text{sf})$", explanation="Evaluate and round -- but keep full precision for part (b)."),
            WorkedSolutionStep(step_number=4, work=r"$BD^2=BC^2+CD^2-2(BC)(CD)\cos(80^\circ)$", explanation="(b) Now use the cosine rule in triangle BCD, using the unrounded value of BC."),
            WorkedSolutionStep(step_number=5, work=r"$BD^2\approx35.9+121-2(5.989)(11)\cos80^\circ \Rightarrow BD=11.6\text{ cm}\ (3\text{sf})$", explanation="Substitute and evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="Angle ACB = 75 degrees found"),
            MarkSchemePoint(code="M1", marks=1, description="(a) Sine rule correctly set up in triangle ABC"),
            MarkSchemePoint(code="A1", marks=1, description="BC = 5.99 cm (3sf)"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Cosine rule correctly set up in triangle BCD, using BC from part (a)"),
            MarkSchemePoint(code="A1", marks=1, description="BD^2 correctly evaluated (unrounded)"),
            MarkSchemePoint(code="A1", marks=1, description="BD = 11.6 cm (3sf)"),
        ],
        common_mistakes=["Using the rounded 5.99 cm instead of full calculator precision for BC when computing BD, drifting the final 3sf answer.", "Applying the sine rule in triangle BCD instead of the cosine rule (only two sides and the included angle are known there, not an angle-side pair)."],
        teacher_notes="Composite two-triangle Higher-tier 'problem-solving' question -- deliberately requires the student to choose sine rule for one triangle and cosine rule for the other, rather than being told which to use.",
        verification_notes=["angleACB=180-40-65=75; BC=9*sin(40deg)/sin(75deg)=5.98916 -> 5.99 (3sf); BD=sqrt(5.98916**2+11**2-2*5.98916*11*cos(80deg))=11.5754 -> 11.6 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-11",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=9,
        skills=["Finding a missing side/angle with the sine rule", "Right-angled trigonometry (SOHCAHTOA)"],
        prerequisites=_PREREQS,
        question=(
            r"A surveyor at point $A$ measures the angle of elevation to the top $T$ of a tower as $28^\circ$. "
            r"She then walks $50\text{ m}$ directly towards the foot of the tower to point $B$ (with $A$, $B$ and "
            r"the foot of the tower in a straight line) and measures the new angle of elevation as $42^\circ$. "
            r"Find the height of the tower, to 3 significant figures."
        ),
        answer="64.9", answer_type="numeric_tolerance",
        diagram=DiagramSpec(
            kind="elevation_problem",
            data={"AB": 50, "elevation_at_A_deg": 28, "elevation_at_B_deg": 42, "labels": ["A", "B", "F (foot of tower)", "T (top of tower)"]},
            caption="A, B and the foot of the tower are collinear; T is directly above the foot of the tower.",
        ),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"In triangle $ABT$: angle $TAB=28^\circ$, angle $ABT=180^\circ-42^\circ=138^\circ$ (angles on a straight line at $B$).", explanation="B lies between A and the tower's foot, so the interior angle ABT is supplementary to the 42-degree elevation angle measured on the far side."),
            WorkedSolutionStep(step_number=2, work=r"Angle $ATB=180^\circ-28^\circ-138^\circ=14^\circ$", explanation="Angle sum of triangle ABT."),
            WorkedSolutionStep(step_number=3, work=r"$\dfrac{BT}{\sin(TAB)}=\dfrac{AB}{\sin(ATB)} \Rightarrow BT=\dfrac{50\sin28^\circ}{\sin14^\circ}$", explanation="Sine rule in triangle ABT gives the slant distance BT."),
            WorkedSolutionStep(step_number=4, work=r"$BT\approx97.0\text{ m}$", explanation="Evaluate (keep full precision for the next step)."),
            WorkedSolutionStep(step_number=5, work=r"Height $=BT\sin42^\circ\approx64.9\text{ m}\ (3\text{sf})$", explanation="In the right-angled triangle formed by B, the tower's foot, and T, the height is opposite the 42-degree angle with hypotenuse BT."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="Angle ABT correctly identified as 138 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Angle ATB correctly found as 14 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Sine rule correctly set up for BT"),
            MarkSchemePoint(code="A1", marks=1, description="BT = 97.0 m (3sf, unrounded value carried forward)"),
            MarkSchemePoint(code="M1", marks=1, description="Right-angled triangle correctly used to find the height from BT"),
            MarkSchemePoint(code="A1", marks=1, description="Height = 64.9 m (3sf)"),
        ],
        common_mistakes=["Using angle ABT=42 degrees directly instead of the correct supplementary interior angle 138 degrees.", "Trying to use the cosine rule for the whole problem instead of recognising the sine-rule-then-right-angle two-stage structure."],
        teacher_notes="Genuine mastery-level connection: sine rule (non-right-angled triangle ABT) feeds into simple right-angled trig for the final height -- exactly the 'unfamiliar context, connects two techniques' style the spec asks for at this level.",
        verification_notes=["angleATB=180-28-138=14; BT=50*sin(28deg)/sin(14deg)=97.0296; height=97.0296*sin(42deg)=64.9255 -> 64.9 (3sf); cross-checked with the closed-form h=AB*tan(a)*tan(b)/(tan(b)-tan(a)) = 64.9255, identical."],
    ),
    _q(
        id="gcse-edexcel-y10-trig-sinecos-12",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding a missing side/angle with the sine rule"],
        prerequisites=_PREREQS,
        question=r"In triangle $DEF$, $d=15\text{ cm}$, angle $E=52^\circ$, angle $F=58^\circ$. Find the length of side $e$, to 3 significant figures.",
        answer="12.6", answer_type="numeric_tolerance",
        diagram=DiagramSpec(kind="triangle", data={"sides": {"d": 15}, "angle_deg": {"E": 52, "F": 58}, "labels": ["D", "E", "F"]}, caption="Triangle DEF, not to scale."),
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Angle $D=180^\circ-52^\circ-58^\circ=70^\circ$", explanation="Angle sum of a triangle -- needed since side d is opposite angle D."),
            WorkedSolutionStep(step_number=2, work=r"$\dfrac{e}{\sin E}=\dfrac{d}{\sin D} \Rightarrow e=\dfrac{15\sin52^\circ}{\sin70^\circ}$", explanation="Sine rule, rearranged for e."),
            WorkedSolutionStep(step_number=3, work=r"$e=12.6\text{ cm}\ (3\text{sf})$", explanation="Evaluate and round."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Angle D correctly found as 70 degrees"),
            MarkSchemePoint(code="M1", marks=1, description="Sine rule correctly set up and rearranged for e"),
            MarkSchemePoint(code="A1", marks=1, description="e = 12.6 cm (3sf)"),
        ],
        common_mistakes=["Forgetting that side d is opposite angle D, and instead pairing d with angle E or F directly.", "Not finding angle D first when it isn't given directly."],
        teacher_notes="Requires the angle-sum step before the sine rule can be applied -- a common source of the 'missing angle' mistake at this level.",
        verification_notes=["D=180-52-58=70; e=15*sin(52deg)/sin(70deg)=12.5788 -> 12.6 (3sf)."],
    ),
]
