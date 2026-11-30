"""Check that every relative link in the Markdown files points to an existing file.

    python tests/test_links.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def broken_links() -> list[str]:
    errors = []
    for md in sorted(ROOT.glob("**/*.md")):
        if ".git" in md.parts:
            continue
        text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = unquote(target.split("#")[0])
            if not (md.parent / path).exists():
                errors.append(f"{md.relative_to(ROOT)} → {target}")
    return errors


def test_markdown_links():
    assert broken_links() == []


if __name__ == "__main__":
    errs = broken_links()
    print("\n".join(errs) or "all Markdown links OK")
    sys.exit(1 if errs else 0)
