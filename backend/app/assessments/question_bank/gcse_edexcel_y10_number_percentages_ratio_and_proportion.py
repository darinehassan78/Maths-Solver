"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Number ->
Percentages, Ratio and Proportion. Part of the ongoing expansion of the
Assessments & Revision question bank. Every answer below was
independently re-derived with SymPy before being hardcoded here -- see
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
_TOPIC = "Number"
_SUBTOPIC = "Percentages, Ratio and Proportion"

_PREREQS = ["Fraction and decimal arithmetic", "Multiplying and dividing"]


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


NUMBER_PERCENTAGES_RATIO_AND_PROPORTION: list[Question] = [
    _q(
        id="gcse-edexcel-y10-num-pct-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Percentage increase and decrease"],
        prerequisites=_PREREQS,
        question=r"Increase $80$ by $15\%$.",
        answer="92", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$100\%+15\%=115\%=1.15$", explanation="A 15% increase means the result is 115% of the original -- convert to a decimal multiplier."),
            WorkedSolutionStep(step_number=2, work=r"$80\times1.15=92$", explanation="Multiply by the decimal multiplier."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct multiplier, 1.15"),
            MarkSchemePoint(code="A1", marks=1, description="92"),
        ],
        common_mistakes=["Finding 15% of 80 (=12) and stopping there, forgetting to add it back to the original 80.", "Using 0.15 as the multiplier instead of 1.15."],
        teacher_notes="The single-multiplier method for percentage change -- faster and less error-prone than 'find the percentage, then add/subtract'.",
        verification_notes=["80*1.15 = 92."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Percentage increase and decrease"],
        prerequisites=_PREREQS,
        question=r"Decrease $250$ by $20\%$.",
        answer="200", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$100\%-20\%=80\%=0.8$", explanation="A 20% decrease means the result is 80% of the original."),
            WorkedSolutionStep(step_number=2, work=r"$250\times0.8=200$", explanation="Multiply by the decimal multiplier."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct multiplier, 0.8"),
            MarkSchemePoint(code="A1", marks=1, description="200"),
        ],
        common_mistakes=["Using 0.2 as the multiplier instead of 0.8.", "Finding 20% of 250 (=50) and giving that as the final answer instead of subtracting it from 250."],
        teacher_notes="Decrease counterpart to Q1 -- same single-multiplier method.",
        verification_notes=["250*0.8 = 200."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Sharing an amount in a given ratio"],
        prerequisites=_PREREQS,
        question=r"Share $£360$ in the ratio $4:5$.",
        answer="160 and 200", answer_type="multiple_valid",
        accepted_equivalents=["£160 and £200", "160, 200"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"4+5=9 \text{ parts total}", explanation="Add the ratio parts to find how many equal shares the total splits into."),
            WorkedSolutionStep(step_number=2, work=r"\text{One part}=360\div9=40", explanation="Divide the total by the number of parts."),
            WorkedSolutionStep(step_number=3, work=r"4\times40=160,\quad 5\times40=200", explanation="Multiply the value of one part by each side of the ratio."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the total number of parts, 9"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the value of one part, 40"),
            MarkSchemePoint(code="A1", marks=1, description="£160 and £200, both stated"),
        ],
        common_mistakes=["Dividing 360 by 2 (the number of ratio terms) instead of 9 (the total number of parts).", "Only giving one of the two shares."],
        teacher_notes="The standard 'find one part, then scale up' ratio-sharing method.",
        verification_notes=["Rational(360,9)*4=160, Rational(360,9)*5=200."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-04",
        difficulty=2, difficulty_label="Standard",
        question_type="short_answer", calculator_allowed=False,
        marks=2, estimated_minutes=2,
        skills=["Simplifying a ratio"],
        prerequisites=_PREREQS,
        question=r"Simplify the ratio $18:24$ fully.",
        answer="3:4", answer_type="multiple_valid",
        accepted_equivalents=["3 : 4"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{HCF of 18 and 24} = 6", explanation="Find the highest common factor of both numbers."),
            WorkedSolutionStep(step_number=2, work=r"18\div6=3,\quad 24\div6=4", explanation="Divide both parts of the ratio by the HCF."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies the HCF, 6"),
            MarkSchemePoint(code="A1", marks=1, description="3:4"),
        ],
        common_mistakes=["Dividing by a common factor that isn't the HIGHEST (e.g. dividing by 2, giving 9:12, which isn't fully simplified).", "Dividing only one side of the ratio by 6."],
        teacher_notes="Basic ratio simplification, prerequisite for every later ratio question.",
        verification_notes=["Rational(18,24) = 3/4, i.e. 18:24 = 3:4."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-05",
        difficulty=2, difficulty_label="Standard",
        question_type="reasoning", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Reverse percentage problems"],
        prerequisites=_PREREQS,
        question=r"After a $20\%$ increase, the price of a jacket is $£96$. Find the original price.",
        answer="80", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"96 \text{ represents } 120\% \text{ of the original price}", explanation="A 20% increase means the new price is 120% of the original -- NOT 96=80%+20% subtracted directly."),
            WorkedSolutionStep(step_number=2, work=r"\text{Original}=96\div1.2=80", explanation="Divide by the decimal multiplier to reverse the increase."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies 96 represents 120% (1.2) of the original"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly divides (not multiplies) to reverse the percentage"),
            MarkSchemePoint(code="A1", marks=1, description="£80"),
        ],
        common_mistakes=["Finding 20% of 96 and subtracting it from 96 (96-19.20=76.80) -- this is WRONG, since 20% of the ORIGINAL price is not the same as 20% of the NEW price.", "Multiplying by 1.2 instead of dividing."],
        teacher_notes="The classic reverse-percentage misconception -- 20% of the new value is not the same as 20% of the original, which is exactly why the single-multiplier division method is needed.",
        verification_notes=["96/1.2 = 80."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-06",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Compound interest"],
        prerequisites=_PREREQS,
        question=r"£2000 is invested at $3\%$ compound interest per annum. Find the total value of the investment after 2 years, to the nearest penny.",
        answer="2121.80", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Multiplier per year}=1.03", explanation="A 3% annual increase corresponds to a multiplier of 1.03."),
            WorkedSolutionStep(step_number=2, work=r"$2000\times1.03^2$", explanation="Compound interest means the multiplier is applied repeatedly -- once per year, as a power."),
            WorkedSolutionStep(step_number=3, work=r"$2000\times1.0609=2121.80$", explanation="Evaluate and round to the nearest penny."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct multiplier per year, 1.03"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly raises the multiplier to the power 2 (for 2 years)"),
            MarkSchemePoint(code="A1", marks=1, description="Unrounded value 2121.799... obtained"),
            MarkSchemePoint(code="A1", marks=1, description="£2121.80"),
        ],
        common_mistakes=["Using simple interest instead (2000+2x(3% of 2000)=2120), which gives a similar but WRONG answer, missing that compound interest earns interest on the interest too.", "Multiplying by 1.03 x 2 (=2.06) instead of 1.03 squared."],
        teacher_notes="Compound interest via the repeated-multiplier method -- the (1+r)^n structure that also underlies compound depreciation.",
        verification_notes=["2000*1.03**2 = 2121.7999... -> 2121.80 (nearest penny)."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Direct proportion"],
        prerequisites=_PREREQS,
        question=r"$y$ is directly proportional to $x$. Given $y=15$ when $x=3$, find $y$ when $x=8$.",
        answer="40", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$y=kx \Rightarrow 15=k(3) \Rightarrow k=5$", explanation="Direct proportion means y=kx for a constant k -- use the given pair of values to find k."),
            WorkedSolutionStep(step_number=2, work=r"$y=5(8)=40$", explanation="Substitute x=8 into the now-complete formula y=5x."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the constant of proportionality, k=5"),
            MarkSchemePoint(code="A1", marks=1, description="Correct formula y=5x used"),
            MarkSchemePoint(code="A1", marks=1, description="40"),
        ],
        common_mistakes=["Using a scale-factor shortcut (8/3 x 15) without understanding why it works, which becomes unreliable for more complex proportion problems.", "Finding k correctly but substituting into y=kx incorrectly (e.g. computing 5/8 instead of 5x8)."],
        teacher_notes="The formal 'find k, then use the formula' method for direct proportion -- more robust than a scale-factor shortcut for later, harder proportion problems.",
        verification_notes=["k=Rational(15,3)=5; y=5*8=40."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=3,
        skills=["Inverse proportion"],
        prerequisites=_PREREQS,
        question=r"$y$ is inversely proportional to $x$. Given $y=4$ when $x=9$, find $y$ when $x=6$.",
        answer="6", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$y=\dfrac{k}{x} \Rightarrow 4=\dfrac{k}{9} \Rightarrow k=36$", explanation="Inverse proportion means y=k/x for a constant k -- use the given pair of values to find k."),
            WorkedSolutionStep(step_number=2, work=r"$y=\dfrac{36}{6}=6$", explanation="Substitute x=6 into the now-complete formula y=36/x."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the constant of proportionality, k=36 (by multiplying, not dividing)"),
            MarkSchemePoint(code="A1", marks=1, description="Correct formula y=36/x used"),
            MarkSchemePoint(code="A1", marks=1, description="6"),
        ],
        common_mistakes=["Treating this as direct proportion and using y=kx instead of y=k/x -- as x decreases, y should INCREASE for inverse proportion, which this mistake gets backwards.", "Finding k=36 correctly but then dividing 6 by 36 instead of 36 by 6."],
        teacher_notes="Direct counterpart to Q7 -- inverse rather than direct proportion, testing whether students correctly distinguish y=kx from y=k/x.",
        verification_notes=["k=4*9=36; y=36/6=6."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-09",
        difficulty=3, difficulty_label="Challenging",
        question_type="algebraic_manipulation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Sharing an amount in a given ratio"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=r"$a:b=3:5$ and $a+b=48$. Find the values of $a$ and $b$.",
        answer="a=18, b=30", answer_type="multiple_valid",
        accepted_equivalents=["18 and 30", "a=18 b=30"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"3+5=8 \text{ parts total}", explanation="The ratio 3:5 splits a+b into 8 equal parts."),
            WorkedSolutionStep(step_number=2, work=r"\text{One part}=48\div8=6", explanation="Divide the total by the number of parts."),
            WorkedSolutionStep(step_number=3, work=r"$a=3\times6=18,\quad b=5\times6=30$", explanation="Scale each side of the ratio by the value of one part."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the total number of parts, 8"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the value of one part, 6"),
            MarkSchemePoint(code="A1", marks=1, description="a=18 and b=30, both stated"),
        ],
        common_mistakes=["Dividing 48 by 2 (the number of variables) instead of 8 (the number of ratio parts).", "Mixing up which of a, b gets the 3 parts and which gets the 5."],
        teacher_notes="Ratio-sharing dressed in algebraic notation (a and b instead of pounds) -- exactly the same method as Q3, in a more abstract form.",
        verification_notes=["Rational(48,8)*3=18, Rational(48,8)*5=30; check 18+30=48."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Reverse percentage problems"],
        prerequisites=_PREREQS,
        question=r"A price of $£84$ already includes $20\%$ VAT. Find (a) the price before VAT was added, and (b) the amount of VAT charged.",
        answer="70 and 14", answer_type="multiple_valid",
        accepted_equivalents=["£70 and £14", "70, 14"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"£84 \text{ represents } 120\% \text{ of the price before VAT}", explanation="Adding 20% VAT means the final price is 120% of the original."),
            WorkedSolutionStep(step_number=2, work=r"$\text{Price before VAT}=84\div1.2=£70$", explanation="(a) Divide to reverse the percentage increase."),
            WorkedSolutionStep(step_number=3, work=r"$\text{VAT}=84-70=£14$", explanation="(b) The VAT is the difference between the final and original prices."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correctly identifies 84 represents 120% of the original"),
            MarkSchemePoint(code="A1", marks=1, description="£70"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct method: 84 minus the part (a) answer"),
            MarkSchemePoint(code="A1", marks=1, description="£14"),
        ],
        common_mistakes=["Finding 20% of £84 (=£16.80) directly as the VAT amount, instead of first reversing to find the pre-VAT price.", "In part (b), forgetting to subtract and just restating 20% of 84."],
        teacher_notes="Real-world reverse-percentage context (VAT) -- exactly the Q5 skill, extended to a genuine two-part exam structure.",
        verification_notes=["84/1.2 = 70; 84-70 = 14."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-11",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=5, estimated_minutes=7,
        skills=["Compound interest"],
        prerequisites=_PREREQS,
        question=(
            r"£1000 is invested for 3 years. Option A pays $5\%$ simple interest per year. Option B pays $4.5\%$ compound interest per year. "
            r"Find the total value under each option, and state which option gives more money, and by how much (to the nearest penny)."
        ),
        answer="A=1150, B=1141.17, A better by 8.83", answer_type="multiple_valid",
        accepted_equivalents=["1150 and 1141.17, difference 8.83", "8.83"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Option A: } 1000+3\times(5\%\text{ of }1000)=1000+150=£1150", explanation="Simple interest earns the SAME amount of interest (5% of the ORIGINAL 1000) every year."),
            WorkedSolutionStep(step_number=2, work=r"\text{Option B: } 1000\times1.045^3=£1141.17\ (2\text{dp})", explanation="Compound interest uses the repeated-multiplier method."),
            WorkedSolutionStep(step_number=3, work=r"1150-1141.17=£8.83", explanation="Option A gives more money -- find the difference."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct simple interest total, £1150"),
            MarkSchemePoint(code="M1", marks=1, description="Correct compound interest method, 1000x1.045^3"),
            MarkSchemePoint(code="A1", marks=1, description="£1141.17 (2dp)"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly identifies Option A as better"),
            MarkSchemePoint(code="A1", marks=1, description="Correct difference, £8.83"),
        ],
        common_mistakes=["Assuming compound interest always beats simple interest, without realising that for a short time period (3 years) and a lower rate (4.5% vs 5%), simple interest can still win.", "Computing 1000x1.045x3 (multiplying, not raising to a power) for the compound option -- this is actually closer to simple interest and gives the wrong value."],
        teacher_notes="Deliberately set up so simple interest WINS over compound interest -- challenges the common assumption that compound interest is always the better deal, which is only true over a long enough time period or at a high enough rate.",
        verification_notes=["1000*0.05*3=150, total 1150; 1000*1.045**3=1141.1661 -> 1141.17 (2dp); 1150-1141.17=8.83."],
    ),
    _q(
        id="gcse-edexcel-y10-num-pct-12",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Percentage increase and decrease"],
        prerequisites=_PREREQS,
        question=(
            r"A shop increases the price of an item by $20\%$, then later reduces the NEW price by $20\%$ in a sale. "
            r"Find the overall percentage change from the original price."
        ),
        answer="4% decrease", answer_type="multiple_valid",
        accepted_equivalents=["-4%", "4% decrease", "decrease of 4%"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{After the increase: } 1.2\times P", explanation="Let the original price be P; a 20% increase gives a multiplier of 1.2."),
            WorkedSolutionStep(step_number=2, work=r"\text{After the decrease: } 0.8\times(1.2P)=0.96P", explanation="The 20% decrease is applied to the NEW (already-increased) price, using a multiplier of 0.8."),
            WorkedSolutionStep(step_number=3, work=r"0.96P \text{ is } 96\% \text{ of the original} \Rightarrow \text{a } 4\% \text{ decrease overall}", explanation="Compare the final multiplier to the original 100%."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly applies the 1.2 multiplier for the increase"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly applies the 0.8 multiplier to the ALREADY-INCREASED price, not the original"),
            MarkSchemePoint(code="A1", marks=1, description="Combined multiplier 0.96 correctly found"),
            MarkSchemePoint(code="A1", marks=1, description="4% decrease correctly stated (not 'no change' or '4% increase')"),
        ],
        common_mistakes=["Assuming a 20% increase followed by a 20% decrease cancels out to give no overall change -- this is the entire point of the question, and it is FALSE, because the second 20% is a percentage of a larger amount.", "Applying both percentages to the ORIGINAL price separately (P+0.2P-0.2P=P) instead of applying the second one to the new, increased price."],
        teacher_notes="Mastery-level: directly targets the extremely common misconception that a percentage increase and an equal percentage decrease cancel out -- they never do (except when the change is 0%), because the base amount changes between the two operations.",
        verification_notes=["1.2*0.8 = 0.96, i.e. a 4% overall decrease."],
    ),
]
