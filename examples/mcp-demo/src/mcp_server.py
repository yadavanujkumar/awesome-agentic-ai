"""Minimal stateless MCP server handler following the 2026-07-28 pattern."""

from typing import Any, Callable, Dict, Tuple


class StatelessMCPServer:
    """Routes stateless MCP requests using HTTP headers (Mcp-Method, Mcp-Name)."""

    def __init__(self) -> None:
        self._tools: Dict[str, Tuple[Dict[str, Any], Callable[[Dict[str, Any]], Any]]] = {}

    def register_tool(
        self,
        name: str,
        description: str,
        input_schema: Dict[str, Any],
        handler: Callable[[Dict[str, Any]], Any],
    ) -> None:
        self._tools[name] = (
            {"name": name, "description": description, "inputSchema": input_schema},
            handler,
        )

    def handle_request(self, headers: Dict[str, str], payload: Dict[str, Any]) -> Tuple[int, Dict[str, Any]]:
        method = headers.get("Mcp-Method", "")
        if method == "tools/list":
            return 200, {
                "cacheControl": "public, max-age=300",
                "tools": [spec for spec, _ in self._tools.values()],
            }

        if method == "tools/call":
            tool_name = headers.get("Mcp-Name") or payload.get("name", "")
            if tool_name not in self._tools:
                return 404, {"error": f"Tool '{tool_name}' is not registered or allowed"}
            _, handler = self._tools[tool_name]
            args = payload.get("arguments", {})
            return 200, {"tool": tool_name, "result": handler(args)}

        return 400, {"error": f"Unsupported Mcp-Method: '{method}'"}
