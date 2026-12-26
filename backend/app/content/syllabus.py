"""Syllabus order for the finished notes library: curriculum -> numbered,
colour-coded section -> group -> page, in the order the course is taught.

The IB courses follow the five official IB topics (the same order Christos
Nikolaidis's IB notes use): 1 Number and algebra, 2 Functions, 3 Geometry and
trigonometry, 4 Statistics and probability, 5 Calculus. The other curricula
follow their own specification order. Every item is either the slug of a
finished page (app/content/*.py, listed in api/routes/notes.py),
{"course": id, "slug": slug} for a textbook-course page (shown once it has
been written), or {"planned": "<title>"}, a syllabus topic with no page yet
("coming soon").

`colour` names a section colour; the frontend maps it to a palette
(frontend/src/lib/sectionColours.ts), so the notes landing page, each card and
each notes page's header ribbon are tinted by section.

tests/test_syllabus.py checks that, for every curriculum, each page that lists
that curriculum in `applicable_curricula` appears exactly once, unless
OUT_OF_SYLLABUS explains why it isn't part of that course.
"""
from app.core.curriculum_data import Curriculum

C = Curriculum

# Pages whose `applicable_curricula` includes a course whose current syllabus
# doesn't actually contain the topic. They stay reachable (search, other
# curricula) but aren't placed in that course's syllabus order.
OUT_OF_SYLLABUS: dict[str, dict[str, str]] = {
    C.IB_AA_SL.value: {"vector-basics": "Vectors are AA HL only (AHL 3.10-3.18) in the current IB syllabus."},
    C.IB_AI_SL.value: {
        "vector-basics": "Vectors are AI HL only (AHL 3.10-3.13) in the current IB syllabus.",
        "graph-transformations": "Transformations of graphs are AI HL only (AHL 2.10).",
    },
    C.IB_AA_HL.value: {
        "matrix-basics": "Matrices are not in IB Maths AA (they are in AI HL).",
        "hypothesis-testing-mean": "Hypothesis testing is not in IB Maths AA (it is in AI).",
    },
}


def _p(title: str) -> dict:
    return {"planned": title}


# --------------------------------------------------------------------- IB AA

_IB_AA_SL = [
    {"number": 1, "title": "Number and Algebra", "colour": "blue", "groups": [
        {"title": "Toolkit (prior learning)", "items": [
            "number-sets-and-set-notation", "indices-and-surds", "rearranging-formulae",
            "algebraic-fractions", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Sequences and series", "items": [
            "standard-form", "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
        ]},
        {"title": "Financial applications", "items": ["compound-and-simple-interest", "financial-maths"]},
        {"title": "Exponents and logarithms", "items": ["laws-of-logarithms"]},
        {"title": "Proof and the binomial theorem", "items": [_p("Simple deductive proof"), "binomial-theorem"]},
    ]},
    {"number": 2, "title": "Functions", "colour": "green", "groups": [
        {"title": "Lines and functions", "items": [
            "equation-of-a-straight-line", "composite-and-inverse-functions", "sketching-standard-graphs",
        ]},
        {"title": "Quadratics", "items": [
            "completing-the-square", "quadratic-formula-and-discriminant", "sketching-quadratic-graphs",
        ]},
        {"title": "Graphs and models", "items": [
            "graph-transformations", _p("Exponential and logarithmic graphs"), _p("Rational functions"),
        ]},
    ]},
    {"number": 3, "title": "Geometry and Trigonometry", "colour": "orange", "groups": [
        {"title": "Triangles", "items": [
            _p("Volume and surface area of 3D solids"), "right-angled-trigonometry", "sine-cosine-rule",
        ]},
        {"title": "Circular functions", "items": [
            _p("Radians, arcs and sectors"), _p("The unit circle and trig identities"),
            "sinusoidal-functions", _p("Solving trigonometric equations"),
        ]},
    ]},
    {"number": 4, "title": "Statistics and Probability", "colour": "pink", "groups": [
        {"title": "Statistics", "items": [
            _p("Sampling and collecting data"), "mean-median-mode-spread", "standard-deviation-and-variance",
            "least-squares-regression",
        ]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": [
            _p("Discrete random variables and expected value"), "binomial-distribution", "normal-distribution",
        ]},
    ]},
    {"number": 5, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Differentiation", "items": [
            "differentiation-power-rule", _p("Chain, product and quotient rules"),
            _p("Stationary points and optimisation"),
        ]},
        {"title": "Integration", "items": [
            "integration-power-rule", "definite-integrals", "area-between-curves", _p("Kinematics with calculus"),
        ]},
    ]},
]

# HL = SL plus the additional higher level (AHL) pages, slotted into the
# same five topics.
_IB_AA_HL = [
    {"number": 1, "title": "Number and Algebra", "colour": "blue", "groups": [
        {"title": "Toolkit (prior learning)", "items": [
            "number-sets-and-set-notation", "indices-and-surds", "rearranging-formulae",
            "algebraic-fractions", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Sequences and series", "items": [
            "standard-form", "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
        ]},
        {"title": "Financial applications", "items": ["compound-and-simple-interest", "financial-maths"]},
        {"title": "Exponents and logarithms", "items": ["laws-of-logarithms"]},
        {"title": "Binomial theorem", "items": ["binomial-theorem", "binomial-expansion"]},
        {"title": "Proof (AHL)", "items": ["proof-by-induction", _p("Proof by contradiction and counterexample")]},
        {"title": "Complex numbers (AHL)", "items": ["introduction-to-complex-numbers", _p("Polar form and De Moivre's theorem")]},
    ]},
    {"number": 2, "title": "Functions", "colour": "green", "groups": [
        {"title": "Lines and functions", "items": [
            "equation-of-a-straight-line", "composite-and-inverse-functions", "sketching-standard-graphs",
        ]},
        {"title": "Quadratics", "items": [
            "completing-the-square", "quadratic-formula-and-discriminant", "sketching-quadratic-graphs",
        ]},
        {"title": "Graphs and models", "items": ["graph-transformations", "modulus-function"]},
        {"title": "Polynomials (AHL)", "items": ["polynomial-division", "roots-of-polynomials"]},
    ]},
    {"number": 3, "title": "Geometry and Trigonometry", "colour": "orange", "groups": [
        {"title": "Triangles", "items": ["right-angled-trigonometry", "sine-cosine-rule"]},
        {"title": "Circular functions", "items": ["sinusoidal-functions", _p("Compound angle identities")]},
        {"title": "Vectors (AHL)", "items": [
            "vector-basics", "vectors-3d-and-products", "vector-equations-of-lines", _p("Vector equations of planes"),
        ]},
    ]},
    {"number": 4, "title": "Statistics and Probability", "colour": "pink", "groups": [
        {"title": "Statistics", "items": ["mean-median-mode-spread", "standard-deviation-and-variance", "least-squares-regression"]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": ["binomial-distribution", "normal-distribution"]},
    ]},
    {"number": 5, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Differentiation", "items": ["differentiation-power-rule", _p("Limits, continuity and L'Hôpital's rule")]},
        {"title": "Integration", "items": [
            "integration-power-rule", "definite-integrals", "area-between-curves",
            _p("Integration by parts and substitution"),
        ]},
        {"title": "Differential equations (AHL)", "items": ["separable-differential-equations", _p("Maclaurin series")]},
    ]},
]

# --------------------------------------------------------------------- IB AI

_IB_AI_SL = [
    {"number": 1, "title": "Number and Algebra", "colour": "blue", "groups": [
        {"title": "Toolkit (prior learning)", "items": [
            "indices-and-surds", "rearranging-formulae", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Sequences and series", "items": [
            "standard-form", "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
        ]},
        {"title": "Approximation and error", "items": ["upper-and-lower-bounds", "percentage-error"]},
        {"title": "Financial mathematics", "items": ["compound-and-simple-interest", "financial-maths"]},
        {"title": "Exponents and logarithms", "items": ["laws-of-logarithms"]},
    ]},
    {"number": 2, "title": "Functions", "colour": "green", "groups": [
        {"title": "Lines and functions", "items": ["equation-of-a-straight-line", "composite-and-inverse-functions"]},
        {"title": "Modelling", "items": [
            "direct-and-inverse-proportion", "completing-the-square", "quadratic-formula-and-discriminant",
            "sketching-quadratic-graphs", "sketching-standard-graphs", _p("Exponential models"),
        ]},
    ]},
    {"number": 3, "title": "Geometry and Trigonometry", "colour": "orange", "groups": [
        {"title": "Triangles and space", "items": [
            _p("Volume and surface area of 3D solids"), "right-angled-trigonometry", "sine-cosine-rule",
            _p("Voronoi diagrams"),
        ]},
        {"title": "Periodic models", "items": ["sinusoidal-functions"]},
    ]},
    {"number": 4, "title": "Statistics and Probability", "colour": "pink", "groups": [
        {"title": "Statistics", "items": [
            _p("Sampling and collecting data"), "mean-median-mode-spread", "histograms",
            "standard-deviation-and-variance", "least-squares-regression",
        ]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": ["binomial-distribution", "normal-distribution"]},
        {"title": "Statistical tests", "items": [_p("Chi-squared tests"), "hypothesis-testing-mean"]},
    ]},
    {"number": 5, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Differentiation", "items": ["differentiation-power-rule", _p("Stationary points and optimisation")]},
        {"title": "Integration", "items": [
            "integration-power-rule", "definite-integrals", "area-between-curves", "trapezoidal-rule",
        ]},
    ]},
]

_IB_AI_HL = [
    {"number": 1, "title": "Number and Algebra", "colour": "blue", "groups": [
        {"title": "Toolkit (prior learning)", "items": [
            "indices-and-surds", "rearranging-formulae", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Sequences and series", "items": [
            "standard-form", "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
        ]},
        {"title": "Approximation and error", "items": ["upper-and-lower-bounds", "percentage-error"]},
        {"title": "Financial mathematics", "items": ["compound-and-simple-interest", "financial-maths"]},
        {"title": "Exponents and logarithms", "items": ["laws-of-logarithms"]},
        {"title": "Complex numbers and matrices (AHL)", "items": [_p("Complex numbers"), _p("Matrices and eigenvalues")]},
    ]},
    {"number": 2, "title": "Functions", "colour": "green", "groups": [
        {"title": "Lines and functions", "items": ["equation-of-a-straight-line", "composite-and-inverse-functions"]},
        {"title": "Modelling", "items": [
            "direct-and-inverse-proportion", "completing-the-square", "quadratic-formula-and-discriminant",
            "sketching-quadratic-graphs", "sketching-standard-graphs",
        ]},
        {"title": "Transformations (AHL)", "items": ["graph-transformations"]},
    ]},
    {"number": 3, "title": "Geometry and Trigonometry", "colour": "orange", "groups": [
        {"title": "Triangles", "items": ["right-angled-trigonometry", "sine-cosine-rule"]},
        {"title": "Periodic models", "items": ["sinusoidal-functions"]},
        {"title": "Vectors (AHL)", "items": [
            "vector-basics", "vectors-3d-and-products", "vector-equations-of-lines", "vector-kinematics",
        ]},
        {"title": "Graph theory (AHL)", "items": ["graph-theory-and-adjacency-matrices", "graph-algorithms"]},
    ]},
    {"number": 4, "title": "Statistics and Probability", "colour": "pink", "groups": [
        {"title": "Statistics", "items": [
            "mean-median-mode-spread", "histograms", "standard-deviation-and-variance", "least-squares-regression",
        ]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": ["binomial-distribution", "normal-distribution", _p("Poisson distribution")]},
        {"title": "Statistical tests", "items": ["hypothesis-testing-mean"]},
    ]},
    {"number": 5, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Differentiation", "items": ["differentiation-power-rule"]},
        {"title": "Integration", "items": [
            "integration-power-rule", "definite-integrals", "area-between-curves", "trapezoidal-rule",
        ]},
        {"title": "Differential equations (AHL)", "items": [_p("Slope fields and Euler's method")]},
    ]},
]

# ---------------------------------------------------------------- GCSE / IGCSE

_GCSE = [
    {"number": 1, "title": "Number", "colour": "blue", "groups": [
        {"title": "Number", "items": [
            "prime-factorisation-hcf-lcm", "number-sets-and-set-notation", "indices-and-surds",
            "standard-form", "upper-and-lower-bounds",
        ]},
    ]},
    {"number": 2, "title": "Algebra", "colour": "purple", "groups": [
        {"title": "Expressions and formulae", "items": [
            "expanding-and-factorising", "factorising-methods", "rearranging-formulae", "algebraic-proof",
        ]},
        {"title": "Equations and inequalities", "items": [
            "simultaneous-equations", "inequalities", "completing-the-square",
            "quadratic-formula-and-discriminant", "iterative-methods",
        ]},
        {"title": "Graphs and functions", "items": [
            "equation-of-a-straight-line", "sketching-quadratic-graphs", "sketching-standard-graphs",
            "graph-transformations", "composite-and-inverse-functions", "sinusoidal-functions",
            "laws-of-logarithms",
        ]},
        {"title": "Sequences", "items": ["arithmetic-sequences", "geometric-sequences"]},
    ]},
    {"number": 3, "title": "Ratio, Proportion and Rates of Change", "colour": "yellow", "groups": [
        {"title": "Ratio and proportion", "items": [
            "ratio-and-proportion", "direct-and-inverse-proportion", "compound-and-simple-interest",
        ]},
    ]},
    {"number": 4, "title": "Geometry and Measures", "colour": "orange", "groups": [
        {"title": "Shape and space", "items": ["circle-theorems", "surface-area-and-volume"]},
        {"title": "Trigonometry", "items": ["right-angled-trigonometry", "sine-cosine-rule", "three-dimensional-trigonometry"]},
        {"title": "Vectors", "items": ["column-vectors-and-translations", "vector-basics"]},
    ]},
    {"number": 5, "title": "Probability", "colour": "magenta", "groups": [
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams"]},
    ]},
    {"number": 6, "title": "Statistics", "colour": "pink", "groups": [
        {"title": "Averages and spread", "items": ["mean-median-mode-spread", "standard-deviation-and-variance"]},
        {"title": "Charts and diagrams", "items": [
            "stem-and-leaf-diagrams", "histograms", "box-plots-cumulative-frequency", "scatter-graphs-and-correlation",
        ]},
    ]},
]

# ------------------------------------------------------- A-Level Mathematics

_A_LEVEL = [
    {"number": 1, "title": "Proof", "colour": "indigo", "groups": [
        {"title": "Proof", "items": ["proof-by-induction", _p("Proof by contradiction")]},
    ]},
    {"number": 2, "title": "Algebra and Functions", "colour": "purple", "groups": [
        {"title": "Algebraic methods", "items": [
            "indices-and-surds", "rearranging-formulae", "algebraic-fractions", "polynomial-division",
            "roots-of-polynomials",
        ]},
        {"title": "Quadratics, equations and inequalities", "items": [
            "completing-the-square", "quadratic-formula-and-discriminant", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Functions and graphs", "items": [
            "sketching-quadratic-graphs", "sketching-standard-graphs", "graph-transformations",
            "composite-and-inverse-functions", "modulus-function",
        ]},
    ]},
    {"number": 3, "title": "Coordinate Geometry and Vectors", "colour": "orange", "groups": [
        {"title": "Coordinate geometry", "items": ["equation-of-a-straight-line", _p("Circles")]},
        {"title": "Vectors", "items": ["vector-basics"]},
        {"title": "Complex numbers and matrices (extension)", "items": ["introduction-to-complex-numbers", "matrix-basics"]},
    ]},
    {"number": 4, "title": "Sequences and Series", "colour": "blue", "groups": [
        {"title": "Sequences and series", "items": [
            "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
            "binomial-theorem", "binomial-expansion",
        ]},
    ]},
    {"number": 5, "title": "Trigonometry", "colour": "red", "groups": [
        {"title": "Trigonometry", "items": [
            "right-angled-trigonometry", "sine-cosine-rule", "sinusoidal-functions",
            _p("Radians"), _p("Trigonometric identities and equations"),
        ]},
    ]},
    {"number": 6, "title": "Exponentials and Logarithms", "colour": "cyan", "groups": [
        {"title": "Exponentials and logarithms", "items": ["laws-of-logarithms", _p("Exponential modelling")]},
    ]},
    {"number": 7, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Differentiation", "items": ["differentiation-power-rule", _p("Chain, product and quotient rules")]},
        {"title": "Integration", "items": [
            "integration-power-rule", "definite-integrals", "area-between-curves",
            _p("Integration by parts and substitution"),
        ]},
        {"title": "Differential equations", "items": ["separable-differential-equations"]},
    ]},
    {"number": 8, "title": "Numerical Methods", "colour": "slate", "groups": [
        {"title": "Numerical methods", "items": [_p("Locating roots and Newton-Raphson"), "trapezoidal-rule"]},
    ]},
    {"number": 9, "title": "Statistics", "colour": "pink", "groups": [
        {"title": "Data presentation and interpretation", "items": [
            "mean-median-mode-spread", "standard-deviation-and-variance", "histograms",
            "box-plots-cumulative-frequency", "scatter-graphs-and-correlation", "least-squares-regression",
        ]},
    ]},
    {"number": 10, "title": "Probability and Distributions", "colour": "magenta", "groups": [
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": ["binomial-distribution", "normal-distribution"]},
        {"title": "Hypothesis testing", "items": ["hypothesis-testing-mean"]},
    ]},
    {"number": 11, "title": "Mechanics", "colour": "amber", "groups": [
        {"title": "Kinematics", "items": ["suvat-kinematics", _p("Forces and Newton's laws"), _p("Moments")]},
    ]},
]

# ----------------------------------------------- Edexcel International A Level

# Library pages by IAL unit, shown as "Extras and prior learning" BELOW the
# chapter-by-chapter textbook course (which covers the whole course). Only
# hand-checked library pages go here, so nothing repeats the course.
_EDEXCEL_IAL = [
    {"number": 0, "title": "Prior Knowledge (IGCSE Refresher)", "colour": "slate", "groups": [
        {"title": "Number and algebra", "items": [
            "number-sets-and-set-notation", "upper-and-lower-bounds", "ratio-and-proportion",
            "direct-and-inverse-proportion", "rearranging-formulae", "algebraic-proof", "iterative-methods",
            "factorising-methods",
        ]},
        {"title": "Geometry", "items": [
            "circle-theorems", "surface-area-and-volume", "right-angled-trigonometry",
            "three-dimensional-trigonometry", "column-vectors-and-translations",
        ]},
        {"title": "Statistics and money", "items": ["stem-and-leaf-diagrams", "compound-and-simple-interest"]},
    ]},
    {"number": 1, "title": "Pure Mathematics 1", "colour": "blue", "groups": [
        {"title": "Algebra", "items": [
            "indices-and-surds", "expanding-and-factorising", "completing-the-square",
            "quadratic-formula-and-discriminant", "simultaneous-equations", "inequalities",
        ]},
        {"title": "Graphs", "items": [
            "sketching-quadratic-graphs", "sketching-standard-graphs", "graph-transformations",
            "equation-of-a-straight-line",
        ]},
        {"title": "Trigonometry", "items": ["sine-cosine-rule", "sinusoidal-functions"]},
        {"title": "Calculus", "items": ["differentiation-power-rule", "integration-power-rule"]},
    ]},
    {"number": 2, "title": "Pure Mathematics 2", "colour": "green", "groups": [
        {"title": "Algebra", "items": ["algebraic-fractions", "polynomial-division"]},
        {"title": "Series and logarithms", "items": [
            "binomial-theorem", "arithmetic-sequences", "geometric-sequences",
            "sequences-and-series-exam-guide", "laws-of-logarithms",
        ]},
        {"title": "Calculus", "items": ["definite-integrals", "area-between-curves", "trapezoidal-rule"]},
    ]},
    {"number": 3, "title": "Pure Mathematics 3", "colour": "purple", "groups": [
        {"title": "Functions", "items": ["composite-and-inverse-functions", "modulus-function"]},
    ]},
    {"number": 4, "title": "Pure Mathematics 4", "colour": "indigo", "groups": [
        {"title": "Algebra and series", "items": ["binomial-expansion"]},
        {"title": "Vectors", "items": ["vector-basics"]},
        {"title": "Integration", "items": ["separable-differential-equations"]},
    ]},
    {"number": 5, "title": "Statistics 1", "colour": "pink", "groups": [
        {"title": "Data", "items": [
            "mean-median-mode-spread", "standard-deviation-and-variance", "histograms",
            "box-plots-cumulative-frequency", "scatter-graphs-and-correlation", "least-squares-regression",
        ]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions", "items": ["normal-distribution"]},
    ]},
    {"number": 6, "title": "Statistics 2", "colour": "magenta", "groups": [
        {"title": "Distributions and tests", "items": ["binomial-distribution", "hypothesis-testing-mean"]},
    ]},
    {"number": 7, "title": "Mechanics 1", "colour": "amber", "groups": [
        {"title": "Kinematics", "items": ["suvat-kinematics"]},
    ]},
    {"number": 8, "title": "Further Pure Mathematics 1", "colour": "red", "groups": [
        {"title": "Further pure", "items": [
            "introduction-to-complex-numbers", "roots-of-polynomials", "matrix-basics", "proof-by-induction",
        ]},
    ]},
]

# ------------------------------------------------------ Further Mathematics

_FURTHER = [
    {"number": 1, "title": "Complex Numbers", "colour": "indigo", "groups": [
        {"title": "Complex numbers", "items": ["introduction-to-complex-numbers", _p("Argand diagrams and loci")]},
    ]},
    {"number": 2, "title": "Matrices", "colour": "blue", "groups": [
        {"title": "Matrices", "items": ["matrix-basics", _p("Matrix transformations")]},
    ]},
    {"number": 3, "title": "Further Algebra and Functions", "colour": "purple", "groups": [
        {"title": "Polynomials", "items": ["roots-of-polynomials", _p("Series and summation")]},
    ]},
    {"number": 4, "title": "Proof", "colour": "red", "groups": [
        {"title": "Proof", "items": ["proof-by-induction"]},
    ]},
    {"number": 5, "title": "Further Calculus", "colour": "teal", "groups": [
        {"title": "Further calculus", "items": [_p("Volumes of revolution"), _p("Polar coordinates")]},
    ]},
]

# ---------------------------------------------------------------- AP Calculus

_AP_CALCULUS = [
    {"number": 1, "title": "Limits and Continuity", "colour": "blue", "groups": [
        {"title": "Limits", "items": [_p("Limits and continuity")]},
    ]},
    {"number": 2, "title": "Differentiation: Definition and Basic Rules", "colour": "green", "groups": [
        {"title": "Derivatives", "items": ["differentiation-power-rule"]},
    ]},
    {"number": 3, "title": "Composite, Implicit and Inverse Functions", "colour": "purple", "groups": [
        {"title": "Further differentiation", "items": [_p("Chain rule and implicit differentiation")]},
    ]},
    {"number": 4, "title": "Applications of Differentiation", "colour": "orange", "groups": [
        {"title": "Applications", "items": [_p("Related rates and motion"), _p("Extreme values and optimisation")]},
    ]},
    {"number": 5, "title": "Integration and Accumulation of Change", "colour": "teal", "groups": [
        {"title": "Integration", "items": [
            "integration-power-rule", _p("Riemann sums and the Fundamental Theorem"), "trapezoidal-rule",
            "definite-integrals",
        ]},
    ]},
    {"number": 6, "title": "Differential Equations", "colour": "pink", "groups": [
        {"title": "Differential equations", "items": ["separable-differential-equations", _p("Slope fields")]},
    ]},
    {"number": 7, "title": "Applications of Integration", "colour": "amber", "groups": [
        {"title": "Applications", "items": ["area-between-curves", _p("Volumes of solids")]},
    ]},
]

# -------------------------------------------------------- American curriculum

_AMERICAN = [
    {"number": 1, "title": "Number and Pre-Algebra", "colour": "blue", "groups": [
        {"title": "Number", "items": [
            "prime-factorisation-hcf-lcm", "number-sets-and-set-notation", "standard-form",
            "upper-and-lower-bounds", "ratio-and-proportion", "compound-and-simple-interest",
        ]},
    ]},
    {"number": 2, "title": "Algebra 1", "colour": "purple", "groups": [
        {"title": "Expressions and equations", "items": [
            "expanding-and-factorising", "factorising-methods", "rearranging-formulae", "simultaneous-equations",
            "inequalities", "direct-and-inverse-proportion", "algebraic-proof",
        ]},
        {"title": "Linear and quadratic functions", "items": [
            "equation-of-a-straight-line", "completing-the-square", "quadratic-formula-and-discriminant",
            "sketching-quadratic-graphs",
        ]},
    ]},
    {"number": 3, "title": "Geometry", "colour": "orange", "groups": [
        {"title": "Shapes and measures", "items": ["circle-theorems", "surface-area-and-volume"]},
        {"title": "Trigonometry", "items": ["right-angled-trigonometry", "sine-cosine-rule", "three-dimensional-trigonometry"]},
        {"title": "Vectors and transformations", "items": ["column-vectors-and-translations", "vector-basics"]},
    ]},
    {"number": 4, "title": "Algebra 2 and Precalculus", "colour": "green", "groups": [
        {"title": "Functions", "items": [
            "composite-and-inverse-functions", "sketching-standard-graphs", "graph-transformations",
            "laws-of-logarithms", "sinusoidal-functions",
        ]},
        {"title": "Polynomials", "items": [
            "polynomial-functions", "polynomial-division", "synthetic-division", "sketching-polynomials",
        ]},
        {"title": "Sequences and series", "items": [
            "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide",
        ]},
    ]},
    {"number": 5, "title": "Statistics and Probability", "colour": "pink", "groups": [
        {"title": "Data", "items": [
            "mean-median-mode-spread", "standard-deviation-and-variance", "stem-and-leaf-diagrams", "histograms",
            "box-plots-cumulative-frequency", "scatter-graphs-and-correlation", "least-squares-regression",
        ]},
        {"title": "Probability", "items": ["basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability"]},
        {"title": "Distributions and inference", "items": [
            "binomial-distribution", "normal-distribution", "hypothesis-testing-mean",
        ]},
    ]},
    {"number": 6, "title": "Calculus", "colour": "teal", "groups": [
        {"title": "Calculus", "items": [
            "differentiation-power-rule", "integration-power-rule", "definite-integrals", "area-between-curves",
        ]},
    ]},
    {"number": 7, "title": "Physics Applications", "colour": "amber", "groups": [
        {"title": "Motion", "items": ["suvat-kinematics"]},
    ]},
]

SYLLABI: dict[str, list[dict]] = {
    C.IB_AA_SL.value: _IB_AA_SL,
    C.IB_AA_HL.value: _IB_AA_HL,
    C.IB_AI_SL.value: _IB_AI_SL,
    C.IB_AI_HL.value: _IB_AI_HL,
    C.GCSE_IGCSE.value: _GCSE,
    C.A_LEVEL.value: _A_LEVEL,
    C.EDEXCEL_IAL.value: _EDEXCEL_IAL,
    C.FURTHER_MATHS.value: _FURTHER,
    C.AP_CALCULUS.value: _AP_CALCULUS,
    C.AMERICAN.value: _AMERICAN,
}

# "Other": every page, in the Nikolaidis-style order Number -> Algebra ->
# Functions -> Geometry and trigonometry -> Statistics and probability ->
# Calculus -> Further topics -> Mechanics. Built from the IB AA HL and GCSE
# orders (which together cover the whole library) by `general_syllabus`.
_GENERAL_SECTIONS = [
    ("Number", "blue"),
    ("Algebra", "purple"),
    ("Functions and Graphs", "green"),
    ("Geometry and Trigonometry", "orange"),
    ("Statistics and Probability", "pink"),
    ("Calculus", "teal"),
    ("Further Topics", "indigo"),
    ("Mechanics", "amber"),
]

# Which general section each page belongs to (also each page's default
# section colour on its own notes page when no curriculum is selected).
PAGE_SECTION: dict[str, str] = {
    **dict.fromkeys([
        "prime-factorisation-hcf-lcm", "number-sets-and-set-notation", "indices-and-surds", "standard-form",
        "upper-and-lower-bounds", "percentage-error", "ratio-and-proportion", "direct-and-inverse-proportion",
        "compound-and-simple-interest", "financial-maths",
    ], "Number"),
    **dict.fromkeys([
        "expanding-and-factorising", "factorising-methods", "rearranging-formulae", "algebraic-fractions",
        "algebraic-proof", "simultaneous-equations", "inequalities", "iterative-methods", "polynomial-division",
        "synthetic-division", "arithmetic-sequences", "geometric-sequences", "sequences-and-series-exam-guide", "laws-of-logarithms",
        "binomial-theorem", "binomial-expansion",
    ], "Algebra"),
    **dict.fromkeys([
        "equation-of-a-straight-line", "completing-the-square", "quadratic-formula-and-discriminant",
        "sketching-quadratic-graphs", "sketching-standard-graphs", "graph-transformations",
        "composite-and-inverse-functions", "modulus-function", "polynomial-functions", "sketching-polynomials",
    ], "Functions and Graphs"),
    **dict.fromkeys([
        "circle-theorems", "surface-area-and-volume", "right-angled-trigonometry", "sine-cosine-rule",
        "three-dimensional-trigonometry", "sinusoidal-functions", "column-vectors-and-translations", "vector-basics",
        "vectors-3d-and-products", "vector-equations-of-lines", "vector-kinematics",
    ], "Geometry and Trigonometry"),
    **dict.fromkeys([
        "mean-median-mode-spread", "standard-deviation-and-variance", "stem-and-leaf-diagrams", "histograms",
        "box-plots-cumulative-frequency", "scatter-graphs-and-correlation", "least-squares-regression",
        "basic-probability-rules", "tree-and-venn-diagrams", "conditional-probability", "binomial-distribution",
        "normal-distribution", "hypothesis-testing-mean",
    ], "Statistics and Probability"),
    **dict.fromkeys([
        "differentiation-power-rule", "integration-power-rule", "definite-integrals", "area-between-curves",
        "trapezoidal-rule", "separable-differential-equations",
    ], "Calculus"),
    **dict.fromkeys([
        "introduction-to-complex-numbers", "matrix-basics", "proof-by-induction", "roots-of-polynomials",
        "graph-theory-and-adjacency-matrices", "graph-algorithms",
    ], "Further Topics"),
    "suvat-kinematics": "Mechanics",
}

SECTION_COLOUR: dict[str, str] = dict(_GENERAL_SECTIONS)


def general_syllabus(all_slugs: list[str]) -> list[dict]:
    """Every page, grouped by PAGE_SECTION, in the order the pages first
    appear across the IB AA HL then GCSE syllabi (then any others)."""
    order: list[str] = []
    for sections in (_IB_AA_HL, _GCSE, _A_LEVEL, _AMERICAN):
        for item in iter_items(sections):
            if isinstance(item, str) and item not in order:
                order.append(item)
    order += [s for s in all_slugs if s not in order]
    sections = []
    for number, (title, colour) in enumerate(_GENERAL_SECTIONS, start=1):
        items = [s for s in order if s in all_slugs and PAGE_SECTION.get(s) == title]
        if items:
            sections.append({"number": number, "title": title, "colour": colour, "groups": [{"title": title, "items": items}]})
    return sections


def iter_items(sections: list[dict]):
    for section in sections:
        for group in section["groups"]:
            yield from group["items"]
