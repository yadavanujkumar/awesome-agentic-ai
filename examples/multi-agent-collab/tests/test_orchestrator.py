import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.orchestrator import MultiAgentOrchestrator


def test_orchestrator_runs_all_planned_steps():
    orchestrator = MultiAgentOrchestrator()
    result = orchestrator.run_collaboration("Build an evaluation pipeline")
    assert result["status"] == "completed"
    assert result["total_steps"] == 3
    assert len(result["trace"]) == 3
    assert all(entry["review"]["approved"] for entry in result["trace"])
