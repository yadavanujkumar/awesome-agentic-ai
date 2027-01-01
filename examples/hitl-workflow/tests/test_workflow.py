import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.workflow import ApprovalWorkflow


def test_safe_action_executes_immediately():
    wf = ApprovalWorkflow()
    res = wf.propose("r1", "read_file", {"path": "README.md"})
    assert res["status"] == "executed"


def test_sensitive_action_pauses_until_human_decision():
    wf = ApprovalWorkflow()
    paused = wf.propose("r2", "delete_file", {"path": "prod.db"})
    assert paused["status"] == "awaiting_approval"

    resumed = wf.resume("r2", approved=False)
    assert resumed["status"] == "rejected"

    wf.propose("r3", "send_email", {"to": "ops@example.com"})
    assert wf.resume("r3", approved=True)["status"] == "executed"
