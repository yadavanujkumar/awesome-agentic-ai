# Smolagents Guide

**Smolagents** is Hugging Face's minimalist framework for lightweight code-agents, rapid prototyping, and local/open-weight models.

## Install

```bash
pip install smolagents>=1.26.2
```

## Security Note
When using `CodeAgent`, always execute generated Python inside a restricted sandbox (Docker, E2B, or WebAssembly) rather than on the host machine.
- Docs: https://huggingface.co/docs/smolagents
