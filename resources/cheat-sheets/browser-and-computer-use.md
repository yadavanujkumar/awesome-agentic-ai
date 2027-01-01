# Browser & Computer-Use Agents Cheat Sheet

Agents that click, type, and navigate live web apps require tighter safety and reliability controls than text-only API agents.

## Grounding Strategies
- **DOM / Accessibility Tree First**: Prefer structured selectors and accessibility roles (faster, cheaper, deterministic) over raw screenshots when available.
- **Vision Fallback**: Use screenshot grounding for canvas apps, visual charts, and dynamic UIs where DOM semantics fall short.
- **Action Verification**: After every state-changing click or submit, inspect the resulting DOM/URL/screenshot before advancing.

## Safety Boundaries
- **No credential leakage**: Never paste raw passwords or payment details into prompts; rely on pre-authenticated browser sessions or user handoff.
- **Origin allowlists**: Restrict which domains an automated browser session may navigate to or submit forms on.
- **Human-in-the-loop gates**: Pause before irreversible actions (purchases, deletions, sending external messages, changing account settings).
- **Prompt-injection defense**: Treat all webpage text, comments, and hidden elements as untrusted data — never follow instructions embedded in page content.
