"""Minimal A2A 1.0.0 opaque agent with Agent Card discovery and task lifecycle."""

from typing import Any, Dict


class A2AAgent:
    """Exposes capabilities via an Agent Card without leaking internal prompts or tools."""

    def __init__(self, name: str, url: str, capabilities: list[str]) -> None:
        self.name = name
        self.url = url
        self.capabilities = capabilities
        self._tasks: Dict[str, Dict[str, Any]] = {}

    def get_agent_card(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "protocolVersion": "1.0.0",
            "url": self.url,
            "modalities": ["text", "json"],
            "capabilities": list(self.capabilities),
        }

    def submit_task(self, task_id: str, instruction: str) -> Dict[str, Any]:
        task = {"id": task_id, "status": "submitted", "instruction": instruction, "output": None}
        self._tasks[task_id] = task
        return dict(task)

    def complete_task(self, task_id: str, output: str) -> Dict[str, Any]:
        task = self._tasks[task_id]
        if task["status"] == "canceled":
            raise ValueError(f"Task '{task_id}' was already canceled")
        task["status"] = "completed"
        task["output"] = output
        return dict(task)

    def cancel_task(self, task_id: str) -> Dict[str, Any]:
        task = self._tasks[task_id]
        task["status"] = "canceled"
        return dict(task)
