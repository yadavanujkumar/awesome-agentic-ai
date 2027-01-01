# OWASP Agentic AI Security Cheat Sheet (2026)

A practical defense guide aligned with the **OWASP Top 10 for Agentic Applications (ASI01–ASI10)** and the **OWASP Agentic Skills Top 10 (AST10)**.

---

## 1. OWASP Top 10 for Agentic Applications (ASI)

| ID | Risk | Concrete Mitigation |
| :--- | :--- | :--- |
| **ASI01** | **Agent Goal Hijack** | Isolate untrusted inputs (web/email/RAG) from system instructions; validate goals/actions before side effects. |
| **ASI02** | **Tool Misuse & Exploitation** | Enforce strict JSON schemas, least-privilege allowlists, and rate limits per tool. |
| **ASI03** | **Identity & Privilege Abuse** | Propagate scoped user tokens (OAuth 2.0 + RFC 8707); never grant agents blanket service-account permissions. |
| **ASI04** | **Agentic Supply Chain** | Pin MCP server and tool versions, verify signed Agent Cards, audit third-party skill bundles. |
| **ASI05** | **Unexpected Code Execution (RCE)** | Execute generated code only inside ephemeral micro-containers or WebAssembly (Wasm) sandboxes. |
| **ASI06** | **Memory & Context Poisoning** | Partition vector/long-term memory per tenant; sanitize and TTL-expire persisted memories. |
| **ASI07** | **Insecure Multi-Agent Messaging** | Authenticate inter-agent messages (mTLS/JWT) and treat peer agent outputs as untrusted data. |
| **ASI08** | **Cascading Failures** | Enforce step budgets, timeouts, circuit breakers, and idempotency keys on tool calls. |
| **ASI09** | **Human-Agent Trust Exploitation** | Require explicit human-in-the-loop approval for irreversible or financial actions; display exact diffs/params. |
| **ASI10** | **Rogue / Unaudited Agents** | Log full immutable traces (prompts, tool calls, inputs/outputs, actor IDs) with OpenTelemetry / Langfuse. |

---

## 2. OWASP Agentic Skills Top 10 (AST10)

Reusable natural-language **agent skills** (instruction bundles that tell an agent how to orchestrate tools) create an intermediate attack surface separate from MCP transport security:

- Review every skill file (`SKILL.md`, prompt templates, scripts) before trusting it in production.
- Watch for hidden prompt injections, exfiltration instructions, and overbroad tool requests.
- Apply **zero-trust egress** — a documentation or formatting skill should never have outbound network or shell access.
- Track skill provenance and checksums in version control, just like software dependencies.

---

## 3. Production Hardening Checklist

- [ ] No raw `eval()` / `exec()` / unsandboxed shell execution on model output
- [ ] Every external tool call passes Pydantic/JSON Schema validation + allowlist check
- [ ] Per-user scoped credentials (no shared admin API keys inside agent containers)
- [ ] Ephemeral sandbox with restricted network egress & read-only root FS for code execution
- [ ] Human approval gate for destructive writes, deployments, emails, and payments
- [ ] Immutable audit traces exported to Langfuse, Phoenix, Weave, or OpenTelemetry collector
