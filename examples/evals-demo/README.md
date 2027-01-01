# Agent Trajectory & Safety Evals Demo

Minimal deterministic evaluation harness verifying:
- Step budgets (anti-loop guard)
- Tool allowlists (OWASP ASI02)
- Citation grounding (no fabricated URLs)

## Run Tests
```bash
pytest tests/ -v
```
