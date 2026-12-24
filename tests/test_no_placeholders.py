"""Published pages do not show placeholder text to readers."""

import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
PLACEHOLDER = re.compile(r"^\s*(?:[-*]\s+)?(?:TODO|TBD)\s*$", re.MULTILINE)


def test_pages_have_no_placeholder_lines() -> None:
    pages = sorted(DOCS.rglob("*.md"))
    assert pages
    found = [
        page.relative_to(DOCS).as_posix()
        for page in pages
        if PLACEHOLDER.search(page.read_text(encoding="utf-8"))
    ]
    assert found == []
