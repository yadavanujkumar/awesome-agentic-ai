# LangGraph Guide

**LangGraph** is the recommended orchestration engine for durable, stateful agent workflows with explicit graph control, checkpointing, streaming, and human-in-the-loop interrupts.

## Install

```bash
pip install langchain langchain-openai langgraph
```

## Minimal Example (v1+ API)

```python
from langchain.agents import create_agent
from langchain_core.tools import tool

@tool
def get_status(service: str) -> str:
    """Return service health status."""
    return f"{service}: healthy"

agent = create_agent(
    model="openai:gpt-4o-mini",
    tools=[get_status],
    system_prompt="Check service status concisely.",
)

result = agent.invoke({"messages": [("user", "Is auth healthy?")]})
print(result["messages"][-1].content)
```

## Migration Note
- Replace deprecated `from langgraph.prebuilt import create_react_agent` with **`from langchain.agents import create_agent`**.
- Docs: https://langchain-ai.github.io/langgraph/
