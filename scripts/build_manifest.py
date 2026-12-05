#!/usr/bin/env python3
"""Create or verify SHA-256 checksums for every tracked repository file."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "BUNDLE_MANIFEST.sha256"
EXCLUDED_DIRS = {".git", "__pycache__", ".venv"}

def calculate() -> str:
    lines = []
    for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and p != MANIFEST):
        if any(part in EXCLUDED_DIRS for part in path.relative_to(ROOT).parts):
            continue
        normalized = path.read_bytes().replace(b"\r\n", b"\n")
        digest = hashlib.sha256(normalized).hexdigest()
        lines.append(f"{digest}  {path.relative_to(ROOT).as_posix()}")
    return "\n".join(lines) + "\n"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="write/update BUNDLE_MANIFEST.sha256")
    group.add_argument("--check", action="store_true", help="verify the existing manifest")
    args = parser.parse_args()
    expected = calculate()
    if args.write:
        MANIFEST.write_text(expected, encoding="utf-8", newline="\n")
        print(f"WROTE: {len(expected.splitlines())} file checksums")
        return 0
    actual = MANIFEST.read_text(encoding="utf-8") if MANIFEST.exists() else ""
    if actual != expected:
        print("FAIL: BUNDLE_MANIFEST.sha256 is missing or stale; run python scripts/build_manifest.py --write", file=sys.stderr)
        return 1
    print(f"PASS: {len(expected.splitlines())} file checksums match")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
