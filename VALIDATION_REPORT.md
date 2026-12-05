# HMI Repository Validation Report — v2.0.0

**Prepared:** 2026-12-04  
**Source package:** user-supplied `all.zip` containing the current snapshots of P1–P6, the previous HMI repository, and the personal website.  
**Scope:** standalone Human Motor Intelligence programme registry repository.

## Repository scope

This release is the complete HMI programme-index repository. It is intentionally not a monorepo and does not bundle the six paper codebases, their raw datasets, feature caches, predictions, or model outputs. Those remain in the six independent P1–P6 repositories and their paper-level archives. The prior HMI v1.2.0 Zenodo record remains the immutable historical archive. The predecessor GitHub repository is intentionally kept at its original URL as a separate read-only archive; the new repository uses the distinct `Human-Motor-Intelligence-Programme` slug.

## Source reconciliation

- Six paper records and three research tracks are present.
- Twelve DOI records are catalogued across current paper resources, the superseded P2 v1.0.0 record, the historical P6 v1.0.0 version record, and the historical HMI v1.2.0 archive.
- P2 v2.0.0 is current; v1.0.0 is explicitly superseded and excluded from current results.
- P3 uses the dedicated Lite-DAN repository and protocol v1.1 record; the duplicated older HMI copy is not part of the current registry.
- P4 and P5 reproduction boundaries are stated as prediction-to-statistics and feature-cache-to-statistics respectively.
- P6 is represented using the supplied standalone repository v1.0.1. R0 is explicitly marked not executed. The prior HMI C1/C2/R0 record is described as historical and is not merged into current P6 outcomes.
- Current manuscript status is only stated where the supplied current repository snapshot explicitly states it. Software/data DOIs are not treated as article-publication evidence.

## Automated checks completed

| Check | Result |
|---|---|
| HMI registry invariants | PASS — six papers, three tracks, 12 unique DOI records |
| Internal Markdown links | PASS — all relative links resolve within repository |
| Unit tests | PASS — 16 tests |
| Python compile check | PASS |
| `papers.json` against `schema.json` | PASS — JSON Schema Draft 2020-12 |
| `outputs.json` against `outputs.schema.json` | PASS — JSON Schema Draft 2020-12 |
| `CITATION.cff` YAML parsing and key metadata | PASS |
| GitHub Actions workflow YAML parsing | PASS |
| Website mirror / six paper README consistency check in combined delivery bundle | PASS |
| Raw dataset / feature payload exclusion check | PASS — no EDF, BDF, MAT, NPZ, or pickle payloads included |
| SHA-256 file manifest | PASS — all listed files match |
| ZIP archive integrity | PASS |

The JSON Schema and CFF parsing checks were independently run in the preparation environment with installed validation libraries. The repository's normal validation scripts and GitHub Actions workflow intentionally require only Python's standard library.


## Windows migration tooling

- Added `scripts/windows/Backup-Legacy-HMI.ps1` to make a full Git mirror and portable bundle of the predecessor repository before archival.
- Added `scripts/windows/Prepare-HMI-Upload.ps1` to run local checks, initialise a clean `main` branch, add the new repository as `origin`, and create the initial commit. It deliberately does not push, delete, rename, or archive any remote repository.
- The PowerShell scripts are packaged for Windows but were not executed in this Linux preparation environment. The upload preflight checks that the selected interpreter is Python 3.11 or newer. Run the scripts from the VS Code PowerShell terminal and verify the printed results before publishing.
- The new repository uses the distinct slug `Qussai-BME/Human-Motor-Intelligence-Programme`; the predecessor keeps the original `Qussai-BME/Human-Motor-Intelligence` URL as a separate archive.

## Checks not claimed

- The GitHub Actions workflow has been updated to `actions/checkout@v7` and `actions/setup-python@v7`, with a Python 3.11–3.15 matrix. Remote workflow execution is outside this local validation report; confirm a green run after the first push.
- This preparation process did not perform a public GitHub push, create a tag, deposit a Zenodo record, or mint a DOI.
- A live HTTP resolution check of every external DOI and GitHub URL could not be completed in the preparation environment. URLs were checked for internal consistency against the supplied repository metadata and source links.
- Full raw-data experimental campaigns were not rerun; this programme index does not claim that they were.
- The separate website production build is a deployment gate for the website repository, not a build step of this HMI registry repository.

## Release recommendation

The HMI v2.0.0 repository contents are structurally complete and passed the local checks listed above. Upload the contents to the root of the new repository `Qussai-BME/Human-Motor-Intelligence-Programme`, allow the GitHub Actions workflow to run, inspect the rendered repository, and then create a GitHub release. Create a new Zenodo archive only if a separate HMI programme-registry DOI is useful; do not overwrite or reuse the historical HMI v1.2.0 DOI.
