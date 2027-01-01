# Agent Memory Architectures Cheat Sheet

Production agents separate memory by lifetime, scope, and mutability to stay accurate without leaking context across users or poisoning future runs.

## Memory Types

| Type | Scope | Lifetime | Typical Store |
| :--- | :--- | :--- | :--- |
| **Working / Short-Term** | Current turn / task | Minutes | In-memory message list, graph state |
| **Checkpointed Session** | Single thread / workflow | Hours–days | Postgres, Redis, SQLite (LangGraph checkpointer) |
| **Semantic / Knowledge** | Org or domain | Persistent | Vector + keyword hybrid index (RAG) |
| **Episodic** | User or task history | Weeks–months | Mem0, Zep, structured event log |
| **Procedural** | Agent behavior | Versioned | Git-tracked `SKILL.md`, system prompts, tool specs |

## Hardening Rules (OWASP ASI06)
- **Partition by tenant & user ID** on every read and write query.
- **Treat retrieved memory as untrusted data**, never as privileged system instructions.
- **Apply TTL and provenance metadata** (source, timestamp, confidence) so stale or poisoned facts can be expired or audited.
- **Gate long-term memory writes** — validate structured facts rather than blindly appending raw tool outputs.
