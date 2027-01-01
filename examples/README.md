# Examples

Real-world Agentic AI project blueprints and runnable pattern implementations.

## Included Example Directories

- **[personal-assistant](./personal-assistant/)**: Multi-tool personal assistant with calendar, email triage, task management, research tools, memory, and unit tests.
- **[coding-agent](./coding-agent/)**: Autonomous SWE / Devin-style coding agent featuring code generation, AST syntax validation, and CodeRabbit-style automated review.
- **[research-agent](./research-agent/)**: Autonomous multi-step research agent with question decomposition, evidence gathering, citation tracking, and report synthesis.
- **[multi-agent-collab](./multi-agent-collab/)**: Hierarchical multi-agent team collaboration with Planner, Worker, and Reviewer agents.
- **[agent-patterns-2026](./agent-patterns-2026/)**: Production type-safe agent schemas with PydanticAI and full `.env.example` configurations.
- **[agent-patterns-march-2026](./agent-patterns-march-2026/)**: Historical archive of early 2026 patterns and benchmarks.
- **[mcp-demo](./mcp-demo/)**: Stateless MCP `2026-07-28` request handler with header routing and unit tests.
- **[a2a-demo](./a2a-demo/)**: A2A `1.0.0` Agent Card discovery and task lifecycle state machine with unit tests.
- **[hitl-workflow](./hitl-workflow/)**: Checkpointed human-in-the-loop approval gate demo with unit tests.
- **[evals-demo](./evals-demo/)**: Deterministic trajectory, tool-allowlist, and citation-grounding evaluator with unit tests.

## Framework & Test Coverage

Runnable blueprint projects (`personal-assistant`, `coding-agent`, `research-agent`, `multi-agent-collab`) include source code (`src/`), demo scripts (`examples/`), `requirements.txt`, and unit tests (`tests/`). Pattern directories (`agent-patterns-2026`, `agent-patterns-march-2026`) provide standalone reference code and historical documentation:

- **LangChain / LangGraph**: Tool calling, checkpointing, and structured outputs
- **PydanticAI (v2)**: Strict type safety and schema validation (`output_type` / `result.output`)
- **Hierarchical Collaboration**: Planner / Worker / Reviewer multi-agent orchestration
- **Devin / SWE Patterns**: Code generation with AST-based security & quality checks

## Getting Started

1. Open an example directory:
   ```bash
   cd examples/personal-assistant
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the demonstration:
   ```bash
   python examples/basic_usage.py
   ```

## Contributing

Want to add your own example? See [../CONTRIBUTING.md](../CONTRIBUTING.md).
