import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.a2a_agent import A2AAgent


def test_agent_card_does_not_leak_internal_state():
    agent = A2AAgent("BillingAgent", "https://billing.example.com", ["invoice_lookup"])
    card = agent.get_agent_card()
    assert card["protocolVersion"] == "1.0.0"
    assert "invoice_lookup" in card["capabilities"]
    assert "system_prompt" not in card


def test_task_lifecycle_and_cancel_guard():
    agent = A2AAgent("BillingAgent", "https://billing.example.com", ["invoice_lookup"])
    assert agent.submit_task("t-1", "Check invoice #42")["status"] == "submitted"
    assert agent.complete_task("t-1", "Paid")["status"] == "completed"

    agent.submit_task("t-2", "Cancelable job")
    assert agent.cancel_task("t-2")["status"] == "canceled"
    try:
        agent.complete_task("t-2", "Should fail")
        raise AssertionError("Expected ValueError on completing canceled task")
    except ValueError:
        pass
