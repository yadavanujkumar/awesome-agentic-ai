# Tutorial 1: Multi-Agent Communication (MCP & A2A)

## Learning Objectives
- Understand the split between **MCP** (agent-to-tool, vertical) and **A2A** (agent-to-agent, horizontal).
- Implement stateless MCP tool routing with `Mcp-Method` / `Mcp-Name` headers.
- Expose an opaque peer agent via an A2A `1.0.0` Agent Card and task lifecycle.

## Hands-On Labs
1. Run the stateless MCP demo: [examples/mcp-demo/](../../../examples/mcp-demo/)
2. Run the A2A Agent Card & task lifecycle demo: [examples/a2a-demo/](../../../examples/a2a-demo/)
3. Review the full protocol reference: [communication-protocols.md](../../../resources/cheat-sheets/communication-protocols.md)

## Security Check
- Validate every tool call schema and allowlist (OWASP ASI02).
- Never leak system prompts, memory, or credentials in an Agent Card.
- Authenticate cross-agent calls with scoped tokens (RFC 8707 / mTLS).
