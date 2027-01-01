# Context & Cost Engineering Cheat Sheet

Agentic loops multiply token usage quickly — one runaway loop can burn 20x the cost of a single completion. Control context and spend by design.

## Core Levers

1. **Prompt Caching**: Put static system prompts, tool schemas, and reference docs first so providers cache the prefix (often 70–90% cheaper on repeated reads).
2. **Model Routing / Cascades**: Use fast, low-cost models for classification, extraction, and simple tool calls; escalate only ambiguous or high-complexity steps to reasoning models.
3. **Context Compaction**: Summarize old tool outputs and intermediate thoughts once they are no longer needed verbatim; keep raw large payloads out of the message history by storing artifacts by ID.
4. **Hard Budgets**: Enforce per-run limits on `max_steps`, `max_tokens`, `max_tool_calls`, and wall-clock timeout.
5. **Tool Output Pruning**: Truncate huge JSON/HTML responses at the tool boundary before returning them to the model.
6. **Observability**: Track cost per successful task (not just cost per token) in Langfuse, Helicone, or OpenTelemetry.
