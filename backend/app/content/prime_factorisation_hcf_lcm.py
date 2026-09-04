"""Eighteenth notes topic, part of the batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (see standard_form.py's docstring for the
batch context). Every HCF/LCM claim below is independently re-derived from
each number's actual prime factorisation in tests/test_notes_content.py,
not just asserted, and cross-checked against the HCF x LCM = a x b identity.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.AMERICAN.value,
]

PRIME_FACTORISATION_HCF_LCM = NoteContent(
    topic_title="Prime Factorisation, HCF & LCM",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Foundation",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    why_it_matters=(
        "Prime factorisation is the building-block skill behind simplifying fractions, finding "
        "common denominators, and a whole category of \"find the HCF/LCM\" exam questions — and "
        "the same prime-factor toolkit reappears later when simplifying surds and indices."
    ),
    key_ideas=[
        "Every integer greater than 1 is either prime, or can be written as a UNIQUE product of "
        "prime factors — this is why a prime factor tree always works, and always gives the same "
        "answer no matter which factors you split off first.",
        r"Once two numbers are written in prime factor form, their HCF is the product of the "
        r"LOWEST power of each prime common to BOTH; their LCM is the product of the HIGHEST power "
        r"of each prime appearing in EITHER.",
        "A Venn diagram with each number's prime factors placed in two overlapping circles — "
        "shared primes in the middle — is a quick way to organise this before multiplying.",
        r"$\text{HCF}(a,b)\times\text{LCM}(a,b) = a\times b$ for any two positive integers — a fast "
        "way to check your two answers agree with each other.",
    ],
    formulas=[
        r"$$\text{HCF}(a,b)\times\text{LCM}(a,b)=a\times b$$",
    ],
    visual_explanation=(
        "Draw two overlapping circles, one per number, and place each number's prime factors "
        "inside — any prime shared by both numbers goes in the overlapping middle section. The HCF "
        "is the product of everything in the middle; the LCM is the product of absolutely "
        "everything in the diagram, middle included."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the HCF and LCM of 36 and 60 using prime factorisation.",
        "steps": [
            {
                "step_number": 1,
                "work": "$36=2^2\\times3^2$",
                "explanation": "Prime factor tree for 36: $36=4\\times9=2^2\\times3^2$.",
            },
            {
                "step_number": 2,
                "work": "$60=2^2\\times3\\times5$",
                "explanation": "Prime factor tree for 60: $60=4\\times15=2^2\\times3\\times5$.",
            },
            {
                "step_number": 3,
                "work": "$\\text{HCF}=2^2\\times3=12$",
                "explanation": "Take the LOWEST power of each prime common to both: $2^2$ (min of $2,2$) and $3^1$ (min of $2,1$) — 5 isn't common to both, so it's excluded.",
            },
            {
                "step_number": 4,
                "work": "$\\text{LCM}=2^2\\times3^2\\times5=180$",
                "explanation": "Take the HIGHEST power of each prime appearing in either number: $2^2$, $3^2$, and $5^1$.",
            },
        ],
        "result": "$$\\text{HCF}=12,\\quad \\text{LCM}=180$$",
    },
    why_the_method_works=(
        "Because prime factorisation is unique (the Fundamental Theorem of Arithmetic), comparing "
        "exponents prime-by-prime is a complete and unambiguous way to find both quantities: taking "
        "the minimum exponent for each prime gives the largest factor that still divides BOTH "
        "numbers exactly, while taking the maximum exponent gives the smallest multiple that both "
        "numbers divide into exactly."
    ),
    common_mistakes=[
        "Multiplying ALL prime factors of both numbers together instead of only the ones common to "
        "both, when finding the HCF.",
        "Swapping the rule: taking the highest power for the HCF, or the lowest power for the LCM "
        "— it's the opposite way round for each.",
        "Forgetting a prime that appears in only ONE of the two numbers when computing the LCM — it "
        "still needs including, at its full power.",
        "Errors in the prime factor tree itself — always check the final row of factors multiplies "
        "back to the original number.",
    ],
    exam_tips=[
        r"Use the identity $\text{HCF}\times\text{LCM}=a\times b$ to check your two answers agree "
        "with each other before moving on.",
        "Draw the Venn diagram when there are more than two shared prime factors — it's much "
        "harder to miscount visually than mentally.",
        "If a question only asks for the HCF (e.g. simplifying a fraction), don't waste time also "
        "computing the LCM — read exactly what's being asked.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: there's no dedicated HCF/LCM function, but a quick numeric check via "
        "$\\text{HCF}\\times\\text{LCM}=a\\times b$ (or trial division for small numbers) confirms "
        "an answer fast."
    ),
    memory_trick=(
        "\"HCF: Highest Common FACTOR — take the LOW power. LCM: Lowest Common MULTIPLE — take the "
        "HIGH power.\" The names sound almost backwards from the rule, which is exactly why this "
        "trips people up — say it out loud until it sticks."
    ),
    quick_practice={
        "prompt": "Find the HCF and LCM of 24 and 90 using prime factorisation.",
        "answer": "$$\\text{HCF}=6,\\quad\\text{LCM}=360$$",
    },
    challenge_question={
        "prompt": "Two numbers have HCF 8 and LCM 240. One of the numbers is 48. Find the other number.",
        "answer": "$$40$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-derived with plain arithmetic from each number's own prime factors: "
        "36=2**2*3**2, 60=2**2*3*5, giving HCF=2**2*3=12 and LCM=2**2*3**2*5=180 (and "
        "HCF*LCM=2160=36*60, confirming the identity). Quick practice (24,90): HCF=6, LCM=360, "
        "6*360=2160=24*90. Challenge: 48*40=1920=8*240 (see tests/test_notes_content.py).",
    ],
)
