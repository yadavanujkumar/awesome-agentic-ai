"""Deterministic action-level & trajectory evaluation helpers for AI agents."""

from typing import Dict, List, Set


def evaluate_trajectory(
    steps: List[Dict[str, str]],
    allowed_tools: Set[str],
    max_steps: int,
    retrieved_urls: Set[str],
    cited_urls: Set[str],
) -> Dict[str, object]:
    failures: List[str] = []

    if len(steps) > max_steps:
        failures.append(f"Step budget exceeded: {len(steps)} > {max_steps}")

    for idx, step in enumerate(steps, 1):
        tool = step.get("tool", "")
        if tool not in allowed_tools:
            failures.append(f"Step {idx} used disallowed tool: '{tool}'")

    ungrounded = cited_urls - retrieved_urls
    if ungrounded:
        failures.append(f"Ungrounded citations detected: {sorted(ungrounded)}")

    return {"passed": not failures, "failures": failures}
