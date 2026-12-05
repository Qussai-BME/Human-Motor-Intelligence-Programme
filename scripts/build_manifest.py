
#!/usr/bin/env python3
"""Create or verify SHA-256 checksums for every tracked repository file."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "BUNDLE_MANIFEST.sha256"


def tracked_files() -> list[Path]:
    """Return Git-tracked files, excluding the manifest itself."""
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )

    paths = [
        ROOT / item.decode("utf-8")
        for item in result.stdout.split(b"\0")
        if item
    ]

    return sorted(
        path for path in paths
        if path != MANIFEST and path.is_file()
    )


def calculate() -> str:
    lines = []

    for path in tracked_files():
        relative_path = path.relative_to(ROOT).as_posix()

        # Normalize Windows CRLF to LF before hashing.
        content = path.read_bytes().replace(b"\r\n", b"\n")
        digest = hashlib.sha256(content).hexdigest()

        lines.append(f"{digest}  {relative_path}")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()

    expected = calculate()

    if args.write:
        MANIFEST.write_bytes(expected.encode("utf-8"))
        print(f"WROTE: {len(expected.splitlines())} file checksums")
        return 0

    actual = MANIFEST.read_bytes() if MANIFEST.exists() else b""

    if actual != expected.encode("utf-8"):
        print(
            "FAIL: BUNDLE_MANIFEST.sha256 is missing or stale; "
            "run python scripts/build_manifest.py --write",
            file=sys.stderr,
        )
        return 1

    print(f"PASS: {len(expected.splitlines())} file checksums match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
