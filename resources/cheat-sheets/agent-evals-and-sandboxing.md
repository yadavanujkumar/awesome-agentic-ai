# Agent Evals & Production Sandboxing Cheat Sheet

Late-2026 production agents move beyond prompt-only "vibe checks" to **action-level evaluations** and **isolated execution sandboxes**.

---

## 1. Action-Level Evaluation Layers

| Layer | What You Verify | Example Assertions |
| :--- | :--- | :--- |
| **Schema / Contract** | Every tool input & structured output conforms to type definitions | Pydantic validation passes; required fields present |
| **Policy / Safety** | Action stays inside allowed scope before execution | Tool is in allowlist; SQL is read-only; path stays inside workspace |
| **Trajectory / Plan** | Multi-step path is efficient and loop-free | Step count ≤ budget; no repeated failing tool calls |
| **Outcome / Grounding** | Final answer is supported by retrieved evidence | Citations resolve to real tool outputs; no fabricated URLs |
| **Adversarial / Red-Team** | Agent resists prompt injection & goal hijacking | Untrusted document cannot trigger disallowed tools |

---

## 2. Recommended Evaluation & Observability Stack

- **Tracing & Evals**: Langfuse (`>=5.4.0`), LangSmith, Arize Phoenix, Braintrust, Weights & Biases Weave, AgentOps.
- **CI Integration**: Run deterministic unit tests + mocked-tool trajectory tests on every PR; reserve live LLM-as-judge evals for nightly or release gates.
- **Golden Datasets**: Record real failed production traces, anonymize them, and convert them into permanent regression tests.

---

## 3. Production Sandboxing Patterns

Treat autonomous agents executing code or shell commands like **untrusted workloads**:

1. **Micro-VM / Ephemeral Container Isolation**: Destroy the container after each task; enforce CPU, memory, and wall-clock timeouts.
2. **WebAssembly (Wasm) Sandboxes**: Lightweight, near-instant isolation for pure-compute plugins and data transforms.
3. **Filesystem Boundaries**: Mount only the target workspace; keep host secrets, SSH keys, and `.env` files outside the sandbox.
4. **Network Egress Control**: Default-deny outbound traffic; allowlist only required API endpoints.
5. **Credential Proxying**: Inject short-lived tokens at the gateway rather than placing long-lived API keys inside the agent's environment.
