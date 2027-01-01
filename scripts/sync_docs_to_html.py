"""Generate a single JSON catalog (docs-index.json) from repo Markdown docs.

Usage:
    python scripts/sync_docs_to_html.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["frameworks", "resources/cheat-sheets", "tutorials", "examples"]


def extract_title(md_path: Path) -> str:
    for line in md_path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip()
    return md_path.stem


def build_index() -> dict:
    catalog: dict[str, list[dict[str, str]]] = {}
    for section in SECTIONS:
        base = ROOT / section
        if not base.exists():
            continue
        entries = []
        for md_file in sorted(base.rglob("*.md")):
            rel = md_file.relative_to(ROOT).as_posix()
            entries.append({"title": extract_title(md_file), "path": rel})
        catalog[section] = entries
    return {"sections": catalog}


def main() -> None:
    out_path = ROOT / "docs-index.json"
    data = build_index()
    out_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    total = sum(len(items) for items in data["sections"].values())
    print(f"Wrote {out_path.relative_to(ROOT)} with {total} markdown entries.")


if __name__ == "__main__":
    main()
