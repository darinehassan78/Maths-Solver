"""Financial Maths: investments, loans, interest rates and inflation, with
step-by-step Casio fx-CG50 Financial (TVM) app instructions — requested and
approved as a topic by the user 2026-10-02. Every value below was computed
with Python, not by hand, and independently re-verified in
tests/test_notes_content.py.

Money is written in pounds (\\pounds inside maths, £ in prose) rather than
dollars on purpose: MathRenderer treats every "$" as a maths delimiter, so a
dollar currency sign would split the surrounding text into broken maths.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
]

FINANCIAL_MATHS = NoteContent(
    topic_title="Financial Maths: Investments, Loans, Interest Rates & Inflation",
    topic="Sequences and Series",
    curriculum="IB Mathematics AI SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Financial maths is compound interest applied to real money decisions: how much a "
        "savings plan will be worth, what the monthly repayment on a car loan or mortgage is, "
        "how much interest you pay in total, and whether your money is actually growing once "
        "inflation is taken into account. Every one of these is a geometric sequence underneath, "
        "and in the exam almost all of them are solved in seconds with the calculator's TVM "
        "(Time Value of Money) solver, as long as you set it up correctly."
    ),
    key_ideas=[
        "INTEREST RATES: the nominal (annual) rate is the headline percentage. If interest is "
        r"compounded $k$ times a year, each period uses $\dfrac{r}{100k}$, and there are $kn$ "
        "periods in $n$ years. The effective annual rate (EAR) is the true one-year growth once "
        "that compounding is included, so it is always a little higher than the nominal rate.",
        "INVESTMENTS: a lump sum grows as "
        r"$FV=PV\left(1+\dfrac{r}{100k}\right)^{kn}$. Regular deposits (a savings plan) are a "
        "geometric series: each deposit grows for a different number of periods, and the TVM "
        "solver adds them all up for you through PMT.",
        "LOANS (amortisation): you receive the loan amount now and pay it back in equal "
        "instalments. Every payment covers that period's interest first; whatever is left "
        "reduces the outstanding balance. That is why early payments are mostly interest and "
        "late payments are mostly capital. Total interest = (number of payments × payment) − "
        "amount borrowed.",
        "INFLATION: prices rise by $i\\%$ a year, so money loses buying power. The real value of "
        r"an amount in today's money is $\dfrac{\text{future amount}}{\left(1+\dfrac{i}{100}"
        r"\right)^{n}}$. The real interest rate is roughly nominal rate − inflation rate "
        "(IB's TVM method uses exactly that: enter I% = r − i).",
        "DEPRECIATION is the same multiplier idea in reverse: an asset losing $d\\%$ a year is "
        r"worth $V=V_0\left(1-\dfrac{d}{100}\right)^{n}$ after $n$ years.",
    ],
    formulas=[
        r"$$FV=PV\left(1+\dfrac{r}{100k}\right)^{kn} \quad (\text{compound interest, } k \text{ times a year})$$",
        r"$$\text{EAR}=\left(1+\dfrac{r}{100k}\right)^{k}-1$$",
        r"$$\text{Real value}=\dfrac{\text{nominal value}}{\left(1+\dfrac{i}{100}\right)^{n}} \qquad r_{\text{real}}\approx r-i$$",
        r"$$V=V_0\left(1-\dfrac{d}{100}\right)^{n} \quad (\text{depreciation})$$",
        r"$$\text{Total interest on a loan}=N\times PMT-PV$$",
    ],
    visual_explanation=(
        "Picture a timeline of money. For an INVESTMENT, money flows out of your pocket at the "
        "start (and at every regular deposit) and one larger amount comes back at the end, so "
        "the balance curves upward faster and faster. For a LOAN, one large amount flows "
        "towards you at the start and many equal payments flow away from you afterwards. The "
        "outstanding balance falls slowly at first, because most of each early payment is "
        "interest, then drops more steeply towards zero at the end. INFLATION is a second, "
        "smaller growth curve running alongside your money. Your real gain is only the gap "
        "between the two curves, not the height of your own curve. The calculator's sign rule "
        "follows this picture directly: money leaving you is negative, money coming to you is "
        "positive."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Sam borrows £15 000 to buy a car. The loan charges 6% nominal annual interest, "
            "compounded monthly, and is repaid with equal monthly payments over 5 years. "
            "(a) Find the monthly payment. (b) Find the total interest Sam pays."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$N=5\times12=60,\quad I\%=6,\quad PV=15000,\quad FV=0,\quad P/Y=C/Y=12$",
                "explanation": (
                    "Identify each TVM value. N is the total number of payments (not the "
                    "number of years). PV is positive because Sam receives the £15 000, and FV "
                    "is 0 because the loan is fully paid off at the end."
                ),
            },
            {
                "step_number": 2,
                "work": r"$\text{fx-CG50: MENU} \to \text{Financial} \to \text{F2 (CMPD)}$",
                "explanation": (
                    "Open the Financial app and choose CMPD (compound interest). Type each value "
                    "from step 1 and press EXE after each one: n = 60, I% = 6, PV = 15000, "
                    "PMT = 0 (the unknown, for now), FV = 0, P/Y = 12, C/Y = 12."
                ),
            },
            {
                "step_number": 3,
                "work": r"$\text{F4 (PMT)} \Rightarrow PMT=-289.992\ldots$",
                "explanation": (
                    "Press F4 to solve for PMT. The answer is negative because each payment is "
                    "money leaving Sam. Sam pays about £289.99 per month."
                ),
            },
            {
                "step_number": 4,
                "work": r"$PMT=\dfrac{15000\times0.005}{1-1.005^{-60}}=289.992\ldots$",
                "explanation": (
                    "Optional check by formula: the monthly rate is 6% ÷ 12 = 0.5% = 0.005. The "
                    "result matches the calculator."
                ),
            },
            {
                "step_number": 5,
                "work": r"$60\times289.99-15000=17399.40-15000=2399.40$",
                "explanation": (
                    "Total interest = everything Sam pays back minus what was borrowed. Use the "
                    "rounded payment (the amount actually paid each month)."
                ),
            },
        ],
        "result": r"$$PMT\approx\pounds289.99 \text{ per month}, \quad \text{total interest}\approx\pounds2399.40$$",
    },
    why_the_method_works=(
        "Each month the balance is multiplied by $1.005$ (interest is added) and then one payment "
        "is subtracted. Writing that out for 60 months gives a geometric series in $1.005$, "
        "and setting the final balance to zero and summing the series gives the payment "
        r"formula $PMT=\dfrac{PV\cdot i}{1-(1+i)^{-N}}$. The TVM solver stores this same "
        "relationship between N, I%, PV, PMT and FV, so if you give it any four of them it "
        "solves for the fifth. That is why one screen handles savings, loans, depreciation and "
        "'how many years until...' questions."
    ),
    common_mistakes=[
        "Entering N as the number of YEARS instead of the total number of payments or "
        "compounding periods (5 years paid monthly is N = 60, not 5).",
        "Getting the signs wrong. If PV and FV (or PV and PMT) have the same sign, the "
        "calculator gives an error or a nonsense answer. Money you pay out is negative, money "
        "you receive is positive.",
        "Leaving P/Y and C/Y set from an old question. Monthly compounding needs 12 in both. "
        "For annual compounding set both to 1.",
        "Subtracting inflation from the final AMOUNT instead of adjusting the RATE or dividing by "
        r"$\left(1+\frac{i}{100}\right)^{n}$.",
        "Rounding the monthly payment too early and then multiplying the rounded value by a "
        "large N without saying so. State which value you used.",
    ],
    exam_tips=[
        "Always write down your TVM inputs (N, I%, PV, PMT, FV, P/Y, C/Y) in your answer. If "
        "the final number is wrong, those lines still earn method marks.",
        "For 'how long until the investment exceeds...' questions, solve for n, then ROUND UP to "
        "the next whole period. The amount only reaches the target at the end of a full period.",
        "For inflation questions, read carefully whether they want the real VALUE (divide by "
        "the inflation factor) or the real RATE (use I% = r − i in TVM).",
        "Money answers go to 2 decimal places (nearest cent or penny) unless the question says "
        "otherwise. Never give them to 3 s.f.",
    ],
    calculator_guidance=(
        "Casio fx-CG50 Financial (TVM) app, step by step:\n"
        "1. Press MENU, highlight Financial and press EXE.\n"
        "2. Check SET UP (SHIFT, MENU): Payment should be END (payments at the end of each "
        "period) unless the question says payments are made at the start.\n"
        "3. Press F2 (CMPD) for anything with compound interest: savings, investments, loans, "
        "mortgages or depreciation.\n"
        "4. Type a value and press EXE for each field: n = total number of periods, I% = "
        "annual nominal rate, PV = present value, PMT = regular payment (0 if none), FV = future "
        "value, P/Y = payments per year, C/Y = compoundings per year.\n"
        "5. Signs: money you give away is negative (an investment's PV, a loan's payments). "
        "Money you receive is positive (a loan's PV, an investment's final FV).\n"
        "6. Solve for the unknown with F1 (n), F2 (I%), F3 (PV), F4 (PMT) or F5 (FV).\n"
        "7. Loan breakdown: go back to the Financial menu and press F4 (AMT). Enter PM1 and PM2 "
        "(the first and last payment numbers you want), then use F1 (BAL) for the balance "
        "after PM2, F2 (INT) / F3 (PRN) for the interest / capital part of one payment, and "
        "F4 (ΣINT) / F5 (ΣPRN) for totals from PM1 to PM2.\n"
        "8. Effective annual rate: from the Financial menu press F5 (CNVT), enter n = "
        "compoundings per year and I% = nominal rate, then press F1 (►EFF).\n"
        "9. Inflation-adjusted growth: in CMPD, enter I% = nominal rate − inflation rate (IB's "
        "standard method)."
    ),
    memory_trick=(
        "\"Out is minus, in is plus.\" Then count PERIODS, not years: \"N is how many times the "
        "money moves.\""
    ),
    quick_practice={
        "prompt": (
            "£5000 is invested at 3.5% nominal annual interest, compounded quarterly. Find the "
            "value of the investment after 8 years, to the nearest penny. (TVM: n = 32, I% = "
            "3.5, PV = −5000, PMT = 0, P/Y = C/Y = 4, then solve FV.)"
        ),
        "answer": r"$$FV\approx\pounds6607.60$$",
    },
    challenge_question={
        "prompt": (
            "£10 000 is invested for 10 years at 5% per year, compounded annually. Inflation "
            "is 2% per year throughout. (a) Find the value of the investment after 10 years. "
            "(b) Find its real value in today's money by dividing by the inflation factor. "
            "Give both to the nearest pound."
        ),
        "answer": r"$$\text{(a) }\pounds16\,289 \qquad \text{(b) }\pounds13\,363$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py. Worked example: PMT = 15000*0.005/(1-1.005**-60) = "
        "289.9920..., rounds to 289.99; 60*289.99 - 15000 = 2399.40. Quick practice: "
        "5000*(1+0.035/4)**32 = 6607.5967..., rounds to 6607.60. Challenge: "
        "10000*1.05**10 = 16288.946..., rounds to 16289; 16288.946.../1.02**10 = 13362.609..., "
        "rounds to 13363 (IB's approximate I% = r - i method would give 10000*1.03**10 = "
        "13439.16, which is why the prompt specifies dividing by the inflation factor).",
        "fx-CG50 key sequences (Financial app: SMPL/CMPD/CASH/AMT/CNVT on F1-F5; CMPD solve "
        "keys n/I%/PV/PMT/FV on F1-F5; AMT BAL/INT/PRN/ΣINT/ΣPRN on F1-F5; CNVT ►EFF on F1) "
        "follow Casio's Financial-mode layout for the fx-CG50 / fx-9860G family. Not yet "
        "spot-checked on a physical calculator.",
    ],
)
