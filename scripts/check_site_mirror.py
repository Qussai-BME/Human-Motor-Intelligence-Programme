#!/usr/bin/env python3
"""Check that the delivery website mirror and six paper README files match HMI registry."""
from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT.parent
WEBSITE = BUNDLE / "Website"
REGISTRY = json.loads((ROOT / "registry/papers.json").read_text(encoding="utf-8"))
MIRROR = json.loads((WEBSITE / "client/src/content/hmi-papers.json").read_text(encoding="utf-8"))

def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)

expected = {p["id"]: p for p in REGISTRY["papers"]}
actual = {p["paper"]: p for p in MIRROR["papers"]}
if set(expected) != {"P1", "P2", "P3", "P4", "P5", "P6"}:
    fail("HMI registry does not contain exactly P1-P6")
if set(actual) != set(expected):
    fail(f"Website mirror paper set differs: {sorted(actual)}")

repo_dirs = {
    "P1": "P1-sEMG-Zero-Calibration",
    "P2": "P2-MiniROCKET-UDA",
    "P3": "P3-LiteDAN",
    "P4": "P4-OpenBMI",
    "P5": "P5-Jeong2020",
    "P6": "P6-EEGMMIDB",
}
for paper_id, repo_dir in repo_dirs.items():
    paper = expected[paper_id]
    mirror = actual[paper_id]
    if paper["repository"] != mirror.get("repository"):
        fail(f"{paper_id} repository URL mismatch between registry and website")
    if paper["title"] != mirror.get("title"):
        fail(f"{paper_id} title mismatch between registry and website")
    repo_readme = BUNDLE / repo_dir / "README.md"
    if not repo_readme.exists():
        fail(f"missing paper README: {repo_readme}")
    readme_text = repo_readme.read_text(encoding="utf-8")
    if "https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme" not in readme_text:
        fail(f"{paper_id} README is missing the HMI programme link")
    for resource in paper.get("resources", []):
        url = resource.get("url")
        if url and url not in mirror.get("resources", []):
            fail(f"{paper_id} current resource missing from website mirror: {url}")
    for resource in paper.get("historical_resources", []):
        url = resource.get("url")
        if url and url not in mirror.get("historical_resources", []):
            fail(f"{paper_id} historical resource missing from website mirror: {url}")
    for resource in paper.get("superseded_resources", []):
        url = resource.get("url")
        if url and url not in mirror.get("superseded_resources", []):
            fail(f"{paper_id} superseded resource missing from website mirror: {url}")

print("PASS: six HMI records match the website mirror; all six paper READMEs link to HMI; current and historical resources are classified.")
