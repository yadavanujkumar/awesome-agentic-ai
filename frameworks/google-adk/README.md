# Google Agent Development Kit (ADK) Guide

**Google ADK** is a code-first, multi-language framework (Python, TypeScript, Go, Java, Kotlin) for building, debugging, evaluating, and deploying agentic systems. It pairs naturally with the unified **`google-genai`** SDK and Gemini/Vertex AI, while remaining model-agnostic.

## Install

```bash
pip install google-genai google-adk
```

## Minimal `google-genai` Client

```python
from google import genai

client = genai.Client()  # Reads GEMINI_API_KEY
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Summarize the benefits of MCP.",
)
print(response.text)
```

## Migration Note
- Do **not** use deprecated `google-generativeai`; always install `google-genai`.
- Docs: https://adk.dev/
