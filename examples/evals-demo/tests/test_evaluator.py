import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.evaluator import evaluate_trajectory


def test_clean_trajectory_passes():
    result = evaluate_trajectory(
        steps=[{"tool": "search"}, {"tool": "summarize"}],
        allowed_tools={"search", "summarize"},
        max_steps=5,
        retrieved_urls={"https://example.com/a"},
        cited_urls={"https://example.com/a"},
    )
    assert result["passed"] is True
    assert result["failures"] == []


def test_catches_disallowed_tool_budget_and_fake_citations():
    result = evaluate_trajectory(
        steps=[{"tool": "search"}, {"tool": "shell_exec"}, {"tool": "summarize"}],
        allowed_tools={"search", "summarize"},
        max_steps=2,
        retrieved_urls={"https://example.com/a"},
        cited_urls={"https://example.com/fabricated"},
    )
    assert result["passed"] is False
    assert len(result["failures"]) == 3
