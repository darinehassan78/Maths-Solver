"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Algebra ->
Inequalities. Part of the ongoing expansion of the Assessments & Revision
question bank. Every answer below was independently re-derived with
SymPy before being hardcoded here -- see tests/test_assessments.py.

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
_SUBTOPIC = "Inequalities"

_PREREQS = ["Solving linear equations", "Negative number arithmetic"]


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


ALGEBRA_INEQUALITIES: list[Question] = [
    _q(
        id="gcse-edexcel-y10-alg-ineq-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"Solve $x+3<7$.",
        answer="x<4", answer_type="multiple_valid",
        accepted_equivalents=["x < 4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x<7-3$", explanation="Subtract 3 from both sides, exactly as with an equation."),
            WorkedSolutionStep(step_number=2, work=r"$x<4$", explanation="Simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranges to isolate x"),
            MarkSchemePoint(code="A1", marks=1, description="x<4"),
        ],
        common_mistakes=["Writing the answer as an equation (x=4) instead of keeping the inequality sign.", "Flipping the inequality sign when it isn't necessary (no multiplication/division by a negative was involved)."],
        teacher_notes="Simplest possible inequality -- solved exactly like an equation, since only addition/subtraction is involved.",
        verification_notes=["sympy.solve_univariate_inequality(x+3<7, x) -> x<4."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"Solve $2x\geq10$.",
        answer="x>=5", answer_type="multiple_valid",
        accepted_equivalents=["x >= 5", "x≥5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x\geq\dfrac{10}{2}$", explanation="Divide both sides by 2 (a positive number, so the inequality sign stays the same)."),
            WorkedSolutionStep(step_number=2, work=r"$x\geq5$", explanation="Simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly divides both sides by 2"),
            MarkSchemePoint(code="A1", marks=1, description="x>=5"),
        ],
        common_mistakes=["Losing the 'or equal to' part of the sign, writing x>5 instead of x>=5.", "Flipping the inequality unnecessarily when dividing by a POSITIVE number."],
        teacher_notes="Dividing by a positive number -- the sign does NOT flip, setting up the contrast with Q4.",
        verification_notes=["sympy.solve_univariate_inequality(2*x>=10, x) -> x>=5."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-03",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"Solve $3x-2<10$.",
        answer="x<4", answer_type="multiple_valid",
        accepted_equivalents=["x < 4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$3x<12$", explanation="Add 2 to both sides."),
            WorkedSolutionStep(step_number=2, work=r"$x<4$", explanation="Divide both sides by 3 (positive, so the sign is unchanged)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly adds 2 to both sides"),
            MarkSchemePoint(code="A1", marks=1, description="x<4"),
        ],
        common_mistakes=["Dividing before adding, leading to an unnecessary fraction step and a higher chance of error.", "Sign error adding 2 to -2 (getting 3x<8 instead of 3x<12)."],
        teacher_notes="Two-step inequality -- same method as solving a two-step linear equation.",
        verification_notes=["sympy.solve_univariate_inequality(3*x-2<10, x) -> x<4."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-04",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"Solve $-2x>8$.",
        answer="x<-4", answer_type="multiple_valid",
        accepted_equivalents=["x < -4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x<\dfrac{8}{-2}$", explanation="Divide both sides by -2. Dividing by a NEGATIVE number flips the direction of the inequality."),
            WorkedSolutionStep(step_number=2, work=r"$x<-4$", explanation="Simplify -- note the sign flipped from > to <."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly divides both sides by -2"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly flips the inequality sign, giving x<-4 (not x>-4)"),
        ],
        common_mistakes=["Forgetting to flip the inequality sign when dividing by a negative number -- the single most common inequality error at GCSE.", "Flipping the sign but making a sign error on the value itself."],
        teacher_notes="THE key inequality rule tested directly -- dividing by a negative number flips the sign. Deliberately placed right after Q2/Q3, where the sign correctly did NOT flip, for contrast.",
        verification_notes=["sympy.solve_univariate_inequality(-2*x>8, x) -> x<-4."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-05",
        difficulty=2, difficulty_label="Standard",
        question_type="short_answer", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"List all the integer values of $x$ that satisfy $-3\leq x<2$.",
        answer="-3, -2, -1, 0, 1", answer_type="multiple_valid",
        accepted_equivalents=["-3,-2,-1,0,1", "{-3,-2,-1,0,1}"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"-3\leq x<2", explanation="x can equal -3 (the lower bound is included, shown by <=) but must be strictly less than 2 (the upper bound is excluded, shown by <)."),
            WorkedSolutionStep(step_number=2, work=r"-3,\ -2,\ -1,\ 0,\ 1", explanation="List every integer in this range, being careful that 2 itself is NOT included."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies -3 is included and 2 is excluded"),
            MarkSchemePoint(code="A1", marks=1, description="All 5 correct integers listed: -3,-2,-1,0,1"),
        ],
        common_mistakes=["Including 2 in the list, missing that <  (strictly less than) excludes the boundary value.", "Excluding -3, missing that <= includes the boundary value."],
        teacher_notes="Directly tests the distinction between <= (inclusive) and < (exclusive) at each end of a compound inequality.",
        verification_notes=["list(range(-3,2)) = [-3,-2,-1,0,1]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-06",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=r"Solve $-1<2x+3\leq9$.",
        answer="-2<x<=3", answer_type="multiple_valid",
        accepted_equivalents=["-2 < x <= 3", "-2<x≤3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$-4<2x\leq6$", explanation="Subtract 3 from all three parts of the compound inequality."),
            WorkedSolutionStep(step_number=2, work=r"$-2<x\leq3$", explanation="Divide all three parts by 2 (positive, so no signs flip)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly subtracts 3 from all three parts"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly divides all three parts by 2"),
            MarkSchemePoint(code="A1", marks=1, description="-2<x<=3, with both inequality signs correctly preserved"),
        ],
        common_mistakes=["Only performing each operation on one or two of the three parts, not all three.", "Losing track of which end is strict (<) and which is inclusive (<=) after rearranging."],
        teacher_notes="First compound (double) inequality -- every operation must be applied to all three parts simultaneously.",
        verification_notes=["sympy.reduce_inequalities([-1<2*x+3, 2*x+3<=9],[x]) -> -2<x<=3."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS + ["Expanding double brackets"],
        question=r"Solve $3(x-2)\geq x+4$.",
        answer="x>=5", answer_type="multiple_valid",
        accepted_equivalents=["x >= 5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$3x-6\geq x+4$", explanation="Expand the bracket on the left-hand side."),
            WorkedSolutionStep(step_number=2, work=r"$2x\geq10$", explanation="Collect the x terms on one side (subtract x) and the numbers on the other (add 6)."),
            WorkedSolutionStep(step_number=3, work=r"$x\geq5$", explanation="Divide both sides by 2 (positive, so the sign is unchanged)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly expands the bracket"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly collects x terms onto one side"),
            MarkSchemePoint(code="A1", marks=1, description="2x>=10 (or equivalent) obtained"),
            MarkSchemePoint(code="A1", marks=1, description="x>=5"),
        ],
        common_mistakes=["Expanding the bracket incorrectly (e.g. 3x-2 instead of 3x-6).", "Sign error moving x from the right side to the left (writing 4x instead of 2x)."],
        teacher_notes="Combines expanding a bracket with solving an inequality with x on both sides -- the same method as the equivalent equation, just tracking the inequality sign throughout.",
        verification_notes=["sympy.solve_univariate_inequality(3*(x-2)>=x+4, x) -> x>=5."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Solving a quadratic inequality"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=r"Solve $x^2-9\leq0$.",
        answer="-3<=x<=3", answer_type="multiple_valid",
        accepted_equivalents=["-3 <= x <= 3", "-3≤x≤3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(x-3)(x+3)\leq0$", explanation="Factorise the quadratic (difference of two squares) to find the critical values, x=3 and x=-3."),
            WorkedSolutionStep(step_number=2, work=r"\text{The graph } y=x^2-9 \text{ is a positive parabola, so it is } \leq0 \text{ BETWEEN its roots.}", explanation="Sketch or picture the parabola: it dips below the x-axis between its two roots."),
            WorkedSolutionStep(step_number=3, work=r"$-3\leq x\leq3$", explanation="State the solution as the region between the two critical values, inclusive."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorises to find critical values x=3 and x=-3"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the parabola opens upwards (positive x^2 coefficient)"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies the solution is BETWEEN the roots (since <=0)"),
            MarkSchemePoint(code="A1", marks=1, description="-3<=x<=3, with both inequality signs correct"),
        ],
        common_mistakes=["Treating this exactly like solving an equation and giving x=3, x=-3 as the final answer instead of a range.", "Choosing the region OUTSIDE the roots (x<=-3 or x>=3) instead of between them -- this is the opposite region, which would be correct for x^2-9>=0 instead."],
        teacher_notes="First quadratic inequality -- the critical new idea versus a linear inequality is that the solution is a RANGE bounded by two critical values, and choosing the correct side requires picturing the parabola's shape.",
        verification_notes=["sympy.solve_univariate_inequality(x**2-9<=0, x) -> -3<=x<=3."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=5, estimated_minutes=6,
        skills=["Solving a quadratic inequality"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=r"Solve $x^2-5x+6>0$.",
        answer="x<2 or x>3", answer_type="multiple_valid",
        accepted_equivalents=["x < 2 or x > 3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(x-2)(x-3)>0$", explanation="Factorise to find the critical values, x=2 and x=3."),
            WorkedSolutionStep(step_number=2, work=r"\text{The graph } y=x^2-5x+6 \text{ is a positive parabola, so it is } >0 \text{ OUTSIDE its roots.}", explanation="Sketch or picture the parabola: it is above the x-axis everywhere except between its two roots."),
            WorkedSolutionStep(step_number=3, work=r"$x<2 \text{ or } x>3$", explanation="State the solution as the two regions outside the roots -- this is NOT a single combined range."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorises to find critical values x=2 and x=3"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the parabola opens upwards"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies the solution is OUTSIDE the roots (since >0)"),
            MarkSchemePoint(code="A1", marks=1, description="x<2 correctly stated as one part of the solution"),
            MarkSchemePoint(code="A1", marks=1, description="x>3 correctly stated as the other part, joined with 'or' (not 'and')"),
        ],
        common_mistakes=["Writing '2<x<3' or '3<x<2', incorrectly combining the two separate regions into one impossible or wrong range.", "Choosing the region BETWEEN the roots instead of outside them -- the opposite of what >0 requires here."],
        teacher_notes="Direct counterpart to Q8 -- same factorising method, but the OUTSIDE-the-roots case (>0 for an upward parabola) rather than the BETWEEN-the-roots case (<=0), reinforcing that the direction of the inequality changes which region is correct.",
        verification_notes=["sympy.solve_univariate_inequality(x**2-5*x+6>0, x) -> (x<2) or (x>3)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=4, estimated_minutes=6,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=(
            r"A rectangle has length $x$ metres and width $(x-2)$ metres. The perimeter of the rectangle is at most $24\text{ m}$. "
            r"Form and solve an inequality to find the maximum possible value of $x$."
        ),
        answer="x<=7", answer_type="multiple_valid",
        accepted_equivalents=["x <= 7"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P=2(x+(x-2))=4x-4$", explanation="Form an expression for the perimeter in terms of x."),
            WorkedSolutionStep(step_number=2, work=r"$4x-4\leq24$", explanation="'At most 24' translates to <= 24."),
            WorkedSolutionStep(step_number=3, work=r"$4x\leq28 \Rightarrow x\leq7$", explanation="Add 4, then divide by 4 (positive, so the sign is unchanged)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct perimeter expression, 4x-4, formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly translates 'at most' as <="),
            MarkSchemePoint(code="A1", marks=1, description="Correctly rearranges to 4x<=28 (or equivalent)"),
            MarkSchemePoint(code="A1", marks=1, description="x<=7"),
        ],
        common_mistakes=["Translating 'at most' as < instead of <= (the boundary value IS allowed).", "Forming the perimeter incorrectly, e.g. forgetting to double, or using x+(x-2) without the factor of 2."],
        teacher_notes="Exam-style question requiring both forming an expression from a geometric context AND correctly translating 'at most' into the right inequality symbol.",
        verification_notes=["sympy.solve_univariate_inequality(4*x-4<=24, x) -> x<=7."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Solving a linear inequality"],
        prerequisites=_PREREQS,
        question=(
            r"Solve the inequalities $2x-1<9$ and $3x+2\geq11$. Hence list all the integer values of $x$ "
            r"that satisfy BOTH inequalities."
        ),
        answer="x=3, 4", answer_type="multiple_valid",
        accepted_equivalents=["3 and 4", "3,4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2x-1<9 \Rightarrow 2x<10 \Rightarrow x<5$", explanation="Solve the first inequality independently."),
            WorkedSolutionStep(step_number=2, work=r"$3x+2\geq11 \Rightarrow 3x\geq9 \Rightarrow x\geq3$", explanation="Solve the second inequality independently."),
            WorkedSolutionStep(step_number=3, work=r"$3\leq x<5$", explanation="Combine both conditions: x must satisfy BOTH, giving the overlap of the two solution sets."),
            WorkedSolutionStep(step_number=4, work=r"$x=3 \text{ or } x=4$", explanation="List the integers within this combined range."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="First inequality correctly solved, x<5"),
            MarkSchemePoint(code="M1", marks=1, description="Second inequality correctly solved, x>=3"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly combines to 3<=x<5"),
            MarkSchemePoint(code="A1", marks=1, description="x=3 correctly listed"),
            MarkSchemePoint(code="A1", marks=1, description="x=4 correctly listed"),
        ],
        common_mistakes=["Solving only one of the two inequalities and stopping there.", "Including x=5 in the final list, missing that the first inequality is strict (< , not <=)."],
        teacher_notes="Two separate inequalities to solve and combine -- students must recognise 'BOTH' means finding the overlap (intersection) of the two solution sets, not the union.",
        verification_notes=["sympy.reduce_inequalities([2*x-1<9, 3*x+2>=11],[x]) -> 3<=x<5; integers: 3,4."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-ineq-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Solving a quadratic inequality"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=(
            r"A rectangle has length $(x+3)$ metres and width $x$ metres, where $x>0$. "
            r"The area of the rectangle is at least $40\text{ m}^2$. Find the possible values of $x$."
        ),
        answer="x>=5", answer_type="multiple_valid",
        accepted_equivalents=["x >= 5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x(x+3)\geq40$", explanation="Form an inequality from the area condition (length x width, at least 40)."),
            WorkedSolutionStep(step_number=2, work=r"$x^2+3x-40\geq0$", explanation="Rearrange into standard quadratic-inequality form."),
            WorkedSolutionStep(step_number=3, work=r"$(x+8)(x-5)\geq0 \Rightarrow x\leq-8 \text{ or } x\geq5$", explanation="Factorise to find critical values -8 and 5; since the parabola opens upwards and we need >=0, the solution is OUTSIDE the roots."),
            WorkedSolutionStep(step_number=4, work=r"\text{Since } x>0 \text{ (a width must be positive), the } x\leq-8 \text{ branch is impossible.}", explanation="Apply the context restriction to discard the algebraically-valid but physically meaningless branch."),
            WorkedSolutionStep(step_number=5, work=r"$x\geq5$", explanation="State the final, context-appropriate answer."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct inequality x(x+3)>=40 formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranged to x^2+3x-40>=0"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorised to find critical values -8 and 5"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies the OUTSIDE-the-roots solution, x<=-8 or x>=5"),
            MarkSchemePoint(code="C1", marks=1, description="Correctly rejects x<=-8 using the context (x>0, a width must be positive)"),
            MarkSchemePoint(code="A1", marks=1, description="x>=5"),
        ],
        common_mistakes=["Giving both branches (x<=-8 or x>=5) as the final answer without applying the x>0 context restriction.", "Choosing the BETWEEN-the-roots region (-8<=x<=5) by mistake, the opposite of what >=0 with an upward parabola requires."],
        teacher_notes="Mastery-level: combines forming a quadratic inequality from a geometric context (mirroring the quadratic-equations topic's Q10) with correctly applying a real-world restriction to discard one algebraically valid branch -- genuinely connects two different skills from across the question bank.",
        verification_notes=["sympy.solve_univariate_inequality(x**2+3*x-40>=0, x) -> x<=-8 or x>=5; x>0 rules out the first branch."],
    ),
]
