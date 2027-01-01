import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.coding_agent import CodingAgent


def test_ast_review_flags_eval_and_debug_and_bare_except():
    agent = CodingAgent()
    bad_code = (
        "def run(x):\n"
        "    try:\n"
        "        return eval(x)\n"
        "    except:\n"
        "        app.run(debug=True)\n"
    )
    report = agent.review_code(bad_code)
    assert report["status"] == "completed"
    severities = {f["severity"] for f in report["findings"]}
    assert "critical" in severities
    assert "major" in severities
    assert "minor" in severities


def test_ast_review_ignores_eval_in_comment_or_string():
    agent = CodingAgent()
    safe_code = '# Do not call eval(x)\nmsg = "debug=True"\nprint(msg)\n'
    report = agent.review_code(safe_code)
    assert report["status"] == "completed"
    assert len(report["findings"]) == 1
    assert report["findings"][0]["severity"] == "info"
