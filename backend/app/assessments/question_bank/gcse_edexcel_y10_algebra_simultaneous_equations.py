"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Algebra ->
Simultaneous Equations. Part of the ongoing expansion of the Assessments &
Revision question bank beyond the original START-SMALL sample (Algebra/
Quadratic Equations, Trigonometry/Sine and Cosine Rule, Number/Indices and
Surds). Every numeric answer below was independently re-derived with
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
_SUBTOPIC = "Simultaneous Equations"

_PREREQS = ["Solving linear equations", "Expanding double brackets", "Rearranging formulae"]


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


ALGEBRA_SIMULTANEOUS_EQUATIONS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-alg-simeq-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Solving linear simultaneous equations by elimination"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $x+y=7$ and $x-y=3$.",
        answer="x=5, y=2", answer_type="multiple_valid",
        accepted_equivalents=["x=5 y=2", "5, 2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2x=10$", explanation="Add the two equations -- the y terms cancel since one is +y and the other -y."),
            WorkedSolutionStep(step_number=2, work=r"$x=5$", explanation="Divide by 2."),
            WorkedSolutionStep(step_number=3, work=r"$5+y=7 \Rightarrow y=2$", explanation="Substitute x=5 back into the first equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly adds the equations to eliminate y"),
            MarkSchemePoint(code="A1", marks=1, description="x=5 and y=2, both stated"),
        ],
        common_mistakes=["Subtracting instead of adding, which does not eliminate y here.", "Finding x but forgetting to substitute back to find y."],
        teacher_notes="The simplest possible elimination case -- coefficients of y are already +1 and -1.",
        verification_notes=["sympy.solve([Eq(x+y,7), Eq(x-y,3)],[x,y]) -> {x:5, y:2}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=3,
        skills=["Solving linear simultaneous equations by substitution"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $2x+y=9$ and $y=x+3$.",
        answer="x=2, y=5", answer_type="multiple_valid",
        accepted_equivalents=["x=2 y=5", "2, 5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2x+(x+3)=9$", explanation="Substitute y=x+3 directly into the first equation."),
            WorkedSolutionStep(step_number=2, work=r"$3x+3=9 \Rightarrow x=2$", explanation="Simplify and solve for x."),
            WorkedSolutionStep(step_number=3, work=r"$y=2+3=5$", explanation="Substitute x=2 back into y=x+3."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of y=x+3 into the other equation"),
            MarkSchemePoint(code="A1", marks=1, description="x=2 and y=5, both stated"),
        ],
        common_mistakes=["Substituting into the wrong equation.", "Sign error expanding 2x+(x+3)."],
        teacher_notes="y is already the subject in the second equation -- the natural cue to use substitution rather than elimination.",
        verification_notes=["sympy.solve([Eq(2*x+y,9), Eq(y,x+3)],[x,y]) -> {x:2, y:5}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Solving linear simultaneous equations by elimination"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $3x+2y=16$ and $x-2y=0$.",
        answer="x=4, y=2", answer_type="multiple_valid",
        accepted_equivalents=["x=4 y=2", "4, 2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$4x=16$", explanation="Add the two equations -- the y terms cancel (+2y and -2y)."),
            WorkedSolutionStep(step_number=2, work=r"$x=4$", explanation="Divide by 4."),
            WorkedSolutionStep(step_number=3, work=r"$4-2y=0 \Rightarrow y=2$", explanation="Substitute x=4 into the second equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly adds the equations to eliminate y"),
            MarkSchemePoint(code="A1", marks=1, description="x=4"),
            MarkSchemePoint(code="A1", marks=1, description="y=2"),
        ],
        common_mistakes=["Not spotting that adding (rather than subtracting) eliminates y here.", "Sign error solving 4-2y=0."],
        teacher_notes="Both y-coefficients already have opposite signs -- a clean introduction to 'add when signs differ'.",
        verification_notes=["sympy.solve([Eq(3*x+2*y,16), Eq(x-2*y,0)],[x,y]) -> {x:4, y:2}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-04",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Solving linear simultaneous equations by elimination"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $5x-3y=11$ and $2x+3y=17$.",
        answer="x=4, y=3", answer_type="multiple_valid",
        accepted_equivalents=["x=4 y=3", "4, 3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$7x=28$", explanation="Add the two equations -- the y terms cancel (-3y and +3y)."),
            WorkedSolutionStep(step_number=2, work=r"$x=4$", explanation="Divide by 7."),
            WorkedSolutionStep(step_number=3, work=r"$2(4)+3y=17 \Rightarrow y=3$", explanation="Substitute x=4 into the second equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly adds the equations to eliminate y"),
            MarkSchemePoint(code="A1", marks=1, description="x=4"),
            MarkSchemePoint(code="A1", marks=1, description="y=3"),
        ],
        common_mistakes=["Subtracting instead of adding, which doubles the y term instead of cancelling it.", "Arithmetic slip dividing 28 by 7."],
        teacher_notes="Matching coefficients (3y) with opposite signs already -- no scaling needed before eliminating.",
        verification_notes=["sympy.solve([Eq(5*x-3*y,11), Eq(2*x+3*y,17)],[x,y]) -> {x:4, y:3}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-05",
        difficulty=2, difficulty_label="Standard",
        question_type="word_problem", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Forming simultaneous equations from a worded context"],
        prerequisites=_PREREQS,
        question="Two numbers have a sum of 15 and a difference of 3. Find the two numbers.",
        answer="9 and 6", answer_type="multiple_valid",
        accepted_equivalents=["x=9, y=6", "6 and 9"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x+y=15,\quad x-y=3$", explanation="Let the numbers be x and y and translate each fact into an equation."),
            WorkedSolutionStep(step_number=2, work=r"$2x=18 \Rightarrow x=9$", explanation="Add the two equations."),
            WorkedSolutionStep(step_number=3, work=r"$9+y=15 \Rightarrow y=6$", explanation="Substitute back."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Both equations correctly formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly solved by elimination"),
            MarkSchemePoint(code="A1", marks=1, description="9 and 6"),
        ],
        common_mistakes=["Forming 'difference of 3' as y-x=3 and then getting a negative value for what should be the larger number, without noticing the inconsistency.", "Only giving one of the two numbers."],
        teacher_notes="Classic 'translate words into two equations' Foundation-to-Standard bridge question.",
        verification_notes=["sympy.solve([Eq(x+y,15), Eq(x-y,3)],[x,y]) -> {x:9, y:6}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Solving linear simultaneous equations by elimination"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $4x+y=10$ and $2x+y=4$.",
        answer="x=3, y=-2", answer_type="multiple_valid",
        accepted_equivalents=["x=3 y=-2", "3, -2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2x=6$", explanation="Subtract the second equation from the first -- the y terms cancel since both are +y."),
            WorkedSolutionStep(step_number=2, work=r"$x=3$", explanation="Divide by 2."),
            WorkedSolutionStep(step_number=3, work=r"$2(3)+y=4 \Rightarrow y=-2$", explanation="Substitute x=3 into the second equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly subtracts to eliminate y"),
            MarkSchemePoint(code="A1", marks=1, description="x=3"),
            MarkSchemePoint(code="A1", marks=1, description="y=-2"),
        ],
        common_mistakes=["Adding instead of subtracting when both y-coefficients have the SAME sign (this doubles y instead of eliminating it).", "Sign error solving 6+y=4."],
        teacher_notes="Deliberately has matching (not opposite) y-coefficients -- tests 'subtract when signs match' as the counterpart to Q3/Q4.",
        verification_notes=["sympy.solve([Eq(4*x+y,10), Eq(2*x+y,4)],[x,y]) -> {x:3, y:-2}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Solving linear simultaneous equations by elimination"],
        prerequisites=_PREREQS,
        question=r"Solve the simultaneous equations $2x+3y=13$ and $3x-y=3$.",
        answer="x=2, y=3", answer_type="multiple_valid",
        accepted_equivalents=["x=2 y=3", "2, 3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$9x-3y=9$", explanation="Multiply the second equation by 3 so the y-coefficients match in size (3y and -3y)."),
            WorkedSolutionStep(step_number=2, work=r"$11x=22$", explanation="Add this to the first equation -- the y terms now cancel."),
            WorkedSolutionStep(step_number=3, work=r"$x=2$", explanation="Divide by 11."),
            WorkedSolutionStep(step_number=4, work=r"$3(2)-y=3 \Rightarrow y=3$", explanation="Substitute x=2 into the second (original) equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly scales one equation so a variable's coefficients match"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly eliminates that variable"),
            MarkSchemePoint(code="A1", marks=1, description="x=2"),
            MarkSchemePoint(code="A1", marks=1, description="y=3"),
        ],
        common_mistakes=["Scaling only one side of the equation (multiplying the LHS but not the RHS) when multiplying through by 3.", "Substituting x=2 into the SCALED equation instead of an original one (still valid, but a common source of arithmetic slips)."],
        teacher_notes="First 'genuine' elimination question requiring a scaling step first -- no coefficient already matches.",
        verification_notes=["sympy.solve([Eq(2*x+3*y,13), Eq(3*x-y,3)],[x,y]) -> {x:2, y:3}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=5, estimated_minutes=6,
        skills=["Solving linear-quadratic simultaneous equations"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=r"Solve the simultaneous equations $y=x+1$ and $y=x^2-5$.",
        answer="(3, 4) and (-2, -1)", answer_type="multiple_valid",
        accepted_equivalents=["x=3,y=4 or x=-2,y=-1", "(-2,-1) and (3,4)"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x^2-5=x+1$", explanation="Both expressions equal y, so set them equal to each other."),
            WorkedSolutionStep(step_number=2, work=r"$x^2-x-6=0$", explanation="Rearrange into standard quadratic form."),
            WorkedSolutionStep(step_number=3, work=r"$(x-3)(x+2)=0 \Rightarrow x=3 \text{ or } x=-2$", explanation="Factorise and solve."),
            WorkedSolutionStep(step_number=4, work=r"$x=3 \Rightarrow y=4;\quad x=-2 \Rightarrow y=-1$", explanation="Substitute each x value into y=x+1 (the simpler, linear equation) to find the matching y."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly equates the two expressions for y"),
            MarkSchemePoint(code="M1", marks=1, description="Rearranged to x^2-x-6=0"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorised/solved to x=3 or x=-2"),
            MarkSchemePoint(code="A1", marks=1, description="First pair (3, 4)"),
            MarkSchemePoint(code="A1", marks=1, description="Second pair (-2, -1)"),
        ],
        common_mistakes=["Substituting x back into the QUADRATIC equation instead of the simpler linear one, risking an arithmetic slip.", "Only giving one of the two solution pairs.", "Mismatching x and y values across the two pairs."],
        teacher_notes="First linear-quadratic simultaneous question -- the key new idea (equate both expressions for y) versus the purely linear questions above.",
        verification_notes=["sympy.solve([Eq(y,x+1), Eq(y,x**2-5)],[x,y]) -> [(-2,-1), (3,4)]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="word_problem", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Forming simultaneous equations from a worded context"],
        prerequisites=_PREREQS,
        question="3 pens and 2 rulers cost £5.50. 5 pens and 2 rulers cost £8.50. Find the cost of one pen and the cost of one ruler.",
        answer="pen=£1.50, ruler=£0.50", answer_type="multiple_valid",
        accepted_equivalents=["1.5 and 0.5", "pen 1.50 ruler 0.50"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$3p+2r=5.50,\quad 5p+2r=8.50$", explanation="Let a pen cost £p and a ruler cost £r."),
            WorkedSolutionStep(step_number=2, work=r"$2p=3.00$", explanation="Subtract the first equation from the second -- the r terms cancel (both +2r)."),
            WorkedSolutionStep(step_number=3, work=r"$p=1.50$", explanation="Divide by 2."),
            WorkedSolutionStep(step_number=4, work=r"$3(1.50)+2r=5.50 \Rightarrow r=0.50$", explanation="Substitute p=1.50 into the first equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Both equations correctly formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly eliminates r by subtracting"),
            MarkSchemePoint(code="A1", marks=1, description="Pen = £1.50"),
            MarkSchemePoint(code="A1", marks=1, description="Ruler = £0.50"),
        ],
        common_mistakes=["Adding the equations instead of subtracting (both have +2r, so subtracting is needed to eliminate it).", "Forgetting the £ / giving the answer as 150 and 50 pence without the decimal point."],
        teacher_notes="Real-money context reinforces reading which operation eliminates a variable when both coefficients already match in sign.",
        verification_notes=["sympy.solve([Eq(3*p+2*r, Rational(550,100)), Eq(5*p+2*r, Rational(850,100))],[p,r]) -> {p: 3/2, r: 1/2}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Solving linear-quadratic simultaneous equations"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=r"Solve the simultaneous equations $y=x^2$ and $y=5x-4$.",
        answer="(1, 1) and (4, 16)", answer_type="multiple_valid",
        accepted_equivalents=["x=1,y=1 or x=4,y=16", "(1,1) and (4,16)"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x^2=5x-4$", explanation="Both expressions equal y, so equate them."),
            WorkedSolutionStep(step_number=2, work=r"$x^2-5x+4=0$", explanation="Rearrange into standard quadratic form."),
            WorkedSolutionStep(step_number=3, work=r"$(x-1)(x-4)=0 \Rightarrow x=1 \text{ or } x=4$", explanation="Factorise and solve."),
            WorkedSolutionStep(step_number=4, work=r"$x=1 \Rightarrow y=1;\quad x=4 \Rightarrow y=16$", explanation="Substitute into y=x^2 (or the linear equation -- both give the same result) to find each y."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly equates the two expressions for y"),
            MarkSchemePoint(code="M1", marks=1, description="Rearranged to x^2-5x+4=0"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorised/solved to x=1 or x=4"),
            MarkSchemePoint(code="A1", marks=1, description="First pair (1, 1)"),
            MarkSchemePoint(code="A1", marks=1, description="Second pair (4, 16)"),
        ],
        common_mistakes=["Sign error rearranging x^2=5x-4 to standard form (writing -5x-4 instead of -5x+4).", "Pairing x=1 with y=16 or vice versa by substituting into the wrong equation."],
        teacher_notes="Exam-style non-calculator linear-quadratic question with a genuinely quadratic (not linear) y=x^2 curve rather than a shifted quadratic -- the cleanest version of this skill.",
        verification_notes=["sympy.solve([Eq(y,x**2), Eq(y,5*x-4)],[x,y]) -> [(1,1), (4,16)]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Forming simultaneous equations from a worded context"],
        prerequisites=_PREREQS,
        question=(
            r"At a cinema, 2 adult tickets and 3 child tickets cost £28 in total. "
            r"4 adult tickets and 1 child ticket cost £36 in total. "
            r"Form and solve a pair of simultaneous equations to find the cost of one adult ticket and one child ticket."
        ),
        answer="adult=£8, child=£4", answer_type="multiple_valid",
        accepted_equivalents=["8 and 4", "adult 8 child 4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2a+3c=28,\quad 4a+c=36$", explanation="Let an adult ticket cost £a and a child ticket cost £c."),
            WorkedSolutionStep(step_number=2, work=r"$12a+3c=108$", explanation="Multiply the second equation by 3 so the c-coefficients match (3c in both)."),
            WorkedSolutionStep(step_number=3, work=r"$10a=80 \Rightarrow a=8$", explanation="Subtract the first equation from this to eliminate c, then solve."),
            WorkedSolutionStep(step_number=4, work=r"$4(8)+c=36 \Rightarrow c=4$", explanation="Substitute a=8 into the second (original) equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Both equations correctly formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly scales one equation to match a coefficient"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly eliminates a variable"),
            MarkSchemePoint(code="A1", marks=1, description="Adult ticket = £8"),
            MarkSchemePoint(code="A1", marks=1, description="Child ticket = £4"),
        ],
        common_mistakes=["Scaling the equation but forgetting to scale the constant term (108) as well as both coefficients.", "Mixing up which price is the adult ticket and which is the child ticket in the final answer."],
        teacher_notes="Realistic multi-step 'form two equations, scale, eliminate' Higher-tier exam question -- the full process end to end.",
        verification_notes=["sympy.solve([Eq(2*a+3*c,28), Eq(4*a+c,36)],[a,c]) -> {a:8, c:4}."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-simeq-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Forming simultaneous equations from a worded context"],
        prerequisites=_PREREQS,
        question=(
            r"A rectangle has length $L$ cm and width $W$ cm, with perimeter $34\text{ cm}$. "
            r"When the length is increased by 3 cm and the width is decreased by 2 cm, the rectangle becomes a square. "
            r"Find the original length and width."
        ),
        answer="L=6, W=11", answer_type="multiple_valid",
        accepted_equivalents=["length=6, width=11", "6 and 11"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2(L+W)=34 \Rightarrow L+W=17$", explanation="Translate the perimeter fact into an equation."),
            WorkedSolutionStep(step_number=2, work=r"$L+3=W-2$", explanation="'Becomes a square' means the new length equals the new width -- this is the second, hidden equation."),
            WorkedSolutionStep(step_number=3, work=r"$L-W=-5$", explanation="Rearrange the square condition into the same L, W form as the first equation."),
            WorkedSolutionStep(step_number=4, work=r"$2L=12 \Rightarrow L=6$", explanation="Add the two equations (L+W=17 and L-W=-5) to eliminate W."),
            WorkedSolutionStep(step_number=5, work=r"$6+W=17 \Rightarrow W=11$", explanation="Substitute L=6 back into L+W=17."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Perimeter equation L+W=17 correctly formed"),
            MarkSchemePoint(code="M1", marks=1, description="'Becomes a square' correctly translated into L+3=W-2"),
            MarkSchemePoint(code="M1", marks=1, description="Rearranged into L-W=-5 (or equivalent)"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly eliminated a variable"),
            MarkSchemePoint(code="A1", marks=1, description="L=6"),
            MarkSchemePoint(code="A1", marks=1, description="W=11"),
        ],
        common_mistakes=["Only using the perimeter fact and not realising 'becomes a square' is a second, independent equation.", "Setting up the square condition backwards, e.g. L-3=W+2."],
        teacher_notes="Mastery-level: the second equation is hidden inside a geometric description ('becomes a square') rather than stated as a number -- genuinely tests whether a student can spot that a described condition IS an equation.",
        verification_notes=["sympy.solve([Eq(L+W,17), Eq(L+3,W-2)],[L,W]) -> {L:6, W:11}."],
    ),
]
