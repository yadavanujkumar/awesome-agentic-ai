# Tutorial 5: Production Monitoring, Evals & Debugging

## Learning Objectives
- Instrument agents with immutable traces (prompts, tool calls, latencies, token cost).
- Replace "vibe checks" with deterministic action-level and trajectory evaluations in CI.
- Detect runaway loops, disallowed tool calls, and fabricated citations automatically.

## Hands-On Lab
1. Run the deterministic trajectory evaluator: [examples/evals-demo/](../../../examples/evals-demo/)
2. Review [agent-evals-and-sandboxing.md](../../../resources/cheat-sheets/agent-evals-and-sandboxing.md) and [production-post-mortems.md](../../../resources/cheat-sheets/production-post-mortems.md).
3. Wire tracing to **Langfuse (`>=5.4.0`)**, **LangSmith**, **Arize Phoenix**, **Braintrust**, or **OpenTelemetry**.
