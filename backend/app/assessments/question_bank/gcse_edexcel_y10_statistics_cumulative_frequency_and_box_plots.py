"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Statistics ->
Cumulative Frequency and Box Plots. Part of the ongoing expansion of the
Assessments & Revision question bank. Every answer below was
independently re-derived with Python/SymPy before being hardcoded here --
see tests/test_assessments.py.

Original questions written for this app; not copied from any past paper
or the project's DARINE/IGCSE resource folder (used only to confirm
authentic Edexcel command-word/mark-scheme style). Questions are posed
against a numeric frequency table rather than a plotted curve/diagram, so
they can be answered and auto-marked precisely -- the same linear-
interpolation method a student would use reading a real cumulative
frequency graph is used throughout (see each worked solution).
"""
from app.assessments.schemas import MarkSchemePoint, Question, WorkedSolutionStep

_CURRICULUM = "GCSE / IGCSE"
_EXAM_BOARD = "Edexcel"
_QUALIFICATION = "IGCSE Mathematics A"
_YEAR = "Year 10"
_COURSE = "Higher"
_TOPIC = "Statistics"
_SUBTOPIC = "Cumulative Frequency and Box Plots"

_PREREQS = ["Calculating the mean, median, mode and range from a list", "Fraction and decimal arithmetic"]

_TABLE_TEXT = (
    "0<t≤10 — 4 people, 10<t≤20 — 9 people, 20<t≤30 — 12 people, 30<t≤40 — 5 people (30 people in total)"
)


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


STATISTICS_CUMULATIVE_FREQUENCY_AND_BOX_PLOTS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-stat-cf-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="data_statistics", calculator_allowed=True,
        marks=1, estimated_minutes=2,
        skills=["Reading cumulative frequency from a table"],
        prerequisites=_PREREQS,
        question=f"A survey of 30 people's travel times, $t$ minutes, gives: {_TABLE_TEXT}. Find the cumulative frequency for $t\\leq20$.",
        answer="13", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"4+9=13", explanation="Cumulative frequency up to a class is the running total of all frequencies up to and including that class."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="13")],
        common_mistakes=["Giving just the frequency of the 10<t<=20 class (9) instead of the RUNNING total.", "Including the next class (20<t<=30) by mistake."],
        teacher_notes="Basic running-total skill every later question in this set depends on.",
        verification_notes=["4+9 = 13."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="data_statistics", calculator_allowed=True,
        marks=1, estimated_minutes=1,
        skills=["Reading cumulative frequency from a table"],
        prerequisites=_PREREQS,
        question=f"Using the same data ({_TABLE_TEXT}), state the total number of people surveyed, $n$.",
        answer="30", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"4+9+12+5=30", explanation="Add every frequency (equivalently, this is the final cumulative frequency value)."),
        ],
        mark_scheme=[MarkSchemePoint(code="B1", marks=1, description="30")],
        common_mistakes=["Counting the number of CLASSES (4) instead of the total number of people.", "Arithmetic slip adding the four frequencies."],
        teacher_notes="Establishes n, needed for every median/quartile position calculation (n/2, n/4, 3n/4) in this set.",
        verification_notes=["4+9+12+5 = 30."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-03",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Estimating the median from cumulative frequency"],
        prerequisites=_PREREQS,
        question=f"Using the same data ({_TABLE_TEXT}), estimate the median travel time, to 1 decimal place.",
        answer="21.7", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Median position} = \dfrac{n}{2}=15", explanation="The median is estimated at the n/2-th value for grouped data."),
            WorkedSolutionStep(step_number=2, work=r"\text{Cumulative frequencies: } 4,\ 13,\ 25,\ 30 \Rightarrow \text{the 15th value falls in class } 20<t\leq30", explanation="Find which class the 15th value falls into, using the running totals."),
            WorkedSolutionStep(step_number=3, work=r"\text{Median}\approx20+\dfrac{15-13}{12}\times10=21.7\ (1\text{dp})", explanation="Linear interpolation within the class: how far through the class (as a fraction of its frequency), scaled by the class width."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the median position as n/2=15"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the class 20<t<=30 using the cumulative frequencies"),
            MarkSchemePoint(code="A1", marks=1, description="Correct interpolation set up: 20+((15-13)/12)x10"),
            MarkSchemePoint(code="A1", marks=1, description="21.7 (1dp)"),
        ],
        common_mistakes=["Using n (30) instead of n/2 (15) as the position to locate.", "Interpolating with the wrong class's cumulative frequencies (e.g. using 4 and 13 for the 10<t<=20 class instead of 13 and 25 for the correct class 20<t<=30)."],
        teacher_notes="Standard Edexcel linear-interpolation method for an estimated median from grouped data -- the same method used to read a value off a real cumulative frequency graph.",
        verification_notes=["20+((15-13)/12)*10 = 21.6667 -> 21.7 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-04",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Estimating the median from cumulative frequency"],
        prerequisites=_PREREQS,
        question=f"Using the same data ({_TABLE_TEXT}), estimate the lower quartile ($Q_1$), to 1 decimal place.",
        answer="13.9", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Q_1 \text{ position} = \dfrac{n}{4}=7.5", explanation="The lower quartile is estimated at the n/4-th value."),
            WorkedSolutionStep(step_number=2, work=r"\text{Cumulative frequencies: } 4,\ 13 \Rightarrow \text{the 7.5th value falls in class } 10<t\leq20", explanation="4 people are below this class, 13 by the end of it, so the 7.5th value lies within it."),
            WorkedSolutionStep(step_number=3, work=r"Q_1\approx10+\dfrac{7.5-4}{9}\times10=13.9\ (1\text{dp})", explanation="Linear interpolation within the class."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the Q1 position as n/4=7.5"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the class 10<t<=20"),
            MarkSchemePoint(code="A1", marks=1, description="Correct interpolation set up: 10+((7.5-4)/9)x10"),
            MarkSchemePoint(code="A1", marks=1, description="13.9 (1dp)"),
        ],
        common_mistakes=["Using n/2 (the median position) instead of n/4.", "Interpolating from the START of the wrong class."],
        teacher_notes="Same interpolation method as Q3 (median), applied to the lower quartile position n/4.",
        verification_notes=["10+((7.5-4)/9)*10 = 13.8889 -> 13.9 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-05",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Estimating the median from cumulative frequency"],
        prerequisites=_PREREQS,
        question=f"Using the same data ({_TABLE_TEXT}), estimate the upper quartile ($Q_3$), to 1 decimal place.",
        answer="27.9", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Q_3 \text{ position} = \dfrac{3n}{4}=22.5", explanation="The upper quartile is estimated at the 3n/4-th value."),
            WorkedSolutionStep(step_number=2, work=r"\text{Cumulative frequencies: } 13,\ 25 \Rightarrow \text{the 22.5th value falls in class } 20<t\leq30", explanation="13 people are below this class, 25 by the end of it, so the 22.5th value lies within it."),
            WorkedSolutionStep(step_number=3, work=r"Q_3\approx20+\dfrac{22.5-13}{12}\times10=27.9\ (1\text{dp})", explanation="Linear interpolation within the class."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the Q3 position as 3n/4=22.5"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the class 20<t<=30"),
            MarkSchemePoint(code="A1", marks=1, description="Correct interpolation set up: 20+((22.5-13)/12)x10"),
            MarkSchemePoint(code="A1", marks=1, description="27.9 (1dp)"),
        ],
        common_mistakes=["Using n/4 (the lower quartile position) instead of 3n/4.", "Using the same class as the median (Q3 and the median happen to share a class here, but the interpolation position within it is different)."],
        teacher_notes="Completes the three key cumulative-frequency positions (median, Q1, Q3) -- deliberately shares its class with the median (Q3) to test whether students still use the correct POSITION (22.5, not 15) within it.",
        verification_notes=["20+((22.5-13)/12)*10 = 27.9167 -> 27.9 (1dp)."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Finding the interquartile range"],
        prerequisites=_PREREQS,
        question=r"The lower quartile of a data set is $14$ and the upper quartile is $28$. Find the interquartile range (IQR).",
        answer="14", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{IQR}=Q_3-Q_1=28-14", explanation="The interquartile range is the difference between the upper and lower quartiles."),
            WorkedSolutionStep(step_number=2, work=r"=14", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct method, Q3-Q1"),
            MarkSchemePoint(code="A1", marks=1, description="14"),
        ],
        common_mistakes=["Adding Q1 and Q3 instead of subtracting.", "Subtracting the wrong way round (14-28=-14) -- the IQR must be positive."],
        teacher_notes="Direct IQR recall using given quartile values, independent of the interpolation method in Q3-Q5.",
        verification_notes=["28-14 = 14."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="multi_step", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Estimating the median from cumulative frequency", "Finding the interquartile range"],
        prerequisites=_PREREQS,
        question=f"Using the same data ({_TABLE_TEXT}), find an estimate for the interquartile range, using your estimates for $Q_1$ and $Q_3$ (each to 1 decimal place).",
        answer="14.0", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"Q_1\approx13.9,\quad Q_3\approx27.9", explanation="Reuse the interpolated estimates from Q4 and Q5."),
            WorkedSolutionStep(step_number=2, work=r"\text{IQR}=27.9-13.9=14.0", explanation="Subtract."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct Q1 estimate, 13.9 (or the correct interpolation method shown)"),
            MarkSchemePoint(code="M1", marks=1, description="Correct Q3 estimate, 27.9 (or the correct interpolation method shown)"),
            MarkSchemePoint(code="A1", marks=1, description="Both quartiles correctly identified as coming from grouped-data interpolation, not read directly from the table"),
            MarkSchemePoint(code="A1", marks=1, description="Correct subtraction Q3-Q1"),
            MarkSchemePoint(code="A1", marks=1, description="14.0"),
        ],
        common_mistakes=["Using the ROUNDED quartile values from earlier working but then re-deriving them inconsistently, introducing small errors.", "Confusing this multi-step 'estimate the IQR from a table' question with Q6's direct 'IQR from given quartiles' question, and expecting the values to be handed to them."],
        teacher_notes="Requires students to generate BOTH quartile estimates themselves via interpolation (unlike Q6, where they're given) before combining them -- the full estimated-IQR process end to end.",
        verification_notes=["Q1=13.8889->13.9, Q3=27.9167->27.9; 27.9-13.9=14.0 (raw unrounded IQR=27.9167-13.8889=14.0278, close enough that rounding each quartile first still gives 14.0)."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Reading and interpreting a box plot"],
        prerequisites=_PREREQS,
        question=r"A box plot has five-number summary: minimum $5$, $Q_1=12$, median $18$, $Q_3=25$, maximum $40$. Find the interquartile range.",
        answer="13", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{IQR}=Q_3-Q_1=25-12", explanation="Read Q1 and Q3 directly from the five-number summary."),
            WorkedSolutionStep(step_number=2, work=r"=13", explanation="Evaluate."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies Q1 and Q3 from the five-number summary (not min/max)"),
            MarkSchemePoint(code="A1", marks=1, description="13"),
        ],
        common_mistakes=["Using the range (max-min=35) instead of the interquartile range (Q3-Q1).", "Using the median instead of one of the quartiles."],
        teacher_notes="Tests reading the correct TWO values (Q1 and Q3, not min/max or median) out of a five-number summary -- the box-plot equivalent of Q6's direct calculation.",
        verification_notes=["25-12 = 13."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Identifying outliers using the IQR"],
        prerequisites=_PREREQS,
        question=r"A data set has $Q_1=12$ and $Q_3=25$. A value is considered an outlier if it is more than $1.5\times\text{IQR}$ above $Q_3$. Find this upper outlier boundary.",
        answer="44.5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{IQR}=25-12=13", explanation="Find the interquartile range first."),
            WorkedSolutionStep(step_number=2, work=r"1.5\times13=19.5", explanation="Find 1.5 times the IQR -- the standard outlier-detection multiplier."),
            WorkedSolutionStep(step_number=3, work=r"25+19.5=44.5", explanation="Add this to Q3 to find the upper boundary."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct IQR found, 13"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds 1.5xIQR=19.5"),
            MarkSchemePoint(code="A1", marks=1, description="44.5"),
        ],
        common_mistakes=["Adding 1.5xIQR to the median or to Q1 instead of Q3.", "Forgetting the 1.5 multiplier and just adding the IQR itself (25+13=38)."],
        teacher_notes="The standard 1.5xIQR outlier rule -- a genuine Higher-tier statistics extension beyond just describing spread.",
        verification_notes=["25+1.5*13 = 44.5."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Reading and interpreting a box plot"],
        prerequisites=_PREREQS,
        question=(
            r"Class A's test scores have five-number summary: min 10, $Q_1=20$, median 30, $Q_3=40$, max 50. "
            r"Class B's test scores have five-number summary: min 15, $Q_1=28$, median 35, $Q_3=42$, max 48. "
            r"Find the interquartile range of each class."
        ),
        answer="A=20, B=14", answer_type="multiple_valid",
        accepted_equivalents=["20 and 14", "IQR_A=20, IQR_B=14"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{IQR}_A=40-20=20", explanation="Class A: Q3 minus Q1."),
            WorkedSolutionStep(step_number=2, work=r"\text{IQR}_B=42-28=14", explanation="Class B: Q3 minus Q1."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct method for Class A, Q3-Q1"),
            MarkSchemePoint(code="A1", marks=1, description="IQR_A=20"),
            MarkSchemePoint(code="M1", marks=1, description="Correct method for Class B, Q3-Q1"),
            MarkSchemePoint(code="A1", marks=1, description="IQR_B=14"),
        ],
        common_mistakes=["Comparing the ranges (max-min) instead of the interquartile ranges when the question specifically asks for IQR.", "Mixing up which five-number summary belongs to which class."],
        teacher_notes="Sets up a genuine two-distribution comparison (Class A's wider spread, IQR=20, vs Class B's more consistent scores, IQR=14) -- the numeric groundwork a real 'compare the two box plots' exam question would build its written comparison on.",
        verification_notes=["40-20 = 20; 42-28 = 14."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Finding the interquartile range"],
        prerequisites=_PREREQS,
        question=r"A data set has median $25$, lower quartile $Q_1=20$, and interquartile range $10$. Find the upper quartile, $Q_3$.",
        answer="30", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{IQR}=Q_3-Q_1 \Rightarrow 10=Q_3-20", explanation="Rearrange the IQR formula to make Q3 the subject."),
            WorkedSolutionStep(step_number=2, work=r"$Q_3=20+10=30$", explanation="Solve for Q3."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly rearranges IQR=Q3-Q1 to make Q3 the subject"),
            MarkSchemePoint(code="A1", marks=1, description="Correct substitution of Q1=20 and IQR=10"),
            MarkSchemePoint(code="A1", marks=1, description="30"),
        ],
        common_mistakes=["Using the median (25) instead of Q1 (20) in the rearranged formula.", "Subtracting instead of adding when rearranging (20-10=10)."],
        teacher_notes="'Reverse' IQR question -- rearranging the IQR=Q3-Q1 relationship rather than just applying it directly as in Q6/Q8.",
        verification_notes=["20+10 = 30."],
    ),
    _q(
        id="gcse-edexcel-y10-stat-cf-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Reading cumulative frequency from a table", "Estimating the median from cumulative frequency"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=(
            r"A grouped frequency table for 30 data values has classes $0<x\leq10$ (frequency 4), $10<x\leq20$ (frequency $f$), "
            r"$20<x\leq30$ (frequency 12), $30<x\leq40$ (frequency 5). (a) Find the value of $f$. "
            r"(b) State which class the median (the 15th value) falls into."
        ),
        answer="f=9, median class=20-30", answer_type="multiple_valid",
        accepted_equivalents=["9 and 20-30", "f=9, 20<x<=30"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$4+f+12+5=30$", explanation="(a) All four frequencies must sum to the total, 30."),
            WorkedSolutionStep(step_number=2, work=r"$f=30-21=9$", explanation="Solve for f."),
            WorkedSolutionStep(step_number=3, work=r"\text{Cumulative frequencies: } 4,\ 13,\ 25,\ 30", explanation="(b) Build the running totals using the now-complete table."),
            WorkedSolutionStep(step_number=4, work=r"\text{The 15th value falls in class } 20<x\leq30 \text{ (since CF is 13 just before it, and 25 by the end of it)}", explanation="Locate which class the median position falls into."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct equation formed, 4+f+12+5=30"),
            MarkSchemePoint(code="A1", marks=1, description="f=9"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct cumulative frequencies built using the completed table"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies the median position, 15"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies 20<x<=30 as the class containing the 15th value"),
            MarkSchemePoint(code="C1", marks=1, description="Clear reasoning given: CF=13 before the class, CF=25 by the end of it, so the 15th value must lie within it"),
        ],
        common_mistakes=["Finding f correctly but then building the cumulative frequency table using the ORIGINAL (incomplete) frequencies, still leaving a gap.", "Choosing the class based on frequency size (12 is the largest frequency) rather than the actual cumulative-frequency position."],
        teacher_notes="Mastery-level: requires reconstructing a missing table value algebraically BEFORE any cumulative-frequency reasoning can even begin -- a genuine algebra/statistics connection, not just a harder version of the direct-lookup questions earlier in this set.",
        verification_notes=["30-4-12-5 = 9; cumulative frequencies 4,13,25,30; 15th value falls in 20<x<=30 since 13<15<=25."],
    ),
]
