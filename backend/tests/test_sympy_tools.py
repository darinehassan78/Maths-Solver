from app.tools import sympy_tools


def test_simplify_and_compare_equivalent():
    result = sympy_tools.simplify_and_compare("(x+1)**2", "x**2 + 2*x + 1")
    assert result["equivalent"] is True


def test_simplify_and_compare_not_equivalent():
    result = sympy_tools.simplify_and_compare("x**2", "x**2 + 1")
    assert result["equivalent"] is False


def test_check_derivative_correct():
    result = sympy_tools.check_derivative("x**3 + 2*x", "x", "3*x**2 + 2")
    assert result["correct"] is True


def test_check_derivative_incorrect():
    result = sympy_tools.check_derivative("x**3", "x", "3*x")
    assert result["correct"] is False


def test_check_integral_correct():
    result = sympy_tools.check_integral("2*x", "x", "x**2")
    assert result["correct"] is True


def test_verify_equation_solution():
    result = sympy_tools.verify_equation_solution("x**2 - 4 = 0", "x", ["2", "-2"])
    assert result["all_candidates_valid"] is True
    assert result["candidate_set_matches_sympy"] is True


def test_verify_equation_solution_wrong_candidate():
    result = sympy_tools.verify_equation_solution("x**2 - 4 = 0", "x", ["2", "3"])
    assert result["all_candidates_valid"] is False


def test_verify_equation_solution_accepts_rounded_answer():
    # 2^x = 50 -> x = 5.6438...; "5.64" (3 s.f.) is right, "5.65" is not.
    good = sympy_tools.verify_equation_solution("2**x - 50 = 0", "x", ["5.64"])
    assert good["all_candidates_valid"] is True
    assert good["candidate_set_matches_sympy"] is True
    bad = sympy_tools.verify_equation_solution("2**x - 50 = 0", "x", ["5.65"])
    assert bad["all_candidates_valid"] is False
    roots = sympy_tools.verify_equation_solution("x**2 - 2 = 0", "x", ["1.414", "-1.414"])
    assert roots["all_candidates_valid"] is True


def test_domain_check_flags_sqrt_negative():
    result = sympy_tools.domain_check("sqrt(x)", "x", "-1")
    assert result["in_domain"] is False


def test_unsafe_input_does_not_execute():
    # Guards against sympify-based code injection: this must fail to parse,
    # never execute Python.
    result = sympy_tools.simplify_and_compare("__import__('os').system('echo pwned')", "1")
    assert result["equivalent"] is None
