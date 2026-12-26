"""Simple & Compound Interest. Rewritten 2026-10-02 at the user's request
(same slug, compound-and-simple-interest) to add compounding frequency and
step-by-step Casio fx-CG50 Financial (TVM) app instructions. The previous
version wrongly said the fx-CG50 has no finance mode. Reverse percentages
are kept as a smaller part of the page. Every value below was computed with
Python, not by hand, and independently re-verified in
tests/test_notes_content.py.

Money is written in pounds (\\pounds inside maths, £ in prose) rather than
dollars: MathRenderer treats every "$" as a maths delimiter, so a dollar
currency sign would split the surrounding text into broken maths.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
]

COMPOUND_AND_SIMPLE_INTEREST = NoteContent(
    topic_title="Simple & Compound Interest",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Every savings account, loan, credit card and mortgage charges or pays interest, and "
        "the difference between simple and compound interest can be thousands of pounds over "
        "a few years. Exam questions use this topic to test percentages, multipliers and "
        "powers all at once. The same multiplier method also covers depreciation, population "
        "growth and reverse percentages."
    ),
    key_ideas=[
        "SIMPLE interest is only ever calculated on the ORIGINAL amount (the principal), so "
        r"the same amount is added every year: $I=\dfrac{Prt}{100}$, total $A=P+I$.",
        "COMPOUND interest is calculated on the CURRENT balance, so interest also earns "
        r"interest. Each year multiplies the balance by $\left(1+\dfrac{r}{100}\right)$: "
        r"$A=P\left(1+\dfrac{r}{100}\right)^{n}$.",
        "The MULTIPLIER is the key: a 5% increase means × 1.05, and a 12% decrease means "
        "× 0.88. Compound growth or decay over n years means multiplying by that number n "
        "times, which is the power n.",
        "COMPOUNDING FREQUENCY: if interest is added k times a year (monthly k = 12, quarterly "
        r"k = 4), each period uses rate $\dfrac{r}{k}\%$ and there are $kn$ periods: "
        r"$A=P\left(1+\dfrac{r}{100k}\right)^{kn}$. More frequent compounding gives slightly "
        "more money.",
        "REVERSE percentages: to find the amount BEFORE a percentage change, DIVIDE by the "
        "multiplier. Never just subtract or add the percentage from the final value.",
    ],
    formulas=[
        r"$$I=\dfrac{Prt}{100} \qquad A=P+I \quad (\text{simple})$$",
        r"$$A=P\left(1+\dfrac{r}{100}\right)^{n} \quad (\text{compound, once a year})$$",
        r"$$A=P\left(1+\dfrac{r}{100k}\right)^{kn} \quad (\text{compound, } k \text{ times a year})$$",
        r"$$\text{Original}=\dfrac{\text{final value}}{\text{multiplier}} \quad (\text{reverse percentage})$$",
    ],
    visual_explanation=(
        "Draw both on one set of axes (years across, money up). SIMPLE interest is a straight "
        "line: £3000 at 5% climbs by exactly £150 every year, 3150, 3300, 3450, 3600. "
        "COMPOUND interest starts on the same line but bends upwards: 3150, 3307.50, 3472.88, "
        "3646.52. Each year's interest is 5% of a slightly bigger number than the year "
        "before. After 1 year the two are equal; after that the gap keeps widening, and over "
        "decades the compound curve leaves the straight line far behind. That widening gap is "
        "'interest on interest'."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "£3000 is invested for 4 years at 5% per year. Find the total value of the "
            "investment if the interest is (a) simple, (b) compound (added once a year). "
            "(c) How much more does compound interest earn?"
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$P=3000,\quad r=5,\quad t=n=4$",
                "explanation": "Identify the principal, the rate and the number of years.",
            },
            {
                "step_number": 2,
                "work": r"$I=\dfrac{3000\times5\times4}{100}=600 \;\Rightarrow\; A=3000+600=3600$",
                "explanation": (
                    "(a) Simple interest: £150 a year for 4 years is £600, added to the "
                    "original £3000."
                ),
            },
            {
                "step_number": 3,
                "work": r"$\text{multiplier}=1+\dfrac{5}{100}=1.05$",
                "explanation": "(b) Compound interest: find the yearly multiplier first.",
            },
            {
                "step_number": 4,
                "work": r"$A=3000\times1.05^{4}=3000\times1.21550625=3646.51875$",
                "explanation": (
                    "Multiply by 1.05 four times (once per year), using the power key. Keep "
                    "every digit until the end."
                ),
            },
            {
                "step_number": 5,
                "work": r"$A\approx3646.52$",
                "explanation": "Round money to 2 decimal places only at the very end: £3646.52.",
            },
            {
                "step_number": 6,
                "work": r"$3646.52-3600=46.52$",
                "explanation": "(c) Compound interest earns £46.52 more. This is the interest on interest.",
            },
        ],
        "result": r"$$\text{(a) }\pounds3600 \qquad \text{(b) }\pounds3646.52 \qquad \text{(c) }\pounds46.52$$",
    },
    why_the_method_works=(
        r"Adding $r\%$ to an amount is the same as multiplying it by $\left(1+\frac{r}{100}\right)$. "
        "With simple interest the amount added is always worked out from the ORIGINAL "
        "principal, so it never changes and the total grows by repeated addition, in a "
        "straight line. With compound interest each year starts from the NEW balance, so it is "
        "repeated multiplication by the same factor, and repeated multiplication is exactly "
        "what a power means. The compound interest formula is just "
        r"$P\times\left(1+\frac{r}{100}\right)\times\left(1+\frac{r}{100}\right)\times\cdots$ "
        "written in one line."
    ),
    common_mistakes=[
        "Using the simple interest formula when the question says 'compound' (or 'per annum, "
        "added to the account each year'), or the other way round. Read the wording carefully.",
        "Giving only the INTEREST when the question asks for the total VALUE, or the other way "
        "round. The total is principal + interest.",
        "Using the wrong multiplier: 1.12 for a 12% DECREASE instead of 0.88, or 0.5 for a 5% "
        "increase instead of 1.05.",
        "With monthly compounding, raising to the power of the number of YEARS instead of the "
        "number of MONTHS, or forgetting to divide the annual rate by 12.",
        "Reverse percentages: treating a 15% decrease to £102 as 102 + 15% of 102, instead of "
        r"$102\div0.85=120$.",
    ],
    exam_tips=[
        "Write the multiplier down FIRST (e.g. 1.04 for 4% growth, 0.88 for 12% decay), then "
        "the formula. It earns method marks and prevents sign errors.",
        "'Depreciates', 'decreases' and 'loses value' all mean a multiplier less than 1. The "
        "same formula works.",
        "For 'after how many years will it first exceed...' questions, try whole numbers of "
        "years (or solve for n on the calculator) and give the first whole year that goes "
        "past the target.",
        "Keep full calculator accuracy and round money to 2 d.p. only at the very end.",
    ],
    calculator_guidance=(
        "Casio fx-CG50, step by step.\n"
        "Formula method (RUN-MATRIX app): type 3000 × 1.05 ^ 4 and press EXE to get "
        "3646.51875. For monthly compounding, type the multiplier in brackets with the power "
        "after it, e.g. 800 × (1 + 0.03 ÷ 12) ^ 24.\n"
        "Financial (TVM) app, for compound interest:\n"
        "1. Press MENU, highlight Financial and press EXE.\n"
        "2. Press F2 (CMPD).\n"
        "3. Type a value and press EXE for each field: n = 4 (number of periods), I% = 5, "
        "PV = −3000 (negative because you pay it in), PMT = 0, FV = 0 for now, P/Y = 1, "
        "C/Y = 1.\n"
        "4. Press F5 (FV) to get 3646.51875. It is positive because you get it back.\n"
        "5. For monthly compounding set n = number of MONTHS and P/Y = C/Y = 12. Keep I% as "
        "the ANNUAL rate.\n"
        "6. To find the rate or the number of years instead, enter everything else and press "
        "F2 (I%) or F1 (n).\n"
        "Simple interest: the Financial app's F1 (SMPL) works in DAYS, so for whole years "
        "the formula is quicker: 3000 × 5 × 4 ÷ 100 = 600."
    ),
    memory_trick=(
        "\"Simple adds, compound multiplies.\" Simple interest adds the same amount every "
        "year. Compound interest multiplies by the same number every year. To undo a "
        "percentage change, divide by that multiplier."
    ),
    quick_practice={
        "prompt": (
            "£800 is invested at 3% per year, compounded monthly. Find the value of the "
            "investment after 2 years, to the nearest penny."
        ),
        "answer": r"$$800\left(1+\dfrac{0.03}{12}\right)^{24}\approx\pounds849.41$$",
    },
    challenge_question={
        "prompt": (
            "Priya's savings account pays 4% compound interest per year. After 3 years she has "
            "£5624.32. How much did she invest at the start? (Hint: reverse percentage.)"
        ),
        "answer": r"$$\dfrac{5624.32}{1.04^{3}}=\pounds5000$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py. Worked example: simple 3000 + 3000*5*4/100 = 3600; "
        "compound 3000*1.05**4 = 3646.51875, rounds to 3646.52; difference 46.52. Year-by-year "
        "compound values in the visual explanation: 3150, 3307.50, 3472.875 (shown as "
        "3472.88), 3646.52. Quick practice: 800*(1+0.03/12)**24 = 849.4056..., rounds to "
        "849.41. Challenge: 5624.32/1.04**3 = 5000.00.",
        "fx-CG50 Financial-app key sequences (CMPD on F2, solve keys n/I%/PV/PMT/FV on F1-F5, "
        "SMPL on F1 working in days) follow Casio's Financial-mode layout for the fx-CG50 / "
        "fx-9860G family. Not yet spot-checked on a physical calculator.",
    ],
)
