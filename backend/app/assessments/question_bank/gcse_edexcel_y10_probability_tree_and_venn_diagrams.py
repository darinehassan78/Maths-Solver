"""Edexcel IGCSE Mathematics A, Higher tier, Year 10 -- Probability ->
Tree Diagrams and Venn Diagrams. Part of the ongoing expansion of the
Assessments & Revision question bank. Every numeric/fraction answer below
was independently re-derived with SymPy before being hardcoded here -- see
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
_TOPIC = "Probability"
_SUBTOPIC = "Tree Diagrams and Venn Diagrams"

_PREREQS = ["Multiplying and adding fractions", "Basic probability rules (probabilities sum to 1)"]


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


PROBABILITY_TREE_AND_VENN_DIAGRAMS: list[Question] = [
    _q(
        id="gcse-edexcel-y10-prob-tree-01",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=2, estimated_minutes=2,
        skills=["Finding probability from a two-way table or bag of objects"],
        prerequisites=_PREREQS,
        question=r"A bag contains 5 red, 3 blue and 2 green counters. A counter is picked at random. Find $P(\text{not red})$.",
        answer="1/2", answer_type="fraction_equivalent",
        accepted_equivalents=["0.5", "5/10"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Not red} = 3+2=5 \text{ counters, out of } 10 \text{ total}", explanation="Count everything that isn't red."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{not red})=\dfrac{5}{10}=\dfrac{1}{2}$", explanation="Simplify the fraction."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="5/10 (or equivalent) correctly identified"),
            MarkSchemePoint(code="A1", marks=1, description="1/2, fully simplified"),
        ],
        common_mistakes=["Finding P(red)=5/10 and forgetting the question asks for 'not red'.", "Using 8 (blue+green) as the denominator instead of the total 10."],
        teacher_notes="Simplest possible complement-of-an-event question, sets up the 'probabilities sum to 1' idea used throughout the rest of this topic.",
        verification_notes=["1 - 5/10 = 1/2 (sympy Rational)."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-02",
        difficulty=1, difficulty_label="Foundation",
        question_type="calculation", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Using a tree diagram for independent events (with replacement)"],
        prerequisites=_PREREQS,
        question=r"A fair spinner has 4 equal sections numbered 1, 2, 3, 4. It is spun twice. Find $P(\text{both spins give the same number})$.",
        answer="1/4", answer_type="fraction_equivalent",
        accepted_equivalents=["0.25", "4/16"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{both } 1)=\tfrac14\times\tfrac14=\tfrac{1}{16}$", explanation="The two spins are independent, so multiply along each matching branch of the tree."),
            WorkedSolutionStep(step_number=2, work=r"\text{Same for both 2, both 3, both 4} \Rightarrow 4\times\tfrac{1}{16}", explanation="There are 4 equally likely ways to get a matching pair (one for each number), so add the 4 branches."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{same}) = \dfrac{4}{16}=\dfrac14$", explanation="Simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds the probability of one matching pair, e.g. 1/16"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly identifies 4 matching branches and adds them"),
            MarkSchemePoint(code="A1", marks=1, description="1/4, fully simplified"),
        ],
        common_mistakes=["Only calculating P(both are 1) and forgetting to add the other 3 matching outcomes.", "Adding the probabilities of the two individual spins (1/4+1/4) instead of multiplying along the tree."],
        teacher_notes="First 'independent events, with replacement' tree-diagram question -- introduces multiplying along branches and adding across branches.",
        verification_notes=["4*(1/4*1/4) = 1/4 (sympy Rational)."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-03",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Using a tree diagram for dependent events (without replacement)"],
        prerequisites=_PREREQS,
        question=r"A bag contains 6 red and 4 blue balls. A ball is picked at random and NOT replaced. A second ball is then picked. Find $P(\text{both red})$.",
        answer="1/3", answer_type="fraction_equivalent",
        accepted_equivalents=["30/90", "0.333"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{1st red})=\dfrac{6}{10}$", explanation="6 red out of 10 balls initially."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{2nd red} \mid \text{1st red})=\dfrac{5}{9}$", explanation="One red ball has been removed and not replaced, so 5 red remain out of 9 total."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{both red})=\dfrac{6}{10}\times\dfrac{5}{9}=\dfrac{30}{90}=\dfrac13$", explanation="Multiply along the branch and simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct first probability 6/10"),
            MarkSchemePoint(code="M1", marks=1, description="Correct second probability 5/9, showing the denominator has reduced"),
            MarkSchemePoint(code="A1", marks=1, description="30/90 (unsimplified) obtained"),
            MarkSchemePoint(code="A1", marks=1, description="1/3, fully simplified"),
        ],
        common_mistakes=["Using 6/10 again for the second pick, forgetting the ball was NOT replaced.", "Reducing the total (denominator) but forgetting to also reduce the number of red balls remaining (numerator)."],
        teacher_notes="First 'without replacement' question -- the key new idea versus Q2 is that the second branch's probabilities change.",
        verification_notes=["Rational(6,10)*Rational(5,9) = 1/3."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-04",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Using a tree diagram for independent events (with replacement)"],
        prerequisites=_PREREQS,
        question=r"A bag contains 3 red and 2 blue balls. A ball is picked, replaced, then a second ball is picked. Find $P(\text{one red and one blue, in either order})$.",
        answer="12/25", answer_type="fraction_equivalent",
        accepted_equivalents=["0.48"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{red then blue})=\dfrac35\times\dfrac25=\dfrac{6}{25}$", explanation="Since the ball is replaced, both picks use the same probabilities: 3/5 red, 2/5 blue."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{blue then red})=\dfrac25\times\dfrac35=\dfrac{6}{25}$", explanation="The other order, giving the same product (multiplication is commutative)."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{one of each})=\dfrac{6}{25}+\dfrac{6}{25}=\dfrac{12}{25}$", explanation="Add the two orders, since either satisfies 'one red and one blue'."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds P(red then blue) = 6/25"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds P(blue then red) = 6/25"),
            MarkSchemePoint(code="A1", marks=1, description="Recognises both orders must be added together"),
            MarkSchemePoint(code="A1", marks=1, description="12/25"),
        ],
        common_mistakes=["Only calculating one order (e.g. red-then-blue) and forgetting 'either order' means two branches must be added.", "Using without-replacement probabilities (2/4 for the second pick) despite the ball being replaced."],
        teacher_notes="Tests the 'either order' idea -- two different tree branches both satisfy the event, so their probabilities must be added.",
        verification_notes=["2*(Rational(3,5)*Rational(2,5)) = 12/25."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-05",
        difficulty=2, difficulty_label="Standard",
        question_type="data_statistics", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Reading and constructing a Venn diagram", "Using set notation and inclusion-exclusion for two sets"],
        prerequisites=_PREREQS,
        question="In a class of 30 students, 18 study French, 15 study Spanish, and 8 study both. Find the number of students who study neither language.",
        answer="5", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$|F\cup S| = 18+15-8=25$", explanation="Inclusion-exclusion: add the two totals, then subtract the overlap (counted twice)."),
            WorkedSolutionStep(step_number=2, work=r"\text{Neither} = 30-25=5", explanation="Subtract from the total class size."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly applies inclusion-exclusion: 18+15-8"),
            MarkSchemePoint(code="A1", marks=1, description="25 studying at least one language obtained"),
            MarkSchemePoint(code="A1", marks=1, description="5 studying neither"),
        ],
        common_mistakes=["Forgetting to subtract the overlap, giving 18+15=33 (more than the class size, an impossible result that should be a red flag).", "Subtracting the overlap twice."],
        teacher_notes="Standard Venn/inclusion-exclusion question -- the foundation every later Venn question in this set builds on.",
        verification_notes=["30-(18+15-8) = 5."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-06",
        difficulty=3, difficulty_label="Challenging",
        question_type="data_statistics", calculator_allowed=True,
        marks=3, estimated_minutes=4,
        skills=["Reading and constructing a Venn diagram", "Using set notation and inclusion-exclusion for two sets"],
        prerequisites=_PREREQS,
        question="In a survey of 50 people, 22 like tea, 25 like coffee, and 10 like both. A person is picked at random. Find the probability that they like tea but not coffee.",
        answer="6/25", answer_type="fraction_equivalent",
        accepted_equivalents=["12/50", "0.24"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Tea only} = 22-10=12", explanation="Subtract those who like both from the total who like tea, to avoid double-counting."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{tea only})=\dfrac{12}{50}=\dfrac{6}{25}$", explanation="Divide by the total surveyed, then simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds tea-only = 12 (22 minus the overlap)"),
            MarkSchemePoint(code="A1", marks=1, description="12/50 (unsimplified) obtained"),
            MarkSchemePoint(code="A1", marks=1, description="6/25, fully simplified"),
        ],
        common_mistakes=["Using 22/50 directly, forgetting that 'tea but not coffee' excludes the overlap.", "Subtracting the overlap from the total surveyed (50) instead of from the tea total (22)."],
        teacher_notes="'X but not Y' phrasing -- tests whether a student correctly identifies which Venn region is being asked for, not just applies inclusion-exclusion mechanically.",
        verification_notes=["Rational(22-10, 50) = 6/25."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-07",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=6,
        skills=["Using a tree diagram for dependent events (without replacement)"],
        prerequisites=_PREREQS,
        question=r"A bag contains 5 red and 3 blue balls. Two balls are picked at random without replacement. Find $P(\text{at least one red})$.",
        answer="25/28", answer_type="fraction_equivalent",
        accepted_equivalents=["0.893"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{no red})=P(\text{both blue})=\dfrac38\times\dfrac27=\dfrac{6}{56}=\dfrac{3}{28}$", explanation="'At least one red' is easier to find via its complement, 'no red at all' -- i.e. both balls are blue."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{at least one red})=1-\dfrac{3}{28}=\dfrac{25}{28}$", explanation="Subtract the complement from 1."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Recognises the complement approach: 1 - P(no red)"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds P(both blue) = 3/8 x 2/7"),
            MarkSchemePoint(code="A1", marks=1, description="3/28 obtained"),
            MarkSchemePoint(code="A1", marks=1, description="25/28"),
        ],
        common_mistakes=["Trying to list all the 'at least one red' branches directly (red-red, red-blue, blue-red) and missing one, rather than using the faster complement method.", "Forgetting the second draw's denominator reduces to 7 (without replacement)."],
        teacher_notes="'At least one' is the standard cue for the complement trick -- introduced here for the first time in this question set.",
        verification_notes=["1 - Rational(3,8)*Rational(2,7) = 25/28."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-08",
        difficulty=3, difficulty_label="Challenging",
        question_type="calculation", calculator_allowed=True,
        marks=4, estimated_minutes=5,
        skills=["Using a tree diagram for independent events (with replacement)"],
        prerequisites=_PREREQS,
        question=(
            r"The probability it rains on a given day is $0.2$. If it rains, the probability a school trip is cancelled is $0.9$. "
            r"If it does not rain, the probability the trip is cancelled is $0.05$. Find the probability the trip is cancelled."
        ),
        answer="0.22", answer_type="numeric_tolerance",
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{rain and cancelled})=0.2\times0.9=0.18$", explanation="Multiply along the 'rain' branch of the tree."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{no rain and cancelled})=0.8\times0.05=0.04$", explanation="Multiply along the 'no rain' branch (P(no rain)=1-0.2=0.8)."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{cancelled})=0.18+0.04=0.22$", explanation="Add the two branches that both end in 'cancelled'."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds P(rain and cancelled) = 0.18"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly finds P(no rain and cancelled) = 0.04, using P(no rain)=0.8"),
            MarkSchemePoint(code="A1", marks=1, description="Recognises both branches must be added"),
            MarkSchemePoint(code="A1", marks=1, description="0.22"),
        ],
        common_mistakes=["Forgetting to find P(no rain)=1-0.2=0.8 and instead using 0.2 again for both branches.", "Only calculating one branch (e.g. rain and cancelled) and giving 0.18 as the final answer."],
        teacher_notes="Classic 'conditional probability tree with two different second-stage probabilities' question -- the probability of the second event genuinely depends on which branch of the first event occurred.",
        verification_notes=["0.2*0.9 + 0.8*0.05 = 0.22."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-09",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Reading and constructing a Venn diagram", "Using set notation and inclusion-exclusion for two sets"],
        prerequisites=_PREREQS + ["Solving linear equations"],
        question=(
            r"In a group of 40 students, $x$ study Physics only, $(x+8)$ study Chemistry only, 5 study both, and 3 study neither. "
            r"Form and solve an equation to find $x$, then state how many students study Chemistry only."
        ),
        answer="x=12, Chemistry only=20", answer_type="multiple_valid",
        accepted_equivalents=["12 and 20", "x=12, 20"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$x+(x+8)+5+3=40$", explanation="Every student falls into exactly one of the four Venn regions, so all four must sum to the total 40."),
            WorkedSolutionStep(step_number=2, work=r"$2x+16=40 \Rightarrow x=12$", explanation="Collect like terms and solve the linear equation."),
            WorkedSolutionStep(step_number=3, work=r"\text{Chemistry only} = x+8 = 20", explanation="Substitute x=12 back into the Chemistry-only expression."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Correct equation formed using all four Venn regions summing to 40"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly collects terms to 2x+16=40 (or equivalent)"),
            MarkSchemePoint(code="A1", marks=1, description="x=12"),
            MarkSchemePoint(code="M1", marks=1, description="Correctly substitutes back into x+8"),
            MarkSchemePoint(code="A1", marks=1, description="Chemistry only = 20"),
            MarkSchemePoint(code="B1", marks=1, description="Correctly identifies that all four regions (not just the two 'only' regions) must be included in the total"),
        ],
        common_mistakes=["Forgetting to include the 'both' and 'neither' regions in the total-40 equation, using only x+(x+8)=40.", "Finding x correctly but forgetting the question asks for Chemistry ONLY, not for x itself."],
        teacher_notes="Exam-style Venn diagram question requiring an algebraic equation to be formed from the four distinct regions -- a genuine probability/algebra crossover at Higher tier.",
        verification_notes=["sympy.solve(Eq(2*x+16,40), x) -> [12]; Chemistry only = 12+8 = 20."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-10",
        difficulty=4, difficulty_label="Exam Style",
        question_type="exam_structured", calculator_allowed=True,
        marks=6, estimated_minutes=8,
        skills=["Using a tree diagram for dependent events (without replacement)"],
        prerequisites=_PREREQS,
        question=(
            r"A box contains 7 red pens and 3 blue pens. Two pens are picked at random without replacement. "
            r"(a) Find $P(\text{both pens are the same colour})$. (b) Find $P(\text{at least one red pen})$."
        ),
        answer="8/15 and 14/15", answer_type="multiple_valid",
        accepted_equivalents=["8/15, 14/15"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"$P(\text{both red})=\dfrac{7}{10}\times\dfrac{6}{9}=\dfrac{42}{90}=\dfrac{7}{15}$", explanation="(a) Multiply along the 'red then red' branch, without replacement."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{both blue})=\dfrac{3}{10}\times\dfrac{2}{9}=\dfrac{6}{90}=\dfrac{1}{15}$", explanation="Multiply along the 'blue then blue' branch."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{same colour})=\dfrac{7}{15}+\dfrac{1}{15}=\dfrac{8}{15}$", explanation="Add the two 'same colour' branches."),
            WorkedSolutionStep(step_number=4, work=r"$P(\text{at least one red})=1-P(\text{both blue})=1-\dfrac{1}{15}=\dfrac{14}{15}$", explanation="(b) Use the complement: 'at least one red' is everything except 'no red at all' (both blue)."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) Correct P(both red) = 7/15"),
            MarkSchemePoint(code="M1", marks=1, description="Correct P(both blue) = 1/15"),
            MarkSchemePoint(code="A1", marks=1, description="8/15"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Recognises the complement approach using P(both blue)"),
            MarkSchemePoint(code="A1", marks=1, description="14/15"),
            MarkSchemePoint(code="B1", marks=1, description="Reuses the P(both blue) value correctly from part (a) rather than recalculating with an error"),
        ],
        common_mistakes=["In part (a), forgetting one of the two 'same colour' branches (usually the less obvious both-blue branch).", "In part (b), recalculating from scratch instead of reusing the P(both blue) value already found in part (a)."],
        teacher_notes="Two-part exam-style question that rewards reusing a part (a) result in part (b) -- the classic Edexcel 'use your answer to the previous part' structure.",
        verification_notes=["Rational(7,10)*Rational(6,9) + Rational(3,10)*Rational(2,9) = 8/15; 1 - Rational(3,10)*Rational(2,9) = 14/15."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-11",
        difficulty=5, difficulty_label="Mastery",
        question_type="problem_solving", calculator_allowed=True,
        marks=6, estimated_minutes=9,
        skills=["Testing two events for independence", "Using set notation and inclusion-exclusion for two sets"],
        prerequisites=_PREREQS,
        question=(
            r"At a school, $P(\text{a student is in Chess Club})=0.4$, $P(\text{a student is in Debate Club})=0.3$, and "
            r"$P(\text{a student is in both})=0.12$. A student is picked at random. "
            r"(a) Show that being in Chess Club and being in Debate Club are independent events. "
            r"(b) Find the probability the student is in neither club."
        ),
        answer="independent since 0.4*0.3=0.12; P(neither)=0.42", answer_type="multiple_valid",
        accepted_equivalents=["0.42", "independent, 0.42"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"\text{Two events are independent if } P(A)\times P(B)=P(A \cap B).", explanation="(a) This is the definition/test for independence."),
            WorkedSolutionStep(step_number=2, work=r"$P(\text{Chess})\times P(\text{Debate}) = 0.4\times0.3=0.12$", explanation="Compute the product of the two individual probabilities."),
            WorkedSolutionStep(step_number=3, work=r"\text{Since this equals the given } P(\text{both})=0.12 \text{, the events are independent.}", explanation="The test is satisfied, so the events are confirmed independent -- as required."),
            WorkedSolutionStep(step_number=4, work=r"$P(\text{at least one club})=0.4+0.3-0.12=0.58$", explanation="(b) Inclusion-exclusion for the union of the two events."),
            WorkedSolutionStep(step_number=5, work=r"$P(\text{neither})=1-0.58=0.42$", explanation="Subtract from 1."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="(a) States the independence test P(A)xP(B)=P(A and B)"),
            MarkSchemePoint(code="A1", marks=1, description="Correctly computes 0.4x0.3=0.12"),
            MarkSchemePoint(code="C1", marks=1, description="Correct conclusion: matches the given 0.12, so independent, as required"),
            MarkSchemePoint(code="M1", marks=1, description="(b) Correct inclusion-exclusion set up: 0.4+0.3-0.12"),
            MarkSchemePoint(code="A1", marks=1, description="0.58 (at least one club) obtained"),
            MarkSchemePoint(code="A1", marks=1, description="0.42 (neither club)"),
        ],
        common_mistakes=["Assuming independence without actually testing it (just asserting it because the question implies it).", "In part (b), adding 0.4+0.3 without subtracting the overlap, double-counting students in both clubs."],
        teacher_notes="Mastery-level: 'show that' independence testing is a genuinely more advanced GCSE Higher skill than mechanically multiplying along a tree, and part (b) then requires recognising the connection between independence and the Venn/inclusion-exclusion approach used elsewhere in this topic.",
        verification_notes=["0.4*0.3 = 0.12 (matches given); 1-(0.4+0.3-0.12) = 0.42."],
    ),
    _q(
        id="gcse-edexcel-y10-prob-tree-12",
        difficulty=2, difficulty_label="Standard",
        question_type="calculation", calculator_allowed=False,
        marks=4, estimated_minutes=5,
        skills=["Using a tree diagram for independent events (with replacement)"],
        prerequisites=_PREREQS,
        question=r"A fair six-sided dice is rolled twice. Find $P(\text{the sum of the two rolls is } 7)$.",
        answer="1/6", answer_type="fraction_equivalent",
        accepted_equivalents=["6/36", "0.167"],
        worked_solution=[
            WorkedSolutionStep(step_number=1, work=r"(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)", explanation="List every pair of rolls that sums to 7 -- there are 6 such pairs."),
            WorkedSolutionStep(step_number=2, work=r"\text{Total possible outcomes} = 6\times6=36", explanation="Each roll has 6 outcomes, and the two rolls are independent."),
            WorkedSolutionStep(step_number=3, work=r"$P(\text{sum}=7)=\dfrac{6}{36}=\dfrac16$", explanation="Divide and simplify."),
        ],
        mark_scheme=[
            MarkSchemePoint(code="M1", marks=1, description="Total outcomes correctly identified as 36"),
            MarkSchemePoint(code="M1", marks=1, description="All 6 pairs summing to 7 correctly listed"),
            MarkSchemePoint(code="A1", marks=1, description="6/36 (unsimplified) obtained"),
            MarkSchemePoint(code="A1", marks=1, description="1/6, fully simplified"),
        ],
        common_mistakes=["Missing a pair when listing outcomes (commonly forgetting that (2,5) and (5,2) are both separate, distinct outcomes).", "Using 21 (the number of UNORDERED pairs) as the denominator instead of 36 (ordered outcomes)."],
        teacher_notes="Sample-space-listing approach as an alternative to a tree diagram -- useful for showing students there is more than one valid method for the same independent-events question.",
        verification_notes=["Rational(6,36) = 1/6."],
    ),
]
