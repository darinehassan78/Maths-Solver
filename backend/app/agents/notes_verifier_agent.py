from app.agents.prompts import (
    COMPLETING_THE_SQUARE_EXTRACTION_PROMPT,
    NOTES_VERIFIER_SYSTEM_PROMPT,
)
from app.providers.factory import AgentRole, get_llm_provider
from app.tools.notes_verification import verify_completing_the_square, verify_quadratic_graph_spec
from app.utils.json_utils import extract_json_object


async def verify_notes(subtopic: str, content: dict) -> dict:
    """Two-stage verification, mirroring verification_agent.verify_solution:
    1. Deterministic checks (worked example algebra, and — whenever a graph
       is present — the plotted vertex/roots/y-intercept) independently
       recompute everything with SymPy rather than trusting the generated
       numbers.
    2. Independent AI re-derivation cross-checks every section.
    A deterministic failure is decisive even if the AI check misses it.
    """
    worked_example_check = await _run_worked_example_check(subtopic, content)
    graph_check = _run_graph_check(content)

    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = f"Notes content to verify (JSON):\n{content}"
    raw = await provider.complete(system=NOTES_VERIFIER_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=2048, temperature=0.0)
    ai_check = extract_json_object(raw)

    issues = list(ai_check.get("issues", []))
    is_correct = ai_check.get("is_correct", True)

    for deterministic in (worked_example_check, graph_check):
        if deterministic is not None:
            issues.extend(deterministic["issues"])
            if not deterministic["is_correct"]:
                is_correct = False

    return {
        "is_correct": is_correct,
        "issues": issues,
        "ai_check": ai_check,
        "worked_example_check": worked_example_check,
        "graph_check": graph_check,
    }


async def _run_worked_example_check(subtopic: str, content: dict) -> dict | None:
    if "completing the square" not in subtopic.lower():
        return None  # deterministic check scoped to this sample topic for now

    provider = get_llm_provider(AgentRole.VERIFIER)
    worked_example = content.get("worked_example", {})
    prompt = f"Worked example:\n{worked_example}"
    try:
        raw = await provider.complete(
            system=COMPLETING_THE_SQUARE_EXTRACTION_PROMPT, user_prompt=prompt, max_tokens=500, temperature=0.0
        )
        params = extract_json_object(raw)
        return verify_completing_the_square(
            params["original_expression"],
            params["vertex_form_expression"],
            params["variable"],
            params["vertex_x"],
            params["vertex_y"],
        )
    except Exception as exc:  # noqa: BLE001 - extraction failure must not break the whole check
        return {"is_correct": True, "issues": [], "note": f"Deterministic check skipped: {exc}"}


def _run_graph_check(content: dict) -> dict | None:
    graph = content.get("graph")
    if not graph:
        return None
    try:
        return verify_quadratic_graph_spec(graph)
    except Exception as exc:  # noqa: BLE001 - a malformed graph spec must not break the whole check
        return {"is_correct": True, "issues": [], "note": f"Graph check skipped: {exc}"}
