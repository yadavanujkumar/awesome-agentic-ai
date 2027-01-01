# Tutorial 2: Advanced Framework Patterns

## Learning Objectives
- Compare when to use **LangGraph v1+**, **Microsoft Agent Framework 1.0**, **Google ADK**, **OpenAI Agents SDK**, **CrewAI**, and **PydanticAI v2**.
- Migrate legacy patterns cleanly (`create_react_agent` → `create_agent`, `result_type`/`result.data` → `output_type`/`result.output`, `pyautogen` → MAF).

## Recommended Decision Matrix
- **Durable stateful workflows & HITL** → [LangGraph](../../../frameworks/langgraph/)
- **Strict typed outputs in Python** → [PydanticAI v2](../../../frameworks/pydantic-ai/)
- **Role-based business crews** → [CrewAI](../../../frameworks/crewai/)
- **Enterprise .NET / Python multi-agent** → [Microsoft Agent Framework](../../../frameworks/microsoft-agent-framework/)
- **Multi-language / Gemini cloud stack** → [Google ADK](../../../frameworks/google-adk/)
- **OpenAI Responses API + handoffs** → [OpenAI Agents SDK](../../../frameworks/openai-agents/)

## Hands-On Lab
- Try the checkpointed approval gate: [examples/hitl-workflow/](../../../examples/hitl-workflow/)
- Compare the framework cheat sheet: [framework-comparison.md](../../../resources/cheat-sheets/framework-comparison.md)
