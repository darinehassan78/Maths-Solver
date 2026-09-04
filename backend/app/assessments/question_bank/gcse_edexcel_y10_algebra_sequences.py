"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Algebra ->
Sequences. Part of the ongoing expansion of the Assessments & Revision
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
_SUBTOPIC = "Sequences"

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


ALGEBRA_SEQUENCES: list[Question] = [
    _q(
        id="gcse-edexcel-y10-alg-seq-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="short_answer", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Finding terms of an arithmetic sequence"],
        prerequisites=_PREREQS,
        question=r"Find the next two terms of the sequence: $3, 7, 11, 15, \ldots$",
        answer="19, 23", answer_type="multiple_valid",
        accepted_equivalents=["19,23", "19 and 23"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"7-3=4,\quad 11-7=4,\quad 15-11=4", explanation="Find the common difference between consecutive terms."),
            WorkedSolutionStep(step_number=2, work=r"15+4=19,\quad 19+4=23", explanation="Keep adding 4 to generate the next two terms."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the common difference as 4"),
            MarkSchemePoint(code="A1", marks=1, description="19 and 23"),
        ],
        common_mistakes=["Using an inconsistent difference by only checking the first pair of terms.", "Adding 4 only once instead of generating two further terms."],
        teacher_notes="Simplest possible arithmetic sequence question -- spotting and continuing a constant difference.",
        verification_notes=["Differences 4,4,4 confirmed constant; 15+4=19, 19+4=23."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Finding the nth term of an arithmetic sequence"],
        prerequisites=_PREREQS,
        question=r"Find the $n$th term of the sequence: $5, 8, 11, 14, \ldots$",
        answer="3n+2", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"8-5=3,\quad 11-8=3", explanation="Find the common difference -- this becomes the coefficient of n."),
            WorkedSolutionStep(step_number=2, work=r"3\times1=3,\text{ but the first term is }5\text{, so add }2", explanation="Compare 3n (3, 6, 9, 12...) to the actual sequence (5, 8, 11, 14...) -- each term is 2 more."),
            WorkedSolutionStep(step_number=3, work=r"$n\text{th term}=3n+2$", explanation="Combine the common difference and the adjustment."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the common difference, 3"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the adjustment (+2) by comparing to the 3n sequence"),
            MarkSchemePoint(code="A1", marks=1, description="3n+2"),
        ],
        common_mistakes=["Using the first term as the constant without checking it against the '3n' comparison sequence (a common but incorrect shortcut when the common difference doesn't equal the first term).", "Writing the nth term as a sequence of numbers rather than an algebraic expression in n."],
        teacher_notes="The standard 'dn + (a-d)' method for arithmetic nth terms, shown via the 3n comparison-sequence technique rather than the formula quoted abstractly.",
        verification_notes=["3*1+2=5, 3*2+2=8, 3*3+2=11, 3*4+2=14 -- all match."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Finding terms of an arithmetic sequence"],
        prerequisites=_PREREQS,
        question=r"A sequence has $n$th term $4n-3$. Find the 10th term.",
        answer="37", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$4(10)-3$", explanation="Substitute n=10 into the nth term formula."),
            WorkedSolutionStep(step_number=2, work=r"$40-3=37$", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of n=10"),
            MarkSchemePoint(code="A1", marks=1, description="37"),
        ],
        common_mistakes=["Substituting n=9 or n=11 by miscounting which term is the '10th'.", "Arithmetic slip evaluating 4x10-3."],
        teacher_notes="Direct substitution into a given nth term formula -- the reverse process of Q2.",
        verification_notes=["4*10-3 = 37."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-04",
        difficulty=2, difficulty_label="Standard",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Finding the nth term of an arithmetic sequence"],
        prerequisites=_PREREQS,
        question=r"Find the $n$th term of the sequence: $20, 17, 14, 11, \ldots$",
        answer="23-3n", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"17-20=-3,\quad 14-17=-3", explanation="Find the common difference -- here it is negative, since the sequence decreases."),
            WorkedSolutionStep(step_number=2, work=r"-3\times1=-3,\text{ but the first term is }20\text{, so add }23", explanation="Compare -3n (-3, -6, -9...) to the actual sequence (20, 17, 14...) -- each term is 23 more."),
            WorkedSolutionStep(step_number=3, work=r"$n\text{th term}=-3n+23=23-3n$", explanation="Combine, conventionally written with the constant first."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the common difference as -3 (negative)"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the adjustment (+23)"),
            MarkSchemePoint(code="A1", marks=1, description="23-3n (or equivalent, e.g. -3n+23)"),
        ],
        common_mistakes=["Using +3 as the common difference instead of -3, since the SIZE of the gap is 3 even though the sequence decreases.", "Sign errors combining -3n with the +23 adjustment."],
        teacher_notes="First DECREASING arithmetic sequence -- tests whether students correctly use a negative common difference rather than just its magnitude.",
        verification_notes=["23-3*1=20, 23-3*2=17, 23-3*3=14, 23-3*4=11 -- all match."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-05",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Determining whether a value is a term of a sequence"],
        prerequisites=_PREREQS,
        question=r"A sequence has $n$th term $3n+1$. Is 100 a term of this sequence? Show working to justify your answer.",
        answer="yes, the 33rd term", answer_type="multiple_valid",
        accepted_equivalents=["yes, n=33", "yes 33"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$3n+1=100$", explanation="Set the nth term formula equal to 100 and solve for n."),
            WorkedSolutionStep(step_number=2, work=r"$3n=99 \Rightarrow n=33$", explanation="Solve the resulting linear equation."),
            WorkedSolutionStep(step_number=3, work=r"\text{Since } n=33 \text{ is a positive integer, 100 IS a term of the sequence (the 33rd term).}", explanation="A value is a genuine term only if the resulting n is a positive whole number."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct equation 3n+1=100 formed"),
            MarkSchemePoint(code="A1", marks=1, description="n=33 correctly found"),
            MarkSchemePoint(code="C1", marks=1, description="Correct conclusion: yes, since n=33 is a positive integer"),
        ],
        common_mistakes=["Solving for n but not checking whether the result is a whole number, missing that this check is exactly what answers the question.", "Stating just 'yes' or 'no' without the required justification/working."],
        teacher_notes="Tests the 'is X a term' question type -- the key insight is that a valid term requires n to be a positive INTEGER, not just any solution to the equation.",
        verification_notes=["sympy.solve(Eq(3*n+1,100), n) -> [33], a positive integer."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-06",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=False,
        marks=3, estimated_minutes=4,
        skills=["Determining whether a value is a term of a sequence"],
        prerequisites=_PREREQS + ["Solving a linear inequality"],
        question=r"A sequence has $n$th term $2n+5$. Find the first term of the sequence that is greater than 50.",
        answer="51", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$2n+5>50$", explanation="Set up an inequality: the nth term must exceed 50."),
            WorkedSolutionStep(step_number=2, work=r"$2n>45 \Rightarrow n>22.5$", explanation="Solve the inequality for n."),
            WorkedSolutionStep(step_number=3, work=r"\text{Smallest integer } n = 23", explanation="Since n must be a whole number (a term number), round UP to the next integer."),
            WorkedSolutionStep(step_number=4, work=r"$2(23)+5=51$", explanation="Substitute n=23 back into the nth term formula to find the actual term value."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct inequality 2n+5>50 formed"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly solves to n>22.5 and rounds UP to n=23"),
            MarkSchemePoint(code="A1", marks=1, description="51"),
        ],
        common_mistakes=["Rounding 22.5 DOWN to 22 instead of up to 23 -- since n=22 gives a term below 50, only n=23 satisfies 'greater than 50'.", "Giving n=23 as the final answer instead of substituting back to find the actual term value, 51."],
        teacher_notes="Sequences/inequalities crossover -- the rounding direction (always up, for a 'first term exceeding' question) is the key idea, and the final answer must be the TERM, not the term NUMBER.",
        verification_notes=["sympy.solve(2*n+5>50, n) -> n>22.5; smallest integer 23; 2*23+5=51."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Finding the nth term of a quadratic sequence"],
        prerequisites=_PREREQS + ["Solving simultaneous equations"],
        question=r"Find the $n$th term of the quadratic sequence: $3, 8, 15, 24, 35, \ldots$",
        answer="n^2+2n", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"5,\ 7,\ 9,\ 11 \quad (\text{1st differences}); \quad 2,\ 2,\ 2 \quad (\text{2nd differences})", explanation="Find the first differences, then the second differences -- a constant second difference confirms this is a quadratic sequence."),
            WorkedSolutionStep(step_number=2, work=r"a=\dfrac{\text{2nd difference}}{2}=\dfrac{2}{2}=1", explanation="The coefficient of n^2 is always half the constant second difference."),
            WorkedSolutionStep(step_number=3, work=r"\text{Compare } n^2 (1,4,9,16,25) \text{ to the sequence } (3,8,15,24,35): \text{ each term is } 2n \text{ more}", explanation="Subtract n^2 from each sequence term to find the remaining linear part."),
            WorkedSolutionStep(step_number=4, work=r"$n\text{th term}=n^2+2n$", explanation="Combine the quadratic and linear parts."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct first differences found (5,7,9,11)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct constant second difference found (2)"),
            MarkSchemePoint(code="A1", marks=1, description="Coefficient of n^2 correctly found as 1"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the remaining linear part by comparing to n^2"),
            MarkSchemePoint(code="A1", marks=1, description="n^2+2n"),
        ],
        common_mistakes=["Using the second difference directly as the n^2 coefficient, forgetting to halve it.", "Only checking the quadratic part (n^2) and forgetting there may also be a linear (n) term to find."],
        teacher_notes="First quadratic sequence -- introduces the full second-differences method for finding a quadratic nth term, the key Higher-tier extension beyond arithmetic sequences.",
        verification_notes=["n**2+2*n at n=1..5: 3,8,15,24,35 -- all match."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=False,
        marks=6, estimated_minutes=8,
        skills=["Finding the nth term of a quadratic sequence"],
        prerequisites=_PREREQS + ["Solving simultaneous equations"],
        question=r"Find the $n$th term of the quadratic sequence: $5, 14, 29, 50, 77, \ldots$",
        answer="3n^2+2", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"9,\ 15,\ 21,\ 27 \quad (\text{1st differences}); \quad 6,\ 6,\ 6 \quad (\text{2nd differences})", explanation="Find the first and second differences."),
            WorkedSolutionStep(step_number=2, work=r"a=\dfrac{6}{2}=3", explanation="The coefficient of n^2 is half the constant second difference."),
            WorkedSolutionStep(step_number=3, work=r"\text{Compare } 3n^2 (3,12,27,48,75) \text{ to the sequence } (5,14,29,50,77): \text{ each term is } 2 \text{ more, with no further } n \text{ term needed}", explanation="Subtract 3n^2 from each sequence term -- the remainder is a constant 2, so there is no linear (n) term this time."),
            WorkedSolutionStep(step_number=4, work=r"$n\text{th term}=3n^2+2$", explanation="Combine."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct first differences found (9,15,21,27)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct constant second difference found (6)"),
            MarkSchemePoint(code="A1", marks=1, description="Coefficient of n^2 correctly found as 3"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly compares 3n^2 to the sequence to find the remaining part"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies there is no linear (n) term, only a constant +2"),
            MarkSchemePoint(code="A1", marks=1, description="3n^2+2"),
        ],
        common_mistakes=["Assuming every quadratic nth term must include a linear (bn) term, and forcing one in where the true answer has b=0.", "Errors in the 3n^2 comparison sequence (3,12,27,48,75) due to arithmetic slips."],
        teacher_notes="Deliberately has NO linear term (b=0) in the final answer -- a genuinely harder variant of Q7's method, since students must correctly conclude the linear part is zero rather than force-fitting one.",
        verification_notes=["3*n**2+2 at n=1..5: 5,14,29,50,77 -- all match."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Finding terms of a geometric sequence"],
        prerequisites=_PREREQS,
        question=r"Find the next term of the geometric sequence: $2, 6, 18, 54, \ldots$",
        answer="162", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"6\div2=3,\quad 18\div6=3,\quad 54\div18=3", explanation="Find the common ratio between consecutive terms (divide each term by the one before it)."),
            WorkedSolutionStep(step_number=2, work=r"$54\times3=162$", explanation="Multiply the last given term by the common ratio."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the common ratio as 3"),
            MarkSchemePoint(code="A1", marks=1, description="162"),
        ],
        common_mistakes=["Treating this as an arithmetic sequence and adding a constant difference instead of multiplying by a constant ratio.", "Finding the ratio between the wrong pair of terms."],
        teacher_notes="First geometric sequence in this set -- 'ratio' is the key new idea versus the arithmetic 'difference' used in every earlier question here.",
        verification_notes=["54*3 = 162; ratio 6/2=18/6=54/18=3, confirmed constant."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=4, estimated_minutes=6,
        skills=["Finding terms of a geometric sequence"],
        prerequisites=_PREREQS,
        question=r"A geometric sequence begins $3, 6, 12, 24, \ldots$. Find the $n$th term formula, and hence find the 6th term.",
        answer="3*2^(n-1), 6th term=96", answer_type="multiple_valid",
        accepted_equivalents=["96", "3*2^(n-1) and 96"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"6\div3=2,\quad 12\div6=2", explanation="Find the common ratio, 2."),
            WorkedSolutionStep(step_number=2, work=r"$n\text{th term}=3\times2^{n-1}$", explanation="A geometric nth term has the form (first term) x (ratio)^(n-1)."),
            WorkedSolutionStep(step_number=3, work=r"6\text{th term}=3\times2^5=3\times32=96", explanation="Substitute n=6 into the formula."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the common ratio, 2"),
            MarkSchemePoint(code="A1", marks=1, description="Correct nth term formula, 3x2^(n-1)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct substitution of n=6"),
            MarkSchemePoint(code="A1", marks=1, description="96"),
        ],
        common_mistakes=["Using the power n instead of (n-1) in the formula, e.g. 3x2^n instead of 3x2^(n-1) (off by one factor of the ratio).", "Evaluating 2^5 incorrectly."],
        teacher_notes="Exam-style geometric-sequence question requiring the general nth term formula to be derived and then applied, not just a single next-term calculation like Q9.",
        verification_notes=["3*2**5 = 96; nth term 3*2**(n-1) at n=1,2,3,4 gives 3,6,12,24 -- matches."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Finding the nth term of a quadratic sequence"],
        prerequisites=_PREREQS + ["Solving a quadratic by factorising"],
        question=(
            r"A sequence has $n$th term $n^2-4n+5$. (a) Find the 6th term. "
            r"(b) Find the value of $n$ for which the $n$th term equals 50."
        ),
        answer="6th term=17, n=9", answer_type="multiple_valid",
        accepted_equivalents=["17 and 9", "17, 9"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$6^2-4(6)+5=36-24+5=17$", explanation="(a) Substitute n=6 into the nth term formula."),
            WorkedSolutionStep(step_number=2, work=r"$n^2-4n+5=50$", explanation="(b) Set the nth term formula equal to 50."),
            WorkedSolutionStep(step_number=3, work=r"$n^2-4n-45=0$", explanation="Rearrange into standard quadratic form."),
            WorkedSolutionStep(step_number=4, work=r"$(n-9)(n+5)=0 \Rightarrow n=9 \text{ or } n=-5$", explanation="Factorise and solve."),
            WorkedSolutionStep(step_number=5, work=r"\text{Reject } n=-5 \text{ (a term number can't be negative)} \Rightarrow n=9", explanation="Apply the context restriction: n must be a positive integer."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct substitution of n=6"),
            MarkSchemePoint(code="A1", marks=1, description="17"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct equation n^2-4n+5=50 formed and rearranged"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly factorised/solved to n=9 or n=-5"),
            MarkSchemePoint(code="A1", marks=1, description="n=9, with n=-5 correctly rejected as a term number"),
        ],
        common_mistakes=["In part (b), giving both n=9 and n=-5 as final answers without rejecting the negative one using the context.", "Sign error rearranging n^2-4n+5=50 to standard form."],
        teacher_notes="Two-part question combining direct substitution (a straightforward Q3-style task) with solving a quadratic equation formed from the nth term (a genuinely harder reverse-direction skill) -- the classic Edexcel multi-part structure.",
        verification_notes=["6**2-4*6+5 = 17; sympy.solve(Eq(n**2-4*n+5,50), n) -> [-5, 9], -5 rejected as n must be a positive integer."],
    ),
    _q(
        id="gcse-edexcel-y10-alg-seq-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=False,
        marks=5, estimated_minutes=7,
        skills=["Finding the nth term of an arithmetic sequence"],
        prerequisites=_PREREQS + ["Solving simultaneous equations"],
        question=(
            r"The 5th term of an arithmetic sequence is 17, and the 12th term is 38. Find the $n$th term of the sequence."
        ),
        answer="3n+2", answer_type="algebraic_equivalent",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{From the 5th term to the 12th term is 7 steps of the common difference } d.", explanation="The two given terms are 7 positions apart (12-5=7)."),
            WorkedSolutionStep(step_number=2, work=r"$d=\dfrac{38-17}{12-5}=\dfrac{21}{7}=3$", explanation="The total increase (38-17=21) divided by the number of steps (7) gives the common difference."),
            WorkedSolutionStep(step_number=3, work=r"\text{5th term} = a+4d=17 \Rightarrow a+12=17 \Rightarrow a=5", explanation="Use the 5th term (a+4d, since the 1st term is a+0d) to find the first term a."),
            WorkedSolutionStep(step_number=4, work=r"$n\text{th term}=a+(n-1)d=5+3(n-1)=3n+2$", explanation="Combine into the general nth term formula."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises the two given terms are 7 positions apart"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the common difference, d=3"),
            MarkSchemePoint(code="M1", marks=1, description="Correct equation a+4d=17 (or equivalent) used to find the first term"),
            MarkSchemePoint(code="A1", marks=1, description="First term a=5 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="3n+2"),
        ],
        common_mistakes=["Treating the 5th term as if it were the 1st term (using a+5d instead of a+4d for the 5th term).", "Dividing the difference in term VALUES (21) by the wrong number of steps (e.g. by 12 or by 5 instead of 7)."],
        teacher_notes="Mastery-level: unlike every earlier arithmetic-sequence question, NEITHER the first term nor the common difference is given directly -- both must be reconstructed from two non-consecutive, non-initial terms, a genuinely unfamiliar reverse-engineering task.",
        verification_notes=["d=(38-17)/(12-5)=3; a=17-4*3=5; nth=5+3*(n-1)=3n+2; check n=5: 17, n=12: 38 -- both match."],
    ),
]
