"""Bridges the LLM's candidate solution to the deterministic verification
tools (SymPy/NumPy/SciPy). A small, cheap LLM call extracts structured
parameters ("what does this solution actually claim, numerically?") from the
candidate's free-text working; a fixed Python dispatcher then runs the
matching deterministic check. The dispatcher itself never trusts the LLM for
the arithmetic — only for identifying *which* check applies and *what the
inputs were*, which is then independently recomputed.
"""
from app.agents.prompts import TOOL_VERIFICATION_EXTRACTION_PROMPT
from app.providers.factory import AgentRole, get_llm_provider
from app.tools import stats_tools, sympy_tools
from app.utils.json_utils import extract_json_object

_DISPATCH_TABLE = {
    "derivative": lambda p: sympy_tools.check_derivative(p["expr"], p["variable"], p["claimed_derivative"]),
    "integral": lambda p: sympy_tools.check_integral(p["expr"], p["variable"], p["claimed_antiderivative"]),
    "equation_solution": lambda p: sympy_tools.verify_equation_solution(
        p["equation"], p["variable"], p["candidate_solutions"]
    ),
    "expression_equivalence": lambda p: sympy_tools.simplify_and_compare(p["expr_a"], p["expr_b"]),
    "domain_check": lambda p: sympy_tools.domain_check(p["expr"], p["variable"], p["candidate_value"]),
    "binomial_probability": lambda p: stats_tools.check_binomial_probability(
        p["n"], p["p"], p["k"], p["mode"], p["claimed_value"]
    ),
    "normal_probability": lambda p: stats_tools.check_normal_probability(
        p["mean"], p["sd"], p["x"], p["mode"], p["claimed_value"]
    ),
    "linear_regression": lambda p: stats_tools.check_linear_regression(
        p["x_values"], p["y_values"], p["claimed_slope"], p["claimed_intercept"], p.get("claimed_r")
    ),
    "hypothesis_test": lambda p: stats_tools.check_hypothesis_test(
        p["test_type"], p["sample_mean"], p["population_mean"], p["sd"], p["n"], p["claimed_p_value"]
    ),
}


async def run_deterministic_verification(question_text: str, candidate: dict) -> list[dict]:
    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = (
        f"Question:\n{question_text}\n\n"
        f"Candidate solution (topic: {candidate.get('topic')}, final_answer: "
        f"{candidate.get('final_answer')}):\n{candidate}"
    )
    try:
        raw = await provider.complete(
            system=TOOL_VERIFICATION_EXTRACTION_PROMPT, user_prompt=prompt, max_tokens=1200, temperature=0.0
        )
        data = extract_json_object(raw)
    except Exception as exc:  # noqa: BLE001 - extraction failure must not break verification
        return [{"check_type": None, "error": f"Parameter extraction failed: {exc}"}]

    results = []
    for check in data.get("checks", []):
        check_type = check.get("check_type")
        params = check.get("params", {})
        if not check_type or check_type not in _DISPATCH_TABLE:
            continue
        try:
            outcome = _DISPATCH_TABLE[check_type](params)
            results.append({"check_type": check_type, "params": params, "result": outcome})
        except Exception as exc:  # noqa: BLE001 - SymPy/NumPy/SciPy raise many exception
            # types (NotImplementedError for equations they can't solve symbolically,
            # PolynomialError, etc.) for legitimately unsolvable inputs. Any one of these
            # is an optional cross-check, not the solution itself — it must degrade to
            # "this check couldn't run" rather than 500 the whole /api/solve request.
            results.append({"check_type": check_type, "params": params, "error": str(exc)})
    return results
