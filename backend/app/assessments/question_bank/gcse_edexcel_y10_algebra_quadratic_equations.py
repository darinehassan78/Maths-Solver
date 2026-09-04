"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Algebra ->
Quadratic Equations. Part of the Assessments & Revision START-SMALL sample
(see app/assessments/curriculum_map.py). Every numeric answer below was
independently re-derived with SymPy before being hardcoded here -- see
tests/test_assessments.py, which repeats every one of those derivations
itself rather than trusting this file's comments.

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
_SUBTOPIC = "Quadratic Equations"

_PREREQS = ["Expanding double brackets", "Solving linear equations", "Negative number arithmetic"]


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


ALGEBRA_QUADRATIC_EQUATIONS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-alg-quad-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="short_answer", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Solving a difference-of-two-squares quadratic"],
        prerequisites=_PREREQS,
        question=r"Solve $x^2 - 9 = 0$.",
        answer="x=3 or x=-3", answer_type="multiple_valid",
        accepted_equivalents=["x = -3, 3", "x=-3 or x=3", "3 or -3"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x^2 = 9$", explanation="Add 9 to both sides."),
            WorkedSolutionStep(step_number=2, work=r"$x = \pm\sqrt{9}$", explanation="Take the square root of both sides -- remember both signs."),
            WorkedSolutionStep(step_number=3, work=r"$x = 3 \text{ or } x = -3$", explanation="Evaluate the square root."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="x = 3"),
            MarkSchemePoint(code="B1", marks=1, description="x = -3"),
        ],
        common_mistakes=["Only giving the positive root and forgetting x=-3.", "Trying to factorise unnecessarily instead of using the square-root shortcut."],
        teacher_notes="A quick foundation check that students remember the +/- when square-rooting both sides.",
        verification_notes=["sympy.solve(x**2-9,x) -> [-3, 3]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Factorising a quadratic with a=1"],
        prerequisites=_PREREQS,
        question=r"Factorise $x^2 + 7x + 10$.",
        answer="(x+2)(x+5)", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work="Find two numbers that multiply to give 10 and add to give 7.", explanation="2 and 5 satisfy both conditions."),
            WorkedSolutionStep(step_number=2, work=r"$(x+2)(x+5)$", explanation="Write as two brackets using those numbers."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct pair of factors of 10 that sum to 7 identified"),
            MarkSchemePoint(code="A1", marks=1, description="(x+2)(x+5)"),
        ],
        common_mistakes=["Picking factors of 10 that multiply correctly but don't sum to 7 (e.g. 1 and 10).", "Sign errors when 10 or 7 is negative in similar questions."],
        teacher_notes="Standard product-sum factorising, a=1.",
        verification_notes=["sympy.factor(x**2+7*x+10) -> (x+2)*(x+5)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=3, estimated_minutes=3,
        skills=["Solving a quadratic by factorising", "Factorising a quadratic with a=1"],
        prerequisites=_PREREQS,
        question=r"Solve $x^2 + 5x + 6 = 0$ by factorising.",
        answer="x=-2 or x=-3", answer_type="multiple_valid",
        accepted_equivalents=["x = -2, -3", "x=-3 or x=-2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(x+2)(x+3)=0$", explanation="Factorise: two numbers multiplying to 6 and summing to 5 are 2 and 3."),
            WorkedSolutionStep(step_number=2, work=r"$x+2=0 \text{ or } x+3=0$", explanation="Set each bracket equal to zero (a product is zero only if a factor is zero)."),
            WorkedSolutionStep(step_number=3, work=r"$x=-2 \text{ or } x=-3$", explanation="Solve each mini-equation."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct factorisation (x+2)(x+3)"),
            MarkSchemePoint(code="A1", marks=1, description="x = -2"),
            MarkSchemePoint(code="A1", marks=1, description="x = -3"),
        ],
        common_mistakes=["Giving x=2, x=3 (forgetting the roots are the negatives of the bracket constants).", "Stopping after factorising without solving for x."],
        teacher_notes="Directly builds on Q2's factorising skill by asking students to finish the solve.",
        verification_notes=["sympy.solve(x**2+5*x+6,x) -> [-3,-2]; sympy.factor -> (x+2)*(x+3)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-04",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Solving a quadratic by factorising (a>1)"],
        prerequisites=_PREREQS,
        question=r"Solve $2x^2 - 5x - 3 = 0$ by factorising.",
        answer="x=-1/2 or x=3", answer_type="multiple_valid",
        accepted_equivalents=["x = -0.5, 3", "x=-0.5 or x=3", "x=3 or x=-1/2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(2x+1)(x-3)=0$", explanation="Factorise with a=2: find factors of 2x-3=-6x^2's coefficient pair whose cross-terms give -5x."),
            WorkedSolutionStep(step_number=2, work=r"$2x+1=0 \text{ or } x-3=0$", explanation="Set each bracket to zero."),
            WorkedSolutionStep(step_number=3, work=r"$x=-\tfrac12 \text{ or } x=3$", explanation="Solve each mini-equation, dividing by the bracket's x-coefficient."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Attempt to factorise with a=2, e.g. (2x _)(x _)"),
            MarkSchemePoint(code="A1", marks=1, description="Correct factorisation (2x+1)(x-3)"),
            MarkSchemePoint(code="A1", marks=1, description="Both roots x=-1/2 and x=3"),
        ],
        common_mistakes=["Forgetting to divide by 2 when solving 2x+1=0, giving x=-1 instead of x=-1/2.", "Cancelling the 2 in 2x+1 incorrectly against the other bracket."],
        teacher_notes="First a>1 factorising question in the set -- the classic 'forgot to divide by the coefficient' slip is exactly what the common_mistakes flags.",
        verification_notes=["sympy.solve(2*x**2-5*x-3,x) -> [-1/2, 3]; sympy.factor -> (x-3)*(2*x+1)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-05",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Solving a quadratic with the quadratic formula"],
        prerequisites=_PREREQS,
        question=r"Use the quadratic formula to solve $3x^2 + 2x - 8 = 0$. Give your answers to 3 significant figures.",
        answer="x=1.33 or x=-2.00", answer_type="multiple_valid",
        accepted_equivalents=["x = 1.33, -2", "x=1.33 or x=-2"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$a=3,\ b=2,\ c=-8$", explanation="Identify the coefficients."),
            WorkedSolutionStep(step_number=2, work=r"$\Delta = 2^2 - 4(3)(-8) = 4+96 = 100$", explanation="Compute the discriminant."),
            WorkedSolutionStep(step_number=3, work=r"$x = \dfrac{-2\pm\sqrt{100}}{6} = \dfrac{-2\pm10}{6}$", explanation="Substitute into the quadratic formula."),
            WorkedSolutionStep(step_number=4, work=r"$x = \dfrac{8}{6}=1.33\ (3\text{sf}) \quad \text{or} \quad x=\dfrac{-12}{6}=-2.00$", explanation="Evaluate both cases and round to 3 significant figures."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into the quadratic formula"),
            MarkSchemePoint(code="M1", marks=1, description="Discriminant correctly evaluated as 100"),
            MarkSchemePoint(code="A1", marks=1, description="x = 1.33 (3sf)"),
            MarkSchemePoint(code="A1", marks=1, description="x = -2.00 (3sf), accept -2"),
        ],
        common_mistakes=["Only dividing the sqrt term by 2a instead of the whole numerator (-b +/- sqrt(...)) by 2a.", "Rounding prematurely inside the square root instead of at the final answer."],
        teacher_notes="First calculator, non-integer-rounded quadratic-formula question in the set.",
        verification_notes=["sympy.solve(3*x**2+2*x-8,x) -> [-2, 4/3]; 4/3 = 1.3333... -> 1.33 (3sf)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-06",
        difficulty=2, difficulty_label="Standard",
        question_type="word_problem", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Forming and solving a quadratic from a worded context"],
        prerequisites=_PREREQS,
        question=r"A rectangle has length $(x+3)$ cm and width $x$ cm. Its area is $40\text{ cm}^2$. Form an equation in $x$ and solve it to find the width, given $x>0$.",
        answer="x=5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x(x+3)=40$", explanation="Area = length x width."),
            WorkedSolutionStep(step_number=2, work=r"$x^2+3x-40=0$", explanation="Expand and rearrange into standard form."),
            WorkedSolutionStep(step_number=3, work=r"$(x+8)(x-5)=0 \Rightarrow x=-8 \text{ or } x=5$", explanation="Factorise and solve."),
            WorkedSolutionStep(step_number=4, work=r"$x=5$", explanation="Reject x=-8 since a width must be positive."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct equation formed, x(x+3)=40 or equivalent"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly solved to x=-8 or x=5"),
            MarkSchemePoint(code="A1", marks=1, description="x=5, with the negative solution rejected as a width"),
        ],
        common_mistakes=["Giving both x=5 and x=-8 as final answers without rejecting the negative one for a length/width context.", "Forgetting units on the final answer."],
        teacher_notes="Tests the very common IGCSE Higher pattern: form -> solve -> reject the invalid root using context.",
        verification_notes=["sympy.solve(x*(x+3)-40,x) -> [-8, 5]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="word_problem", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Solving a quadratic with the quadratic formula", "Forming and solving a quadratic from a worded context"],
        prerequisites=_PREREQS,
        question=(
            r"A ball's height above the ground, $h$ metres, $t$ seconds after being thrown is modelled by "
            r"$h = -5t^2 + 20t + 1$. Find the times at which the ball is at a height of 10 metres, "
            r"giving your answers to 2 decimal places."
        ),
        answer="t=0.52 or t=3.48", answer_type="multiple_valid",
        accepted_equivalents=["t = 0.52, 3.48", "t=0.52 or t=3.48 seconds"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$-5t^2+20t+1=10$", explanation="Set the height expression equal to 10."),
            WorkedSolutionStep(step_number=2, work=r"$5t^2-20t+9=0$", explanation="Rearrange into standard form (multiplying through by -1 to make a positive)."),
            WorkedSolutionStep(step_number=3, work=r"$\Delta = (-20)^2-4(5)(9)=400-180=220$", explanation="Compute the discriminant, since this doesn't factorise nicely."),
            WorkedSolutionStep(step_number=4, work=r"$t = \dfrac{20\pm\sqrt{220}}{10} \Rightarrow t=0.52 \text{ or } t=3.48$", explanation="Apply the quadratic formula and round each root to 2 dp."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct equation formed and rearranged to standard form"),
            MarkSchemePoint(code="M1", marks=1, description="Correct use of the quadratic formula (or equivalent method)"),
            MarkSchemePoint(code="A1", marks=1, description="t=0.52 (2dp)"),
            MarkSchemePoint(code="A1", marks=1, description="t=3.48 (2dp)"),
        ],
        common_mistakes=["Rounding intermediate values (e.g. sqrt(220)) before the final division, causing the 2dp answer to be slightly off.", "Only giving one root when the physical situation clearly has two (ball passes through 10m on the way up and the way down)."],
        teacher_notes="Real-world quadratic-formula application where the discriminant is not a perfect square -- tests full method, not memorised factorisation.",
        verification_notes=["sympy.solve(-5*x**2+20*x+1-10,x) numerically -> 0.516760, 3.48324 -> 0.52, 3.48 (2dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="proof", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Using the discriminant to determine the number of roots"],
        prerequisites=_PREREQS,
        question=r"Show that the equation $x^2 - 6x + 11 = 0$ has no real roots.",
        answer="no real roots", answer_type="multiple_valid",
        accepted_equivalents=["-8", "no real solutions", "no solutions", "discriminant=-8", "delta=-8"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$a=1,\ b=-6,\ c=11$", explanation="Identify the coefficients."),
            WorkedSolutionStep(step_number=2, work=r"$\Delta = (-6)^2-4(1)(11)=36-44=-8$", explanation="Compute the discriminant."),
            WorkedSolutionStep(step_number=3, work=r"$-8<0$, so the equation has no real roots.", explanation="A negative discriminant means the square root in the quadratic formula doesn't exist for real numbers."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution into b^2-4ac"),
            MarkSchemePoint(code="A1", marks=1, description="Discriminant correctly evaluated as -8"),
            MarkSchemePoint(code="C1", marks=1, description="Correct conclusion stated: -8<0 so no real roots"),
        ],
        common_mistakes=["Sign error computing -4ac when c=11 (writing +44 or -44 incorrectly combined with 36).", "Stating 'the equation is wrong' rather than the correct conclusion that it simply has no real solutions."],
        teacher_notes="'Show that' command term -- the answer is given, so the working and final conclusion sentence are what earn the marks (Edexcel style).",
        verification_notes=["(-6)**2-4*1*11 = -8, confirmed by direct computation."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Using the discriminant to determine the number of roots"],
        prerequisites=_PREREQS,
        question=r"Find the values of $k$ for which the equation $x^2 + kx + 4 = 0$ has equal roots.",
        answer="k=4 or k=-4", answer_type="multiple_valid",
        accepted_equivalents=["k = -4, 4", "k=+-4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Equal roots $\Rightarrow \Delta = 0$", explanation="A repeated root happens exactly when the discriminant is zero."),
            WorkedSolutionStep(step_number=2, work=r"$k^2 - 4(1)(4) = 0 \Rightarrow k^2 - 16 = 0$", explanation="Substitute a=1, b=k, c=4 into the discriminant."),
            WorkedSolutionStep(step_number=3, work=r"$k^2=16 \Rightarrow k=4 \text{ or } k=-4$", explanation="Solve for k, remembering both square roots."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="States or uses the condition Delta=0"),
            MarkSchemePoint(code="M1", marks=1, description="Correct equation k^2-16=0 formed"),
            MarkSchemePoint(code="A1", marks=1, description="k=4"),
            MarkSchemePoint(code="A1", marks=1, description="k=-4"),
        ],
        common_mistakes=["Only giving k=4, forgetting the negative root of k^2=16.", "Confusing 'equal roots' with 'no real roots' and setting Delta<0 instead of Delta=0."],
        teacher_notes="Parameter-finding discriminant question, a common Higher-tier exam style beyond just solving a fixed quadratic.",
        verification_notes=["sympy.solve(k**2-16,k) -> [-4, 4]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Forming and solving a quadratic from a worded context"],
        prerequisites=_PREREQS,
        question=(
            r"A farmer has 60 m of fencing to enclose a rectangular field against a straight wall "
            r"(so only three sides need fencing). Let the width perpendicular to the wall be $x$ metres. "
            r"(a) Show that the area enclosed, $A$, satisfies $A = 60x - 2x^2$. "
            r"(b) The farmer wants the enclosed area to be $400\text{ m}^2$. Form and solve a quadratic "
            r"equation to find the possible values of $x$."
        ),
        answer="x=10 or x=20", answer_type="multiple_valid",
        accepted_equivalents=["x = 10, 20", "x=10 or x=20 metres"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Length along the wall $=60-2x$, so $A=x(60-2x)=60x-2x^2$.", explanation="(a) Two sides of length x use 2x of fencing, leaving 60-2x for the side parallel to the wall."),
            WorkedSolutionStep(step_number=2, work=r"$60x-2x^2=400$", explanation="(b) Set the area expression equal to 400."),
            WorkedSolutionStep(step_number=3, work=r"$x^2-30x+200=0$", explanation="Divide through by -2 and rearrange into standard form."),
            WorkedSolutionStep(step_number=4, work=r"$(x-10)(x-20)=0 \Rightarrow x=10 \text{ or } x=20$", explanation="Factorise and solve; both are valid widths (0<x<30)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="B1", marks=1, description="(a) Correct derivation of A=60x-2x^2 shown"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Equation 60x-2x^2=400 formed"),
            MarkSchemePoint(code="M1", marks=1, description="Rearranged to x^2-30x+200=0 (or equivalent) and factorised/solved"),
            MarkSchemePoint(code="A1", marks=1, description="x=10"),
            MarkSchemePoint(code="A1", marks=1, description="x=20"),
        ],
        common_mistakes=["Using 4x of fencing for the two widths instead of 2x, forgetting the wall replaces one side.", "Dividing by -2 but not flipping the equation correctly, leading to a sign error in the x^2-30x+200 line."],
        teacher_notes="Classic multi-part 'show that / then solve' Higher-tier structure -- part (a) is worth marks independently of part (b).",
        verification_notes=["60*x-2*x**2=400 -> sympy.solve gives x=10, x=20; check 10*(60-20)=400 and 20*(60-40)=400."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Using the discriminant to determine the number of roots"],
        prerequisites=_PREREQS,
        question=r"The equation $x^2 + (k+2)x + (2k+1) = 0$ has equal roots. Find the possible values of $k$.",
        answer="k=0 or k=4", answer_type="multiple_valid",
        accepted_equivalents=["k = 0, 4", "k=0 or k=4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Equal roots $\Rightarrow (k+2)^2-4(1)(2k+1)=0$", explanation="Set the discriminant to zero, with a=1, b=k+2, c=2k+1."),
            WorkedSolutionStep(step_number=2, work=r"$k^2+4k+4-8k-4=0$", explanation="Expand both parts of the discriminant."),
            WorkedSolutionStep(step_number=3, work=r"$k^2-4k=0$", explanation="Collect like terms."),
            WorkedSolutionStep(step_number=4, work=r"$k(k-4)=0 \Rightarrow k=0 \text{ or } k=4$", explanation="Factorise and solve."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct discriminant condition set up with a=1, b=k+2, c=2k+1"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly expanded to k^2+4k+4-8k-4=0"),
            MarkSchemePoint(code="M1", marks=1, description="Simplified and factorised to k(k-4)=0"),
            MarkSchemePoint(code="A1", marks=1, description="k=0"),
            MarkSchemePoint(code="A1", marks=1, description="k=4"),
        ],
        common_mistakes=["Expanding (k+2)^2 incorrectly as k^2+4 (forgetting the middle 4k term).", "Sign error distributing -4(2k+1), writing -8k+4 instead of -8k-4."],
        teacher_notes="Parameterised discriminant question with the unknown in both b and c -- a genuine Higher-tier exam-style stretch question.",
        verification_notes=["sympy.expand((k+2)**2-4*(2*k+1)) -> k**2-4*k; sympy.solve(k**2-4*k,k) -> [0,4]."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-quad-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Forming and solving a quadratic from a worded context", "Solving a quadratic by factorising"],
        prerequisites=_PREREQS,
        question="Two numbers differ by 3. The sum of the squares of the two numbers is 89. Find the two possible pairs of numbers.",
        answer="(5, 8) or (-8, -5)", answer_type="multiple_valid",
        accepted_equivalents=["5 and 8, or -8 and -5", "x=5,x+3=8 or x=-8,x+3=-5"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Let the numbers be $x$ and $x+3$.", explanation="Define a variable for the smaller number; the larger is 3 more."),
            WorkedSolutionStep(step_number=2, work=r"$x^2+(x+3)^2=89$", explanation="Sum of squares equals 89."),
            WorkedSolutionStep(step_number=3, work=r"$2x^2+6x+9=89 \Rightarrow 2x^2+6x-80=0 \Rightarrow x^2+3x-40=0$", explanation="Expand, rearrange to standard form, and divide by 2."),
            WorkedSolutionStep(step_number=4, work=r"$(x+8)(x-5)=0 \Rightarrow x=-8 \text{ or } x=5$", explanation="Factorise and solve."),
            WorkedSolutionStep(step_number=5, work=r"If $x=5$: numbers are $5, 8$. If $x=-8$: numbers are $-8, -5$.", explanation="Both roots are valid here since the problem doesn't restrict to positive numbers -- give both pairs."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Variables defined, e.g. x and x+3"),
            MarkSchemePoint(code="M1", marks=1, description="Correct equation x^2+(x+3)^2=89 formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly expanded and simplified to x^2+3x-40=0 (or equivalent)"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorised/solved to x=-8 or x=5"),
            MarkSchemePoint(code="A1", marks=1, description="First pair identified: 5 and 8"),
            MarkSchemePoint(code="A1", marks=1, description="Second pair identified: -8 and -5"),
        ],
        common_mistakes=["Assuming only positive numbers are wanted and discarding the x=-8 solution without checking the problem allows negatives.", "Forgetting to add 3 back on to state the second number in each pair (only giving x, not x+3)."],
        teacher_notes="Mastery-level: unfamiliar phrasing (no explicit 'rectangle'/'area' cue), and BOTH quadratic roots lead to valid, distinct answer pairs -- tests whether students blindly reject negative roots out of habit.",
        verification_notes=["sympy.solve(x**2+3*x-40,x) -> [-8,5]; checked 5**2+8**2=89 and (-8)**2+(-5)**2=89."],
    ),
]
