"""Deterministic mathematics verification tools.

These functions back the "verification agent": rather than trusting the LLM's
own arithmetic/algebra, we re-derive or spot-check results with SymPy wherever
the claimed working is expressible symbolically. This is what lets the app
avoid ever "confidently inventing" a calculation result.

Security note: `sympify`/`parse_expr` normally accept a Python-eval-like
grammar, which is a code-injection risk if given attacker-controlled strings
(and these strings originate from LLM output derived from user questions, so
they are not trusted). We therefore always parse through `_safe_parse`, which
strips the builtins namespace and only exposes a fixed set of SymPy names.
"""
from __future__ import annotations

import math
import re

import sympy
from sympy import Eq, symbols
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

# convert_xor treats "^" as power (matching the LaTeX "^" every generated
# string also has to satisfy for KaTeX display, e.g. "x^2") rather than
# Python's bitwise XOR, which is never a legitimate meaning in this app's
# maths-expression context — so this is a strict superset of what already
# parsed, not a behaviour change for any existing "**"-based expression.
_TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application, convert_xor)

_SAFE_NAMES = {
    name: getattr(sympy, name)
    for name in (
        "sin", "cos", "tan", "asin", "acos", "atan", "sinh", "cosh", "tanh",
        "exp", "log", "ln", "sqrt", "Abs", "pi", "E", "I", "oo", "factorial",
        "Rational", "Integer", "Float", "Symbol", "symbols", "Matrix",
        "binomial", "gamma", "floor", "ceiling", "sec", "csc", "cot",
    )
}
# UK/IB spellings of the same functions (P3 writes cosec x and arcsin x).
_SAFE_NAMES.update(
    cosec=sympy.csc, arcsin=sympy.asin, arccos=sympy.acos, arctan=sympy.atan,
)


class MathParseError(ValueError):
    pass


def _safe_parse(expression: str):
    if not isinstance(expression, str) or not expression.strip():
        raise MathParseError("Empty expression")
    try:
        return parse_expr(
            expression,
            local_dict=dict(_SAFE_NAMES),
            global_dict={"__builtins__": {}},
            transformations=_TRANSFORMATIONS,
            evaluate=True,
        )
    except Exception as exc:  # noqa: BLE001 - surface as our own error type
        raise MathParseError(f"Could not parse {expression!r}: {exc}") from exc


def simplify_and_compare(expr_a: str, expr_b: str, *, tol: float = 1e-9) -> dict:
    """Checks whether two expressions are mathematically equivalent."""
    try:
        a, b = _safe_parse(expr_a), _safe_parse(expr_b)
        diff = sympy.simplify(sympy.nsimplify(a - b))
        if diff == 0:
            return {"equivalent": True, "detail": "Symbolic difference simplifies to 0."}
        numeric_diff = complex(diff.evalf())
        equivalent = abs(numeric_diff) < tol
        return {
            "equivalent": equivalent,
            "detail": f"Simplified difference: {diff}",
        }
    except MathParseError as exc:
        return {"equivalent": None, "detail": str(exc)}


def check_derivative(expr: str, variable: str, claimed_derivative: str) -> dict:
    try:
        var = symbols(variable)
        f = _safe_parse(expr)
        true_derivative = sympy.diff(f, var)
        claimed = _safe_parse(claimed_derivative)
        diff = sympy.simplify(true_derivative - claimed)
        correct = diff == 0
        return {
            "correct": correct,
            "computed_derivative": str(sympy.simplify(true_derivative)),
            "detail": "Matches" if correct else f"Discrepancy: {diff}",
        }
    except MathParseError as exc:
        return {"correct": None, "detail": str(exc)}


def check_integral(expr: str, variable: str, claimed_antiderivative: str) -> dict:
    """Verifies an antiderivative by differentiating it back and comparing
    to the original integrand (robust to the arbitrary constant of
    integration, which SymPy's `diff` naturally eliminates).
    """
    try:
        var = symbols(variable)
        integrand = _safe_parse(expr)
        claimed = _safe_parse(claimed_antiderivative)
        back_derivative = sympy.diff(claimed, var)
        diff = sympy.simplify(back_derivative - integrand)
        correct = diff == 0
        return {
            "correct": correct,
            "detail": "d/dx of claimed antiderivative matches the integrand"
            if correct
            else f"Discrepancy after differentiating claimed antiderivative: {diff}",
        }
    except MathParseError as exc:
        return {"correct": None, "detail": str(exc)}


def verify_equation_solution(equation: str, variable: str, candidate_solutions: list[str]) -> dict:
    """`equation` may be given as 'lhs = rhs' or as an expression implicitly
    equal to 0. Compares SymPy's own solve() output to the candidates,
    and independently substitutes each candidate back in as a cross-check.
    """
    try:
        var = symbols(variable)
        if "=" in equation and "==" not in equation:
            lhs_str, rhs_str = equation.split("=", 1)
            lhs, rhs = _safe_parse(lhs_str), _safe_parse(rhs_str)
            eq = Eq(lhs, rhs)
        else:
            eq = Eq(_safe_parse(equation), 0)

        true_solutions = sympy.solve(eq, var)
        substitution_results = []
        all_candidates_valid = True
        for candidate_str in candidate_solutions:
            candidate = _safe_parse(candidate_str)
            residual = sympy.simplify(eq.lhs - eq.rhs).subs(var, candidate)
            residual_val = sympy.simplify(residual)
            is_root = residual_val == 0
            if not is_root:
                try:
                    is_root = abs(complex(residual_val.evalf())) < 1e-9
                except Exception:  # noqa: BLE001
                    is_root = False
            if not is_root:
                # A rounded answer ("5.64" for 2^x = 50) never satisfies the
                # equation exactly: accept it when it is a true root rounded
                # to the number of decimal places it was given to.
                is_root = any(_rounds_to(s, candidate_str) for s in true_solutions)
            all_candidates_valid &= is_root
            substitution_results.append({"candidate": candidate_str, "satisfies_equation": is_root})

        return {
            "sympy_solutions": [str(s) for s in true_solutions],
            "candidate_checks": substitution_results,
            "all_candidates_valid": bool(all_candidates_valid),
            "candidate_set_matches_sympy": _solution_sets_match(true_solutions, candidate_solutions),
        }
    except MathParseError as exc:
        return {"error": str(exc)}


def _solution_sets_match(sympy_solutions: list, candidate_strs: list[str]) -> bool | None:
    try:
        candidates = [_safe_parse(c) for c in candidate_strs]
    except MathParseError:
        return None
    if len(sympy_solutions) != len(candidates):
        return False
    remaining = list(sympy_solutions)
    for cand, cand_str in zip(candidates, candidate_strs):
        match = next(
            (s for s in remaining if sympy.simplify(s - cand) == 0 or _rounds_to(s, cand_str)), None
        )
        if match is None:
            return False
        remaining.remove(match)
    return True


def _rounds_to(exact, candidate_str: str) -> bool:
    """True when `candidate_str` is a decimal (e.g. "5.64", "-0.250") that
    `exact` rounds to at that many decimal places. Only decimals count:
    a whole number like "6" must still match exactly."""
    m = re.fullmatch(r"\s*[-+]?\d*\.(\d+)\s*", candidate_str)
    if not m:
        return False
    try:
        value = complex(sympy.N(exact, 30))
        claimed = float(candidate_str)
    except Exception:  # noqa: BLE001 - not a plain number
        return False
    if abs(value.imag) > 1e-12:
        return False
    return abs(value.real - claimed) <= 0.5 * 10 ** -len(m.group(1)) + 1e-12


def evaluate_at(expr: str, variable_values: dict[str, float]) -> dict:
    """Evaluates `expr` at the given point, no expected value to compare
    against — used where the caller wants the raw number back (e.g. to
    check its sign for an inequality region), not a match/no-match verdict.
    """
    try:
        f = _safe_parse(expr)
        subs = {symbols(name): val for name, val in variable_values.items()}
        result = complex(f.evalf(subs=subs))
        if abs(result.imag) > 1e-9:
            return {"error": f"Non-real result: {result}"}
        return {"value": result.real}
    except MathParseError as exc:
        return {"error": str(exc)}


def numeric_substitution_check(expr: str, variable_values: dict[str, float], expected_value: float, tol: float = 1e-6) -> dict:
    """Substitutes numeric values into `expr` and compares to an expected result."""
    try:
        f = _safe_parse(expr)
        subs = {symbols(name): val for name, val in variable_values.items()}
        result = complex(f.evalf(subs=subs))
        matches = abs(result - expected_value) < tol or (
            math.isfinite(result.real) and abs(result.real - expected_value) < tol
        )
        return {"computed_value": result.real if abs(result.imag) < 1e-9 else str(result), "matches_expected": matches}
    except MathParseError as exc:
        return {"matches_expected": None, "detail": str(exc)}


def domain_check(expr: str, variable: str, candidate_value: str) -> dict:
    """Flags common domain issues: division by zero, negative under an even
    root, log of non-positive, at the candidate value.
    """
    try:
        var = symbols(variable)
        f = _safe_parse(expr)
        candidate = _safe_parse(candidate_value)
        issues = []

        denominators = sympy.denom(sympy.together(f))
        if denominators != 1:
            if sympy.simplify(denominators.subs(var, candidate)) == 0:
                issues.append("Denominator is zero at this value (undefined).")

        for node in sympy.preorder_traversal(f):
            if isinstance(node, sympy.log):
                arg_val = sympy.simplify(node.args[0].subs(var, candidate))
                if arg_val.is_real and arg_val <= 0:
                    issues.append(f"log() argument is non-positive ({arg_val}) at this value.")
            if isinstance(node, sympy.Pow) and node.exp == sympy.Rational(1, 2):
                base_val = sympy.simplify(node.base.subs(var, candidate))
                if base_val.is_real and base_val < 0:
                    issues.append(f"Square root of a negative value ({base_val}) at this value.")

        return {"in_domain": len(issues) == 0, "issues": issues}
    except MathParseError as exc:
        return {"in_domain": None, "detail": str(exc)}
