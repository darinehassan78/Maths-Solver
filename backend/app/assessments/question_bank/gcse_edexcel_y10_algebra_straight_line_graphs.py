"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Algebra ->
Straight-Line Graphs. Part of the ongoing expansion of the Assessments &
Revision question bank. Every answer below was independently re-derived
with SymPy before being hardcoded here -- see tests/test_assessments.py.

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
_TOPIC = "Algebra"
_SUBTOPIC = "Straight-Line Graphs"

_PREREQS = ["Solving linear equations", "Negative number arithmetic", "Rearranging formulae"]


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


ALGEBRA_STRAIGHT_LINE_GRAPHS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-alg-line-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="short_answer", calculator_allowed=False,
        marks=1, estimated_minutes=1,
        skills=["Finding the gradient and intercept from y=mx+c"],
        prerequisites=_PREREQS,
        question=r"State the gradient of the line $y=2x+7$.",
        answer="2", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"y=mx+c", explanation="In this form, m (the coefficient of x) is always the gradient."),
            WorkedSolutionStep(step_number=2, work=r"\text{Gradient}=2", explanation="Read the coefficient of x directly."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="2")],
        common_mistakes=["Confusing the gradient with the y-intercept (giving 7 instead of 2).", "Not recognising y=mx+c form when the equation isn't in that exact layout."],
        teacher_notes="Direct recall of y=mx+c, the foundation of every other question in this set.",
        verification_notes=["Coefficient of x in y=2x+7 is 2."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Finding the gradient between two points"],
        prerequisites=_PREREQS,
        question=r"Find the gradient of the line joining $(2, 3)$ and $(5, 9)$.",
        answer="2", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Gradient}=\dfrac{y_2-y_1}{x_2-x_1}=\dfrac{9-3}{5-2}", explanation="Change in y divided by change in x, between the two points."),
            WorkedSolutionStep(step_number=2, work=r"$\dfrac{6}{3}=2$", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into the gradient formula"),
            MarkSchemePoint(code="A1", marks=1, description="2"),
        ],
        common_mistakes=["Subtracting the coordinates in the wrong order for x but not y (or vice versa), causing a sign error.", "Dividing change in x by change in y (upside down)."],
        teacher_notes="The gradient-between-two-points formula, the tool every later 'find the equation of a line' question in this set relies on.",
        verification_notes=["Rational(9-3, 5-2) = 2."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Finding the midpoint of a line segment"],
        prerequisites=_PREREQS,
        question=r"Find the midpoint of the line segment joining $(1, 4)$ and $(7, 10)$.",
        answer="(4, 7)", answer_type="multiple_valid",
        accepted_equivalents=["4, 7", "(4,7)"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Midpoint}=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)", explanation="Average the x-coordinates and average the y-coordinates separately."),
            WorkedSolutionStep(step_number=2, work=r"\left(\dfrac{1+7}{2},\ \dfrac{4+10}{2}\right)=(4,7)", explanation="Evaluate each coordinate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct method, averaging both coordinates"),
            MarkSchemePoint(code="A1", marks=1, description="(4, 7)"),
        ],
        common_mistakes=["Finding the DIFFERENCE between coordinates instead of the average.", "Only averaging one coordinate and leaving the other as one of the original values."],
        teacher_notes="Standalone midpoint skill, also needed later for the perpendicular bisector question.",
        verification_notes=["((1+7)/2, (4+10)/2) = (4, 7)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-04",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Finding the equation of a line given a gradient and a point"],
        prerequisites=_PREREQS,
        question=r"Find the equation of the line with gradient $3$ that passes through $(2, 5)$, giving your answer in the form $y=mx+c$.",
        answer="y=3x-1", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$y=3x+c$", explanation="Start with y=mx+c, using the given gradient m=3."),
            WorkedSolutionStep(step_number=2, work=r"$5=3(2)+c \Rightarrow c=-1$", explanation="Substitute the known point (2, 5) to find c."),
            WorkedSolutionStep(step_number=3, work=r"$y=3x-1$", explanation="Write the final equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly starts with y=3x+c"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly substitutes (2,5) to form an equation for c"),
            MarkSchemePoint(code="A1", marks=1, description="y=3x-1"),
        ],
        common_mistakes=["Substituting x and y the wrong way round (using x=5, y=2).", "Sign error solving 5=6+c, giving c=1 instead of c=-1."],
        teacher_notes="The standard 'substitute a known point into y=mx+c' method for finding a line's equation.",
        verification_notes=["sympy.solve(Eq(5, 3*2+c), c) -> [-1]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-05",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Finding the equation of a line through two points"],
        prerequisites=_PREREQS,
        question=r"Find the equation of the line through $(1, 2)$ and $(3, 10)$, giving your answer in the form $y=mx+c$.",
        answer="y=4x-2", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$m=\dfrac{10-2}{3-1}=\dfrac{8}{2}=4$", explanation="Find the gradient between the two points first."),
            WorkedSolutionStep(step_number=2, work=r"$2=4(1)+c \Rightarrow c=-2$", explanation="Substitute either point (here, (1,2)) into y=4x+c to find c."),
            WorkedSolutionStep(step_number=3, work=r"$y=4x-2$", explanation="Write the final equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct gradient found, 4"),
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of a point into y=4x+c"),
            MarkSchemePoint(code="A1", marks=1, description="c=-2 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="y=4x-2"),
        ],
        common_mistakes=["Using the two-point gradient formula upside down.", "Substituting the wrong point, or substituting both points instead of just one."],
        teacher_notes="Combines Q2's gradient skill with Q4's 'find c' method -- the full two-point-to-equation process.",
        verification_notes=["gradient = Rational(10-2,3-1) = 4; sympy.solve(Eq(2, 4*1+c), c) -> [-2]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding the length of a line segment"],
        prerequisites=_PREREQS + ["Finding the hypotenuse with Pythagoras' theorem"],
        question=r"Find the length of the line segment joining $(1, 1)$ and $(4, 5)$.",
        answer="5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Horizontal change}=4-1=3,\quad \text{Vertical change}=5-1=4", explanation="Find how far apart the two points are in each direction -- these form the two shorter sides of a right-angled triangle."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Length}=\sqrt{3^2+4^2}=\sqrt{25}=5$", explanation="Apply Pythagoras' theorem (the distance formula is just Pythagoras applied to coordinates)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct horizontal and vertical changes found (3 and 4)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct use of Pythagoras' theorem"),
            MarkSchemePoint(code="A1", marks=1, description="5"),
        ],
        common_mistakes=["Forgetting to square-root at the end, giving 25 as the final answer.", "Using a 3-4-5 triangle correctly but making an arithmetic slip squaring or adding."],
        teacher_notes="Connects coordinate geometry to Pythagoras' theorem -- a well-disguised 3-4-5 triangle.",
        verification_notes=["sqrt((4-1)**2+(5-1)**2) = sqrt(25) = 5."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="short_answer", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Working with parallel and perpendicular lines"],
        prerequisites=_PREREQS,
        question=r"Find the gradient of a line perpendicular to $y=2x+3$.",
        answer="-1/2", answer_type="fraction_equivalent",
        accepted_equivalents=["-0.5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Perpendicular gradients multiply to give } -1.", explanation="This is the key rule linking perpendicular lines' gradients."),
            WorkedSolutionStep(step_number=2, work=r"$2\times m=-1 \Rightarrow m=-\dfrac12$", explanation="The perpendicular gradient is the negative reciprocal of the original."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="States or uses the negative-reciprocal rule"),
            MarkSchemePoint(code="A1", marks=1, description="-1/2"),
        ],
        common_mistakes=["Giving the negative but not the reciprocal (e.g. -2), or the reciprocal but not the negative (e.g. 1/2).", "Confusing the rule for perpendicular lines with the rule for parallel lines (equal gradients)."],
        teacher_notes="THE key perpendicular-lines rule -- negative reciprocal -- tested in isolation before being applied in later questions.",
        verification_notes=["-1/2 (negative reciprocal of 2)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Working with parallel and perpendicular lines", "Finding the equation of a line given a gradient and a point"],
        prerequisites=_PREREQS,
        question=r"Find the equation of the line perpendicular to $y=2x-1$ that passes through $(4, 3)$, giving your answer in the form $y=mx+c$.",
        answer="y=-0.5x+5", answer_type="algebraic_equivalent",
        accepted_equivalents=["y=-x/2+5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Perpendicular gradient}=-\dfrac12", explanation="Negative reciprocal of the original gradient, 2."),
            WorkedSolutionStep(step_number=2, work=r"$3=-\dfrac12(4)+c \Rightarrow c=5$", explanation="Substitute the point (4,3) into y=-1/2 x+c to find c."),
            WorkedSolutionStep(step_number=3, work=r"$y=-\dfrac12x+5$", explanation="Write the final equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct perpendicular gradient, -1/2"),
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of (4,3) to form an equation for c"),
            MarkSchemePoint(code="A1", marks=1, description="c=5 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="y=-0.5x+5"),
        ],
        common_mistakes=["Using the ORIGINAL gradient (2) instead of the perpendicular gradient when substituting the point.", "Sign error: 3=-2+c instead of 3=-1/2(4)+c=-2+c (these happen to look similar but the -2 must come from -1/2 x 4, not from misreading -1/2 as -2)."],
        teacher_notes="Combines Q7's perpendicular-gradient rule with Q4's 'find c' method into a single multi-step question.",
        verification_notes=["sympy.solve(Eq(3, Rational(-1,2)*4+c), c) -> [5]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Working with parallel and perpendicular lines"],
        prerequisites=_PREREQS,
        question=r"Are the lines $y=3x+2$ and $2y=6x-4$ parallel? Justify your answer.",
        answer="yes, parallel", answer_type="multiple_valid",
        accepted_equivalents=["yes", "parallel"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2y=6x-4 \Rightarrow y=3x-2$", explanation="Rearrange the second equation into y=mx+c form so its gradient can be compared directly."),
            WorkedSolutionStep(step_number=2, work=r"\text{Both lines have gradient } 3.", explanation="Compare the two gradients."),
            WorkedSolutionStep(step_number=3, work=r"\text{Since the gradients are equal, the lines ARE parallel.}", explanation="Parallel lines always have equal gradients."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranges 2y=6x-4 into y=mx+c form"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies both gradients are 3"),
            MarkSchemePoint(code="C1", marks=1, description="Correct conclusion with reasoning: parallel, since gradients are equal"),
        ],
        common_mistakes=["Comparing the equations without rearranging the second one into y=mx+c form first, and incorrectly reading its gradient as 6.", "Giving 'yes' with no justification, losing the communication mark."],
        teacher_notes="Tests whether a line NOT already in y=mx+c form is correctly rearranged before its gradient is compared -- a common source of error.",
        verification_notes=["2y=6x-4 rearranges to y=3x-2; both lines have gradient 3, confirming parallel."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=6, estimated_minutes=8,
        skills=["Finding the midpoint of a line segment", "Working with parallel and perpendicular lines", "Finding the equation of a line given a gradient and a point"],
        prerequisites=_PREREQS,
        question=r"Find the equation of the perpendicular bisector of the line segment joining $(2, 8)$ and $(6, 2)$, giving your answer in the form $y=mx+c$.",
        answer="y=2x/3+7/3", answer_type="algebraic_equivalent",
        accepted_equivalents=["3y=2x+7", "y=(2x+7)/3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Midpoint}=\left(\dfrac{2+6}{2},\dfrac{8+2}{2}\right)=(4,5)", explanation="The perpendicular bisector passes through the midpoint of the segment."),
            WorkedSolutionStep(step_number=2, work=r"\text{Gradient of segment}=\dfrac{2-8}{6-2}=-\dfrac32", explanation="Find the gradient of the ORIGINAL segment first."),
            WorkedSolutionStep(step_number=3, work=r"\text{Perpendicular gradient}=\dfrac23", explanation="Negative reciprocal of -3/2."),
            WorkedSolutionStep(step_number=4, work=r"$5=\dfrac23(4)+c \Rightarrow c=\dfrac73$", explanation="Substitute the midpoint (4,5) into y=2/3 x+c to find c."),
            WorkedSolutionStep(step_number=5, work=r"$y=\dfrac23x+\dfrac73$", explanation="Write the final equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct midpoint (4,5) found"),
            MarkSchemePoint(code="M1", marks=1, description="Correct gradient of the original segment, -3/2"),
            MarkSchemePoint(code="A1", marks=1, description="Correct perpendicular gradient, 2/3"),
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of the midpoint to find c"),
            MarkSchemePoint(code="A1", marks=1, description="c=7/3 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="y=2x/3+7/3 (or an exact equivalent form)"),
        ],
        common_mistakes=["Using the ORIGINAL gradient instead of its perpendicular for the final equation.", "Substituting one of the two ORIGINAL points instead of the midpoint when finding c."],
        teacher_notes="'Perpendicular bisector' combines every skill from this question set into one multi-step exam-style question: midpoint, gradient between two points, the perpendicular rule, and finding an equation from a gradient and a point.",
        verification_notes=["midpoint (4,5); segment gradient=Rational(2-8,6-2)=-3/2; perp gradient=2/3; sympy.solve(Eq(5, Rational(2,3)*4+c), c) -> [7/3]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Working with parallel and perpendicular lines", "Finding the equation of a line given a gradient and a point"],
        prerequisites=_PREREQS,
        question=(
            r"$L_1$ has equation $y=2x-3$. $L_2$ is perpendicular to $L_1$ and passes through $(0, 2)$. "
            r"(a) Find the equation of $L_2$. (b) Find the coordinates of the point where $L_1$ and $L_2$ intersect."
        ),
        answer="L2: y=-0.5x+2, intersection (2,1)", answer_type="multiple_valid",
        accepted_equivalents=["(2,1)", "y=-0.5x+2 and (2,1)"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Perpendicular gradient}=-\dfrac12", explanation="(a) Negative reciprocal of L1's gradient, 2."),
            WorkedSolutionStep(step_number=2, work=r"$L_2: y=-\dfrac12x+2$", explanation="Since L2 passes through (0,2), the y-intercept is already known -- 2."),
            WorkedSolutionStep(step_number=3, work=r"$2x-3=-\dfrac12x+2$", explanation="(b) At the intersection, both equations give the same y, so set them equal."),
            WorkedSolutionStep(step_number=4, work=r"$\dfrac52x=5 \Rightarrow x=2$", explanation="Collect terms and solve for x."),
            WorkedSolutionStep(step_number=5, work=r"$y=2(2)-3=1$", explanation="Substitute back into L1 (or L2) to find y."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct perpendicular gradient, -1/2"),
            MarkSchemePoint(code="A1", marks=1, description="L2: y=-0.5x+2 (using the given point directly as the y-intercept)"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly equates the two equations"),
            MarkSchemePoint(code="A1", marks=1, description="x=2 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="y=1, giving the point (2,1)"),
        ],
        common_mistakes=["Not recognising that (0,2) directly gives the y-intercept of L2, and unnecessarily substituting into y=mx+c to 're-find' c.", "Sign or fraction error collecting 2x-(-1/2 x) as 5/2 x."],
        teacher_notes="Two-part exam-style question: find a perpendicular line, then find where it crosses the original -- the standard 'intersection of two lines' structure.",
        verification_notes=["sympy.solve(Eq(2*x-3, Rational(-1,2)*x+2), x) -> [2]; y=2*2-3=1."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-line-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Working with parallel and perpendicular lines"],
        prerequisites=_PREREQS,
        question=r"Triangle $ABC$ has vertices $A(1, 1)$, $B(5, 3)$ and $C(3, 7)$. Show that the triangle is right-angled at $B$.",
        answer="gradient AB=1/2, gradient BC=-2, product=-1, right angle at B", answer_type="multiple_valid",
        accepted_equivalents=["shown, product=-1", "-1"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Gradient of } AB=\dfrac{3-1}{5-1}=\dfrac12", explanation="Find the gradient of the side leading into B."),
            WorkedSolutionStep(step_number=2, work=r"\text{Gradient of } BC=\dfrac{7-3}{3-5}=-2", explanation="Find the gradient of the side leading out of B."),
            WorkedSolutionStep(step_number=3, work=r"$\dfrac12\times(-2)=-1$", explanation="Multiply the two gradients meeting at B."),
            WorkedSolutionStep(step_number=4, work=r"\text{Since the product is } -1\text{, } AB \perp BC\text{, so the triangle IS right-angled at } B\text{, as required.}", explanation="The negative-reciprocal (product = -1) test for perpendicularity, applied to confirm the geometric claim."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct gradient of AB, 1/2"),
            MarkSchemePoint(code="M1", marks=1, description="Correct gradient of BC, -2"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly multiplies the two gradients to get -1"),
            MarkSchemePoint(code="C1", marks=1, description="Correct concluding statement: product=-1 confirms AB perpendicular to BC, as required"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies that AB and BC are the two sides that MEET at B (not AC, which doesn't touch B)"),
        ],
        common_mistakes=["Testing the wrong pair of sides (e.g. AB and AC) instead of the two sides that actually meet at the vertex named in the question (B).", "Finding the two gradients correctly but not stating the product-equals-negative-one conclusion explicitly, losing the 'show that' communication marks."],
        teacher_notes="Mastery-level: connects coordinate gradients to a geometric proof ('show that... right-angled') -- genuinely different from every earlier question in this set, which only ever asked for a direct calculation, not a justified geometric claim.",
        verification_notes=["gradient AB=Rational(3-1,5-1)=1/2; gradient BC=Rational(7-3,3-5)=-2; product=1/2*-2=-1."],
    ),
]
