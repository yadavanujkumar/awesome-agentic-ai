# Production Agent Post-Mortems & Failure Modes

Common real-world failure modes in agentic systems and the engineering controls that prevent them.

| Failure Mode | Root Cause | Prevention |
| :--- | :--- | :--- |
| **Infinite Retry Loop** | Tool returns vague error; model retries identical args until timeout | Cap `max_steps`, detect repeated `(tool, args)` hashes, return structured actionable errors |
| **Silent Partial Failure** | Sub-agent swallows exception and reports "completed" | Require typed output schemas with explicit `status`, `error`, and `evidence` fields |
| **Hallucinated Citations** | Model invents URLs or IDs not present in tool output | Programmatically verify every cited ID/URL appears verbatim in retrieved tool results |
| **Cross-User Data Leak** | Shared vector index or global memory missing tenant filter | Mandatory `tenant_id` scoping enforced at the storage adapter, never via prompt |
| **Indirect Prompt Injection** | Email/PDF/webpage tells agent to call exfiltration tool | Least-privilege tool allowlists + human approval on outbound/destructive actions |
| **Runaway Token Bill** | Unbounded tool payloads re-sent on every loop turn | Truncate tool outputs, compact old turns, enforce per-run token budgets |
