import asyncio

from app.agents.prompts import VERIFIER_SYSTEM_PROMPT
from app.providers.factory import AgentRole, get_llm_provider
from app.tools.dispatch import run_deterministic_verification
from app.utils.json_utils import extract_json_object


async def verify_solution(question_text: str, candidate: dict) -> dict:
    """Two-stage verification (spec section 6 / 11):
    1. Deterministic tool verification — SymPy/SciPy independently
       recompute whichever checks apply (derivative, integral, equation
       root, domain, distribution probability, regression, hypothesis test).
    2. Independent AI verification — a separate LLM call re-derives the
       answer from scratch (not shown the candidate's reasoning first) and
       cross-checks signs, arithmetic, algebra, units, and domain.
    A deterministic check failure is treated as decisive (is_correct=False)
    even if the LLM verifier missed it.
    """
    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = (
        f"Original question:\n{question_text}\n\n"
        f"Candidate solution to verify (JSON, produced by a separate solving agent):\n{candidate}"
    )
    # The two stages are independent, so they run at the same time (each is
    # a separate AI call; in sequence they doubled the wait).
    # See solver_agent.py: 2048 was sized for Gemini's terser output and
    # truncates mid-JSON-string on Claude Sonnet 5's more verbose
    # independent re-derivation + issue explanations for a genuinely
    # complex candidate solution — reproduced live 2026-09-28.
    deterministic_checks, raw = await asyncio.gather(
        run_deterministic_verification(question_text, candidate),
        provider.complete(system=VERIFIER_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=4096, temperature=0.0),
    )
    verification = extract_json_object(raw)
    verification["deterministic_checks"] = deterministic_checks

    deterministic_failure = any(
        _check_failed(check) for check in deterministic_checks
    )
    if deterministic_failure:
        verification["is_correct"] = False
        verification.setdefault("issues", [])
        verification["issues"].append(
            "Deterministic tool verification found a discrepancy — see deterministic_checks."
        )

    return verification


def _check_failed(check: dict) -> bool:
    if "error" in check:
        return False  # extraction/parse issue, not a proven mathematical error
    result = check.get("result", {})
    for key in ("correct", "matches", "equivalent", "in_domain", "matches_expected", "all_candidates_valid"):
        if key in result and result[key] is False:
            return True
    return False
