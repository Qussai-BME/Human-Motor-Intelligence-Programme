#!/usr/bin/env python3
"""Validate the HMI programme registry and its DOI cross-reference table."""
from __future__ import annotations
import json
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "registry" / "papers.json"
OUT = ROOT / "registry" / "outputs.json"
SCHEMA = ROOT / "registry" / "schema.json"
OUTPUTS_SCHEMA = ROOT / "registry" / "outputs.schema.json"
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
EXPECTED = ["P1", "P2", "P3", "P4", "P5", "P6"]
EXPECTED_TRACKS = {"semg": ["P1", "P2", "P3"], "eeg": ["P4", "P5"], "control": ["P6"]}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot load {path.relative_to(ROOT)}: {exc}")
    if not isinstance(value, dict):
        fail(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def validate_resource(item: dict, context: str) -> None:
    doi = item.get("doi")
    url = item.get("url")
    if not isinstance(doi, str) or not DOI_RE.fullmatch(doi):
        fail(f"invalid/missing DOI in {context}: {doi!r}")
    if url != f"https://doi.org/{doi}":
        fail(f"DOI URL mismatch in {context}: {url!r} != https://doi.org/{doi}")
    if not item.get("type"):
        fail(f"missing resource type in {context}")


def main() -> int:
    data = load_json(REG)
    outputs = load_json(OUT)
    papers_schema = load_json(SCHEMA)
    outputs_schema = load_json(OUTPUTS_SCHEMA)

    if data.get("programme") != "Human Motor Intelligence" or data.get("programme_acronym") != "HMI":
        fail("programme identity mismatch")
    if data.get("registry_version") != "2.0.0":
        fail("registry version must match the v2.0.0 repository package")
    try:
        date.fromisoformat(data.get("last_reconciled", ""))
    except ValueError:
        fail("last_reconciled must be an ISO date")
    if papers_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail("papers schema must declare JSON Schema 2020-12")
    if outputs_schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail("outputs schema must declare JSON Schema 2020-12")

    papers = data.get("papers", [])
    ids = [p.get("id") for p in papers]
    if ids != EXPECTED:
        fail(f"expected papers in P1-P6 order exactly once; got {ids}")
    orders = [p.get("order") for p in papers]
    if orders != [1, 2, 3, 4, 5, 6]:
        fail(f"paper order mismatch: {orders}")

    tracks = data.get("tracks", [])
    track_members = {t.get("id"): t.get("papers") for t in tracks}
    if track_members != EXPECTED_TRACKS:
        fail(f"track membership mismatch: {track_members}")
    assigned = [paper for t in tracks for paper in t.get("papers", [])]
    if sorted(assigned) != EXPECTED or len(assigned) != len(set(assigned)):
        fail("every paper must appear in exactly one track")

    expected_repos = {
        "P1": "https://github.com/Qussai-BME/sEMG-Zero-Calibration-LOSO-Benchmark",
        "P2": "https://github.com/Qussai-BME/MiniROCKET-sEMG-CrossSubject-DomainAdaptation",
        "P3": "https://github.com/Qussai-BME/LiteDAN-cross-subject-sEMG",
        "P4": "https://github.com/Qussai-BME/P4-OpenBMI-Research",
        "P5": "https://github.com/Qussai-BME/P5-Jeong2020-EEG-EMG-Research",
        "P6": "https://github.com/Qussai-BME/P6-EEGMMIDB-Research",
    }
    all_paper_dois: set[str] = set()
    for paper in papers:
        pid = paper["id"]
        if paper.get("repository") != expected_repos[pid]:
            fail(f"unexpected repository URL for {pid}")
        if not paper.get("short_title") or not paper.get("title"):
            fail(f"missing title fields for {pid}")
        if not paper.get("reproduction_boundary") or not isinstance(paper.get("claims_not_supported"), list):
            fail(f"missing evidence boundary/claim exclusions for {pid}")
        for field in ("resources", "superseded_resources", "historical_resources"):
            for i, resource in enumerate(paper.get(field, [])):
                validate_resource(resource, f"{pid}.{field}[{i}]")
                if resource["doi"] in all_paper_dois:
                    fail(f"duplicate paper DOI: {resource['doi']}")
                all_paper_dois.add(resource["doi"])

    # P2: its current protocol is target-unlabelled UDA with a capped source pool, not strict zero-calibration.
    p2 = next(p for p in papers if p["id"] == "P2")
    p2_eval = p2.get("protocol", {}).get("evaluation", "")
    p2_target = p2.get("protocol", {}).get("target_data", "")
    if "capped-pool" not in p2_eval or "not full-source-pool LOSO" not in p2_eval:
        fail("P2 evaluation wording must preserve the capped-pool limitation")
    if "unlabeled calibration" not in p2_target or "disjoint" not in p2_target:
        fail("P2 target calibration/test separation is missing")
    if "10.5281/zenodo.21940501" not in [x.get("doi") for x in p2.get("superseded_resources", [])]:
        fail("P2 superseded v1.0.0 DOI not retained as historical")
    if p2.get("resources", [{}])[0].get("doi") != "10.5281/zenodo.23136515":
        fail("P2 current DOI must be v2.0.0 record 23136515")

    # P6: keep current standalone repository lineage distinct from the old HMI C1/C2 record.
    p6 = next(p for p in papers if p["id"] == "P6")
    if p6.get("current_software_version") != "1.0.1":
        fail("P6 current repository version must match supplied CFF v1.0.1")
    if "not executed" not in p6.get("protocol", {}).get("R0", ""):
        fail("P6 R0 must be recorded as not executed")
    if p6.get("protocol", {}).get("episodes", {}).get("analytical_total_excluding_X0") != 72350:
        fail("P6 analytical episode count mismatch")
    if not any(x.get("doi") == "10.5281/zenodo.24759805" for x in p6.get("historical_resources", [])):
        fail("P6 v1.0.0 version-specific DOI must remain historical")
    if not any(x.get("doi") == "10.5281/zenodo.24759804" for x in p6.get("resources", [])):
        fail("P6 software Concept DOI missing")

    records = outputs.get("records", [])
    if outputs.get("programme") != "Human Motor Intelligence":
        fail("outputs programme identity mismatch")
    if len(records) != 12:
        fail(f"expected 12 DOI records; got {len(records)}")
    output_dois: set[str] = set()
    for i, record in enumerate(records):
        validate_resource(record, f"outputs.records[{i}]")
        if record["doi"] in output_dois:
            fail(f"duplicate DOI output record: {record['doi']}")
        output_dois.add(record["doi"])
    if output_dois != all_paper_dois | {"10.5281/zenodo.23406267"}:
        fail("outputs DOI inventory does not match paper resources plus historical HMI archive")

    p2_old = next(r for r in records if r["doi"] == "10.5281/zenodo.21940501")
    p6_old = next(r for r in records if r["doi"] == "10.5281/zenodo.24759805")
    hmi_old = next(r for r in records if r["doi"] == "10.5281/zenodo.23406267")
    if p2_old.get("active", True) or p6_old.get("active", True) or hmi_old.get("active", True):
        fail("historical/superseded DOI records must be explicitly inactive")

    print(f"PASS: {len(papers)} papers; 3 tracks; {len(records)} unique DOI records; P2/P6 history and evidence boundaries valid.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
