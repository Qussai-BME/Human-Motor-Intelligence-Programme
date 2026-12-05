#!/usr/bin/env python3
"""Check relative links in Markdown files without third-party dependencies."""
from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
BAD_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")

def main() -> int:
    errors: list[str] = []
    checked = 0
    for markdown in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".venv", "__pycache__"} for part in markdown.parts):
            continue
        text = markdown.read_text(encoding="utf-8", errors="replace")
        # Remove fenced code blocks to avoid treating examples as active links.
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for raw in LINK_RE.findall(text):
            target = raw.strip().split()[0].strip("<>")
            if not target or target.startswith(BAD_SCHEMES) or target.startswith("#"):
                continue
            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue
            checked += 1
            local = (markdown.parent / path_part).resolve()
            try:
                local.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not local.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: missing local target: {target}")
    if errors:
        for item in errors:
            print(f"FAIL: {item}", file=sys.stderr)
        return 1
    print(f"PASS: {checked} relative Markdown links checked; no missing or escaping targets.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
