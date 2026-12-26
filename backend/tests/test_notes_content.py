import math
from app.content.algebraic_fractions import ALGEBRAIC_FRACTIONS
from app.content.algebraic_proof import ALGEBRAIC_PROOF
from app.content.arithmetic_sequences import ARITHMETIC_SEQUENCES
from app.content.basic_probability_rules import BASIC_PROBABILITY_RULES
from app.content.binomial_distribution import BINOMIAL_DISTRIBUTION
from app.content.binomial_expansion import BINOMIAL_EXPANSION
from app.content.binomial_theorem import BINOMIAL_THEOREM
from app.content.box_plots_cumulative_frequency import BOX_PLOTS_CUMULATIVE_FREQUENCY
from app.content.circle_theorems import CIRCLE_THEOREMS
from app.content.column_vectors_and_translations import COLUMN_VECTORS_AND_TRANSLATIONS
from app.content.completing_the_square import COMPLETING_THE_SQUARE
from app.content.composite_and_inverse_functions import COMPOSITE_AND_INVERSE_FUNCTIONS
from app.content.compound_and_simple_interest import COMPOUND_AND_SIMPLE_INTEREST
from app.content.conditional_probability import CONDITIONAL_PROBABILITY
from app.content.differentiation_power_rule import DIFFERENTIATION_POWER_RULE
from app.content.direct_and_inverse_proportion import DIRECT_AND_INVERSE_PROPORTION
from app.content.equation_of_a_straight_line import EQUATION_OF_A_STRAIGHT_LINE
from app.content.expanding_and_factorising import EXPANDING_AND_FACTORISING
from app.content.factorising_methods import FACTORISING_METHODS
from app.content.financial_maths import FINANCIAL_MATHS
from app.content.geometric_sequences import GEOMETRIC_SEQUENCES
from app.content.graph_transformations import GRAPH_TRANSFORMATIONS
from app.content.histograms import HISTOGRAMS
from app.content.hypothesis_testing_mean import HYPOTHESIS_TESTING_MEAN
from app.content.indices_and_surds import INDICES_AND_SURDS
from app.content.inequalities import INEQUALITIES
from app.content.integration_power_rule import INTEGRATION_POWER_RULE
from app.content.introduction_to_complex_numbers import INTRODUCTION_TO_COMPLEX_NUMBERS
from app.content.iterative_methods import ITERATIVE_METHODS
from app.content.laws_of_logarithms import LAWS_OF_LOGARITHMS
from app.content.least_squares_regression import LEAST_SQUARES_REGRESSION
from app.content.matrix_basics import MATRIX_BASICS
from app.content.mean_median_mode_spread import MEAN_MEDIAN_MODE_SPREAD
from app.content.modulus_function import MODULUS_FUNCTION
from app.content.normal_distribution import NORMAL_DISTRIBUTION
from app.content.number_sets_and_set_notation import NUMBER_SETS_AND_SET_NOTATION
from app.content.polynomial_division import POLYNOMIAL_DIVISION
from app.content.prime_factorisation_hcf_lcm import PRIME_FACTORISATION_HCF_LCM
from app.content.proof_by_induction import PROOF_BY_INDUCTION
from app.content.quadratic_formula_and_discriminant import QUADRATIC_FORMULA_AND_DISCRIMINANT
from app.content.ratio_and_proportion import RATIO_AND_PROPORTION
from app.content.rearranging_formulae import REARRANGING_FORMULAE
from app.content.right_angled_trigonometry import RIGHT_ANGLED_TRIGONOMETRY
from app.content.roots_of_polynomials import ROOTS_OF_POLYNOMIALS
from app.content.scatter_graphs_and_correlation import SCATTER_GRAPHS_AND_CORRELATION
from app.content.sequences_and_series_exam_guide import SEQUENCES_AND_SERIES_EXAM_GUIDE
from app.content.separable_differential_equations import SEPARABLE_DIFFERENTIAL_EQUATIONS
from app.content.simultaneous_equations import SIMULTANEOUS_EQUATIONS
from app.content.sine_cosine_rule import SINE_COSINE_RULE
from app.content.sinusoidal_functions import SINUSOIDAL_FUNCTIONS
from app.content.sketching_quadratic_graphs import SKETCHING_QUADRATIC_GRAPHS
from app.content.sketching_standard_graphs import SKETCHING_STANDARD_GRAPHS
from app.content.standard_deviation_and_variance import STANDARD_DEVIATION_AND_VARIANCE
from app.content.standard_form import STANDARD_FORM
from app.content.stem_and_leaf_diagrams import STEM_AND_LEAF_DIAGRAMS
from app.content.surface_area_and_volume import SURFACE_AREA_AND_VOLUME
from app.content.suvat_kinematics import SUVAT_KINEMATICS
from app.content.three_dimensional_trigonometry import THREE_DIMENSIONAL_TRIGONOMETRY
from app.content.tree_and_venn_diagrams import TREE_AND_VENN_DIAGRAMS
from app.content.upper_and_lower_bounds import UPPER_AND_LOWER_BOUNDS
from app.content.percentage_error import PERCENTAGE_ERROR
from app.content.definite_integrals import DEFINITE_INTEGRALS
from app.content.area_between_curves import AREA_BETWEEN_CURVES
from app.content.trapezoidal_rule import TRAPEZOIDAL_RULE
from app.content.vector_basics import VECTOR_BASICS
from app.core.curriculum_data import Curriculum
from app.schemas.notes import MethodsGuideContent, NoteContent
from app.tools.notes_verification import (
    check_latex_wrapping,
    verify_algebraic_equivalence,
    verify_area_model_grid,
    verify_arithmetic_sequence,
    verify_geometric_sequence,
    verify_inequality_solution,
    verify_quadratic_graph_spec,
    verify_system_solution,
)
from app.tools.sympy_tools import (
    check_derivative,
    check_integral,
    numeric_substitution_check,
    simplify_and_compare,
)


def test_all_topics_declare_their_broad_topic_bucket():
    # Powers the notes landing page's topic grouping — every static content
    # file must say which broad TOPICS bucket (curriculum_data.TOPICS) it
    # lives under, or it silently disappears from that topic's card list.
    from app.core.curriculum_data import TOPICS

    for content in (
        COMPLETING_THE_SQUARE,
        EXPANDING_AND_FACTORISING,
        INDICES_AND_SURDS,
        SIMULTANEOUS_EQUATIONS,
        INEQUALITIES,
        ALGEBRAIC_FRACTIONS,
        POLYNOMIAL_DIVISION,
        MODULUS_FUNCTION,
        BINOMIAL_EXPANSION,
        BINOMIAL_THEOREM,
        ARITHMETIC_SEQUENCES,
        GEOMETRIC_SEQUENCES,
        QUADRATIC_FORMULA_AND_DISCRIMINANT,
        SKETCHING_QUADRATIC_GRAPHS,
        STANDARD_FORM,
        REARRANGING_FORMULAE,
        DIRECT_AND_INVERSE_PROPORTION,
        ALGEBRAIC_PROOF,
        PRIME_FACTORISATION_HCF_LCM,
        ITERATIVE_METHODS,
        COMPOSITE_AND_INVERSE_FUNCTIONS,
        RIGHT_ANGLED_TRIGONOMETRY,
        EQUATION_OF_A_STRAIGHT_LINE,
        LAWS_OF_LOGARITHMS,
        VECTOR_BASICS,
        DIFFERENTIATION_POWER_RULE,
        BASIC_PROBABILITY_RULES,
        INTEGRATION_POWER_RULE,
        INTRODUCTION_TO_COMPLEX_NUMBERS,
        MEAN_MEDIAN_MODE_SPREAD,
        MATRIX_BASICS,
        SUVAT_KINEMATICS,
        BINOMIAL_DISTRIBUTION,
        SEPARABLE_DIFFERENTIAL_EQUATIONS,
        NORMAL_DISTRIBUTION,
        PROOF_BY_INDUCTION,
        HYPOTHESIS_TESTING_MEAN,
        LEAST_SQUARES_REGRESSION,
        ROOTS_OF_POLYNOMIALS,
        SINE_COSINE_RULE,
        CIRCLE_THEOREMS,
        SURFACE_AREA_AND_VOLUME,
        TREE_AND_VENN_DIAGRAMS,
        HISTOGRAMS,
        BOX_PLOTS_CUMULATIVE_FREQUENCY,
        COMPOUND_AND_SIMPLE_INTEREST,
        RATIO_AND_PROPORTION,
        GRAPH_TRANSFORMATIONS,
        SINUSOIDAL_FUNCTIONS,
        NUMBER_SETS_AND_SET_NOTATION,
        UPPER_AND_LOWER_BOUNDS,
        PERCENTAGE_ERROR,
        DEFINITE_INTEGRALS,
        AREA_BETWEEN_CURVES,
        TRAPEZOIDAL_RULE,
        THREE_DIMENSIONAL_TRIGONOMETRY,
        COLUMN_VECTORS_AND_TRANSLATIONS,
        STEM_AND_LEAF_DIAGRAMS,
        SCATTER_GRAPHS_AND_CORRELATION,
        STANDARD_DEVIATION_AND_VARIANCE,
        CONDITIONAL_PROBABILITY,
        SKETCHING_STANDARD_GRAPHS,
        FINANCIAL_MATHS,
    ):
        assert content.topic in TOPICS, f"{content.topic_title!r} has an unrecognised topic {content.topic!r}"


def test_content_matches_schema():
    # Constructing it in completing_the_square.py already validates this,
    # but assert the type explicitly so a future refactor can't silently
    # swap in a plain dict that skips Pydantic validation.
    assert isinstance(COMPLETING_THE_SQUARE, NoteContent)


def test_content_is_marked_verified():
    assert COMPLETING_THE_SQUARE.verified is True


def test_main_worked_example_is_mathematically_correct():
    # x^2 + 6x + 5 = (x+3)^2 - 4, vertex (-3, -4) — independently
    # recomputed with SymPy, not trusted from the content file's prose.
    equivalence = simplify_and_compare("x**2 + 6*x + 5", "(x+3)**2 - 4")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("x**2 + 6*x + 5", {"x": -3}, -4)
    assert vertex["matches_expected"] is True


def test_quick_practice_answer_is_mathematically_correct():
    # x^2 - 8x + 7 = (x-4)^2 - 9, vertex (4, -9)
    equivalence = simplify_and_compare("x**2 - 8*x + 7", "(x-4)**2 - 9")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("x**2 - 8*x + 7", {"x": 4}, -9)
    assert vertex["matches_expected"] is True


def test_challenge_answer_is_mathematically_correct():
    # 2x^2 - 12x + 7 = 2(x-3)^2 - 11, vertex (3, -11)
    equivalence = simplify_and_compare("2*x**2 - 12*x + 7", "2*(x-3)**2 - 11")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("2*x**2 - 12*x + 7", {"x": 3}, -11)
    assert vertex["matches_expected"] is True


def test_graph_spec_is_present_and_mathematically_correct():
    graph = COMPLETING_THE_SQUARE.graph
    assert graph is not None
    result = verify_quadratic_graph_spec(graph.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_applicable_curricula_are_populated_with_valid_curriculum_names():
    applicable = COMPLETING_THE_SQUARE.applicable_curricula
    assert len(applicable) >= 5  # this topic is genuinely widespread
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names, "every entry must match the shared Curriculum taxonomy"
    # the notes' own pitched-at curriculum must be included in the list
    assert COMPLETING_THE_SQUARE.curriculum in applicable


def test_worked_example_steps_are_present_and_ordered():
    steps = COMPLETING_THE_SQUARE.worked_example.steps
    assert [s.step_number for s in steps] == list(range(1, len(steps) + 1))


def test_all_required_sections_are_non_empty():
    content = COMPLETING_THE_SQUARE
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_expanding_content_matches_schema():
    assert isinstance(EXPANDING_AND_FACTORISING, NoteContent)


def test_expanding_content_is_marked_verified():
    assert EXPANDING_AND_FACTORISING.verified is True


def test_expanding_worked_example_is_mathematically_correct():
    # 2x^2 + 7x + 3 = (2x+1)(x+3) — independently recomputed with SymPy,
    # via the same generic check the live verifier pipeline uses.
    result = verify_algebraic_equivalence("2*x**2 + 7*x + 3", "(2*x+1)*(x+3)")
    assert result["is_correct"] is True, result["issues"]


def test_expanding_quick_practice_answer_is_mathematically_correct():
    # (3x-2)(x+5) = 3x^2 + 13x - 10
    equivalence = simplify_and_compare("(3*x-2)*(x+5)", "3*x**2 + 13*x - 10")
    assert equivalence["equivalent"] is True


def test_expanding_challenge_answer_is_mathematically_correct():
    # 6x^2 - 11x - 10 = (3x+2)(2x-5)
    equivalence = simplify_and_compare("6*x**2 - 11*x - 10", "(3*x+2)*(2*x-5)")
    assert equivalence["equivalent"] is True


def test_expanding_has_no_graph():
    # Deliberately dropped: a parabola-curve plot doesn't illustrate an
    # area-model explanation (see the content file's docstring) — it uses
    # an actual area_model_grid instead (checked below).
    assert EXPANDING_AND_FACTORISING.graph is None


def test_expanding_area_model_grid_is_present_and_mathematically_correct():
    grid = EXPANDING_AND_FACTORISING.area_model_grid
    assert grid is not None
    result = verify_area_model_grid(grid.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_expanding_applicable_curricula_are_populated_with_valid_curriculum_names():
    applicable = EXPANDING_AND_FACTORISING.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names, "every entry must match the shared Curriculum taxonomy"
    assert EXPANDING_AND_FACTORISING.curriculum in applicable


def test_expanding_worked_example_steps_are_present_and_ordered():
    steps = EXPANDING_AND_FACTORISING.worked_example.steps
    assert [s.step_number for s in steps] == list(range(1, len(steps) + 1))


def test_expanding_all_required_sections_are_non_empty():
    content = EXPANDING_AND_FACTORISING
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_expanding_content_has_no_unwrapped_latex():
    result = check_latex_wrapping(EXPANDING_AND_FACTORISING.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_indices_content_matches_schema_and_is_verified():
    assert isinstance(INDICES_AND_SURDS, NoteContent)
    assert INDICES_AND_SURDS.verified is True


def test_indices_worked_example_is_mathematically_correct():
    # (8x^3)^(-1/3) * 4x^2 / sqrt(x) simplifies to 2*sqrt(x) — checked
    # numerically at several positive x (fractional powers of a free
    # symbol aren't safely comparable via plain symbolic simplify without
    # a positivity assumption, so spot-check like the graph checks do).
    expr = "(8*x**3)**Rational(-1,3) * 4*x**2 / sqrt(x)"
    for x_val in (1, 2, 4, 9):
        expected = 2 * x_val**0.5
        check = numeric_substitution_check(expr, {"x": x_val}, expected)
        assert check["matches_expected"] is True, check


def test_indices_quick_practice_answer_is_mathematically_correct():
    # (27/8)^(-2/3) = 4/9
    equivalence = simplify_and_compare("Rational(27,8)**Rational(-2,3)", "Rational(4,9)")
    assert equivalence["equivalent"] is True


def test_indices_challenge_answer_is_mathematically_correct():
    # 2*sqrt(3)/(sqrt(5)-sqrt(2)) rationalises to (2*sqrt(15)+2*sqrt(6))/3
    equivalence = simplify_and_compare(
        "2*sqrt(3)/(sqrt(5)-sqrt(2))", "(2*sqrt(15)+2*sqrt(6))/3"
    )
    assert equivalence["equivalent"] is True


def test_indices_applicable_curricula_are_valid():
    applicable = INDICES_AND_SURDS.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert INDICES_AND_SURDS.curriculum in applicable


def test_indices_content_has_no_unwrapped_latex():
    result = check_latex_wrapping(INDICES_AND_SURDS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_indices_all_required_sections_are_non_empty():
    content = INDICES_AND_SURDS
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_simultaneous_content_matches_schema_and_is_verified():
    assert isinstance(SIMULTANEOUS_EQUATIONS, NoteContent)
    assert SIMULTANEOUS_EQUATIONS.verified is True


def test_simultaneous_worked_example_solution_satisfies_both_equations():
    result = verify_system_solution(["3*x + 2*y = 15", "x - 2*y = 5"], {"x": 5, "y": 0})
    assert result["is_correct"] is True, result["issues"]


def test_simultaneous_quick_practice_solution_satisfies_both_equations():
    result = verify_system_solution(["2*x + y = 7", "x + y = 4"], {"x": 3, "y": 1})
    assert result["is_correct"] is True, result["issues"]


def test_simultaneous_challenge_solution_satisfies_both_equations():
    result = verify_system_solution(["4*x - 3*y = 18", "2*x + 5*y = -4"], {"x": 3, "y": -2})
    assert result["is_correct"] is True, result["issues"]


def test_simultaneous_applicable_curricula_are_valid():
    applicable = SIMULTANEOUS_EQUATIONS.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert SIMULTANEOUS_EQUATIONS.curriculum in applicable


def test_simultaneous_content_has_no_unwrapped_latex():
    result = check_latex_wrapping(SIMULTANEOUS_EQUATIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_simultaneous_all_required_sections_are_non_empty():
    content = SIMULTANEOUS_EQUATIONS
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_factorising_methods_matches_schema_and_is_verified():
    assert isinstance(FACTORISING_METHODS, MethodsGuideContent)
    assert FACTORISING_METHODS.verified is True


def test_factorising_methods_declares_its_broad_topic_bucket():
    from app.core.curriculum_data import TOPICS

    assert FACTORISING_METHODS.topic in TOPICS


def test_factorising_methods_has_at_least_four_methods():
    assert len(FACTORISING_METHODS.methods) >= 4
    # every method must be genuinely distinct
    assert len({m.name for m in FACTORISING_METHODS.methods}) == len(FACTORISING_METHODS.methods)


def test_factorising_methods_mini_examples_are_mathematically_correct():
    # Independently recomputed with SymPy — mirrors verification_notes.
    cases = [
        ("Common Factor", "3*x*(2*x+3)", "6*x**2+9*x"),
        ("Product-Sum", "(3*x+2)*(x+3)", "3*x**2+11*x+6"),
        ("Difference of Two Squares", "(3*x-5)*(3*x+5)", "9*x**2-25"),
        ("Slip and Slide", "(x+4)*(2*x+3)", "2*x**2+11*x+12"),
    ]
    for label, lhs, rhs in cases:
        equivalence = simplify_and_compare(lhs, rhs)
        assert equivalence["equivalent"] is True, f"{label}: {equivalence}"


def test_factorising_methods_practice_answers_are_mathematically_correct():
    equivalence = simplify_and_compare("(5*x-2)*(5*x+2)", "25*x**2-4")
    assert equivalence["equivalent"] is True

    equivalence = simplify_and_compare("(4*x-3)*(2*x+5)", "8*x**2+14*x-15")
    assert equivalence["equivalent"] is True


def test_factorising_methods_completing_the_square_link_is_valid():
    # The one method that defers to a full dedicated page must point at a
    # slug that actually exists, or it's a dead link on the live site.
    cts_method = next(m for m in FACTORISING_METHODS.methods if m.see_also_slug is not None)
    assert cts_method.see_also_slug == "completing-the-square"


def test_factorising_methods_decision_guide_is_populated():
    assert len(FACTORISING_METHODS.decision_guide) >= 3


def test_factorising_methods_has_no_unwrapped_latex():
    result = check_latex_wrapping(FACTORISING_METHODS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_inequalities_content_matches_schema_and_is_verified():
    assert isinstance(INEQUALITIES, NoteContent)
    assert INEQUALITIES.verified is True


def test_inequalities_worked_example_region_is_correct():
    result = verify_inequality_solution(
        "x**2-2*x-8", "x", "<=", points_inside=[-2, 0, 4], points_outside=[-3, 10]
    )
    assert result["is_correct"] is True, result["issues"]


def test_inequalities_quick_practice_region_is_correct():
    result = verify_inequality_solution(
        "(5*x-3)-(2*x+9)", "x", ">=", points_inside=[4, 10], points_outside=[0, 3.9]
    )
    assert result["is_correct"] is True, result["issues"]


def test_inequalities_challenge_region_is_correct():
    # 3x-5<10 gives x<5; x^2-8x+12>0 gives x<2 or x>6; combined: x<2.
    linear = verify_inequality_solution(
        "(3*x-5)-10", "x", "<", points_inside=[0, 4.9], points_outside=[5, 10]
    )
    quadratic = verify_inequality_solution(
        "x**2-8*x+12", "x", ">", points_inside=[0, 7], points_outside=[3, 4]
    )
    assert linear["is_correct"] is True, linear["issues"]
    assert quadratic["is_correct"] is True, quadratic["issues"]


def test_inequalities_graph_matches_its_own_visual_explanation():
    # a=1,b=-4,c=-5 -> roots -1,5, matching the visual_explanation's example.
    graph = INEQUALITIES.graph
    assert graph is not None
    result = verify_quadratic_graph_spec(graph.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_inequalities_applicable_curricula_are_valid():
    applicable = INEQUALITIES.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert INEQUALITIES.curriculum in applicable


def test_inequalities_has_no_unwrapped_latex():
    result = check_latex_wrapping(INEQUALITIES.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_inequalities_all_required_sections_are_non_empty():
    content = INEQUALITIES
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_algebraic_fractions_content_matches_schema_and_is_verified():
    assert isinstance(ALGEBRAIC_FRACTIONS, NoteContent)
    assert ALGEBRAIC_FRACTIONS.verified is True


def test_algebraic_fractions_worked_example_is_mathematically_correct():
    result = verify_algebraic_equivalence("(5*x-3)/((x-3)*(x+1))", "3/(x-3)+2/(x+1)")
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_fractions_quick_practice_is_mathematically_correct():
    result = verify_algebraic_equivalence("(7*x+8)/((x+2)*(x-1))", "2/(x+2)+5/(x-1)")
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_fractions_challenge_is_mathematically_correct():
    result = verify_algebraic_equivalence(
        "(3*x**2+4*x+7)/((x+1)*(x**2+2))", "2/(x+1)+(x+3)/(x**2+2)"
    )
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_fractions_applicable_curricula_are_valid():
    applicable = ALGEBRAIC_FRACTIONS.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert ALGEBRAIC_FRACTIONS.curriculum in applicable


def test_algebraic_fractions_has_no_unwrapped_latex():
    result = check_latex_wrapping(ALGEBRAIC_FRACTIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_fractions_all_required_sections_are_non_empty():
    content = ALGEBRAIC_FRACTIONS
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_polynomial_division_content_matches_schema_and_is_verified():
    assert isinstance(POLYNOMIAL_DIVISION, NoteContent)
    assert POLYNOMIAL_DIVISION.verified is True


def test_polynomial_division_worked_example_is_mathematically_correct():
    # quotient*divisor+remainder must reconstruct the original dividend
    result = verify_algebraic_equivalence(
        "(2*x**2+x-1)*(x-3)+3", "2*x**3-5*x**2-4*x+6"
    )
    assert result["is_correct"] is True, result["issues"]


def test_polynomial_division_quick_practice_is_mathematically_correct():
    equivalence = simplify_and_compare("3*2**3-7*2**2+2*2-5", "-5")
    assert equivalence["equivalent"] is True


def test_polynomial_division_challenge_is_mathematically_correct():
    # f(-2)=0 confirms k=-2, and the factorisation reconstructs f(x) exactly.
    result = verify_algebraic_equivalence(
        "x**3-2*x**2-5*x+6", "(x+2)*(x-1)*(x-3)"
    )
    assert result["is_correct"] is True, result["issues"]


def test_polynomial_division_applicable_curricula_are_valid():
    applicable = POLYNOMIAL_DIVISION.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert POLYNOMIAL_DIVISION.curriculum in applicable


def test_polynomial_division_has_no_unwrapped_latex():
    result = check_latex_wrapping(POLYNOMIAL_DIVISION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_polynomial_division_all_required_sections_are_non_empty():
    content = POLYNOMIAL_DIVISION
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_modulus_content_matches_schema_and_is_verified():
    assert isinstance(MODULUS_FUNCTION, NoteContent)
    assert MODULUS_FUNCTION.verified is True


def test_modulus_worked_example_solutions_satisfy_the_original_equation():
    # Both roots of the squared equation must be checked against the
    # ORIGINAL |2x-3|=x+1, since squaring can introduce extraneous ones.
    from app.tools.sympy_tools import evaluate_at

    for x_val in (2 / 3, 4):
        left = evaluate_at("Abs(2*x-3)", {"x": x_val})["value"]
        right = evaluate_at("x+1", {"x": x_val})["value"]
        assert abs(left - right) < 1e-9, (x_val, left, right)


def test_modulus_quick_practice_is_mathematically_correct():
    from app.tools.sympy_tools import evaluate_at

    for x_val in (2, -4 / 3):
        value = evaluate_at("Abs(3*x-1)", {"x": x_val})["value"]
        assert abs(value - 5) < 1e-9


def test_modulus_challenge_region_is_correct():
    # |x-2| > 2x+1  <=>  x < 1/3
    result = verify_inequality_solution(
        "Abs(x-2)-(2*x+1)", "x", ">", points_inside=[-5, 0], points_outside=[1, 5]
    )
    assert result["is_correct"] is True, result["issues"]


def test_modulus_has_no_graph():
    # A smooth QuadraticGraphSpec can't represent a V-shaped piecewise
    # linear function without misrepresenting the sharp corner.
    assert MODULUS_FUNCTION.graph is None


def test_modulus_applicable_curricula_are_valid():
    applicable = MODULUS_FUNCTION.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert MODULUS_FUNCTION.curriculum in applicable


def test_modulus_has_no_unwrapped_latex():
    result = check_latex_wrapping(MODULUS_FUNCTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_modulus_all_required_sections_are_non_empty():
    content = MODULUS_FUNCTION
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_binomial_expansion_content_matches_schema_and_is_verified():
    assert isinstance(BINOMIAL_EXPANSION, NoteContent)
    assert BINOMIAL_EXPANSION.verified is True


def test_binomial_expansion_worked_example_series_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    series = sp.series((4 - 2 * x) ** sp.Rational(-1, 2), x, 0, 4).removeO()
    expected = sp.Rational(1, 2) + x / 8 + sp.Rational(3, 64) * x**2 + sp.Rational(5, 256) * x**3
    assert sp.simplify(series - expected) == 0


def test_binomial_expansion_quick_practice_series_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    series = sp.series((1 - 3 * x) ** sp.Rational(-1, 3), x, 0, 3).removeO()
    expected = 1 + x + 2 * x**2
    assert sp.simplify(series - expected) == 0


def test_binomial_expansion_challenge_coefficient_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    series = sp.series((3 + x) / (1 - 2 * x) ** 2, x, 0, 4).removeO()
    assert series.coeff(x, 3) == 108


def test_binomial_expansion_applicable_curricula_are_valid():
    applicable = BINOMIAL_EXPANSION.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert BINOMIAL_EXPANSION.curriculum in applicable


def test_binomial_expansion_has_no_unwrapped_latex():
    result = check_latex_wrapping(BINOMIAL_EXPANSION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_binomial_expansion_all_required_sections_are_non_empty():
    content = BINOMIAL_EXPANSION
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_arithmetic_sequences_content_matches_schema_and_is_verified():
    assert isinstance(ARITHMETIC_SEQUENCES, NoteContent)
    assert ARITHMETIC_SEQUENCES.verified is True


def test_arithmetic_sequences_worked_example_is_correct():
    result = verify_arithmetic_sequence(a=5, d=6, n=50, claimed_nth_term=299, claimed_sum=7600)
    assert result["is_correct"] is True, result["issues"]


def test_arithmetic_sequences_quick_practice_is_correct():
    result = verify_arithmetic_sequence(a=4, d=5, n=20, claimed_nth_term=99)
    assert result["is_correct"] is True, result["issues"]


def test_arithmetic_sequences_challenge_is_correct():
    # a+2d=13, a+7d=33 -> a=5, d=4 -> S_40 should be 3320
    result = verify_arithmetic_sequence(a=5, d=4, n=40, claimed_nth_term=5 + 39 * 4, claimed_sum=3320)
    assert result["is_correct"] is True, result["issues"]


def test_arithmetic_sequences_applicable_curricula_are_valid():
    applicable = ARITHMETIC_SEQUENCES.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert ARITHMETIC_SEQUENCES.curriculum in applicable


def test_arithmetic_sequences_has_no_unwrapped_latex():
    result = check_latex_wrapping(ARITHMETIC_SEQUENCES.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_arithmetic_sequences_all_required_sections_are_non_empty():
    content = ARITHMETIC_SEQUENCES
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_geometric_sequences_content_matches_schema_and_is_verified():
    assert isinstance(GEOMETRIC_SEQUENCES, NoteContent)
    assert GEOMETRIC_SEQUENCES.verified is True


def test_geometric_sequences_worked_example_is_correct():
    result = verify_geometric_sequence(a=3, r=2, n=8, claimed_nth_term=384, claimed_sum=765)
    assert result["is_correct"] is True, result["issues"]


def test_geometric_sequences_quick_practice_is_correct():
    result = verify_geometric_sequence(a=5, r=3, n=6, claimed_nth_term=1215)
    assert result["is_correct"] is True, result["issues"]


def test_geometric_sequences_challenge_is_correct():
    # u2=12, u5=96 -> r^3=8 -> r=2, u1=6
    result = verify_geometric_sequence(a=6, r=2, n=2, claimed_nth_term=12)
    assert result["is_correct"] is True, result["issues"]


def test_geometric_sequences_applicable_curricula_are_valid():
    applicable = GEOMETRIC_SEQUENCES.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert GEOMETRIC_SEQUENCES.curriculum in applicable


def test_geometric_sequences_has_no_unwrapped_latex():
    result = check_latex_wrapping(GEOMETRIC_SEQUENCES.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_geometric_sequences_all_required_sections_are_non_empty():
    content = GEOMETRIC_SEQUENCES
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_quadratic_formula_content_matches_schema_and_is_verified():
    assert isinstance(QUADRATIC_FORMULA_AND_DISCRIMINANT, NoteContent)
    assert QUADRATIC_FORMULA_AND_DISCRIMINANT.verified is True


def test_quadratic_formula_worked_example_roots_satisfy_the_equation():
    # 2x^2-7x+3=0 via the formula gives x=3 or x=0.5
    for x_val in (3, 0.5):
        check = numeric_substitution_check("2*x**2-7*x+3", {"x": x_val}, 0)
        assert check["matches_expected"] is True, check


def test_quadratic_formula_worked_example_discriminant_is_correct():
    a, b, c = 2, -7, 3
    discriminant = b**2 - 4 * a * c
    assert discriminant == 25


def test_quadratic_formula_graph_matches_its_own_worked_example():
    graph = QUADRATIC_FORMULA_AND_DISCRIMINANT.graph
    assert graph is not None
    result = verify_quadratic_graph_spec(graph.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_quadratic_formula_quick_practice_roots_satisfy_the_equation():
    for x_val in (1 / 3, -2):
        check = numeric_substitution_check("3*x**2+5*x-2", {"x": x_val}, 0)
        assert check["matches_expected"] is True, check


def test_quadratic_formula_challenge_k_values_give_equal_roots():
    # x^2+kx+9=0 has a repeated root exactly when the discriminant k^2-36 is 0
    for k in (6, -6):
        discriminant = k**2 - 4 * 1 * 9
        assert discriminant == 0
        repeated_root = -k / 2
        check = numeric_substitution_check("x**2+k*x+9", {"x": repeated_root, "k": k}, 0)
        assert check["matches_expected"] is True, check


def test_quadratic_formula_applicable_curricula_are_valid():
    applicable = QUADRATIC_FORMULA_AND_DISCRIMINANT.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert QUADRATIC_FORMULA_AND_DISCRIMINANT.curriculum in applicable


def test_quadratic_formula_has_no_unwrapped_latex():
    result = check_latex_wrapping(QUADRATIC_FORMULA_AND_DISCRIMINANT.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_quadratic_formula_all_required_sections_are_non_empty():
    content = QUADRATIC_FORMULA_AND_DISCRIMINANT
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def test_sketching_quadratics_content_matches_schema_and_is_verified():
    assert isinstance(SKETCHING_QUADRATIC_GRAPHS, NoteContent)
    assert SKETCHING_QUADRATIC_GRAPHS.verified is True


def test_sketching_quadratics_worked_example_key_features_are_correct():
    # y=x^2-2x-3: roots -1,3; y-intercept (0,-3); vertex (1,-4)
    for x_val, expected in ((-1, 0), (3, 0), (0, -3), (1, -4)):
        check = numeric_substitution_check("x**2-2*x-3", {"x": x_val}, expected)
        assert check["matches_expected"] is True, check


def test_sketching_quadratics_graph_matches_its_own_worked_example():
    graph = SKETCHING_QUADRATIC_GRAPHS.graph
    assert graph is not None
    result = verify_quadratic_graph_spec(graph.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_sketching_quadratics_quick_practice_key_features_are_correct():
    # y=x^2-5x+4: roots 1,4; y-intercept (0,4); vertex (2.5,-2.25)
    for x_val, expected in ((1, 0), (4, 0), (0, 4), (2.5, -2.25)):
        check = numeric_substitution_check("x**2-5*x+4", {"x": x_val}, expected)
        assert check["matches_expected"] is True, check


def test_sketching_quadratics_challenge_key_features_are_correct():
    # y=-2x^2+8x-6 (a<0): roots 1,3; y-intercept (0,-6); vertex (2,2)
    for x_val, expected in ((1, 0), (3, 0), (0, -6), (2, 2)):
        check = numeric_substitution_check("-2*x**2+8*x-6", {"x": x_val}, expected)
        assert check["matches_expected"] is True, check


def test_sketching_quadratics_applicable_curricula_are_valid():
    applicable = SKETCHING_QUADRATIC_GRAPHS.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert SKETCHING_QUADRATIC_GRAPHS.curriculum in applicable


def test_sketching_quadratics_has_no_unwrapped_latex():
    result = check_latex_wrapping(SKETCHING_QUADRATIC_GRAPHS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_sketching_quadratics_all_required_sections_are_non_empty():
    content = SKETCHING_QUADRATIC_GRAPHS
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def _required_sections_are_non_empty(content):
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer


def _applicable_curricula_are_valid(content):
    applicable = content.applicable_curricula
    assert len(applicable) >= 1
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names
    assert content.curriculum in applicable


def test_standard_form_content_matches_schema_and_is_verified():
    assert isinstance(STANDARD_FORM, NoteContent)
    assert STANDARD_FORM.verified is True


def test_standard_form_worked_example_is_correct():
    assert 4.5 * 10**4 == 45000


def test_standard_form_extra_worked_examples_are_correct():
    assert len(STANDARD_FORM.extra_worked_examples) == 5
    assert abs(7.2e-4 - 0.00072) < 1e-12
    assert abs((3.2e5) * (4e-2) - 1.28e4) < 1e-6
    assert abs((6e8) / (1.5e3) - 4e5) < 1e-6
    assert abs((4.2e5) + (3.6e4) - 4.56e5) < 1e-6
    assert abs((1.5e11) / (3e8) - 5e2) < 1e-6


def test_standard_form_quick_practice_is_correct():
    assert abs((2.5e-3) * (6e4) - 1.5e2) < 1e-6


def test_standard_form_challenge_is_correct():
    assert abs((8e-3) - (5e-4) - 7.5e-3) < 1e-12


def test_standard_form_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(STANDARD_FORM)


def test_standard_form_has_no_unwrapped_latex():
    result = check_latex_wrapping(STANDARD_FORM.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_standard_form_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(STANDARD_FORM)


def test_rearranging_formulae_content_matches_schema_and_is_verified():
    assert isinstance(REARRANGING_FORMULAE, NoteContent)
    assert REARRANGING_FORMULAE.verified is True


def test_rearranging_formulae_worked_example_is_correct():
    # x=(5y-2)/3 substituted back into 3x+2 must reconstruct 5y exactly
    result = verify_algebraic_equivalence("3*((5*y-2)/3)+2", "5*y")
    assert result["is_correct"] is True, result["issues"]


def test_rearranging_formulae_quick_practice_is_correct():
    import math

    a_val = 50.0
    r_val = math.sqrt(a_val / math.pi)
    assert abs(math.pi * r_val**2 - a_val) < 1e-9


def test_rearranging_formulae_challenge_is_correct():
    a_val, b_val = 5, 8
    x_val = 10 / (b_val - a_val)
    assert abs((a_val * x_val + 3) - (b_val * x_val - 7)) < 1e-9


def test_rearranging_formulae_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(REARRANGING_FORMULAE)


def test_rearranging_formulae_has_no_unwrapped_latex():
    result = check_latex_wrapping(REARRANGING_FORMULAE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_rearranging_formulae_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(REARRANGING_FORMULAE)


def test_direct_and_inverse_proportion_content_matches_schema_and_is_verified():
    assert isinstance(DIRECT_AND_INVERSE_PROPORTION, NoteContent)
    assert DIRECT_AND_INVERSE_PROPORTION.verified is True


def test_direct_and_inverse_proportion_worked_example_is_correct():
    k = 45 / 3**2
    assert abs(k - 5) < 1e-9
    assert abs(k * 5**2 - 125) < 1e-9


def test_direct_and_inverse_proportion_quick_practice_is_correct():
    k = 4 * 15
    assert abs(k - 60) < 1e-9
    assert abs(k / 10 - 6) < 1e-9


def test_direct_and_inverse_proportion_challenge_is_correct():
    k = 9 * 2**2
    assert abs(k - 36) < 1e-9
    q = (k / 1) ** 0.5
    assert abs(q - 6) < 1e-9


def test_direct_and_inverse_proportion_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(DIRECT_AND_INVERSE_PROPORTION)


def test_direct_and_inverse_proportion_has_no_unwrapped_latex():
    result = check_latex_wrapping(DIRECT_AND_INVERSE_PROPORTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_direct_and_inverse_proportion_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(DIRECT_AND_INVERSE_PROPORTION)


def test_algebraic_proof_content_matches_schema_and_is_verified():
    assert isinstance(ALGEBRAIC_PROOF, NoteContent)
    assert ALGEBRAIC_PROOF.verified is True


def test_algebraic_proof_worked_example_identity_is_correct():
    result = verify_algebraic_equivalence("(2*n+1)+(2*n+3)", "4*(n+1)")
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_proof_quick_practice_identity_is_correct():
    result = verify_algebraic_equivalence("n+(n+1)+(n+2)", "3*(n+1)")
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_proof_challenge_identity_is_correct():
    result = verify_algebraic_equivalence("(n+1)**2-(n-1)**2", "4*n")
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_proof_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(ALGEBRAIC_PROOF)


def test_algebraic_proof_has_no_unwrapped_latex():
    result = check_latex_wrapping(ALGEBRAIC_PROOF.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_algebraic_proof_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(ALGEBRAIC_PROOF)


def test_prime_factorisation_hcf_lcm_content_matches_schema_and_is_verified():
    assert isinstance(PRIME_FACTORISATION_HCF_LCM, NoteContent)
    assert PRIME_FACTORISATION_HCF_LCM.verified is True


def _hcf_lcm(a: int, b: int) -> tuple[int, int]:
    import math

    hcf = math.gcd(a, b)
    lcm = a * b // hcf
    return hcf, lcm


def test_prime_factorisation_hcf_lcm_worked_example_is_correct():
    hcf, lcm = _hcf_lcm(36, 60)
    assert (hcf, lcm) == (12, 180)
    assert hcf * lcm == 36 * 60


def test_prime_factorisation_hcf_lcm_quick_practice_is_correct():
    hcf, lcm = _hcf_lcm(24, 90)
    assert (hcf, lcm) == (6, 360)
    assert hcf * lcm == 24 * 90


def test_prime_factorisation_hcf_lcm_challenge_is_correct():
    # HCF=8, LCM=240, one number is 48 -> other = HCF*LCM/48
    other = 8 * 240 // 48
    assert other == 40
    hcf, lcm = _hcf_lcm(48, other)
    assert (hcf, lcm) == (8, 240)


def test_prime_factorisation_hcf_lcm_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(PRIME_FACTORISATION_HCF_LCM)


def test_prime_factorisation_hcf_lcm_has_no_unwrapped_latex():
    result = check_latex_wrapping(PRIME_FACTORISATION_HCF_LCM.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_prime_factorisation_hcf_lcm_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(PRIME_FACTORISATION_HCF_LCM)


def test_iterative_methods_content_matches_schema_and_is_verified():
    assert isinstance(ITERATIVE_METHODS, NoteContent)
    assert ITERATIVE_METHODS.verified is True


def _iterate(g, x0: float, n: int) -> float:
    x = x0
    for _ in range(n):
        x = g(x)
    return x


def test_iterative_methods_worked_example_sign_change_and_convergence():
    f = lambda x: x**3 - x - 1
    assert f(1) < 0 < f(2)
    g = lambda x: (x + 1) ** (1 / 3)
    x3 = _iterate(g, 1.5, 3)
    assert round(x3, 3) == 1.326


def test_iterative_methods_quick_practice_sign_change_and_convergence():
    f = lambda x: x**3 - 3 * x - 4
    assert f(2) < 0 < f(3)
    g = lambda x: (3 * x + 4) ** (1 / 3)
    x2 = _iterate(g, 2.0, 2)
    assert round(x2, 3) == 2.187


def test_iterative_methods_challenge_sign_change_and_convergence():
    f = lambda x: x**3 - 2 * x - 5
    assert f(2) < 0 < f(3)
    g = lambda x: (2 * x + 5) ** (1 / 3)
    x3 = _iterate(g, 2.0, 3)
    assert round(x3, 3) == 2.094


def test_iterative_methods_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(ITERATIVE_METHODS)


def test_iterative_methods_has_no_unwrapped_latex():
    result = check_latex_wrapping(ITERATIVE_METHODS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_iterative_methods_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(ITERATIVE_METHODS)


def test_composite_and_inverse_functions_content_matches_schema_and_is_verified():
    assert isinstance(COMPOSITE_AND_INVERSE_FUNCTIONS, NoteContent)
    assert COMPOSITE_AND_INVERSE_FUNCTIONS.verified is True


def test_composite_and_inverse_functions_worked_example_is_correct():
    fg = verify_algebraic_equivalence("2*(x**2-1)+3", "2*x**2+1")
    assert fg["is_correct"] is True, fg["issues"]
    gf = verify_algebraic_equivalence("(2*x+3)**2-1", "4*x**2+12*x+8")
    assert gf["is_correct"] is True, gf["issues"]


def test_composite_and_inverse_functions_quick_practice_inverse_is_correct():
    # f(f^-1(x)) must simplify to exactly x
    result = verify_algebraic_equivalence("(3*((2*x+1)/3)-1)/2", "x")
    assert result["is_correct"] is True, result["issues"]


def test_composite_and_inverse_functions_challenge_is_correct():
    g_at_3 = numeric_substitution_check("2*x-1", {"x": 3}, 5)
    assert g_at_3["matches_expected"] is True, g_at_3
    f_at_5 = numeric_substitution_check("y**2+4", {"y": 5}, 29)
    assert f_at_5["matches_expected"] is True, f_at_5
    g_at_neg2 = numeric_substitution_check("2*x-1", {"x": -2}, -5)
    assert g_at_neg2["matches_expected"] is True, g_at_neg2
    assert -5 < 0  # outside f's stated domain x>=0, so x=-2 is correctly rejected


def test_composite_and_inverse_functions_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(COMPOSITE_AND_INVERSE_FUNCTIONS)


def test_composite_and_inverse_functions_has_no_unwrapped_latex():
    result = check_latex_wrapping(COMPOSITE_AND_INVERSE_FUNCTIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_composite_and_inverse_functions_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(COMPOSITE_AND_INVERSE_FUNCTIONS)


def test_right_angled_trig_content_matches_schema_and_is_verified():
    assert isinstance(RIGHT_ANGLED_TRIGONOMETRY, NoteContent)
    assert RIGHT_ANGLED_TRIGONOMETRY.verified is True


def test_right_angled_trig_worked_example_is_correct():
    import math

    opp = 12 * math.sin(math.radians(35))
    assert round(opp, 1) == 6.9


def test_right_angled_trig_quick_practice_is_correct():
    import math

    hyp = 8 / math.cos(math.radians(50))
    assert round(hyp, 1) == 12.4


def test_right_angled_trig_challenge_is_correct():
    import math

    theta = math.degrees(math.asin(5.2 / 6))
    assert round(theta, 1) == 60.1


def test_right_angled_trig_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(RIGHT_ANGLED_TRIGONOMETRY)


def test_right_angled_trig_has_no_unwrapped_latex():
    result = check_latex_wrapping(RIGHT_ANGLED_TRIGONOMETRY.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_right_angled_trig_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(RIGHT_ANGLED_TRIGONOMETRY)


def test_straight_line_content_matches_schema_and_is_verified():
    assert isinstance(EQUATION_OF_A_STRAIGHT_LINE, NoteContent)
    assert EQUATION_OF_A_STRAIGHT_LINE.verified is True


def test_straight_line_worked_example_is_correct():
    gradient = (10 - 2) / (5 - 1)
    assert gradient == 2
    for x_val, y_val in ((1, 2), (5, 10)):
        assert 2 * x_val == y_val


def test_straight_line_quick_practice_is_correct():
    perp_gradient = -1 / 3
    assert 3 * perp_gradient == -1
    x_val, y_val = 6, 2
    assert abs(perp_gradient * x_val + 4 - y_val) < 1e-9


def test_straight_line_challenge_is_correct():
    a, b = (2, -1), (8, 7)
    midpoint = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    assert midpoint == (5, 3)
    gradient_ab = (b[1] - a[1]) / (b[0] - a[0])
    perp_gradient = -1 / gradient_ab
    assert abs(gradient_ab * perp_gradient - (-1)) < 1e-9
    assert 3 * midpoint[0] + 4 * midpoint[1] == 27


def test_straight_line_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(EQUATION_OF_A_STRAIGHT_LINE)


def test_straight_line_has_no_unwrapped_latex():
    result = check_latex_wrapping(EQUATION_OF_A_STRAIGHT_LINE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_straight_line_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(EQUATION_OF_A_STRAIGHT_LINE)


def test_laws_of_logarithms_content_matches_schema_and_is_verified():
    assert isinstance(LAWS_OF_LOGARITHMS, NoteContent)
    assert LAWS_OF_LOGARITHMS.verified is True


def test_laws_of_logarithms_worked_example_is_correct():
    import math

    x = math.log(30) / math.log(5)
    assert abs(5**x - 30) < 1e-6


def test_laws_of_logarithms_quick_practice_is_correct():
    import math

    x = math.log(50) / math.log(2)
    assert abs(2**x - 50) < 1e-6


def test_laws_of_logarithms_challenge_is_correct():
    import math

    x = (math.log(40) / math.log(3) + 1) / 2
    assert abs(3 ** (2 * x - 1) - 40) < 1e-6


def test_laws_of_logarithms_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(LAWS_OF_LOGARITHMS)


def test_laws_of_logarithms_has_no_unwrapped_latex():
    result = check_latex_wrapping(LAWS_OF_LOGARITHMS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_laws_of_logarithms_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(LAWS_OF_LOGARITHMS)


def test_vector_basics_content_matches_schema_and_is_verified():
    assert isinstance(VECTOR_BASICS, NoteContent)
    assert VECTOR_BASICS.verified is True


def test_vector_basics_worked_example_is_correct():
    import math

    ab = (7 - 2, -5 - 3)
    assert ab == (5, -8)
    mag = math.sqrt(ab[0] ** 2 + ab[1] ** 2)
    assert round(mag, 3) == 9.434


def test_vector_basics_quick_practice_is_correct():
    import math

    mag = math.sqrt(3**2 + 4**2)
    assert mag == 5
    unit = (3 / mag, 4 / mag)
    assert abs(math.sqrt(unit[0] ** 2 + unit[1] ** 2) - 1) < 1e-9


def test_vector_basics_challenge_is_correct():
    oa, oc = (4, 1), (2, 5)
    ob = (oa[0] + oc[0], oa[1] + oc[1])
    assert ob == (6, 6)


def test_vector_basics_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(VECTOR_BASICS)


def test_vector_basics_has_no_unwrapped_latex():
    result = check_latex_wrapping(VECTOR_BASICS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_vector_basics_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(VECTOR_BASICS)


def test_differentiation_power_rule_content_matches_schema_and_is_verified():
    assert isinstance(DIFFERENTIATION_POWER_RULE, NoteContent)
    assert DIFFERENTIATION_POWER_RULE.verified is True


def test_differentiation_power_rule_worked_example_is_correct():
    result = check_derivative("3*x**4-5*x**2+7*x-2", "x", "12*x**3-10*x+7")
    assert result["correct"] is True, result
    gradient = 12 * 1**3 - 10 * 1 + 7
    assert gradient == 9


def test_differentiation_power_rule_quick_practice_is_correct():
    result = check_derivative("x**5-4*x**3+6", "x", "5*x**4-12*x**2")
    assert result["correct"] is True, result
    gradient = 5 * (-1) ** 4 - 12 * (-1) ** 2
    assert gradient == -7


def test_differentiation_power_rule_challenge_is_correct():
    result = check_derivative("x**3-6*x**2+9*x", "x", "3*x**2-12*x+9")
    assert result["correct"] is True, result
    for x_val in (1, 3):
        assert 3 * x_val**2 - 12 * x_val + 9 == 0


def test_differentiation_power_rule_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(DIFFERENTIATION_POWER_RULE)


def test_differentiation_power_rule_has_no_unwrapped_latex():
    result = check_latex_wrapping(DIFFERENTIATION_POWER_RULE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_differentiation_power_rule_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(DIFFERENTIATION_POWER_RULE)


def test_basic_probability_rules_content_matches_schema_and_is_verified():
    assert isinstance(BASIC_PROBABILITY_RULES, NoteContent)
    assert BASIC_PROBABILITY_RULES.verified is True


def test_basic_probability_rules_worked_example_is_correct():
    p_red, p_blue = 5 / 10, 3 / 10
    assert abs((p_red + p_blue) - 0.8) < 1e-9


def test_basic_probability_rules_quick_practice_is_correct():
    p = (1 / 6) * (1 / 6)
    assert abs(p - 1 / 36) < 1e-9


def test_basic_probability_rules_challenge_is_correct():
    p = 18 / 30 + 12 / 30 - 7 / 30
    assert abs(p - 23 / 30) < 1e-9


def test_basic_probability_rules_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(BASIC_PROBABILITY_RULES)


def test_basic_probability_rules_has_no_unwrapped_latex():
    result = check_latex_wrapping(BASIC_PROBABILITY_RULES.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_basic_probability_rules_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(BASIC_PROBABILITY_RULES)


def test_integration_power_rule_content_matches_schema_and_is_verified():
    assert isinstance(INTEGRATION_POWER_RULE, NoteContent)
    assert INTEGRATION_POWER_RULE.verified is True


def test_integration_power_rule_worked_example_is_correct():
    result = check_integral("6*x**2-4*x+5", "x", "2*x**3-2*x**2+5*x")
    assert result["correct"] is True, result


def test_integration_power_rule_quick_practice_is_correct():
    result = check_integral("3*x**4-2*x+1", "x", "3*x**5/5-x**2+x")
    assert result["correct"] is True, result


def test_integration_power_rule_challenge_is_correct():
    result = check_integral("4*x**3-6*x**2+2", "x", "x**4-2*x**3+2*x")
    assert result["correct"] is True, result
    y_at_1 = 1**4 - 2 * 1**3 + 2 * 1 + 2
    assert y_at_1 == 3


def test_integration_power_rule_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(INTEGRATION_POWER_RULE)


def test_integration_power_rule_has_no_unwrapped_latex():
    result = check_latex_wrapping(INTEGRATION_POWER_RULE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_integration_power_rule_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(INTEGRATION_POWER_RULE)


def test_complex_numbers_content_matches_schema_and_is_verified():
    assert isinstance(INTRODUCTION_TO_COMPLEX_NUMBERS, NoteContent)
    assert INTRODUCTION_TO_COMPLEX_NUMBERS.verified is True


def test_complex_numbers_worked_example_is_correct():
    import sympy as sp

    result = sp.expand((3 + 2 * sp.I) * (1 - 4 * sp.I))
    assert result == 11 - 10 * sp.I


def test_complex_numbers_quick_practice_is_correct():
    import math

    assert math.sqrt(5**2 + 12**2) == 13


def test_complex_numbers_challenge_is_correct():
    import sympy as sp

    result = sp.simplify((4 + 3 * sp.I) / (1 + sp.I))
    assert result == sp.Rational(7, 2) - sp.I * sp.Rational(1, 2)


def test_complex_numbers_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(INTRODUCTION_TO_COMPLEX_NUMBERS)


def test_complex_numbers_has_no_unwrapped_latex():
    result = check_latex_wrapping(INTRODUCTION_TO_COMPLEX_NUMBERS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_complex_numbers_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(INTRODUCTION_TO_COMPLEX_NUMBERS)


def test_mean_median_mode_spread_content_matches_schema_and_is_verified():
    assert isinstance(MEAN_MEDIAN_MODE_SPREAD, NoteContent)
    assert MEAN_MEDIAN_MODE_SPREAD.verified is True


def test_mean_median_mode_spread_worked_example_is_correct():
    data = [4, 7, 7, 9, 12, 15, 22]
    assert sum(data) / len(data) == 76 / 7
    sorted_data = sorted(data)
    median = sorted_data[len(sorted_data) // 2]
    assert median == 9
    assert max(data) - min(data) == 18


def test_mean_median_mode_spread_quick_practice_is_correct():
    from collections import Counter

    data = [2, 3, 3, 5, 6, 8, 8, 8, 10]
    mode = Counter(data).most_common(1)[0][0]
    assert mode == 8
    lower_half = data[:4]
    upper_half = data[5:]
    q1 = (lower_half[1] + lower_half[2]) / 2
    q3 = (upper_half[1] + upper_half[2]) / 2
    assert q1 == 3
    assert q3 == 8
    assert q3 - q1 == 5


def test_mean_median_mode_spread_challenge_is_correct():
    known = [8, 10, 15, 18]
    fifth = 5 * 12 - sum(known)
    assert fifth == 9


def test_mean_median_mode_spread_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(MEAN_MEDIAN_MODE_SPREAD)


def test_mean_median_mode_spread_has_no_unwrapped_latex():
    result = check_latex_wrapping(MEAN_MEDIAN_MODE_SPREAD.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_mean_median_mode_spread_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(MEAN_MEDIAN_MODE_SPREAD)


def test_matrix_basics_content_matches_schema_and_is_verified():
    assert isinstance(MATRIX_BASICS, NoteContent)
    assert MATRIX_BASICS.verified is True


def test_matrix_basics_worked_example_is_correct():
    import sympy as sp

    a = sp.Matrix([[2, 1], [3, 4]])
    b = sp.Matrix([[1, 0], [2, 5]])
    assert a * b == sp.Matrix([[4, 5], [11, 20]])


def test_matrix_basics_quick_practice_is_correct():
    import sympy as sp

    a = sp.Matrix([[2, 1], [3, 4]])
    assert a.det() == 5


def test_matrix_basics_challenge_is_correct():
    import sympy as sp

    a = sp.Matrix([[2, 1], [3, 4]])
    expected_inv = sp.Matrix([[sp.Rational(4, 5), sp.Rational(-1, 5)], [sp.Rational(-3, 5), sp.Rational(2, 5)]])
    assert a.inv() == expected_inv
    assert a * a.inv() == sp.eye(2)


def test_matrix_basics_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(MATRIX_BASICS)


def test_matrix_basics_has_no_unwrapped_latex():
    result = check_latex_wrapping(MATRIX_BASICS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_matrix_basics_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(MATRIX_BASICS)


def test_suvat_kinematics_content_matches_schema_and_is_verified():
    assert isinstance(SUVAT_KINEMATICS, NoteContent)
    assert SUVAT_KINEMATICS.verified is True


def test_suvat_kinematics_worked_example_is_correct():
    u, a, t = 0, 2, 6
    s = u * t + 0.5 * a * t**2
    assert s == 36


def test_suvat_kinematics_quick_practice_is_correct():
    u, a, t = 15, -9.8, 2
    v = u + a * t
    assert abs(v - (-4.6)) < 1e-9


def test_suvat_kinematics_challenge_is_correct():
    u, v, s = 30, 0, 225
    a = (v**2 - u**2) / (2 * s)
    assert a == -2.0


def test_suvat_kinematics_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SUVAT_KINEMATICS)


def test_suvat_kinematics_has_no_unwrapped_latex():
    result = check_latex_wrapping(SUVAT_KINEMATICS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_suvat_kinematics_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SUVAT_KINEMATICS)


def test_binomial_distribution_content_matches_schema_and_is_verified():
    assert isinstance(BINOMIAL_DISTRIBUTION, NoteContent)
    assert BINOMIAL_DISTRIBUTION.verified is True


def test_binomial_distribution_worked_example_is_correct():
    from sympy import Rational, binomial

    p = Rational(1, 2)
    result = binomial(8, 5) * p**5 * (1 - p) ** 3
    assert result == Rational(7, 32)
    assert abs(float(result) - 0.21875) < 1e-9


def test_binomial_distribution_quick_practice_is_correct():
    from sympy import Rational, binomial

    n, p, r = 10, Rational(3, 10), 4
    result = binomial(n, r) * p**r * (1 - p) ** (n - r)
    assert round(float(result), 4) == 0.2001


def test_binomial_distribution_challenge_is_correct():
    from sympy import Rational

    n, p = 6, Rational(1, 4)
    result = 1 - (1 - p) ** n
    assert round(float(result), 4) == 0.8220


def test_binomial_distribution_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(BINOMIAL_DISTRIBUTION)


def test_binomial_distribution_has_no_unwrapped_latex():
    result = check_latex_wrapping(BINOMIAL_DISTRIBUTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_binomial_distribution_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(BINOMIAL_DISTRIBUTION)


def test_separable_de_content_matches_schema_and_is_verified():
    assert isinstance(SEPARABLE_DIFFERENTIAL_EQUATIONS, NoteContent)
    assert SEPARABLE_DIFFERENTIAL_EQUATIONS.verified is True


def test_separable_de_worked_example_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    y = 3 * sp.exp(x**2)
    assert sp.simplify(sp.diff(y, x) - 2 * x * y) == 0
    assert y.subs(x, 0) == 3


def test_separable_de_quick_practice_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    y = 2 * x
    assert sp.simplify(sp.diff(y, x) - y / x) == 0
    assert y.subs(x, 1) == 2


def test_separable_de_challenge_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    y = sp.sqrt(2 * x**3 + 2)
    assert sp.simplify(sp.diff(y, x) - 3 * x**2 / y) == 0
    assert y.subs(x, 1) == 2


def test_separable_de_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SEPARABLE_DIFFERENTIAL_EQUATIONS)


def test_separable_de_has_no_unwrapped_latex():
    result = check_latex_wrapping(SEPARABLE_DIFFERENTIAL_EQUATIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_separable_de_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SEPARABLE_DIFFERENTIAL_EQUATIONS)


def test_normal_distribution_content_matches_schema_and_is_verified():
    assert isinstance(NORMAL_DISTRIBUTION, NoteContent)
    assert NORMAL_DISTRIBUTION.verified is True


def test_normal_distribution_worked_example_is_correct():
    from scipy import stats

    p = stats.norm.cdf(58, 50, 8)
    assert round(p, 4) == 0.8413


def test_normal_distribution_quick_practice_is_correct():
    from scipy import stats

    p = 1 - stats.norm.cdf(115, 100, 15)
    assert round(p, 4) == 0.1587


def test_normal_distribution_challenge_is_correct():
    from scipy import stats

    k = 60 + stats.norm.ppf(0.9) * 10
    assert round(k, 1) == 72.8


def test_normal_distribution_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(NORMAL_DISTRIBUTION)


def test_normal_distribution_has_no_unwrapped_latex():
    result = check_latex_wrapping(NORMAL_DISTRIBUTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_normal_distribution_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(NORMAL_DISTRIBUTION)


def test_proof_by_induction_content_matches_schema_and_is_verified():
    assert isinstance(PROOF_BY_INDUCTION, NoteContent)
    assert PROOF_BY_INDUCTION.verified is True


def test_proof_by_induction_worked_example_is_correct():
    result = verify_algebraic_equivalence("k*(k+1)/2+(k+1)", "(k+1)*(k+2)/2")
    assert result["is_correct"] is True, result["issues"]


def test_proof_by_induction_quick_practice_is_correct():
    import sympy as sp

    m = sp.symbols("m")
    expr = 7 * (6 * m + 1) - 1
    assert sp.simplify(sp.factor(expr) - 6 * (7 * m + 1)) == 0


def test_proof_by_induction_challenge_is_correct():
    result = verify_algebraic_equivalence(
        "k*(k+1)*(2*k+1)/6+(k+1)**2", "(k+1)*(k+2)*(2*k+3)/6"
    )
    assert result["is_correct"] is True, result["issues"]


def test_proof_by_induction_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(PROOF_BY_INDUCTION)


def test_proof_by_induction_has_no_unwrapped_latex():
    result = check_latex_wrapping(PROOF_BY_INDUCTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_proof_by_induction_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(PROOF_BY_INDUCTION)


def test_hypothesis_testing_content_matches_schema_and_is_verified():
    assert isinstance(HYPOTHESIS_TESTING_MEAN, NoteContent)
    assert HYPOTHESIS_TESTING_MEAN.verified is True


def test_hypothesis_testing_worked_example_is_correct():
    from scipy import stats

    z = (495 - 500) / (12 / 36**0.5)
    assert z == -2.5
    p = stats.norm.cdf(z)
    assert round(p, 4) == 0.0062


def test_hypothesis_testing_quick_practice_is_correct():
    z = (1180 - 1200) / (80 / 64**0.5)
    assert z == -2


def test_hypothesis_testing_challenge_is_correct():
    from scipy import stats

    p = stats.norm.cdf(-2)
    assert round(p, 4) == 0.0228


def test_hypothesis_testing_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(HYPOTHESIS_TESTING_MEAN)


def test_hypothesis_testing_has_no_unwrapped_latex():
    result = check_latex_wrapping(HYPOTHESIS_TESTING_MEAN.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_hypothesis_testing_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(HYPOTHESIS_TESTING_MEAN)


def test_least_squares_regression_content_matches_schema_and_is_verified():
    assert isinstance(LEAST_SQUARES_REGRESSION, NoteContent)
    assert LEAST_SQUARES_REGRESSION.verified is True


def _regression_line(xs, ys):
    n = len(xs)
    sum_x, sum_y = sum(xs), sum(ys)
    sum_xy = sum(x * y for x, y in zip(xs, ys))
    sum_x2 = sum(x**2 for x in xs)
    sxy = sum_xy - sum_x * sum_y / n
    sxx = sum_x2 - sum_x**2 / n
    b = sxy / sxx
    a = sum_y / n - b * sum_x / n
    return a, b


def test_least_squares_regression_worked_example_is_correct():
    xs = [1, 2, 3, 4, 5]
    ys = [3, 5, 4, 6, 8]
    a, b = _regression_line(xs, ys)
    assert abs(b - 1.1) < 1e-9
    assert abs(a - 1.9) < 1e-9
    mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
    assert abs((a + b * mean_x) - mean_y) < 1e-9


def test_least_squares_regression_quick_practice_is_correct():
    a, b = 1.9, 1.1
    assert abs((a + b * 6) - 8.5) < 1e-9


def test_least_squares_regression_challenge_is_correct():
    xs = [2, 4, 6, 8, 10]
    ys = [1, 3, 5, 6, 9]
    a, b = _regression_line(xs, ys)
    assert abs(b - 0.95) < 1e-9
    assert abs(a - (-0.9)) < 1e-9


def test_least_squares_regression_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(LEAST_SQUARES_REGRESSION)


def test_least_squares_regression_has_no_unwrapped_latex():
    result = check_latex_wrapping(LEAST_SQUARES_REGRESSION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_least_squares_regression_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(LEAST_SQUARES_REGRESSION)


def test_roots_of_polynomials_content_matches_schema_and_is_verified():
    assert isinstance(ROOTS_OF_POLYNOMIALS, NoteContent)
    assert ROOTS_OF_POLYNOMIALS.verified is True


def test_roots_of_polynomials_worked_example_is_correct():
    # 2x^2-7x+3=0 factors to (x-3)(2x-1), roots 3 and 0.5
    alpha, beta = 3, 0.5
    assert alpha + beta == 3.5
    assert alpha * beta == 1.5
    assert alpha**2 + beta**2 == 9.25
    assert (alpha + beta) ** 2 - 2 * alpha * beta == 9.25


def test_roots_of_polynomials_quick_practice_is_correct():
    # x^2-5x+6=0 factors to (x-2)(x-3), roots 2 and 3
    alpha, beta = 2, 3
    assert alpha**3 + beta**3 == 35
    assert (alpha + beta) ** 3 - 3 * alpha * beta * (alpha + beta) == 35


def test_roots_of_polynomials_challenge_is_correct():
    # x^3-6x^2+11x-6=0 factors to (x-1)(x-2)(x-3), roots 1,2,3
    alpha, beta, gamma = 1, 2, 3
    assert alpha**2 + beta**2 + gamma**2 == 14
    sum_roots = alpha + beta + gamma
    sum_pairs = alpha * beta + beta * gamma + gamma * alpha
    assert sum_roots**2 - 2 * sum_pairs == 14


def test_roots_of_polynomials_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(ROOTS_OF_POLYNOMIALS)


def test_roots_of_polynomials_has_no_unwrapped_latex():
    result = check_latex_wrapping(ROOTS_OF_POLYNOMIALS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_roots_of_polynomials_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(ROOTS_OF_POLYNOMIALS)


def test_sine_cosine_rule_content_matches_schema_and_is_verified():
    assert isinstance(SINE_COSINE_RULE, NoteContent)
    assert SINE_COSINE_RULE.verified is True


def test_sine_cosine_rule_worked_example_is_correct():
    import math

    a, b, C = 7, 9, math.radians(40)
    c = math.sqrt(a**2 + b**2 - 2 * a * b * math.cos(C))
    assert round(c, 1) == 5.8


def test_sine_cosine_rule_quick_practice_is_correct():
    import math

    a, b, c = 8, 10, 6
    cos_a = (b**2 + c**2 - a**2) / (2 * b * c)
    angle_a = math.degrees(math.acos(cos_a))
    assert round(angle_a, 1) == 53.1


def test_sine_cosine_rule_challenge_is_correct():
    import math

    a, b, C = 11, 14, math.radians(63)
    area = 0.5 * a * b * math.sin(C)
    assert round(area, 1) == 68.6


def test_sine_cosine_rule_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SINE_COSINE_RULE)


def test_sine_cosine_rule_has_no_unwrapped_latex():
    result = check_latex_wrapping(SINE_COSINE_RULE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_sine_cosine_rule_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SINE_COSINE_RULE)


def test_circle_theorems_content_matches_schema_and_is_verified():
    assert isinstance(CIRCLE_THEOREMS, NoteContent)
    assert CIRCLE_THEOREMS.verified is True


def test_circle_theorems_worked_example_is_correct():
    centre_angle = 130
    assert centre_angle / 2 == 65


def test_circle_theorems_quick_practice_is_correct():
    angle_a = 85
    assert 180 - angle_a == 95


def test_circle_theorems_challenge_is_correct():
    # (3x+10)+(2x+30)=180
    x = (180 - 40) / 5
    assert x == 28
    angle_a = 3 * x + 10
    assert angle_a == 94


def test_circle_theorems_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(CIRCLE_THEOREMS)


def test_circle_theorems_has_no_unwrapped_latex():
    result = check_latex_wrapping(CIRCLE_THEOREMS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_circle_theorems_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(CIRCLE_THEOREMS)


def test_surface_area_and_volume_content_matches_schema_and_is_verified():
    assert isinstance(SURFACE_AREA_AND_VOLUME, NoteContent)
    assert SURFACE_AREA_AND_VOLUME.verified is True


def test_surface_area_and_volume_worked_example_is_correct():
    import math

    r, h = 6, 10
    v_cone = (1 / 3) * math.pi * r**2 * h
    assert round(v_cone) == 377


def test_surface_area_and_volume_quick_practice_is_correct():
    import math

    r, h = 4, 9
    sa = 2 * math.pi * r * (r + h)
    assert round(sa) == 327


def test_surface_area_and_volume_challenge_is_correct():
    import math

    big = (1 / 3) * math.pi * 9**2 * 12
    small = (1 / 3) * math.pi * 3**2 * 4
    frustum = big - small
    assert round(frustum) == 980


def test_surface_area_and_volume_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SURFACE_AREA_AND_VOLUME)


def test_surface_area_and_volume_has_no_unwrapped_latex():
    result = check_latex_wrapping(SURFACE_AREA_AND_VOLUME.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_surface_area_and_volume_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SURFACE_AREA_AND_VOLUME)


def test_tree_and_venn_diagrams_content_matches_schema_and_is_verified():
    assert isinstance(TREE_AND_VENN_DIAGRAMS, NoteContent)
    assert TREE_AND_VENN_DIAGRAMS.verified is True


def test_tree_and_venn_diagrams_worked_example_is_correct():
    from fractions import Fraction as F

    p_rr = F(5, 8) * F(4, 7)
    assert p_rr == F(5, 14)


def test_tree_and_venn_diagrams_quick_practice_is_correct():
    from fractions import Fraction as F

    p_diff = F(5, 8) * F(3, 7) + F(3, 8) * F(5, 7)
    assert p_diff == F(15, 28)


def test_tree_and_venn_diagrams_challenge_is_correct():
    from fractions import Fraction as F

    at_least_one = 22 + 18 - 8
    neither = 40 - at_least_one
    assert F(neither, 40) == F(1, 5)


def test_tree_and_venn_diagrams_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(TREE_AND_VENN_DIAGRAMS)


def test_tree_and_venn_diagrams_has_no_unwrapped_latex():
    result = check_latex_wrapping(TREE_AND_VENN_DIAGRAMS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_tree_and_venn_diagrams_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(TREE_AND_VENN_DIAGRAMS)


def test_histograms_content_matches_schema_and_is_verified():
    assert isinstance(HISTOGRAMS, NoteContent)
    assert HISTOGRAMS.verified is True


def test_histograms_worked_example_is_correct():
    freqs = [8, 15, 17]
    widths = [20, 10, 30]
    densities = [f / w for f, w in zip(freqs, widths)]
    assert densities[0] == 0.4
    assert densities[1] == 1.5
    assert round(densities[2], 3) == 0.567
    assert sum(freqs) == 40


def test_histograms_quick_practice_is_correct():
    density, width = 3.5, 6
    assert density * width == 21


def test_histograms_challenge_is_correct():
    freq, density = 27, 4.5
    width = freq / density
    assert width == 6
    upper_boundary = 15 + width
    assert upper_boundary == 21


def test_histograms_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(HISTOGRAMS)


def test_histograms_has_no_unwrapped_latex():
    result = check_latex_wrapping(HISTOGRAMS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_histograms_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(HISTOGRAMS)


def test_box_plots_cumulative_frequency_content_matches_schema_and_is_verified():
    assert isinstance(BOX_PLOTS_CUMULATIVE_FREQUENCY, NoteContent)
    assert BOX_PLOTS_CUMULATIVE_FREQUENCY.verified is True


def _cumulative_frequencies(freqs):
    cf = []
    running = 0
    for f in freqs:
        running += f
        cf.append(running)
    return cf


def test_box_plots_cumulative_frequency_worked_example_is_correct():
    freqs = [8, 14, 30, 18, 10]
    cf = _cumulative_frequencies(freqs)
    assert cf == [8, 22, 52, 70, 80]
    n = sum(freqs)
    assert n == 80
    median = 20 + ((n / 2 - 22) / 30) * 10
    assert median == 26.0


def test_box_plots_cumulative_frequency_quick_practice_is_correct():
    q1, q3 = 12, 25
    iqr = q3 - q1
    assert iqr == 13
    fence = q3 + 1.5 * iqr
    assert fence == 44.5
    assert 27 < fence


def test_box_plots_cumulative_frequency_challenge_is_correct():
    freqs = [12, 28, 34, 21, 5]
    cf = _cumulative_frequencies(freqs)
    assert cf == [12, 40, 74, 95, 100]
    n = sum(freqs)
    q3 = 60 + ((3 * n / 4 - 74) / 21) * 20
    assert round(q3, 1) == 61.0


def test_box_plots_cumulative_frequency_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(BOX_PLOTS_CUMULATIVE_FREQUENCY)


def test_box_plots_cumulative_frequency_has_no_unwrapped_latex():
    result = check_latex_wrapping(BOX_PLOTS_CUMULATIVE_FREQUENCY.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_box_plots_cumulative_frequency_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(BOX_PLOTS_CUMULATIVE_FREQUENCY)


def test_compound_and_simple_interest_content_matches_schema_and_is_verified():
    assert isinstance(COMPOUND_AND_SIMPLE_INTEREST, NoteContent)
    assert COMPOUND_AND_SIMPLE_INTEREST.verified is True


def test_compound_and_simple_interest_worked_example_is_correct():
    simple_total = 3000 + 3000 * 5 * 4 / 100
    compound_total = 3000 * 1.05**4
    assert simple_total == 3600
    assert round(compound_total, 2) == 3646.52
    assert round(round(compound_total, 2) - simple_total, 2) == 46.52
    # Year-by-year values quoted in visual_explanation
    assert [round(3000 * 1.05**k, 2) for k in range(1, 5)] == [3150.0, 3307.5, 3472.88, 3646.52]


def test_compound_and_simple_interest_quick_practice_is_correct():
    value = 800 * (1 + 0.03 / 12) ** 24
    assert round(value, 2) == 849.41


def test_compound_and_simple_interest_challenge_is_correct():
    original = 5624.32 / 1.04**3
    assert round(original, 2) == 5000.00


def test_compound_and_simple_interest_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(COMPOUND_AND_SIMPLE_INTEREST)
    assert COMPOUND_AND_SIMPLE_INTEREST.calculator_guidance


def test_compound_and_simple_interest_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(COMPOUND_AND_SIMPLE_INTEREST)


def test_compound_and_simple_interest_has_no_unwrapped_latex():
    result = check_latex_wrapping(COMPOUND_AND_SIMPLE_INTEREST.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_financial_maths_content_matches_schema_and_is_verified():
    assert isinstance(FINANCIAL_MATHS, NoteContent)
    assert FINANCIAL_MATHS.verified is True


def test_financial_maths_worked_example_is_correct():
    rate = 0.06 / 12
    pmt = 15000 * rate / (1 - (1 + rate) ** -60)
    assert round(pmt, 2) == 289.99
    assert round(60 * round(pmt, 2) - 15000, 2) == 2399.40


def test_financial_maths_quick_practice_is_correct():
    value = 5000 * (1 + 0.035 / 4) ** 32
    assert round(value, 2) == 6607.60


def test_financial_maths_challenge_is_correct():
    nominal = 10000 * 1.05**10
    real = nominal / 1.02**10
    assert round(nominal) == 16289
    assert round(real) == 13363
    # The prompt pins the exact (divide-by-inflation) method because IB's
    # approximate I% = r - i method gives a different answer.
    assert round(10000 * 1.03**10, 2) == 13439.16


def test_financial_maths_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(FINANCIAL_MATHS)
    assert FINANCIAL_MATHS.calculator_guidance


def test_financial_maths_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(FINANCIAL_MATHS)


def test_financial_maths_has_no_unwrapped_latex():
    result = check_latex_wrapping(FINANCIAL_MATHS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_money_notes_use_no_dollar_currency_signs():
    # MathRenderer treats every "$" as a maths delimiter, so an escaped "\$"
    # currency sign splits the surrounding text into broken maths.
    for content in (FINANCIAL_MATHS, COMPOUND_AND_SIMPLE_INTEREST):
        assert r"\$" not in content.model_dump_json()


def test_compound_and_simple_interest_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(COMPOUND_AND_SIMPLE_INTEREST)


def test_ratio_and_proportion_content_matches_schema_and_is_verified():
    assert isinstance(RATIO_AND_PROPORTION, NoteContent)
    assert RATIO_AND_PROPORTION.verified is True


def test_ratio_and_proportion_worked_example_is_correct():
    one_part = 360 / 9
    shares = [2 * one_part, 3 * one_part, 4 * one_part]
    assert shares == [80, 120, 160]
    assert sum(shares) == 360


def test_ratio_and_proportion_quick_practice_is_correct():
    scale_factor = 10 / 4
    assert 300 * scale_factor == 750


def test_ratio_and_proportion_challenge_is_correct():
    x = 12 / 2
    assert x == 6
    boys, girls = 3 * x, 5 * x
    assert boys == 18
    assert girls == 30
    assert boys + girls == 48


def test_ratio_and_proportion_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(RATIO_AND_PROPORTION)


def test_ratio_and_proportion_has_no_unwrapped_latex():
    result = check_latex_wrapping(RATIO_AND_PROPORTION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_ratio_and_proportion_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(RATIO_AND_PROPORTION)


def test_graph_transformations_content_matches_schema_and_is_verified():
    assert isinstance(GRAPH_TRANSFORMATIONS, NoteContent)
    assert GRAPH_TRANSFORMATIONS.verified is True


def test_graph_transformations_worked_example_is_correct():
    point = (3, -2)
    shifted = (point[0] + 2, point[1])
    final = (shifted[0], shifted[1] + 5)
    assert final == (5, 3)


def test_graph_transformations_quick_practice_is_correct():
    point = (4, 7)
    transformed = (point[0], 2 * point[1])
    assert transformed == (4, 14)


def test_graph_transformations_challenge_is_correct():
    point = (-1, 6)
    shifted = (point[0] - 3, point[1])
    reflected = (shifted[0], -shifted[1])
    assert reflected == (-4, -6)


def test_graph_transformations_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(GRAPH_TRANSFORMATIONS)


def test_graph_transformations_has_no_unwrapped_latex():
    result = check_latex_wrapping(GRAPH_TRANSFORMATIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_graph_transformations_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(GRAPH_TRANSFORMATIONS)


def test_sinusoidal_functions_content_matches_schema_and_is_verified():
    assert isinstance(SINUSOIDAL_FUNCTIONS, NoteContent)
    assert SINUSOIDAL_FUNCTIONS.verified is True


def test_sinusoidal_functions_worked_example_is_correct():
    a, d, b = 15, 17, 30
    assert d + a == 32
    assert d - a == 2
    assert 360 / b == 12


def test_sinusoidal_functions_quick_practice_is_correct():
    amplitude, axis = 4, 6
    assert axis + amplitude == 10
    assert axis - amplitude == 2


def test_sinusoidal_functions_challenge_is_correct():
    max_v, min_v, period = 24, 8, 40
    a = (max_v - min_v) / 2
    d = (max_v + min_v) / 2
    b = 360 / period
    assert a == 8
    assert d == 16
    assert b == 9


def test_sinusoidal_functions_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SINUSOIDAL_FUNCTIONS)


def test_sinusoidal_functions_has_no_unwrapped_latex():
    result = check_latex_wrapping(SINUSOIDAL_FUNCTIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_sinusoidal_functions_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SINUSOIDAL_FUNCTIONS)


def test_number_sets_content_matches_schema_and_is_verified():
    assert isinstance(NUMBER_SETS_AND_SET_NOTATION, NoteContent)
    assert NUMBER_SETS_AND_SET_NOTATION.verified is True


def test_number_sets_worked_example_is_correct():
    xi = set(range(1, 11))
    a = {2, 4, 6, 8, 10}
    b = {1, 2, 3, 5, 7}
    assert a & b == {2}
    assert a | b == {1, 2, 3, 4, 5, 6, 7, 8, 10}
    assert xi - a == {1, 3, 5, 7, 9}


def test_number_sets_quick_practice_is_correct():
    from fractions import Fraction

    assert Fraction(3, 4) == Fraction(75, 100)
    assert 16**0.5 == 4


def test_number_sets_challenge_is_correct():
    xi = set(range(1, 21))
    primes = {2, 3, 5, 7, 11, 13, 17, 19}
    evens = {x for x in xi if x % 2 == 0}
    assert len(primes & evens) == 1


def test_number_sets_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(NUMBER_SETS_AND_SET_NOTATION)


def test_number_sets_has_no_unwrapped_latex():
    result = check_latex_wrapping(NUMBER_SETS_AND_SET_NOTATION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_number_sets_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(NUMBER_SETS_AND_SET_NOTATION)


def test_upper_and_lower_bounds_content_matches_schema_and_is_verified():
    assert isinstance(UPPER_AND_LOWER_BOUNDS, NoteContent)
    assert UPPER_AND_LOWER_BOUNDS.verified is True


def test_upper_and_lower_bounds_worked_example_is_correct():
    assert abs((8.4 - 0.05) - 8.35) < 1e-9
    assert abs((8.4 + 0.05) - 8.45) < 1e-9


def test_upper_and_lower_bounds_extra_worked_examples_are_correct():
    assert len(UPPER_AND_LOWER_BOUNDS.extra_worked_examples) == 5
    # 350 g to the nearest 10 g.
    assert (350 - 5, 350 + 5) == (345, 355)
    # 2400 to 2 s.f.: unit 100.
    assert (2400 - 50, 2400 + 50) == (2350, 2450)
    # LB of a square's area: LB side squared.
    assert (6 - 0.5) ** 2 == 30.25
    # Shortest rope left: LB of 9 minus UB of 4.
    assert (9 - 0.5) - (4 + 0.5) == 4
    # Max speed: UB distance over LB time.
    assert abs((120 + 2.5) / (2.5 - 0.05) - 50) < 1e-9


def test_upper_and_lower_bounds_quick_practice_is_correct():
    max_area = 12.5 * 5.5
    assert max_area == 68.75


def test_upper_and_lower_bounds_challenge_is_correct():
    # Min density: LB mass over UB volume.
    min_density = 63.5 / 8.5
    assert round(min_density, 2) == 7.47


def test_upper_and_lower_bounds_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(UPPER_AND_LOWER_BOUNDS)


def test_upper_and_lower_bounds_has_no_unwrapped_latex():
    result = check_latex_wrapping(UPPER_AND_LOWER_BOUNDS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_upper_and_lower_bounds_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(UPPER_AND_LOWER_BOUNDS)


def test_percentage_error_content_matches_schema_and_is_verified():
    assert isinstance(PERCENTAGE_ERROR, NoteContent)
    assert PERCENTAGE_ERROR.verified is True
    assert PERCENTAGE_ERROR.compact is True


def _pct_error(approx, exact):
    return abs(approx - exact) / abs(exact) * 100


def test_percentage_error_worked_examples_are_correct():
    assert len(PERCENTAGE_ERROR.extra_worked_examples) == 5
    assert round(_pct_error(5, 4.8), 2) == 4.17
    assert round(_pct_error(3.14, math.pi), 4) == 0.0507
    assert round(_pct_error(24, 23.68), 2) == 1.35
    assert round(_pct_error(1200, 1350), 1) == 11.1
    assert round(_pct_error(36 * math.pi, 6.4**2 * math.pi), 1) == 12.1
    # 60 is 20% below the exact value v: (v - 60) / v = 0.2  =>  v = 75.
    assert abs(_pct_error(60, 75) - 20) < 1e-9


def test_percentage_error_practice_is_correct():
    assert abs(_pct_error(240, 250) - 4) < 1e-9
    assert round(_pct_error(5.2**2, 5**2), 2) == 8.16


def test_percentage_error_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(PERCENTAGE_ERROR)


def test_percentage_error_has_no_unwrapped_latex():
    result = check_latex_wrapping(PERCENTAGE_ERROR.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_percentage_error_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(PERCENTAGE_ERROR)


def test_definite_integrals_content_matches_schema_and_is_verified():
    assert isinstance(DEFINITE_INTEGRALS, NoteContent)
    assert DEFINITE_INTEGRALS.verified is True
    assert DEFINITE_INTEGRALS.compact is True


def test_definite_integrals_worked_examples_are_correct():
    import sympy as sp

    x, k = sp.symbols("x k", positive=True)
    assert len(DEFINITE_INTEGRALS.extra_worked_examples) == 3
    assert sp.integrate(3 * x**2 - 2 * x + 1, (x, 1, 3)) == 20
    assert sp.integrate(6 * x**2 + 4 / x**3, (x, 1, 2)) == sp.Rational(31, 2)
    roots = sp.solve(sp.integrate(1 + 2 / x**2, (x, 1, k)) - 2, k)
    assert [r for r in roots if r > 1] == [2]
    # Properties: int f = 9, int g = 4 over [2, 6].
    assert 2 * 9 - 3 * 4 + (6 - 2) == 10
    exact = sp.integrate(sp.log(x), (x, 1, 3))
    assert sp.simplify(exact - (3 * sp.log(3) - 2)) == 0
    assert round(float(exact), 2) == 1.30


def test_definite_integrals_practice_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    assert sp.integrate(2 * x + 5, (x, -3, 1)) == 12
    # Challenge: int_1^4 2f = 10, so int_1^4 f = 5.
    assert sp.integrate(x, (x, 1, 4)) + 5 == sp.Rational(25, 2)


def test_definite_integrals_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(DEFINITE_INTEGRALS)


def test_definite_integrals_has_no_unwrapped_latex():
    result = check_latex_wrapping(DEFINITE_INTEGRALS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_definite_integrals_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(DEFINITE_INTEGRALS)


def test_area_between_curves_content_matches_schema_and_is_verified():
    assert isinstance(AREA_BETWEEN_CURVES, NoteContent)
    assert AREA_BETWEEN_CURVES.verified is True
    assert AREA_BETWEEN_CURVES.compact is True


def test_area_between_curves_worked_examples_are_correct():
    import sympy as sp

    x = sp.symbols("x", real=True)
    assert len(AREA_BETWEEN_CURVES.extra_worked_examples) == 3
    assert set(sp.solve(4 * x - x**2, x)) == {0, 4}
    assert sp.integrate(4 * x - x**2, (x, 0, 4)) == sp.Rational(32, 3)
    # Crosses the axis at 2: split, add sizes. The unsplit integral is -3.
    below, above = sp.integrate(x**2 - 4, (x, 0, 2)), sp.integrate(x**2 - 4, (x, 2, 3))
    assert (below, above) == (sp.Rational(-16, 3), sp.Rational(7, 3))
    assert -below + above == sp.Rational(23, 3)
    assert sp.integrate(x**2 - 4, (x, 0, 3)) == -3
    # Curve and line.
    assert set(sp.solve(6 * x - x**2 - x, x)) == {0, 5}
    assert sp.integrate(6 * x - x**2 - x, (x, 0, 5)) == sp.Rational(125, 6)
    # Two parabolas.
    assert set(sp.solve(4 - x**2 - (x**2 - 2 * x), x)) == {-1, 2}
    assert sp.integrate(4 - x**2 - (x**2 - 2 * x), (x, -1, 2)) == 9


def test_area_between_curves_practice_is_correct():
    import sympy as sp

    x = sp.symbols("x", real=True)
    assert sp.integrate(x**2, (x, 1, 3)) == sp.Rational(26, 3)
    assert set(sp.solve(x**3 - 3 * x - x, x)) == {-2, 0, 2}
    assert sp.integrate(sp.Abs(x**3 - 4 * x), (x, -2, 2)) == 8


def test_area_between_curves_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(AREA_BETWEEN_CURVES)


def test_area_between_curves_has_no_unwrapped_latex():
    result = check_latex_wrapping(AREA_BETWEEN_CURVES.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_area_between_curves_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(AREA_BETWEEN_CURVES)


def test_trapezoidal_rule_content_matches_schema_and_is_verified():
    assert isinstance(TRAPEZOIDAL_RULE, NoteContent)
    assert TRAPEZOIDAL_RULE.verified is True
    assert TRAPEZOIDAL_RULE.compact is True


def _trapezoidal(ys, h):
    return h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))


def test_trapezoidal_rule_worked_examples_are_correct():
    assert len(TRAPEZOIDAL_RULE.extra_worked_examples) == 3
    ys = [4 * x - x**2 for x in (0, 0.5, 1, 1.5, 2)]
    assert ys == [0, 1.75, 3, 3.75, 4]
    assert _trapezoidal(ys, 0.5) == 5.25 < 16 / 3
    assert abs(_trapezoidal([3, 4.2, 5.1, 5.6, 5.4, 4.6, 3.2], 1) - 28) < 1e-9
    est = _trapezoidal([1 / x for x in (1, 1.5, 2, 2.5, 3)], 0.5)
    assert round(est, 2) == 1.12
    assert round(_pct_error(est, math.log(3)), 2) == 1.64
    assert _trapezoidal([0, 8, 14, 18, 20], 10) == 500


def test_trapezoidal_rule_tables_are_correct():
    from fractions import Fraction

    xs = (0, 0.5, 1, 1.5, 2)
    # The "4x - x^2" row shows 4x and x^2 for each x.
    assert [4 * x for x in xs] == [0, 2, 4, 6, 8]
    assert [x**2 for x in xs] == [0, 0.25, 1, 2.25, 4]
    assert [Fraction(1) / Fraction(x) for x in ("1", "1.5", "2", "2.5", "3")] == [
        1, Fraction(2, 3), Fraction(1, 2), Fraction(2, 5), Fraction(1, 3)
    ]
    steps = [s.work for ex in TRAPEZOIDAL_RULE.extra_worked_examples for s in ex.steps]
    steps += [s.work for s in TRAPEZOIDAL_RULE.worked_example.steps]
    assert sum("begin{array}" in w for w in steps) == 4  # every example has its x/y table


def test_trapezoidal_rule_practice_is_correct():
    assert _trapezoidal([0, 1, 4, 9], 1) == 9.5
    est = _trapezoidal([2**x for x in (0, 0.5, 1, 1.5, 2)], 0.5)
    assert round(est, 2) == 4.37
    assert round(_pct_error(est, 3 / math.log(2)), 3) == 0.999


def test_trapezoidal_rule_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(TRAPEZOIDAL_RULE)


def test_trapezoidal_rule_has_no_unwrapped_latex():
    result = check_latex_wrapping(TRAPEZOIDAL_RULE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_trapezoidal_rule_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(TRAPEZOIDAL_RULE)


def test_3d_trig_content_matches_schema_and_is_verified():
    assert isinstance(THREE_DIMENSIONAL_TRIGONOMETRY, NoteContent)
    assert THREE_DIMENSIONAL_TRIGONOMETRY.verified is True


def test_3d_trig_worked_example_is_correct():
    import math

    base_diag = math.sqrt(8**2 + 6**2)
    assert base_diag == 10
    space_diag = math.sqrt(base_diag**2 + 5**2)
    assert round(space_diag, 1) == 11.2


def test_3d_trig_quick_practice_is_correct():
    import math

    angle = math.degrees(math.atan(5 / 10))
    assert round(angle, 1) == 26.6


def test_3d_trig_challenge_is_correct():
    import math

    half_diag = (10 * math.sqrt(2)) / 2
    slant = math.sqrt(12**2 + half_diag**2)
    assert round(slant, 1) == 13.9


def test_3d_trig_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(THREE_DIMENSIONAL_TRIGONOMETRY)


def test_3d_trig_has_no_unwrapped_latex():
    result = check_latex_wrapping(THREE_DIMENSIONAL_TRIGONOMETRY.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_3d_trig_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(THREE_DIMENSIONAL_TRIGONOMETRY)


def test_column_vectors_content_matches_schema_and_is_verified():
    assert isinstance(COLUMN_VECTORS_AND_TRANSLATIONS, NoteContent)
    assert COLUMN_VECTORS_AND_TRANSLATIONS.verified is True


def test_column_vectors_worked_example_is_correct():
    vertices = [(1, 2), (4, 2), (1, 6)]
    vector = (3, -2)
    translated = [(x + vector[0], y + vector[1]) for x, y in vertices]
    assert translated == [(4, 0), (7, 0), (4, 4)]


def test_column_vectors_quick_practice_is_correct():
    p = (-3, 5)
    v1, v2 = (-2, 4), (5, -1)
    combined = (v1[0] + v2[0], v1[1] + v2[1])
    assert combined == (3, 3)
    final = (p[0] + combined[0], p[1] + combined[1])
    assert final == (0, 8)


def test_column_vectors_challenge_is_correct():
    start, end = (2, -3), (-1, 4)
    a = end[0] - start[0]
    b = end[1] - start[1]
    assert (a, b) == (-3, 7)
    point = (5, 1)
    image = (point[0] + a, point[1] + b)
    assert image == (2, 8)


def test_column_vectors_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(COLUMN_VECTORS_AND_TRANSLATIONS)


def test_column_vectors_has_no_unwrapped_latex():
    result = check_latex_wrapping(COLUMN_VECTORS_AND_TRANSLATIONS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_column_vectors_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(COLUMN_VECTORS_AND_TRANSLATIONS)


def test_stem_and_leaf_content_matches_schema_and_is_verified():
    assert isinstance(STEM_AND_LEAF_DIAGRAMS, NoteContent)
    assert STEM_AND_LEAF_DIAGRAMS.verified is True


def _median_of(lst):
    n = len(lst)
    if n % 2 == 1:
        return lst[n // 2]
    return (lst[n // 2 - 1] + lst[n // 2]) / 2


def test_stem_and_leaf_worked_example_is_correct():
    data = [12, 15, 15, 18, 21, 23, 23, 25, 29, 31, 34]
    assert len(data) == 11
    assert data[5] == 23
    assert max(data) - min(data) == 22


def test_stem_and_leaf_quick_practice_is_correct():
    from collections import Counter

    data = [8, 11, 11, 14, 17, 19, 22, 22, 22, 26, 29]
    mode = Counter(data).most_common(1)[0][0]
    assert mode == 22
    lower = data[:5]
    upper = data[6:]
    q1 = _median_of(lower)
    q3 = _median_of(upper)
    assert q1 == 11
    assert q3 == 22
    assert q3 - q1 == 11


def test_stem_and_leaf_challenge_is_correct():
    data = [12, 14, 17, 19, 20, 20, 23, 25, 28, 31, 32, 36]
    assert len(data) == 12
    median = _median_of(data)
    assert median == 21.5
    lower = data[:6]
    upper = data[6:]
    q1 = _median_of(lower)
    q3 = _median_of(upper)
    assert q1 == 18
    assert q3 == 29.5
    assert q3 - q1 == 11.5


def test_stem_and_leaf_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(STEM_AND_LEAF_DIAGRAMS)


def test_stem_and_leaf_has_no_unwrapped_latex():
    result = check_latex_wrapping(STEM_AND_LEAF_DIAGRAMS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_stem_and_leaf_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(STEM_AND_LEAF_DIAGRAMS)


def test_scatter_graphs_content_matches_schema_and_is_verified():
    assert isinstance(SCATTER_GRAPHS_AND_CORRELATION, NoteContent)
    assert SCATTER_GRAPHS_AND_CORRELATION.verified is True


def test_scatter_graphs_worked_example_is_correct():
    y = [120, 95, 80, 55, 30]
    diffs = [y[i + 1] - y[i] for i in range(len(y) - 1)]
    assert all(d < 0 for d in diffs)
    estimate = 95 + ((12 - 10) / (15 - 10)) * (80 - 95)
    assert estimate == 89.0


def test_scatter_graphs_quick_practice_is_correct():
    y = [20, 45, 52, 78, 95]
    diffs = [y[i + 1] - y[i] for i in range(len(y) - 1)]
    assert all(d > 0 for d in diffs)
    estimate = 52 + ((5 - 4) / (6 - 4)) * (78 - 52)
    assert estimate == 65.0


def test_scatter_graphs_challenge_is_correct():
    y = [72, 65, 80, 58, 75]
    diffs = [y[i + 1] - y[i] for i in range(len(y) - 1)]
    assert any(d > 0 for d in diffs) and any(d < 0 for d in diffs)


def test_scatter_graphs_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SCATTER_GRAPHS_AND_CORRELATION)


def test_scatter_graphs_has_no_unwrapped_latex():
    result = check_latex_wrapping(SCATTER_GRAPHS_AND_CORRELATION.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_scatter_graphs_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SCATTER_GRAPHS_AND_CORRELATION)


def test_standard_deviation_content_matches_schema_and_is_verified():
    assert isinstance(STANDARD_DEVIATION_AND_VARIANCE, NoteContent)
    assert STANDARD_DEVIATION_AND_VARIANCE.verified is True


def test_standard_deviation_worked_example_is_correct():
    import math

    data = [4, 6, 8, 10, 12]
    mean = sum(data) / len(data)
    assert mean == 8
    variance = sum((v - mean) ** 2 for v in data) / len(data)
    assert variance == 8
    assert round(math.sqrt(variance), 3) == 2.828


def test_standard_deviation_quick_practice_is_correct():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    mean = sum(data) / len(data)
    assert mean == 5
    variance = sum(v**2 for v in data) / len(data) - mean**2
    assert variance == 4


def test_standard_deviation_challenge_is_correct():
    data = [10, 12, 14, 16, 18]
    mean = sum(data) / len(data)
    var_a = sum((v - mean) ** 2 for v in data) / len(data)
    var_b = sum(v**2 for v in data) / len(data) - mean**2
    assert var_a == var_b == 8


def test_standard_deviation_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(STANDARD_DEVIATION_AND_VARIANCE)


def test_standard_deviation_has_no_unwrapped_latex():
    result = check_latex_wrapping(STANDARD_DEVIATION_AND_VARIANCE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_standard_deviation_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(STANDARD_DEVIATION_AND_VARIANCE)


def test_conditional_probability_content_matches_schema_and_is_verified():
    assert isinstance(CONDITIONAL_PROBABILITY, NoteContent)
    assert CONDITIONAL_PROBABILITY.verified is True


def test_conditional_probability_worked_example_is_correct():
    p_bike_given_car = (30 / 100) / (60 / 100)
    assert p_bike_given_car == 0.5


def test_conditional_probability_quick_practice_is_correct():
    p_king_given_face = 4 / 12
    assert abs(p_king_given_face - 1 / 3) < 1e-9


def test_conditional_probability_challenge_is_correct():
    p_spanish_given_french = 0.15 / 0.6
    assert p_spanish_given_french == 0.25


def test_conditional_probability_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(CONDITIONAL_PROBABILITY)


def test_conditional_probability_has_no_unwrapped_latex():
    result = check_latex_wrapping(CONDITIONAL_PROBABILITY.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_conditional_probability_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(CONDITIONAL_PROBABILITY)


def test_sketching_standard_graphs_content_matches_schema_and_is_verified():
    assert isinstance(SKETCHING_STANDARD_GRAPHS, NoteContent)
    assert SKETCHING_STANDARD_GRAPHS.verified is True


def test_sketching_standard_graphs_worked_example_is_correct():
    result = verify_algebraic_equivalence("x**3-4*x", "x*(x-2)*(x+2)")
    assert result["is_correct"] is True, result["issues"]
    for x_val in (-2, 0, 2):
        check = numeric_substitution_check("x**3-4*x", {"x": x_val}, 0)
        assert check["matches_expected"] is True, check


def test_sketching_standard_graphs_quick_practice_is_correct():
    assert 3**0 - 5 == -4


def test_sketching_standard_graphs_challenge_is_correct():
    for x_val, y_val in ((3, 2), (-2, -3)):
        assert abs(6 / x_val - y_val) < 1e-9
        assert abs((x_val - 1) - y_val) < 1e-9


def test_sketching_standard_graphs_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SKETCHING_STANDARD_GRAPHS)


def test_sketching_standard_graphs_has_no_unwrapped_latex():
    result = check_latex_wrapping(SKETCHING_STANDARD_GRAPHS.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_sketching_standard_graphs_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(SKETCHING_STANDARD_GRAPHS)


def test_sequences_guide_matches_schema_and_is_verified():
    from app.core.curriculum_data import TOPICS

    assert isinstance(SEQUENCES_AND_SERIES_EXAM_GUIDE, MethodsGuideContent)
    assert SEQUENCES_AND_SERIES_EXAM_GUIDE.verified is True
    assert SEQUENCES_AND_SERIES_EXAM_GUIDE.topic in TOPICS
    assert len(SEQUENCES_AND_SERIES_EXAM_GUIDE.decision_guide) >= 3
    names = [m.name for m in SEQUENCES_AND_SERIES_EXAM_GUIDE.methods]
    assert len(set(names)) == len(names) >= 6


def test_sequences_guide_arithmetic_examples_are_correct():
    d = (33 - 13) / 5
    u1 = 13 - 2 * d
    assert (u1, d, u1 + 19 * d) == (5, 4, 81)

    multiples = [k for k in range(100, 501) if k % 7 == 0]
    assert (multiples[0], multiples[-1], len(multiples), sum(multiples)) == (105, 497, 57, 17157)

    s = lambda n: n / 2 * (2 * 3 + (n - 1) * 4)
    assert s(22) == 990 and s(23) == 1081
    assert min(n for n in range(1, 100) if s(n) > 1000) == 23


def test_sequences_guide_geometric_examples_are_correct():
    r = -2
    assert 12 / r * r**4 == -96
    assert (12 / r) * r**9 == 3072

    s = lambda n: 2 * (3**n - 1) / (3 - 1)
    assert s(8) == 6560 and s(9) == 19682
    assert min(n for n in range(1, 50) if s(n) > 10000) == 9

    r = 1 - 24 / 96
    assert r == 0.75 and 24 / (1 - r) == 96
    assert 24 * r**3 == 10.125


def test_sequences_guide_practice_answers_are_correct():
    assert sum(3 * k + 2 for k in range(1, 21)) == 670
    r = 2 * 0.8 - 1
    assert abs(1 / (1 - r) - 2.5) < 1e-12


def test_sequences_guide_links_to_existing_topic_pages():
    from app.api.routes.notes import _AVAILABLE_TOPICS

    for method in SEQUENCES_AND_SERIES_EXAM_GUIDE.methods:
        assert method.see_also_slug in _AVAILABLE_TOPICS


def test_sequences_guide_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(SEQUENCES_AND_SERIES_EXAM_GUIDE)


def test_sequences_guide_has_no_unwrapped_latex():
    result = check_latex_wrapping(SEQUENCES_AND_SERIES_EXAM_GUIDE.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_binomial_theorem_content_matches_schema_and_is_verified():
    assert isinstance(BINOMIAL_THEOREM, NoteContent)
    assert BINOMIAL_THEOREM.verified is True


def test_binomial_theorem_worked_example_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    expansion = sp.expand((2 - 3 * x) ** 5)
    assert [expansion.coeff(x, k) for k in range(4)] == [32, -240, 720, -1080]
    estimate = sum(expansion.coeff(x, k) * sp.Rational(1, 100) ** k for k in range(4))
    assert estimate == sp.Rational("29.67092")
    assert round(float(sp.Rational(197, 100) ** 5), 4) == round(float(estimate), 4) == 29.6709


def test_binomial_theorem_quick_practice_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    assert sp.expand((1 + 2 * x) ** 7).coeff(x, 3) == 280


def test_binomial_theorem_challenge_is_correct():
    import sympy as sp

    x = sp.symbols("x")
    expansion = sp.expand((2 * x - 1 / x**2) ** 6)
    assert expansion.as_independent(x)[0] == 240


def test_binomial_theorem_exam_tip_constant_is_correct():
    import sympy as sp

    k = sp.symbols("k")
    assert set(sp.solve(sp.binomial(6, 2) * k**2 - 60, k)) == {-2, 2}
    assert sp.binomial(8, 3) == 56


def test_binomial_theorem_all_required_sections_are_non_empty():
    _required_sections_are_non_empty(BINOMIAL_THEOREM)
    assert BINOMIAL_THEOREM.calculator_guidance


def test_binomial_theorem_applicable_curricula_are_valid():
    _applicable_curricula_are_valid(BINOMIAL_THEOREM)


def test_binomial_theorem_has_no_unwrapped_latex():
    result = check_latex_wrapping(BINOMIAL_THEOREM.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_binomial_theorem_diagram_matches_row_n_and_binomial_coefficient():
    from math import comb

    diagram = BINOMIAL_THEOREM.binomial_diagram
    assert diagram is not None
    assert diagram.pascal_rows[diagram.n] == [comb(diagram.n, k) for k in range(diagram.n + 1)]
    assert len(diagram.choose_selections) == comb(diagram.n, diagram.choose_r)


def test_binomial_diagram_rejects_wrong_numbers():
    import pytest
    from pydantic import ValidationError

    from app.schemas.notes import BinomialDiagramSpec

    good = BINOMIAL_THEOREM.binomial_diagram.model_dump()
    wrong_row = {**good, "pascal_rows": [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 5, 4, 1]]}
    missing_choice = {**good, "choose_selections": good["choose_selections"][:-1]}
    duplicate_choice = {**good, "choose_selections": good["choose_selections"][:-1] + ["bbaa"]}
    edge_addition = {**good, "addition_example": (4, 0)}
    for bad in (wrong_row, missing_choice, duplicate_choice, edge_addition):
        with pytest.raises(ValidationError):
            BinomialDiagramSpec(**bad)


# ---------------------------------------------------------------------------
# American Algebra 2 polynomial pages + harder log examples (added 2026-11-08)
# ---------------------------------------------------------------------------
import pytest
import sympy as _sp

from app.core.curriculum_data import TOPICS

from app.content.polynomial_functions import POLYNOMIAL_FUNCTIONS
from app.content.sketching_polynomials import SKETCHING_POLYNOMIALS
from app.content.synthetic_division import SYNTHETIC_DIVISION

_x = _sp.symbols("x")
_NEW_POLY_PAGES = (SYNTHETIC_DIVISION, POLYNOMIAL_FUNCTIONS, SKETCHING_POLYNOMIALS)


def _synthetic(coeffs, c):
    row = [coeffs[0]]
    for a in coeffs[1:]:
        row.append(a + row[-1] * c)
    return row


@pytest.mark.parametrize("content", _NEW_POLY_PAGES, ids=lambda c: c.topic_title)
def test_new_polynomial_pages_are_well_formed(content):
    assert isinstance(content, NoteContent) and content.verified is True
    assert content.topic in TOPICS
    _required_sections_are_non_empty(content)
    _applicable_curricula_are_valid(content)
    result = check_latex_wrapping(content.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_synthetic_division_tables_are_correct():
    assert _synthetic([2, -5, -4, 6], 3) == [2, 1, -1, 3]
    assert _synthetic([2, 3, -11, -6], 2) == [2, 7, 3, 0]
    assert _synthetic([1, 0, -3, 5, -2], -2) == [1, -2, 1, 3, -8]
    assert _synthetic([1, -6, 11, -6], 1) == [1, -5, 6, 0]
    assert _synthetic([3, -4, -17, 6], 3) == [3, 5, -2, 0]
    # quotient * divisor + remainder rebuilds each dividend
    for p, q, d, r in (
        (2*_x**3 - 5*_x**2 - 4*_x + 6, 2*_x**2 + _x - 1, _x - 3, 3),
        (_x**4 - 3*_x**2 + 5*_x - 2, _x**3 - 2*_x**2 + _x + 3, _x + 2, -8),
        (_x**3 - 6*_x**2 + 11*_x - 6, _x**2 - 5*_x + 6, _x - 1, 0),
    ):
        assert _sp.expand(q * d + r - p) == 0


def test_synthetic_division_zeros_are_correct():
    assert _sp.expand((_x - 2)*(2*_x + 1)*(_x + 3) - (2*_x**3 + 3*_x**2 - 11*_x - 6)) == 0
    assert _sp.expand((_x - 3)*(3*_x - 1)*(_x + 2) - (3*_x**3 - 4*_x**2 - 17*_x + 6)) == 0
    # every rational zero is on the Rational Root Theorem list for 2x^3+3x^2-11x-6
    candidates = {_sp.Rational(s * p, q) for s in (1, -1) for p in (1, 2, 3, 6) for q in (1, 2)}
    assert set(_sp.solve(2*_x**3 + 3*_x**2 - 11*_x - 6, _x)) <= candidates


def test_polynomial_functions_examples_are_correct():
    f = 3*_x**2 - 2*_x**5 + 7 + _x
    poly = _sp.Poly(f, _x)
    assert (poly.degree(), poly.LC(), poly.eval(0)) == (5, -2, 7)
    qp = _sp.Poly(_sp.expand((2*_x - 1)*(_x + 3)**2), _x)
    assert (qp.degree(), qp.LC()) == (3, 2)
    ch = _sp.Poly(_sp.expand((1 - _x)*(_x + 2)**2*(_x - 4)), _x)
    assert (ch.degree(), ch.LC()) == (4, -1)
    assert _sp.expand((_x**2 + 1) / 3).is_polynomial(_x)
    for not_poly in (4*_x**-2 + 1, _sp.sqrt(_x) + 3, 2**_x):
        assert not not_poly.is_polynomial(_x)
    assert (_sp.sqrt(5)*_x**3 - _sp.pi*_x).is_polynomial(_x)


def test_sketching_polynomials_examples_are_correct():
    q = (_x + 2)*(_x - 1)**2*(_x - 3)
    assert _sp.roots(_sp.Poly(q, _x)) == {-2: 1, 1: 2, 3: 1}
    assert q.subs(_x, 0) == -6 and q.subs(_x, 2) == -4
    assert _sp.Poly(_sp.expand(q), _x).LC() == 1
    for eq, (px, py), zeros in (
        (-2*(_x + 1)**2*(_x - 3), (0, 6), {-1: 2, 3: 1}),
        (-(_x + 2)*(_x - 1)*(_x - 4), (2, 8), {-2: 1, 1: 1, 4: 1}),
        (-_sp.Rational(1, 2)*(_x + 1)**2*(_x - 2)**2, (0, -2), {-1: 2, 2: 2}),
    ):
        assert eq.subs(_x, px) == py
        assert _sp.roots(_sp.Poly(eq, _x)) == zeros
    assert ((_x - 2)**3*(_x + 1)).subs(_x, 0) == -8


def test_laws_of_logarithms_extra_examples_are_correct():
    ex = LAWS_OF_LOGARITHMS.extra_worked_examples
    assert len(ex) == 4
    assert 8**2 == 4**3  # 8^x = 4^(x+1) at x = 2
    x = (math.log(3) + 2*math.log(5)) / (math.log(5) - math.log(3))
    assert abs(3**(x + 1) - 5**(x - 2)) < 1e-6 * 5**(x - 2) and round(x, 2) == 8.45
    for x in (1, 2):
        assert 4**x - 6*2**x + 8 == 0
    assert math.log2(5 + 3) + math.log2(5 - 3) == 4
    assert -5 - 3 < 0  # x = -5 makes log2(x - 3) undefined
    result = check_latex_wrapping(LAWS_OF_LOGARITHMS.model_dump())
    assert result["is_correct"] is True, result["issues"]



# ---------------------------------------------------------------------------
# AI HL vectors and graph theory pages (added 2026-11-10)
# ---------------------------------------------------------------------------
import itertools as _it

import numpy as _np

from app.content.graph_algorithms import GRAPH_ALGORITHMS
from app.content.graph_theory_and_adjacency_matrices import GRAPH_THEORY_AND_ADJACENCY_MATRICES
from app.content.vector_equations_of_lines import VECTOR_EQUATIONS_OF_LINES
from app.content.vector_kinematics import VECTOR_KINEMATICS
from app.content.vectors_3d_and_products import VECTORS_3D_AND_PRODUCTS

_AHL_PAGES = (VECTORS_3D_AND_PRODUCTS, VECTOR_EQUATIONS_OF_LINES, VECTOR_KINEMATICS,
              GRAPH_THEORY_AND_ADJACENCY_MATRICES, GRAPH_ALGORITHMS)


@pytest.mark.parametrize("content", _AHL_PAGES, ids=lambda c: c.topic_title)
def test_ahl_vector_and_graph_pages_are_well_formed(content):
    assert isinstance(content, NoteContent) and content.verified is True
    assert content.topic in TOPICS
    assert Curriculum.IB_AI_HL.value in content.applicable_curricula
    _required_sections_are_non_empty(content)
    _applicable_curricula_are_valid(content)
    result = check_latex_wrapping(content.model_dump())
    assert result["is_correct"] is True, result["issues"]


def _deg(u, v):
    return math.degrees(math.acos(abs(u @ v) / (_np.linalg.norm(u) * _np.linalg.norm(v))))


def test_vectors_3d_examples_are_correct():
    A, B, C = _np.array([1, 2, -1]), _np.array([4, 0, 1]), _np.array([2, 5, 3])
    ab, ac = B - A, C - A
    assert list(ab) == [3, -2, 2] and list(ac) == [1, 3, 4] and ab @ ac == 5
    assert round(math.degrees(math.acos(5 / math.sqrt(17 * 26))), 1) == 76.2
    cross = _np.cross(ab, ac)
    assert list(cross) == [-14, -10, 11] and cross @ cross == 417
    assert cross @ ab == 0 and cross @ ac == 0
    assert round(math.sqrt(417) / 2, 1) == 10.2
    assert _np.array([2, -2, -3]) @ _np.array([4, 1, 2]) == 0  # p = -2
    assert _np.linalg.norm([2, -1, 2]) == 3
    a, b = _np.array([5, 1, 2]), _np.array([2, -1, 2])
    assert a @ b == 13 and math.isclose(math.sqrt(30 - (13 / 3) ** 2), math.sqrt(101) / 3)
    p = _np.cross([2, 1, 0], [1, 3, 2])
    assert list(p) == [2, -4, 5] and p @ p == 45
    assert _np.linalg.norm([2, -3, 6]) == 7
    assert round(_deg(_np.array([1, 1, 0]), _np.array([1, 0, 1])), 6) == 60
    assert list(_np.cross([1, 1, 0], [1, 0, 1])) == [1, -1, -1]


def test_vector_lines_examples_are_correct():
    lam, mu = _sp.symbols("lam mu")
    a, d = _sp.Matrix([2, -1, 3]), _sp.Matrix([5, 1, 2]) - _sp.Matrix([2, -1, 3])
    assert list(d) == [3, 2, -1] and a + 3 * d == _sp.Matrix([11, 5, 0])
    assert round(_deg(_np.array([3, 2, -1]), _np.array([1, -1, 4])), 1) == 79.1

    def meet(p1, d1, p2, d2):
        eqs = list(_sp.Matrix(p1) + lam * _sp.Matrix(d1) - _sp.Matrix(p2) - mu * _sp.Matrix(d2))
        return _sp.solve(eqs, [lam, mu], dict=True)

    assert meet([1, 2, 0], [1, -1, 2], [5, 1, 2], [2, 1, -2]) == [{lam: 2, mu: -1}]
    assert _sp.Matrix([1, 2, 0]) + 2 * _sp.Matrix([1, -1, 2]) == _sp.Matrix([3, 0, 4])
    assert meet([1, 2, 0], [1, -1, 2], [0, 1, 1], [1, 1, 1]) == []  # skew
    assert meet([1, 0, 2], [2, 1, -1], [4, 3, 0], [1, 2, -1]) == [{lam: 1, mu: -1}]
    assert _sp.Matrix([1, 0, 2]) + _sp.Matrix([2, 1, -1]) == _sp.Matrix([3, 1, 1])
    assert round(_deg(_np.array([2, 1, -1]), _np.array([1, 2, -1])), 1) == 33.6
    t = _sp.symbols("t")
    x, y = 1 + 2 * t, 4 - t
    assert _sp.expand(x + 2 * y) == 9


def test_vector_kinematics_examples_are_correct():
    t = _sp.symbols("t")
    rA = _sp.Matrix([1, 2]) + t * _sp.Matrix([3, 4])
    rB = _sp.Matrix([10, -3]) + t * _sp.Matrix([1, 6])
    gap = rB - rA
    d2 = _sp.expand(gap.dot(gap))
    assert d2 == 8 * t**2 - 56 * t + 106
    tmin = _sp.solve(_sp.diff(d2, t), t)[0]
    assert tmin == _sp.Rational(7, 2) and d2.subs(t, tmin) == 8
    assert rA.subs(t, tmin) == _sp.Matrix([_sp.Rational(23, 2), 16])
    assert rB.subs(t, tmin) == _sp.Matrix([_sp.Rational(27, 2), 18])
    rP = _sp.Matrix([2, 5]) + t * _sp.Matrix([3, -1])
    rQ = _sp.Matrix([-4, 11]) + t * _sp.Matrix([5, -3])
    assert _sp.solve(list(rP - rQ), t, dict=True) == [{t: 3}]
    assert rP.subs(t, 3) == _sp.Matrix([11, 2])
    s, u = _sp.symbols("s u")
    sol = _sp.solve(list(s * _sp.Matrix([2, 1]) - _sp.Matrix([10, -5]) - u * _sp.Matrix([-2, 4])), [s, u])
    assert sol == {s: 3, u: 2}
    r = _sp.Matrix([2 * t, 12 * t - 5 * t**2])
    v = r.diff(t)
    assert v == _sp.Matrix([2, 12 - 10 * t]) and v.diff(t) == _sp.Matrix([0, -10])
    assert v.subs(t, 1).norm() == 2 * _sp.sqrt(2)
    assert r.subs(t, _sp.Rational(6, 5)) == _sp.Matrix([_sp.Rational(12, 5), _sp.Rational(36, 5)])
    assert _sp.Matrix([3, -1]) + 2 * _sp.Matrix([2, 5]) == _sp.Matrix([7, 9])
    gap = _sp.Matrix([20, -5, 4]) + t * _sp.Matrix([-1, 3, 1]) - t * _sp.Matrix([3, 1, 1])
    d2 = _sp.expand(gap.dot(gap))
    tmin = _sp.solve(_sp.diff(d2, t), t)[0]
    assert tmin == _sp.Rational(9, 2) and d2.subs(t, tmin) == 36


def test_graph_theory_examples_are_correct():
    A = _np.array([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 0]])
    assert A.sum() == 10 and list(A.sum(axis=1)) == [2, 3, 3, 2]
    A2, A3 = A @ A, A @ A @ A
    assert A2.tolist() == [[2, 1, 1, 2], [1, 3, 2, 1], [1, 2, 3, 1], [2, 1, 1, 2]]
    assert A3.tolist() == [[2, 5, 5, 2], [5, 4, 5, 5], [5, 5, 4, 5], [2, 5, 5, 2]]
    assert A3[0, 1] == 5 and (A + A2 + A3)[0, 3] == 4
    idx = {c: i for i, c in enumerate("ABCD")}
    for walk in ("ABAB", "ACAB", "ABCB", "ABDB", "ACDB"):
        assert all(A[idx[x], idx[y]] for x, y in zip(walk, walk[1:]))
    assert sum([1, 2, 2, 3, 4]) // 2 == 6 and (5 * 3) % 2 == 1
    T = A / A.sum(axis=0)  # column j: equal chance of each neighbour of j
    assert _np.allclose(T.sum(axis=0), 1)
    assert _np.allclose(_np.linalg.matrix_power(T, 2)[:, 0], [1 / 3, 1 / 6, 1 / 6, 1 / 3])
    assert _np.allclose(_np.linalg.matrix_power(T, 50)[:, 0], [0.2, 0.3, 0.3, 0.2])
    assert 6 * 5 // 2 == 15
    K3 = _np.ones((3, 3), dtype=int) - _np.eye(3, dtype=int)
    assert _np.linalg.matrix_power(K3, 4)[0, 0] == 6


def _w(table, x, y):
    return table.get(x + y, table.get(y + x))


def _kruskal(vertices, table):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    chosen = []
    for e in sorted((e for e in table if e[0] in vertices and e[1] in vertices), key=lambda e: table[e]):
        a, b = find(e[0]), find(e[1])
        if a != b:
            parent[a] = b
            chosen.append(e)
    return chosen


def test_graph_algorithms_examples_are_correct():
    G = {"AB": 7, "AC": 4, "BC": 3, "BD": 6, "CD": 8, "CE": 5, "DE": 2, "BE": 9}
    mst = _kruskal("ABCDE", G)
    assert mst == ["DE", "BC", "AC", "CE"] and sum(G[e] for e in mst) == 14
    tree, order = {"A"}, []  # Prim from A
    while len(tree) < 5:
        e = min((e for e in G if (e[0] in tree) != (e[1] in tree)), key=lambda e: G[e])
        order.append(e)
        tree |= set(e)
    assert order == ["AC", "BC", "CE", "DE"]
    deg = {v: sum(v in e for e in G) for v in "ABCDE"}
    assert deg == {"A": 2, "B": 4, "C": 4, "D": 3, "E": 3} and sum(G.values()) == 44
    route = "ABDEDCEBCA"
    legs = sorted("".join(sorted(x + y)) for x, y in zip(route, route[1:]))
    assert legs == sorted(list(G) + ["DE"]) and sum(_w(G, x, y) for x, y in zip(route, route[1:])) == 46
    D = {"AB": 8, "AC": 5, "AD": 9, "AE": 10, "BC": 6, "BD": 4, "BE": 9, "CD": 8, "CE": 7, "DE": 5}
    assert all(_w(D, x, z) <= _w(D, x, y) + _w(D, y, z) for x, y, z in _it.permutations("ABCDE", 3))
    tour, total = ["A"], 0
    while len(tour) < 5:
        options = sorted((_w(D, tour[-1], v), v) for v in "ABCDE" if v not in tour)
        assert len(options) == 1 or options[0][0] < options[1][0]  # no ties
        total += options[0][0]
        tour.append(options[0][1])
    total += _w(D, tour[-1], "A")
    assert "".join(tour) == "ACBDE" and total == 30
    rest = _kruskal("BCDE", D)
    assert sorted(rest) == ["BC", "BD", "DE"] and sum(D[e] for e in rest) == 15
    assert 15 + sum(sorted(_w(D, "A", v) for v in "BCDE")[:2]) == 28
    best = min(_w(D, "A", p[0]) + sum(_w(D, x, y) for x, y in zip(p, p[1:])) + _w(D, p[-1], "A")
               for p in _it.permutations("BCDE"))
    assert best == 29
    assert sum(d % 2 for d in (2, 4, 3, 3, 2)) == 2
    K4 = {"AB": 5, "AC": 7, "AD": 3, "BC": 4, "BD": 6, "CD": 6}
    for e, w in K4.items():  # each direct edge is also the shortest path between its ends
        assert all(w <= _w(K4, e[0], m) + _w(K4, m, e[1]) for m in "ABCD" if m not in e)
    pairings = [K4["AB"] + K4["CD"], K4["AC"] + K4["BD"], K4["AD"] + K4["BC"]]
    assert pairings == [11, 13, 7] and sum(K4.values()) + min(pairings) == 38
