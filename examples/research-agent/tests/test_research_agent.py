import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.research_agent import ResearchAgent


def test_conduct_research_returns_structured_report():
    agent = ResearchAgent()
    report = agent.conduct_research("Model Context Protocol")
    assert report["topic"] == "Model Context Protocol"
    assert report["sources_count"] == 3
    assert "# Research Report: Model Context Protocol" in report["report_markdown"]
    assert "2602.1001" not in report["report_markdown"]
