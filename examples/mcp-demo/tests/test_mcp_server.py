import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.mcp_server import StatelessMCPServer


def _build_server() -> StatelessMCPServer:
    srv = StatelessMCPServer()
    srv.register_tool(
        name="add_numbers",
        description="Add two numbers",
        input_schema={"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}}},
        handler=lambda args: args["a"] + args["b"],
    )
    return srv


def test_list_tools_is_cacheable():
    srv = _build_server()
    status, body = srv.handle_request({"Mcp-Method": "tools/list"}, {})
    assert status == 200
    assert "max-age=" in body["cacheControl"]
    assert body["tools"][0]["name"] == "add_numbers"


def test_call_registered_and_unregistered_tool():
    srv = _build_server()
    status, body = srv.handle_request(
        {"Mcp-Method": "tools/call", "Mcp-Name": "add_numbers"},
        {"arguments": {"a": 12, "b": 30}},
    )
    assert status == 200
    assert body["result"] == 42

    bad_status, _ = srv.handle_request({"Mcp-Method": "tools/call", "Mcp-Name": "rm_rf"}, {})
    assert bad_status == 404
