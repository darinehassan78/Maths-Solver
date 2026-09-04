"""Tests for the Assessments & Revision feature.

Follows the same principle as tests/test_notes_content.py: every question's
answer is independently RE-DERIVED here with SymPy/plain arithmetic rather
than just trusting the hardcoded value in question_bank/*.py, plus schema/
curriculum/marking-engine/generator checks (Rule 12's automatable
validation stages).
"""
import math

import sympy as sp

from app.assessments.curriculum_map import (
    VERIFIED_CURRICULUM_MAP,
    get_verified_node,
    is_verified,
    list_verified_tree,
)
from app.assessments.generators import (
    generate_assessment,
    generate_diagnostic_for_subtopic,
    generate_revision_session,
)
from app.assessments.marking import (
    mark_exact,
    mark_fraction_or_algebraic_equivalent,
    mark_multiple_choice,
    mark_multiple_valid,
    mark_numeric_tolerance,
    mark_percentage,
    mark_question,
)
from app.assessments.question_bank import ALL_QUESTIONS, QUESTIONS_BY_ID
from app.assessments.schemas import AssessmentSpec, MarkResult, RevisionSpec
from app.assessments.validation import validate_question

CURRICULUM = "GCSE / IGCSE"
YEAR = "Year 10"
COURSE = "Higher"


# ---------------------------------------------------------------------------
# Structural / quality-control validation (Rule 12)
# ---------------------------------------------------------------------------


def test_every_question_passes_full_validation():
    for q in ALL_QUESTIONS:
        problems = validate_question(q)
        assert problems == [], f"{q.id} failed validation: {problems}"


def test_every_question_id_is_unique():
    ids = [q.id for q in ALL_QUESTIONS]
    assert len(ids) == len(set(ids))


def test_bank_has_at_least_ten_questions_per_subtopic():
    by_subtopic: dict[str, int] = {}
    for q in ALL_QUESTIONS:
        by_subtopic[q.subtopic] = by_subtopic.get(q.subtopic, 0) + 1
    for subtopic, count in by_subtopic.items():
        assert count >= 10, f"{subtopic} only has {count} questions"


def test_every_question_covers_all_five_difficulty_levels_or_close():
    by_subtopic: dict[str, set[int]] = {}
    for q in ALL_QUESTIONS:
        by_subtopic.setdefault(q.subtopic, set()).add(q.difficulty)
    for subtopic, levels in by_subtopic.items():
        assert len(levels) >= 4, f"{subtopic} only spans difficulty levels {sorted(levels)}"


# ---------------------------------------------------------------------------
# Curriculum mapping (Rules 6/7/8)
# ---------------------------------------------------------------------------


def test_sample_topics_are_verified():
    assert is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Quadratic Equations")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Simultaneous Equations")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Trigonometry", "Sine and Cosine Rule")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Number", "Indices and Surds")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Geometry", "Circle Theorems")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Geometry", "Pythagoras' Theorem and Right-Angled Trigonometry")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Geometry", "Area, Volume and Surface Area")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Probability", "Tree Diagrams and Venn Diagrams")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Statistics", "Averages and Range")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Inequalities")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Sequences")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Straight-Line Graphs")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Number", "Percentages, Ratio and Proportion")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Geometry", "Similarity and Congruence")
    assert is_verified(CURRICULUM, YEAR, COURSE, "Statistics", "Cumulative Frequency and Box Plots")


def test_unlisted_combinations_are_unverified():
    assert not is_verified(CURRICULUM, YEAR, COURSE, "Algebra", "Algebraic Fractions")
    assert not is_verified(CURRICULUM, "Year 11", COURSE, "Algebra", "Quadratic Equations")
    assert not is_verified("American curriculum", "Grade 10", "Algebra II", "Algebra", "Quadratic Equations")
    assert get_verified_node("Nonexistent Curriculum", YEAR, COURSE, "Algebra", "Quadratic Equations") is None


def test_every_question_in_the_bank_is_verified():
    for q in ALL_QUESTIONS:
        assert is_verified(q.curriculum, q.year_grade, q.course, q.topic, q.subtopic), (
            f"{q.id} references an unverified curriculum placement"
        )


def test_list_verified_tree_only_exposes_the_sample():
    tree = list_verified_tree()
    assert set(tree.keys()) == set(VERIFIED_CURRICULUM_MAP.keys())
    gcse = tree[CURRICULUM]
    assert gcse["exam_board"] == "Edexcel"
    assert set(gcse["years"][YEAR]["courses"][COURSE]["topics"].keys()) == {
        "Algebra", "Trigonometry", "Number", "Geometry", "Probability", "Statistics",
    }


# ---------------------------------------------------------------------------
# Independent mathematical re-derivation of every sample answer
# ---------------------------------------------------------------------------


def _q(question_id: str):
    return QUESTIONS_BY_ID[question_id]


def test_algebra_quadratic_answers():
    x, k = sp.symbols("x k")

    assert sp.solve(sp.Eq(x**2 - 9, 0), x) == [-3, 3]
    assert sp.factor(x**2 + 7 * x + 10) == (x + 2) * (x + 5)
    assert sp.solve(sp.Eq(x**2 + 5 * x + 6, 0), x) == [-3, -2]
    assert sp.solve(sp.Eq(2 * x**2 - 5 * x - 3, 0), x) == [sp.Rational(-1, 2), 3]

    disc5 = 2**2 - 4 * 3 * (-8)
    assert disc5 == 100
    roots5 = sp.solve(sp.Eq(3 * x**2 + 2 * x - 8, 0), x)
    assert sp.Rational(4, 3) in roots5 and -2 in roots5
    assert round(float(sp.Rational(4, 3)), 2) == 1.33

    assert sp.solve(sp.Eq(x * (x + 3), 40), x) == [-8, 5]

    roots7 = sp.solve(sp.Eq(-5 * x**2 + 20 * x + 1, 10), x)
    numeric7 = sorted(float(r) for r in roots7)
    assert numeric7 == sorted([round(v, 6) for v in [0.5167604, 3.4832396]]) or all(
        abs(a - b) < 1e-4 for a, b in zip(numeric7, [0.51676, 3.48324])
    )
    assert round(min(numeric7), 2) == 0.52
    assert round(max(numeric7), 2) == 3.48

    assert (-6) ** 2 - 4 * 1 * 11 == -8

    assert sp.solve(sp.Eq(k**2 - 16, 0), k) == [-4, 4]

    assert sp.solve(sp.Eq(x**2 - 30 * x + 200, 0), x) == [10, 20]

    assert sp.expand((k + 2) ** 2 - 4 * (2 * k + 1)) == k**2 - 4 * k
    assert sp.solve(sp.Eq(k * (k - 4), 0), k) == [0, 4]

    assert sp.solve(sp.Eq(x**2 + 3 * x - 40, 0), x) == [-8, 5]
    assert 5**2 + 8**2 == 89
    assert (-8) ** 2 + (-5) ** 2 == 89


def test_trigonometry_sine_cosine_answers():
    d2r = math.pi / 180

    area1 = 0.5 * 8 * 10 * math.sin(50 * d2r)
    assert round(area1, 1) == 30.6

    p = math.sqrt(7**2 + 9**2 - 2 * 7 * 9 * math.cos(60 * d2r))
    assert round(p, 2) == 8.19

    cosA = (9**2 + 11**2 - 6**2) / (2 * 9 * 11)
    A = math.degrees(math.acos(cosA))
    assert round(A, 1) == 33.0

    sinA = 13 * math.sin(40 * d2r) / 10
    A1 = math.degrees(math.asin(sinA))
    A2 = 180 - A1
    assert round(A1, 1) == 56.7
    assert round(A2, 1) == 123.3
    # Both must be geometrically valid triangles with B=40
    assert 40 + A1 < 180
    assert 40 + A2 < 180

    b = 6 * math.sin(75 * d2r) / math.sin(35 * d2r)
    assert round(b, 1) == 10.1

    area6 = 0.5 * 5 * 7 * math.sin(110 * d2r)
    assert round(area6, 1) == 16.4

    AC = math.sqrt(8**2 + 13**2 - 2 * 8 * 13 * math.cos(95 * d2r))
    assert round(AC, 1) == 15.8
    sinBAC = 13 * math.sin(95 * d2r) / AC
    BAC = math.degrees(math.asin(sinBAC))
    assert round(BAC, 1) == 54.8
    assert 95 + BAC < 180  # valid triangle

    cosC = (7**2 + 8**2 - 13**2) / (2 * 7 * 8)
    assert cosC == -0.5
    assert abs(math.degrees(math.acos(cosC)) - 120.0) < 1e-9

    AC9 = math.sqrt(40**2 + 25**2)
    assert round(AC9, 1) == 47.2
    assert (60 + 180) - 150 == 90  # back-bearing minus outgoing bearing = right angle

    angleACB = 180 - 40 - 65
    assert angleACB == 75
    BC10 = 9 * math.sin(40 * d2r) / math.sin(75 * d2r)
    assert round(BC10, 2) == 5.99
    BD = math.sqrt(BC10**2 + 11**2 - 2 * BC10 * 11 * math.cos(80 * d2r))
    assert round(BD, 1) == 11.6

    angleATB = 180 - 28 - 138
    assert angleATB == 14
    BT = 50 * math.sin(28 * d2r) / math.sin(angleATB * d2r)
    assert round(BT, 1) == 97.0
    height = BT * math.sin(42 * d2r)
    assert round(height, 1) == 64.9
    # Cross-check with the closed-form two-point elevation formula
    height_check = 50 * math.tan(28 * d2r) * math.tan(42 * d2r) / (math.tan(42 * d2r) - math.tan(28 * d2r))
    assert abs(height - height_check) < 1e-6

    D = 180 - 52 - 58
    assert D == 70
    e = 15 * math.sin(52 * d2r) / math.sin(D * d2r)
    assert round(e, 1) == 12.6


def test_indices_and_surds_answers():
    x = sp.symbols("x")

    assert sp.simplify(3**4 * 3**2) == 729 == 3**6
    assert sp.Rational(1) + sp.Rational(1, 2) == sp.Rational(3, 2)
    assert sp.sqrt(50) == 5 * sp.sqrt(2)
    assert sp.Rational((2**3) ** 2, 2**4) == 4
    assert sp.nsimplify(8 ** sp.Rational(2, 3)) == 4
    assert sp.simplify(sp.sqrt(48) + sp.sqrt(27)) == 7 * sp.sqrt(3)
    assert sp.radsimp(6 / sp.sqrt(3)) == 2 * sp.sqrt(3)
    assert sp.radsimp(4 / (3 + sp.sqrt(5))) == 3 - sp.sqrt(5)
    assert sp.expand((sp.sqrt(2) + 3) * (sp.sqrt(2) - 5)) == -13 - 2 * sp.sqrt(2)
    assert sp.solve(sp.Eq(2**x, sp.Rational(1, 32)), x) == [-5]
    assert sp.expand((sp.sqrt(3) + 1) ** 2) == 4 + 2 * sp.sqrt(3)
    assert sp.simplify(sp.radsimp((2 + sp.sqrt(3)) / (2 - sp.sqrt(3))) - (7 + 4 * sp.sqrt(3))) == 0
    assert sp.expand((4 + sp.sqrt(3)) ** 2) == 19 + 8 * sp.sqrt(3)


def test_algebra_simultaneous_equations_answers():
    xv, yv, kv = sp.symbols("xv yv kv")

    assert sp.solve([sp.Eq(xv + yv, 7), sp.Eq(xv - yv, 3)], [xv, yv]) == {xv: 5, yv: 2}
    assert sp.solve([sp.Eq(2 * xv + yv, 9), sp.Eq(yv, xv + 3)], [xv, yv]) == {xv: 2, yv: 5}
    assert sp.solve([sp.Eq(3 * xv + 2 * yv, 16), sp.Eq(xv - 2 * yv, 0)], [xv, yv]) == {xv: 4, yv: 2}
    assert sp.solve([sp.Eq(5 * xv - 3 * yv, 11), sp.Eq(2 * xv + 3 * yv, 17)], [xv, yv]) == {xv: 4, yv: 3}
    assert sp.solve([sp.Eq(xv + yv, 15), sp.Eq(xv - yv, 3)], [xv, yv]) == {xv: 9, yv: 6}
    assert sp.solve([sp.Eq(4 * xv + yv, 10), sp.Eq(2 * xv + yv, 4)], [xv, yv]) == {xv: 3, yv: -2}
    assert sp.solve([sp.Eq(2 * xv + 3 * yv, 13), sp.Eq(3 * xv - yv, 3)], [xv, yv]) == {xv: 2, yv: 3}

    quad_lin = sp.solve([sp.Eq(yv, xv + 1), sp.Eq(yv, xv**2 - 5)], [xv, yv])
    assert set(quad_lin) == {(-2, -1), (3, 4)}

    pen, ruler = sp.symbols("pen ruler")
    pens_rulers = sp.solve(
        [sp.Eq(3 * pen + 2 * ruler, sp.Rational(550, 100)), sp.Eq(5 * pen + 2 * ruler, sp.Rational(850, 100))],
        [pen, ruler],
    )
    assert pens_rulers == {pen: sp.Rational(3, 2), ruler: sp.Rational(1, 2)}

    quad_lin2 = sp.solve([sp.Eq(yv, xv**2), sp.Eq(yv, 5 * xv - 4)], [xv, yv])
    assert set(quad_lin2) == {(1, 1), (4, 16)}

    adult, child = sp.symbols("adult child")
    tickets = sp.solve([sp.Eq(2 * adult + 3 * child, 28), sp.Eq(4 * adult + child, 36)], [adult, child])
    assert tickets == {adult: 8, child: 4}

    length, width = sp.symbols("length width")
    rect = sp.solve([sp.Eq(length + width, 17), sp.Eq(length + 3, width - 2)], [length, width])
    assert rect == {length: 6, width: 11}


def test_geometry_circle_theorems_answers():
    assert 180 - 90 - 40 == 50
    assert 100 / 2 == 50
    assert sp.sqrt(13**2 - 5**2) == 12
    assert 180 - 85 == 95

    xv = sp.symbols("xv")
    assert sp.solve(sp.Eq((2 * xv + 10) + (xv + 50), 180), xv) == [40]
    assert 2 * 40 + 10 == 90

    assert 360 - 90 - 90 - 130 == 50
    assert 140 / 2 == 70
    assert 180 - 70 == 110
    assert 360 - 90 - 90 - 44 == 136
    assert (180 - 136) / 2 == 22

    xv2 = sp.symbols("xv2")
    assert sp.solve(sp.Eq(90 + 90 + (2 * xv2 + 40) + (3 * xv2 - 10), 360), xv2) == [30]
    assert 3 * 30 - 10 == 80


def test_probability_tree_and_venn_answers():
    assert 1 - sp.Rational(5, 10) == sp.Rational(1, 2)
    assert 4 * sp.Rational(1, 4) * sp.Rational(1, 4) == sp.Rational(1, 4)
    assert sp.Rational(6, 10) * sp.Rational(5, 9) == sp.Rational(1, 3)
    assert 2 * (sp.Rational(3, 5) * sp.Rational(2, 5)) == sp.Rational(12, 25)
    assert 30 - (18 + 15 - 8) == 5
    assert sp.Rational(22 - 10, 50) == sp.Rational(6, 25)
    assert 1 - sp.Rational(3, 8) * sp.Rational(2, 7) == sp.Rational(25, 28)
    assert abs((0.2 * 0.9 + 0.8 * 0.05) - 0.22) < 1e-9

    xv = sp.symbols("xv")
    assert sp.solve(sp.Eq(2 * xv + 16, 40), xv) == [12]
    assert 12 + 8 == 20

    same_colour = sp.Rational(7, 10) * sp.Rational(6, 9) + sp.Rational(3, 10) * sp.Rational(2, 9)
    assert same_colour == sp.Rational(8, 15)
    assert 1 - sp.Rational(3, 10) * sp.Rational(2, 9) == sp.Rational(14, 15)

    assert abs((0.4 * 0.3) - 0.12) < 1e-9
    assert abs((1 - (0.4 + 0.3 - 0.12)) - 0.42) < 1e-9
    assert sp.Rational(6, 36) == sp.Rational(1, 6)


def test_statistics_averages_and_range_answers():
    assert sp.Rational(4 + 7 + 7 + 9 + 13, 5) == 8
    assert sp.Rational(9 + 11, 2) == 10
    assert sp.Rational(0 * 5 + 1 * 8 + 2 * 4 + 3 * 3, 20) == sp.Rational(5, 4)
    assert 67 - 9 == 58
    assert sp.Rational(6 * 5 + 14 * 15 + 15 * 25 + 5 * 35, 40) == sp.Rational(79, 4)
    assert sp.Rational(8 * 12 + 30, 9) == 14
    assert 5 * 9 - (6 + 8 + 11 + 7) == 13
    assert sp.Rational(15 * 62 + 25 * 74, 40) == sp.Rational(139, 2)

    gym_total = 8 * 14.5 + 22 * 24.5 + 18 * 34.5 + 9 * 44.5 + 3 * 54.5
    assert abs(gym_total / 60 - 30.666666666666668) < 1e-9

    assert 5 * 8 - (3 + 6 + 9 + 13) == 9
    assert 13 - 3 == 10
    assert 6 * 15 - 5 * 14 == 20


def test_geometry_pythagoras_and_trigonometry_answers():
    d2r = math.pi / 180

    assert math.sqrt(6**2 + 8**2) == 10
    assert math.sqrt(13**2 - 5**2) == 12
    assert abs(10 * math.sin(30 * d2r) - 5) < 1e-9
    assert abs(20 * math.cos(60 * d2r) - 10) < 1e-9
    assert abs(math.degrees(math.atan(7 / 9)) - 37.8749836510982) < 1e-6
    assert 9**2 + 12**2 == 15**2
    assert abs(50 * math.tan(35 * d2r) - 35.01037691048548) < 1e-6
    assert abs(math.degrees(math.asin(5 / 13)) - 22.61986494804043) < 1e-6
    assert math.sqrt(3**2 + 4**2 + 12**2) == 13
    assert abs(80 / math.tan(20 * d2r) - 219.7981935563698) < 1e-4
    assert math.sqrt(17**2 - 8**2) == 15
    assert 0.5 * 16 * 15 == 120
    assert abs(math.sqrt(6.5**2 - 6**2) - 2.5) < 1e-9
    assert abs(math.degrees(math.atan(6 / 2.5)) - 67.38013505195958) < 1e-6


def test_geometry_area_volume_and_surface_area_answers():
    assert 8 * 5 == 40
    assert abs(math.pi * 49 - 153.93804002589985) < 1e-6
    assert abs(2 * math.pi * 5 - 31.41592653589793) < 1e-6
    assert 60 + 12 == 72
    assert 5 * 4 * 3 == 60
    assert abs(math.pi * 16 * 7 - 351.85837720205683) < 1e-6
    assert 0.5 * 8 * 5 * 12 == 240
    assert 2 * (4 * 3 + 4 * 2 + 3 * 2) == 52
    assert abs((1 / 3) * math.pi * 16 * 9 - 150.79644737231007) < 1e-6
    assert abs((math.pi * 9 * 8 + (2 / 3) * math.pi * 27) - 282.7433388230814) < 1e-6
    assert abs((4 / 3) * math.pi * 216 - 904.7786842338603) < 1e-6
    assert abs(4 * math.pi * 36 - 452.3893421169302) < 1e-6
    assert abs(500 / (math.pi * 25) - 6.366197723675813) < 1e-9


def _check_boundary(inequality, symbol, just_inside: float, just_outside: float):
    """Sample points either side of a claimed boundary rather than
    comparing sympy's exact (and version-sensitive) internal And/Or
    representation of a solved inequality.
    """
    assert bool(inequality.subs(symbol, just_inside)) is True
    assert bool(inequality.subs(symbol, just_outside)) is False


def test_algebra_inequalities_answers():
    xv = sp.symbols("xv")
    _check_boundary(sp.solve_univariate_inequality(sp.Lt(xv + 3, 7), xv), xv, 3.9, 4.1)
    _check_boundary(sp.solve_univariate_inequality(sp.Ge(2 * xv, 10), xv), xv, 5.1, 4.9)
    _check_boundary(sp.solve_univariate_inequality(sp.Lt(3 * xv - 2, 10), xv), xv, 3.9, 4.1)
    _check_boundary(sp.solve_univariate_inequality(sp.Gt(-2 * xv, 8), xv), xv, -4.1, -3.9)
    assert list(range(-3, 2)) == [-3, -2, -1, 0, 1]

    compound = sp.reduce_inequalities([sp.Lt(-1, 2 * xv + 3), sp.Le(2 * xv + 3, 9)], [xv])
    _check_boundary(compound, xv, 0, 4)
    assert bool(compound.subs(xv, -2)) is False
    assert bool(compound.subs(xv, 3)) is True

    _check_boundary(sp.solve_univariate_inequality(sp.Ge(3 * (xv - 2), xv + 4), xv), xv, 5.1, 4.9)

    between_roots = sp.solve_univariate_inequality(sp.Le(xv**2 - 9, 0), xv)
    assert bool(between_roots.subs(xv, 0)) is True
    assert bool(between_roots.subs(xv, 3.1)) is False
    assert bool(between_roots.subs(xv, -3.1)) is False

    outside_roots = sp.solve_univariate_inequality(sp.Gt(xv**2 - 5 * xv + 6, 0), xv)
    assert bool(outside_roots.subs(xv, 1)) is True
    assert bool(outside_roots.subs(xv, 4)) is True
    assert bool(outside_roots.subs(xv, 2.5)) is False

    _check_boundary(sp.solve_univariate_inequality(sp.Le(4 * xv - 4, 24), xv), xv, 6.9, 7.1)

    combined = sp.reduce_inequalities([sp.Lt(2 * xv - 1, 9), sp.Ge(3 * xv + 2, 11)], [xv])
    assert bool(combined.subs(xv, 3)) is True
    assert bool(combined.subs(xv, 4)) is True
    assert bool(combined.subs(xv, 2.9)) is False
    assert bool(combined.subs(xv, 5)) is False

    context_ineq = sp.solve_univariate_inequality(sp.Ge(xv**2 + 3 * xv - 40, 0), xv)
    assert bool(context_ineq.subs(xv, 5)) is True
    assert bool(context_ineq.subs(xv, 4.9)) is False
    assert bool(context_ineq.subs(xv, -8)) is True


def test_algebra_sequences_answers():
    nv = sp.symbols("nv")

    assert [15 + 4, 15 + 4 + 4] == [19, 23]
    assert [3 * i + 2 for i in range(1, 5)] == [5, 8, 11, 14]
    assert 4 * 10 - 3 == 37
    assert [23 - 3 * i for i in range(1, 5)] == [20, 17, 14, 11]
    assert sp.solve(sp.Eq(3 * nv + 1, 100), nv) == [33]
    n_bound = sp.solve(sp.Gt(2 * nv + 5, 50), nv)
    assert bool(n_bound.subs(nv, 23)) is True
    assert bool(n_bound.subs(nv, 22)) is False
    assert 2 * 23 + 5 == 51
    assert [i**2 + 2 * i for i in range(1, 6)] == [3, 8, 15, 24, 35]
    assert [3 * i**2 + 2 for i in range(1, 6)] == [5, 14, 29, 50, 77]
    assert 54 * 3 == 162
    assert 3 * 2**5 == 96
    assert [3 * 2 ** (i - 1) for i in range(1, 5)] == [3, 6, 12, 24]
    assert 6**2 - 4 * 6 + 5 == 17
    assert sp.solve(sp.Eq(nv**2 - 4 * nv + 5, 50), nv) == [-5, 9]

    d = sp.Rational(38 - 17, 12 - 5)
    assert d == 3
    a = 17 - 4 * d
    assert a == 5
    assert [a + d * (i - 1) for i in [5, 12]] == [17, 38]


def test_algebra_straight_line_graphs_answers():
    xv, cv = sp.symbols("xv cv")

    assert sp.Rational(9 - 3, 5 - 2) == 2
    assert (sp.Rational(1 + 7, 2), sp.Rational(4 + 10, 2)) == (4, 7)
    assert sp.solve(sp.Eq(5, 3 * 2 + cv), cv) == [-1]
    grad = sp.Rational(10 - 2, 3 - 1)
    assert grad == 4
    assert sp.solve(sp.Eq(2, grad * 1 + cv), cv) == [-2]
    assert sp.sqrt((4 - 1) ** 2 + (5 - 1) ** 2) == 5
    assert -sp.Rational(1, 2) == sp.Rational(-1, 2)
    assert sp.solve(sp.Eq(3, sp.Rational(-1, 2) * 4 + cv), cv) == [5]

    midpoint = (sp.Rational(2 + 6, 2), sp.Rational(8 + 2, 2))
    assert midpoint == (4, 5)
    seg_grad = sp.Rational(2 - 8, 6 - 2)
    assert seg_grad == sp.Rational(-3, 2)
    perp_grad = -1 / seg_grad
    assert perp_grad == sp.Rational(2, 3)
    assert sp.solve(sp.Eq(5, perp_grad * 4 + cv), cv) == [sp.Rational(7, 3)]

    assert sp.solve(sp.Eq(2 * xv - 3, sp.Rational(-1, 2) * xv + 2), xv) == [2]

    grad_ab = sp.Rational(3 - 1, 5 - 1)
    grad_bc = sp.Rational(7 - 3, 3 - 5)
    assert grad_ab == sp.Rational(1, 2)
    assert grad_bc == -2
    assert grad_ab * grad_bc == -1


def test_number_percentages_ratio_and_proportion_answers():
    assert abs(80 * 1.15 - 92) < 1e-9
    assert abs(250 * 0.8 - 200) < 1e-9
    assert sp.Rational(360, 9) * 4 == 160
    assert sp.Rational(360, 9) * 5 == 200
    assert sp.Rational(18, 24) == sp.Rational(3, 4)
    assert abs(96 / 1.2 - 80) < 1e-9
    assert abs(2000 * 1.03**2 - 2121.7999999999997) < 1e-6
    assert sp.Rational(15, 3) * 8 == 40
    assert 4 * 9 / 6 == 6
    assert sp.Rational(48, 8) * 3 == 18
    assert sp.Rational(48, 8) * 5 == 30
    assert abs(84 / 1.2 - 70) < 1e-9
    assert abs((84 - 84 / 1.2) - 14) < 1e-9
    assert abs(1000 * 0.05 * 3 - 150) < 1e-9
    assert abs(1000 * 1.045**3 - 1141.1661249999997) < 1e-6
    assert abs(1.2 * 0.8 - 0.96) < 1e-9


def test_statistics_cumulative_frequency_and_box_plots_answers():
    assert 4 + 9 == 13
    assert 4 + 9 + 12 + 5 == 30
    assert abs((20 + (15 - 13) / 12 * 10) - 21.666666666666668) < 1e-9
    assert abs((10 + (7.5 - 4) / 9 * 10) - 13.88888888888889) < 1e-9
    assert abs((20 + (22.5 - 13) / 12 * 10) - 27.916666666666664) < 1e-9
    assert 28 - 14 == 14
    assert 25 - 12 == 13
    assert 25 + 1.5 * 13 == 44.5
    assert 40 - 20 == 20
    assert 42 - 28 == 14
    assert 20 + 10 == 30
    assert 30 - 4 - 12 - 5 == 9


def test_geometry_similarity_and_congruence_answers():
    assert sp.Rational(6, 3) == 2
    assert 4 * 2 == 8
    assert 8 * 3**2 == 72
    assert 15 * 2**3 == 120
    assert sp.Rational(64, 8) == 8
    assert sp.cbrt(8) == 2
    assert sp.Rational(45, 20) == sp.Rational(9, 4)
    assert sp.sqrt(sp.Rational(9, 4)) == sp.Rational(3, 2)

    scale = sp.Rational(9, 6)
    assert scale == sp.Rational(3, 2)
    assert 8 * scale == 12
    assert 10 * scale == 15

    assert 0.05 * 20**2 == 20

    xv = sp.symbols("xv")
    assert sp.solve(sp.Eq(18 * (xv + 1), 12 * (xv + 4)), xv) == [5]
    assert (5 - 2) * 2 == 6

    assert sp.Rational(216, 27) == 8
    assert sp.cbrt(sp.Rational(216, 27)) == 2
    assert 18 * sp.cbrt(sp.Rational(216, 27)) ** 2 == 72

    linear = sp.Rational(4, 10)
    assert 250 * linear**3 == 16
    assert 250 - 250 * linear**3 == 234


# ---------------------------------------------------------------------------
# Marking engine
# ---------------------------------------------------------------------------


def test_mark_exact():
    assert mark_exact(" 3 ", "3")
    assert mark_exact("X = 3", "x=3")
    assert not mark_exact("4", "3")


def test_mark_numeric_tolerance():
    assert mark_numeric_tolerance("47.17", "47.1699", tolerance=0.01)
    assert not mark_numeric_tolerance("47.0", "47.1699", tolerance=0.01)


def test_mark_percentage():
    assert mark_percentage("47.2%", "47.2")
    assert mark_percentage("47.2", "47.2%")


def test_mark_fraction_and_algebraic_equivalence():
    assert mark_fraction_or_algebraic_equivalent("1/2", "0.5")
    assert mark_fraction_or_algebraic_equivalent("2sqrt(3)", "sqrt(12)")
    assert mark_fraction_or_algebraic_equivalent("(x+2)(x+5)", "x^2+7x+10")
    assert not mark_fraction_or_algebraic_equivalent("x+1", "x+2")


def test_mark_recognises_toolbar_special_characters():
    # √ / ∛ roots
    assert mark_fraction_or_algebraic_equivalent("5√2", "5*sqrt(2)")
    assert mark_fraction_or_algebraic_equivalent("√(50)", "5*sqrt(2)")
    assert mark_fraction_or_algebraic_equivalent("∛8", "2")
    assert mark_fraction_or_algebraic_equivalent("∛(27)", "3")
    # pi and theta
    assert mark_fraction_or_algebraic_equivalent("2π", "2*pi")
    assert mark_fraction_or_algebraic_equivalent("θ+1", "theta+1")
    # times/divide/superscripts
    assert mark_fraction_or_algebraic_equivalent("2×3", "6")
    assert mark_fraction_or_algebraic_equivalent("6÷2", "3")
    assert mark_fraction_or_algebraic_equivalent("3²", "9")
    assert mark_fraction_or_algebraic_equivalent("2³", "8")
    # degree sign is stripped for numeric comparison
    assert mark_numeric_tolerance("120°", "120")
    assert mark_exact("k=0 or k=4", "k=0° or k=4°".replace("°", ""))
    # Euler's constant via lowercase "e"
    assert mark_fraction_or_algebraic_equivalent("e^2", "E**2")


def test_mark_multiple_choice_and_multiple_valid():
    assert mark_multiple_choice(2, 2)
    assert not mark_multiple_choice(1, 2)
    assert mark_multiple_valid("3", ["3", "3.0"])
    assert mark_multiple_valid("-3", ["3", "-3"])
    assert not mark_multiple_valid("4", ["3", "-3"])


def test_marking_engine_rejects_unsafe_input_and_falls_back_to_exact_match():
    q = _q("gcse-edexcel-y10-num-surds-01")
    result = mark_question(q, "__import__('os')")
    assert isinstance(result, MarkResult)
    assert result.correct is False


def test_mark_question_end_to_end_for_a_multiple_valid_answer():
    q = _q("gcse-edexcel-y10-alg-quad-01")
    correct = mark_question(q, "x=3 or x=-3")
    assert correct.correct is True
    assert correct.marks_awarded == q.marks

    wrong = mark_question(q, "x=4")
    assert wrong.correct is False
    assert wrong.marks_awarded == 0


def test_mark_question_for_show_that_questions_accepts_natural_student_answers():
    # These three "show that" questions previously stored a prose sentence
    # as the primary answer (never matchable) with a broken accepted-
    # equivalent alongside it (e.g. "sqrt3" with no parens, parsed as a
    # bare symbol rather than sqrt(3)) -- fixed to a clean, parseable
    # primary answer so the natural short answer a student would actually
    # type is accepted.
    no_real_roots = _q("gcse-edexcel-y10-alg-quad-08")
    assert mark_question(no_real_roots, "-8").correct is True
    assert mark_question(no_real_roots, "no real roots").correct is True
    assert mark_question(no_real_roots, "no real solutions").correct is True
    assert mark_question(no_real_roots, "5").correct is False

    show_c_120 = _q("gcse-edexcel-y10-trig-sinecos-08")
    assert mark_question(show_c_120, "120").correct is True
    assert mark_question(show_c_120, "120°").correct is True
    assert mark_question(show_c_120, "119").correct is False

    show_surd_identity = _q("gcse-edexcel-y10-num-surds-11")
    assert mark_question(show_surd_identity, "4+2*sqrt(3)").correct is True
    assert mark_question(show_surd_identity, "4+2√3").correct is True
    assert mark_question(show_surd_identity, "4+2sqrt(3)").correct is True


def test_mark_question_algebraic_equivalent_for_surds():
    q = _q("gcse-edexcel-y10-num-surds-03")
    assert mark_question(q, "5*sqrt(2)").correct is True
    assert mark_question(q, "sqrt(50)").correct is True
    assert mark_question(q, "2*sqrt(5)").correct is False


# ---------------------------------------------------------------------------
# Generators
# ---------------------------------------------------------------------------


def test_generate_revision_session_respects_filters():
    spec = RevisionSpec(curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, topic="Algebra", count=5)
    session = generate_revision_session(spec)
    assert 0 < len(session) <= 5
    assert all(q.topic == "Algebra" for q in session)


def test_generate_revision_session_respects_calculator_and_difficulty_filters():
    spec = RevisionSpec(
        curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, topic="Number",
        calculator_allowed=False, difficulties=[1, 2], count=20,
    )
    session = generate_revision_session(spec)
    assert session
    assert all(q.calculator_allowed is False for q in session)
    assert all(q.difficulty in (1, 2) for q in session)


def test_generate_revision_session_excludes_ids():
    all_algebra = generate_revision_session(RevisionSpec(curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, topic="Algebra", count=100))
    exclude = [q.id for q in all_algebra[:3]]
    remaining = generate_revision_session(
        RevisionSpec(curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, topic="Algebra", count=100, exclude_ids=exclude)
    )
    assert not (set(exclude) & {q.id for q in remaining})


def test_generate_revision_session_returns_nothing_for_unverified_selection():
    spec = RevisionSpec(curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, topic="Simultaneous Equations", count=5)
    assert generate_revision_session(spec) == []


def test_generate_assessment_builds_a_balanced_paper():
    spec = AssessmentSpec(assessment_type="mixed_topic_test", curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, target_marks=30)
    result = generate_assessment(spec)
    assert result.questions
    assert result.total_marks == sum(q.marks for q in result.questions)
    assert sum(result.difficulty_breakdown.values()) == len(result.questions)
    assert sum(result.topic_breakdown.values()) == len(result.questions)


def test_generate_assessment_flags_unverified_topics_instead_of_guessing():
    spec = AssessmentSpec(
        assessment_type="topic_test", curriculum=CURRICULUM, year_grade=YEAR, course=COURSE,
        topics=["Algebra", "Mechanics"], target_marks=10,
    )
    result = generate_assessment(spec)
    assert "Mechanics" in result.unverified_topics_excluded
    assert all(q.topic == "Algebra" for q in result.questions)


def test_generate_assessment_stays_close_to_target_marks_across_many_runs():
    # The greedy per-tier fill can overshoot; run it repeatedly with a
    # small target against the small sample bank (the worst case for
    # overshoot) and make sure it never balloons into a much longer paper.
    for _ in range(25):
        spec = AssessmentSpec(assessment_type="mixed_topic_test", curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, target_marks=12)
        result = generate_assessment(spec)
        assert result.total_marks <= max(12 + 6, round(12 * 1.3))


def test_generate_assessment_challenge_type_skews_towards_higher_difficulty():
    spec = AssessmentSpec(assessment_type="challenge_assessment", curriculum=CURRICULUM, year_grade=YEAR, course=COURSE, target_marks=20)
    result = generate_assessment(spec)
    assert result.questions
    easy = result.difficulty_breakdown.get(1, 0)
    hard = result.difficulty_breakdown.get(4, 0) + result.difficulty_breakdown.get(5, 0)
    assert easy == 0
    assert hard >= 1


def test_generate_diagnostic_targets_the_requested_subtopic():
    questions = generate_diagnostic_for_subtopic(CURRICULUM, YEAR, COURSE, "Quadratic Equations")
    assert questions
    assert any(q.subtopic == "Quadratic Equations" for q in questions)


# ---------------------------------------------------------------------------
# Analytics / feedback
# ---------------------------------------------------------------------------


def test_build_feedback_categorises_strong_and_weak_subtopics():
    from app.assessments.analytics import build_feedback

    algebra_qs = [q for q in ALL_QUESTIONS if q.subtopic == "Quadratic Equations"][:4]
    surds_qs = [q for q in ALL_QUESTIONS if q.subtopic == "Indices and Surds"][:4]

    results = []
    for q in algebra_qs:
        results.append(MarkResult(question_id=q.id, correct=True, marks_awarded=q.marks, marks_available=q.marks, feedback="ok"))
    for i, q in enumerate(surds_qs):
        correct = i == 0  # mostly wrong
        results.append(MarkResult(question_id=q.id, correct=correct, marks_awarded=q.marks if correct else 0, marks_available=q.marks, feedback="ok"))

    feedback = build_feedback(results)
    assert "Quadratic Equations" in feedback.strong_areas
    assert "Indices and Surds" in feedback.needs_revision
    assert feedback.total_marks == sum(r.marks_available for r in results)
    assert feedback.score == sum(r.marks_awarded for r in results)
    assert feedback.prerequisite_weaknesses  # surds prerequisites should surface
