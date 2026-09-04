"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Statistics ->
Averages and Range. Part of the ongoing expansion of the Assessments &
Revision question bank. Every numeric answer below was independently
re-derived with SymPy before being hardcoded here -- see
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
_TOPIC = "Statistics"
_SUBTOPIC = "Averages and Range"

_PREREQS = ["Ordering numbers", "Fraction and decimal arithmetic"]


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


STATISTICS_AVERAGES_AND_RANGE: list[Question] = [
    _q(
        id="gcse-edexcel-y10-stat-avg-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Calculating the mean, median, mode and range from a list"],
        prerequisites=_PREREQS,
        question="Find the mean of: 4, 7, 7, 9, 13.",
        answer="8", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$4+7+7+9+13=40$", explanation="Add all the values together."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Mean}=\dfrac{40}{5}=8$", explanation="Divide by how many values there are (5)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct total, 40"),
            MarkSchemePoint(code="A1", marks=1, description="8"),
        ],
        common_mistakes=["Arithmetic slip adding the five values.", "Dividing by the wrong count, e.g. dividing by 4 instead of 5."],
        teacher_notes="Simplest possible mean-from-a-list question.",
        verification_notes=["Rational(4+7+7+9+13, 5) = 8."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=3,
        skills=["Calculating the mean, median, mode and range from a list"],
        prerequisites=_PREREQS,
        question="Find the median of: 12, 5, 9, 15, 7, 11.",
        answer="10", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$5,\ 7,\ 9,\ 11,\ 12,\ 15$", explanation="Order the values from smallest to largest first."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Median}=\dfrac{9+11}{2}=10$", explanation="With 6 values (an even count), the median is the mean of the middle two, 9 and 11."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Values correctly ordered"),
            MarkSchemePoint(code="A1", marks=1, description="10"),
        ],
        common_mistakes=["Forgetting to order the list first, and picking the middle of the UNSORTED data.", "For an even number of values, giving one of the two middle values instead of their mean."],
        teacher_notes="Deliberately uses an even count of values so the 'average the middle two' rule is actually tested.",
        verification_notes=["Rational(9+11, 2) = 10."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-03",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Calculating the mean from a frequency table"],
        prerequisites=_PREREQS,
        question=(
            "The table shows the number of siblings for 20 students: "
            "0 siblings — 5 students, 1 sibling — 8 students, 2 siblings — 4 students, 3 siblings — 3 students. "
            "Find the mean number of siblings."
        ),
        answer="1.25", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$(0\times5)+(1\times8)+(2\times4)+(3\times3)=0+8+8+9=25$", explanation="Multiply each value by its frequency, then add (this gives the total number of siblings across all students)."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Mean}=\dfrac{25}{20}=1.25$", explanation="Divide by the total number of students (20)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly multiplies each value by its frequency"),
            MarkSchemePoint(code="M1", marks=1, description="Correct total, 25"),
            MarkSchemePoint(code="A1", marks=1, description="1.25"),
        ],
        common_mistakes=["Finding the mean of just the four frequencies (5,8,4,3) instead of weighting by the sibling values.", "Dividing by 4 (the number of rows) instead of 20 (the number of students)."],
        teacher_notes="First frequency-table mean -- the value x frequency step is the key new idea versus a plain list.",
        verification_notes=["Rational(0*5+1*8+2*4+3*3, 20) = 5/4 = 1.25."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-04",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Calculating the mean, median, mode and range from a list"],
        prerequisites=_PREREQS,
        question="Find the range of: 23, 45, 12, 67, 34, 9.",
        answer="58", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Largest} = 67, \quad \text{Smallest} = 9", explanation="Identify the largest and smallest values in the list."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Range}=67-9=58$", explanation="Range = largest - smallest."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies largest (67) and smallest (9)"),
            MarkSchemePoint(code="A1", marks=1, description="58"),
        ],
        common_mistakes=["Confusing range with the number of values in the list.", "Subtracting the wrong way round if the list isn't already sorted."],
        teacher_notes="Simple range question with an unsorted list, to check students identify max/min correctly without needing to sort everything first.",
        verification_notes=["67-9 = 58."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-05",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Estimating the mean from a grouped frequency table"],
        prerequisites=_PREREQS,
        question=(
            "The table shows the time, $t$ minutes, taken by 40 students to complete a puzzle: "
            "$0<t\\leq10$ — 6 students, $10<t\\leq20$ — 14 students, $20<t\\leq30$ — 15 students, $30<t\\leq40$ — 5 students. "
            "Find an estimate for the mean time, using the midpoint of each class."
        ),
        answer="19.75", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"5,\ 15,\ 25,\ 35", explanation="Find the midpoint of each class interval."),
            WorkedSolutionStep(step_number=2, work=r"$(6\times5)+(14\times15)+(15\times25)+(5\times35)=30+210+375+175=790$", explanation="Multiply each midpoint by its frequency, then add."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Estimated mean}=\dfrac{790}{40}=19.75$", explanation="Divide by the total number of students (40)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct midpoints used for each class"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly multiplies each midpoint by its frequency"),
            MarkSchemePoint(code="A1", marks=1, description="Correct total, 790"),
            MarkSchemePoint(code="A1", marks=1, description="19.75"),
        ],
        common_mistakes=["Using the class boundary (e.g. 10) instead of the true midpoint (5) for the first class.", "Forgetting the word 'estimate' matters -- grouped data can never give an exact mean, only an estimate, since the individual values inside each class aren't known."],
        teacher_notes="Classic Higher-tier grouped-frequency estimated-mean question -- the midpoint step is the one new idea versus Q3's plain frequency table.",
        verification_notes=["Rational(6*5+14*15+15*25+5*35, 40) = 79/4 = 19.75."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-06",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Finding a missing value given the mean"],
        prerequisites=_PREREQS,
        question="A list of 8 numbers has a mean of 12. A ninth number, 30, is added to the list. Find the new mean.",
        answer="14", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Original total} = 8\times12=96", explanation="Mean x count gives the total of the original 8 numbers."),
            WorkedSolutionStep(step_number=2, work=r"\text{New total} = 96+30=126", explanation="Add the new number to the original total."),
            WorkedSolutionStep(step_number=3, work=r"$\text{New mean}=\dfrac{126}{9}=14$", explanation="Divide by the new count, 9."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the original total, 96"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the new total, 126"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly divides by 9 (not 8)"),
            MarkSchemePoint(code="A1", marks=1, description="14"),
        ],
        common_mistakes=["Dividing the new total by 8 instead of 9, forgetting the count also increased.", "Simply averaging the old mean (12) and the new number (30) as (12+30)/2 -- this is not how means work."],
        teacher_notes="'Mean x count = total' is the key relationship this question (and Q7, Q8, Q10, Q11) all build on.",
        verification_notes=["Rational(8*12+30, 9) = 14."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding a missing value given the mean"],
        prerequisites=_PREREQS,
        question="Five numbers have a mean of 9. Four of the numbers are 6, 8, 11 and 7. Find the fifth number.",
        answer="13", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Total needed} = 5\times9=45", explanation="Mean x count gives the required total of all five numbers."),
            WorkedSolutionStep(step_number=2, work=r"$6+8+11+7=32$", explanation="Add the four known numbers."),
            WorkedSolutionStep(step_number=3, work=r"\text{Fifth number} = 45-32=13", explanation="Subtract the known total from the required total."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the required total, 45"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the sum of the four known numbers, 32"),
            MarkSchemePoint(code="A1", marks=1, description="13"),
        ],
        common_mistakes=["Dividing 9 by 4 or by 5 instead of multiplying, to try to 'undo' the mean.", "Arithmetic slip adding the four known numbers."],
        teacher_notes="Reverse-engineering a missing value directly from the mean, without the 'adding a new number' framing of Q6.",
        verification_notes=["5*9 - (6+8+11+7) = 13."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="reasoning", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Combining the mean of two groups"],
        prerequisites=_PREREQS,
        question="Class A has 15 students with a mean test mark of 62. Class B has 25 students with a mean test mark of 74. Find the mean mark for both classes combined.",
        answer="69.5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Class A total} = 15\times62=930", explanation="Mean x count for Class A."),
            WorkedSolutionStep(step_number=2, work=r"\text{Class B total} = 25\times74=1850", explanation="Mean x count for Class B."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Combined mean}=\dfrac{930+1850}{15+25}=\dfrac{2780}{40}=69.5$", explanation="Combined total marks divided by combined number of students -- NOT the average of 62 and 74."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds Class A total, 930"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds Class B total, 1850"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly divides the combined total by the combined count (40)"),
            MarkSchemePoint(code="A1", marks=1, description="69.5"),
        ],
        common_mistakes=["Simply averaging the two means, (62+74)/2=68, which ignores the different class sizes and is mathematically wrong whenever the groups aren't equal size.", "Adding the two means instead of the two totals."],
        teacher_notes="Directly targets the 'you can't just average two means' misconception -- the combined mean must be weighted by group size.",
        verification_notes=["Rational(15*62+25*74, 40) = 139/2 = 69.5."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-09",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Estimating the mean from a grouped frequency table"],
        prerequisites=_PREREQS,
        question=(
            "The table shows the age, in completed years, of 60 people at a gym: "
            "10-19 — 8 people, 20-29 — 22 people, 30-39 — 18 people, 40-49 — 9 people, 50-59 — 3 people. "
            "(a) Find an estimate for the mean age, to 2 decimal places. (b) State the modal class."
        ),
        answer="mean=30.67, modal class=20-29", answer_type="multiple_valid",
        accepted_equivalents=["30.67 and 20-29", "30.67, 20-29"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"14.5,\ 24.5,\ 34.5,\ 44.5,\ 54.5", explanation="(a) Find the midpoint of each class (e.g. the class '10-19' completed years spans 9.5 to 19.5, so its midpoint is 14.5)."),
            WorkedSolutionStep(step_number=2, work=r"(8\times14.5)+(22\times24.5)+(18\times34.5)+(9\times44.5)+(3\times54.5)=1840", explanation="Multiply each midpoint by its frequency and add."),
            WorkedSolutionStep(step_number=3, work=r"$\text{Estimated mean}=\dfrac{1840}{60}=30.67\ (2\text{dp})$", explanation="Divide by the total number of people (60)."),
            WorkedSolutionStep(step_number=4, work=r"\text{(b) Modal class} = 20\text{-}29", explanation="This is simply the class with the highest frequency (22), no calculation needed."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct midpoints used, including the half-year adjustment for 'completed years' classes"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly multiplies each midpoint by its frequency"),
            MarkSchemePoint(code="A1", marks=1, description="Mean = 30.67 (2dp)"),
            MarkSchemePoint(code="B1", marks=1, description="(b) Modal class correctly identified as 20-29"),
            MarkSchemePoint(code="C1", marks=1, description="Understands the modal class is read directly from the frequencies, not calculated from the mean"),
        ],
        common_mistakes=["Using 15, 25, 35... as midpoints (treating the classes as if they started at whole tens) instead of the correct 14.5, 24.5... for 'completed years' data.", "Confusing modal class (highest frequency) with the class containing the mean."],
        teacher_notes="Two-part exam-style question -- deliberately uses 'completed years' (age data) so the midpoint calculation needs the half-year correction, a common Higher-tier subtlety.",
        verification_notes=["(8*14.5+22*24.5+18*34.5+9*44.5+3*54.5)/60 = 1840/60 = 30.6667 -> 30.67 (2dp); modal class = 20-29 (highest frequency, 22)."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=6,
        skills=["Finding a missing value given the mean", "Calculating the mean, median, mode and range from a list"],
        prerequisites=_PREREQS,
        question=(
            "The mean of five numbers is 8. Four of the numbers are 3, 6, 9 and 13. "
            "(a) Find the fifth number. (b) Verify that the range of all five numbers is 10."
        ),
        answer="fifth number=9, range=10", answer_type="multiple_valid",
        accepted_equivalents=["9 and 10", "fifth=9"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Total needed} = 5\times8=40", explanation="(a) Mean x count gives the required total."),
            WorkedSolutionStep(step_number=2, work=r"$3+6+9+13=31$", explanation="Add the four known numbers."),
            WorkedSolutionStep(step_number=3, work=r"\text{Fifth number} = 40-31=9", explanation="Subtract to find the missing value."),
            WorkedSolutionStep(step_number=4, work=r"3,\ 6,\ 9,\ 9,\ 13", explanation="(b) The full list of five numbers, once the fifth (9) is included."),
            WorkedSolutionStep(step_number=5, work=r"$\text{Range}=13-3=10$, \text{ as required.}", explanation="Largest minus smallest confirms the given range."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correctly finds the required total, 40"),
            MarkSchemePoint(code="A1", marks=1, description="Fifth number = 9"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correctly identifies the largest (13) and smallest (3) of all five numbers"),
            MarkSchemePoint(code="A1", marks=1, description="Range = 10, matching the given value"),
            MarkSchemePoint(code="C1", marks=1, description="Clear concluding statement confirming the range matches, as the 'verify' command word requires"),
        ],
        common_mistakes=["In part (b), forgetting to include the newly-found fifth number (9) when checking the range.", "Not writing a concluding statement for the 'verify' part, losing the communication mark even with correct working."],
        teacher_notes="'Verify' command term -- like a 'show that' question, the result is given and the working/conclusion is what earns the marks, not just a bare final number.",
        verification_notes=["5*8 - (3+6+9+13) = 9; full list 3,6,9,9,13 has range 13-3=10, matching the given value."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-11",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=4, estimated_minutes=8,
        skills=["Finding a missing value given the mean"],
        prerequisites=_PREREQS,
        question=(
            "The mean of 6 numbers is 15. When one number is removed, the mean of the remaining 5 numbers is 14. "
            "Find the number that was removed."
        ),
        answer="20", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Original total} = 6\times15=90", explanation="Mean x count for all 6 numbers."),
            WorkedSolutionStep(step_number=2, work=r"\text{Remaining total} = 5\times14=70", explanation="Mean x count for the 5 numbers left after removal."),
            WorkedSolutionStep(step_number=3, work=r"\text{Removed number} = 90-70=20", explanation="The removed number is exactly the difference between the two totals."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the original total, 90"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the remaining total, 70"),
            MarkSchemePoint(code="M1", marks=1, description="Recognises the removed number equals the difference between the two totals"),
            MarkSchemePoint(code="A1", marks=1, description="20"),
        ],
        common_mistakes=["Trying to work directly with the two means (15 and 14) via some average or difference, rather than converting each to a total first.", "Subtracting the counts (6-5=1) or means (15-14=1) instead of the totals, missing the actual relationship entirely."],
        teacher_notes="Mastery-level: 'removing a number changes the mean' is a genuinely unfamiliar framing versus 'adding a number' (Q6) -- both rely on the same total=mean x count relationship, but working backwards from a REDUCED mean after removal is a step further removed from a direct calculation.",
        verification_notes=["6*15 - 5*14 = 90-70 = 20."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-avg-12",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Calculating the mean, median, mode and range from a list"],
        prerequisites=_PREREQS,
        question="Find the mode of: 3, 5, 5, 7, 8, 5, 9, 7.",
        answer="5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"3\ (\times1),\ 5\ (\times3),\ 7\ (\times2),\ 8\ (\times1),\ 9\ (\times1)", explanation="Count how many times each value appears in the list."),
            WorkedSolutionStep(step_number=2, work=r"\text{Mode} = 5", explanation="5 appears most often (three times), so it is the mode."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly counts the frequency of each value"),
            MarkSchemePoint(code="A1", marks=1, description="5"),
        ],
        common_mistakes=["Confusing mode (most frequent VALUE) with the frequency itself (giving 3 instead of 5).", "Picking 7, which appears twice, without checking 5 appears even more often."],
        teacher_notes="Straightforward mode-from-a-list question, rounding out the four averages (mean, median, mode, range) covered across this set.",
        verification_notes=["5 appears 3 times, more than any other value in the list."],
    ),
]
