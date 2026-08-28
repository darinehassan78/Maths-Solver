from app.tools import stats_tools


def test_binomial_probability_eq():
    # X ~ B(10, 0.3), P(X=3)
    result = stats_tools.check_binomial_probability(10, 0.3, 3, "eq", 0.2668279)
    assert result["matches"] is True


def test_normal_probability_le():
    # X ~ N(0,1), P(X<=0) = 0.5
    result = stats_tools.check_normal_probability(0, 1, 0, "le", 0.5)
    assert result["matches"] is True


def test_linear_regression_perfect_line():
    result = stats_tools.check_linear_regression([1, 2, 3, 4], [2, 4, 6, 8], claimed_slope=2, claimed_intercept=0)
    assert result["slope_matches"] is True
    assert result["intercept_matches"] is True


def test_hypothesis_test_z():
    # z = (52-50)/(10/sqrt(25)) = 1.0 -> two-tailed p = 2*(1-Phi(1)) ~= 0.3173
    result = stats_tools.check_hypothesis_test("z", sample_mean=52, population_mean=50, sd=10, n=25, claimed_p_value=0.3173)
    assert result["matches"] is True
