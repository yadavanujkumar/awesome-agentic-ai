"""Checkpointed human-in-the-loop (HITL) workflow gate for sensitive agent actions."""

from typing import Any, Dict, Set


class ApprovalWorkflow:
    def __init__(self, sensitive_actions: Set[str] | None = None) -> None:
        self.sensitive_actions = sensitive_actions or {"delete_file", "send_email", "charge_card"}
        self.checkpoints: Dict[str, Dict[str, Any]] = {}

    def propose(self, run_id: str, action: str, params: Dict[str, Any]) -> Dict[str, Any]:
        if action in self.sensitive_actions:
            state = {"run_id": run_id, "action": action, "params": params, "status": "awaiting_approval"}
            self.checkpoints[run_id] = state
            return dict(state)
        state = {"run_id": run_id, "action": action, "params": params, "status": "executed"}
        self.checkpoints[run_id] = state
        return dict(state)

    def resume(self, run_id: str, approved: bool) -> Dict[str, Any]:
        state = self.checkpoints[run_id]
        if state["status"] != "awaiting_approval":
            raise ValueError(f"Run '{run_id}' is not awaiting approval")
        state["status"] = "executed" if approved else "rejected"
        return dict(state)
