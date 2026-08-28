"""Deterministic statistics verification tools (NumPy/SciPy), covering the
distribution/regression/hypothesis-testing topics SymPy handles less
naturally. Same role as sympy_tools.py: ground-truth numeric checks that
back the verification agent, never trusted to the LLM's own arithmetic.
"""
from __future__ import annotations

import numpy as np
from scipy import stats


def check_binomial_probability(n: int, p: float, k: int, mode: str, claimed_value: float, tol: float = 1e-6) -> dict:
    """`mode`: "eq" (P(X=k)), "le" (P(X<=k)), "ge" (P(X>=k)), "lt", "gt"."""
    dist = stats.binom(n, p)
    if mode == "eq":
        computed = dist.pmf(k)
    elif mode == "le":
        computed = dist.cdf(k)
    elif mode == "lt":
        computed = dist.cdf(k - 1)
    elif mode == "ge":
        computed = 1 - dist.cdf(k - 1)
    elif mode == "gt":
        computed = 1 - dist.cdf(k)
    else:
        return {"matches": None, "detail": f"Unknown mode {mode!r}"}
    return {"computed_value": float(computed), "matches": bool(abs(computed - claimed_value) < tol)}


def check_normal_probability(mean: float, sd: float, x: float, mode: str, claimed_value: float, tol: float = 1e-6) -> dict:
    """`mode`: "le" (P(X<=x)), "ge" (P(X>=x))."""
    dist = stats.norm(loc=mean, scale=sd)
    if mode == "le":
        computed = dist.cdf(x)
    elif mode == "ge":
        computed = 1 - dist.cdf(x)
    else:
        return {"matches": None, "detail": f"Unknown mode {mode!r}"}
    return {"computed_value": float(computed), "matches": bool(abs(computed - claimed_value) < tol)}


def check_inverse_normal(mean: float, sd: float, probability: float, mode: str, claimed_x: float, tol: float = 1e-4) -> dict:
    dist = stats.norm(loc=mean, scale=sd)
    computed = dist.ppf(probability) if mode == "le" else dist.ppf(1 - probability)
    return {"computed_x": float(computed), "matches": bool(abs(computed - claimed_x) < tol)}


def check_linear_regression(
    x_values: list[float],
    y_values: list[float],
    claimed_slope: float,
    claimed_intercept: float,
    claimed_r: float | None = None,
    tol: float = 1e-4,
) -> dict:
    result = stats.linregress(np.asarray(x_values, dtype=float), np.asarray(y_values, dtype=float))
    checks = {
        "computed_slope": float(result.slope),
        "computed_intercept": float(result.intercept),
        "computed_r": float(result.rvalue),
        "slope_matches": bool(abs(result.slope - claimed_slope) < tol),
        "intercept_matches": bool(abs(result.intercept - claimed_intercept) < tol),
    }
    if claimed_r is not None:
        checks["r_matches"] = bool(abs(result.rvalue - claimed_r) < tol)
    return checks


def check_hypothesis_test(
    test_type: str,
    sample_mean: float,
    population_mean: float,
    sd: float,
    n: int,
    claimed_p_value: float,
    tol: float = 1e-4,
) -> dict:
    """`test_type`: "z" (known population sd) or "t" (sample sd, df = n-1)."""
    se = sd / np.sqrt(n)
    stat = (sample_mean - population_mean) / se
    if test_type == "z":
        p_value = 2 * (1 - stats.norm.cdf(abs(stat)))
    elif test_type == "t":
        p_value = 2 * (1 - stats.t.cdf(abs(stat), df=n - 1))
    else:
        return {"matches": None, "detail": f"Unknown test_type {test_type!r}"}
    return {
        "computed_statistic": float(stat),
        "computed_p_value": float(p_value),
        "matches": bool(abs(p_value - claimed_p_value) < tol),
    }
