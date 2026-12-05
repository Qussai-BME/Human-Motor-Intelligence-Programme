# Contributing to the HMI programme registry

Thank you for helping keep the Human Motor Intelligence programme record accurate. HMI is an index and evidence-governance repository; it is not the development home for the six paper codebases.

## Source-of-truth hierarchy

1. The current dedicated P1–P6 repository and its release notes are authoritative for that study's code, protocol, results, and paper-level status.
2. The corresponding versioned Zenodo record is authoritative for the archived release contents and persistent identifier.
3. `registry/papers.json` and `registry/outputs.json` summarize those records at programme level.
4. The website mirror is a presentation copy and must not silently diverge from the canonical HMI registry.

## Required update procedure

When a paper repository or archive changes:

1. Inspect its current `README.md`, `CITATION.cff`, changelog/release notes, protocol documents, and release manifest.
2. Update the paper record in `registry/papers.json` and all corresponding DOI records in `registry/outputs.json`.
3. Keep current, historical, and superseded records in separate fields. Never reuse a DOI for different contents and never delete a superseded DOI merely because it is no longer current.
4. Update the website's `hmi-papers.json` mirror and visible page copy in the website repository.
5. Update the affected paper repository's short HMI programme link, without changing its experiment protocol or numerical evidence unless that change belongs to the paper itself.
6. Record any meaningful interpretation change in `CHANGELOG.md` and the relevant programme note.
7. Run all validation commands below and review the diff before merging.

## Scientific wording rules

- Do not describe every HMI paper as zero-calibration. P2 uses capped-pool subject-held-out UDA with unlabeled target-participant calibration; P1, P3, and P4 use strict zero-calibration protocols. P5 and P6 have their own distinct designs.
- Do not pool performance metrics across papers. Datasets, tasks, labels, participants, protocols, and endpoints differ.
- Do not present software or derived-data DOIs as journal publication records. State a manuscript status only when an authoritative current source supports it.
- For P4, retain the prediction-to-statistics reproduction boundary. For P5, retain the feature-cache-to-statistics boundary. For P6, retain the offline sample-and-hold and simulation-only limitations.
- Do not turn a negative or null finding in one dataset into a universal claim about a method family.
- Do not upload raw NinaPro, OpenBMI, Jeong2020, or EEGMMIDB recordings to HMI. Follow the upstream dataset terms.

## Local validation

Python 3.11 or newer is required. Python 3.10 reached end of life on 2026-10-01; see the [official Python version status](https://devguide.python.org/versions/). The core checks use only the Python standard library:

```bash
python scripts/validate_registry.py
python scripts/check_internal_links.py
python -m unittest discover -s tests -v
python scripts/build_manifest.py --check
```

For the cross-repository consistency check, use the combined delivery bundle with the `Website/` and six paper-repository folders as siblings of the HMI repository, then run:

```bash
python scripts/check_site_mirror.py
```

## Pull requests

Keep pull requests focused. Include the source record(s) supporting each changed fact, describe any supersession, and report the validation commands and results. Do not add credentials, private participant information, raw datasets, unlicensed material, or machine-specific absolute paths.
