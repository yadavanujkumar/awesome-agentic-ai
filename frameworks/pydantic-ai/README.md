# PydanticAI Guide

**PydanticAI** brings Pydantic-native type safety, dependency injection, and validated structured outputs to Python agents.

## Install

```bash
pip install pydantic-ai
```

## Minimal Example (v2 API)

```python
from pydantic import BaseModel
from pydantic_ai import Agent

class Answer(BaseModel):
    summary: str
    confidence: float

agent = Agent(
    "openai:gpt-4o-mini",
    output_type=Answer,
    system_prompt="Answer concisely with a confidence score between 0 and 1.",
)

result = agent.run_sync("What does A2A stand for in agentic AI?")
print(result.output)
```

## Migration Note
- Replace legacy `result_type=` with **`output_type=`**.
- Replace legacy `result.data` with **`result.output`**.
- Docs: https://ai.pydantic.dev/
