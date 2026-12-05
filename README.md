# Human Motor Intelligence (HMI)

**Research programme registry · Version `v2.0.0` · 4 December 2026**

[![Validate HMI registry](https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme/actions/workflows/validate.yml/badge.svg)](https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme/actions/workflows/validate.yml) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24850757.svg)](https://doi.org/10.5281/zenodo.24850757)


**Programme website:** [qussai-bme.github.io](https://qussai-bme.github.io/)

Human Motor Intelligence is a six-study research programme investigating how motor-related information can be decoded from physiological signals, evaluated across participants and modalities, and translated responsibly into computational and simulated action.

It is organised into three research tracks:

| Track | Studies | Focus |
|---|---|---|
| **01 · sEMG motor decoding** | P1–P3 | Metric integrity, unsupervised domain adaptation, and adversarial domain confusion under subject-held-out evaluation |
| **02 · EEG and multimodal decoding** | P4–P5 | External participant-held-out EEG validation and an EEG–EMG fusion comparison |
| **03 · Reliable intent-to-action systems** | P6 | Decoder confidence, controller gating, EEG-derived replay, and simulated task outcomes |

## What this repository is — and is not

This repository is the **programme index and evidence-governance layer**. It records the six studies, their current repositories, versioned software/data archives, publication-status evidence, and reproducibility boundaries.

It is **not** a combined software stack. The six paper repositories remain independent. HMI does not copy their datasets, experiment outputs, model code, or runtime dependencies. The repository for a given paper is the source of truth for its code, results, protocol, and paper-level release.

## The six studies

| Study | Title / focus | Repository | Persistent archive |
|---|---|---|---|
| **P1** | Rest-class metric inflation in zero-calibration cross-subject sEMG | [P1 GitHub](https://github.com/Qussai-BME/sEMG-Zero-Calibration-LOSO-Benchmark) | [10.5281/zenodo.21940345](https://doi.org/10.5281/zenodo.21940345) |
| **P2** | Reference MiniROCKET multi-seed UDA benchmark | [P2 GitHub](https://github.com/Qussai-BME/MiniROCKET-sEMG-CrossSubject-DomainAdaptation) | [10.5281/zenodo.23136515](https://doi.org/10.5281/zenodo.23136515) — v2.0.0 |
| **P3** | Lite-DAN and covariance alignment under strict zero-calibration LOSO | [P3 GitHub](https://github.com/Qussai-BME/LiteDAN-cross-subject-sEMG) | [10.5281/zenodo.22768799](https://doi.org/10.5281/zenodo.22768799) — protocol v1.1 |
| **P4** | Strict zero-calibration EEG motor-imagery decoding on OpenBMI | [P4 GitHub](https://github.com/Qussai-BME/P4-OpenBMI-Research) | [Software](https://doi.org/10.5281/zenodo.24834663) · [Derived predictions](https://doi.org/10.5281/zenodo.24835790) |
| **P5** | Eleven-class EEG–EMG fusion on Jeong2020 | [P5 GitHub](https://github.com/Qussai-BME/P5-Jeong2020-EEG-EMG-Research) | [Software](https://doi.org/10.5281/zenodo.24834683) · [Derived data](https://doi.org/10.5281/zenodo.24835533) |
| **P6** | EEGMMIDB decoder confidence and simulated control utility | [P6 GitHub](https://github.com/Qussai-BME/P6-EEGMMIDB-Research) — current repository version `v1.0.1` | [Software Concept DOI](https://doi.org/10.5281/zenodo.24759804) · [Derived data](https://doi.org/10.5281/zenodo.24761201) · historical `v1.0.0` record in the registry |

Full study records and evidence boundaries are in [`registry/papers.json`](registry/papers.json). Persistent identifiers are catalogued in [`registry/outputs.json`](registry/outputs.json).

## Important interpretation rules

- **Zero-calibration is not a programme-wide claim.** P1, P3, and P4 use strict zero-calibration protocols. P2 uses unlabeled target-participant calibration repetitions in a capped-pool UDA protocol. P5 and P6 have their own distinct evaluation designs.
- **P2 v2.0.0 supersedes v1.0.0.** The older archive [10.5281/zenodo.21940501](https://doi.org/10.5281/zenodo.21940501) is historical only; its numeric results and conclusions must not be used as current P2 evidence.
- **P4 and P5 public reproduction starts downstream of raw recordings.** P4 begins from retained predictions; P5 begins from derived feature caches. Neither current release claims complete raw-recording-to-prediction reproduction.
- **P6 is offline and simulated.** R1 is sample-and-hold replay, R0 was not executed, D5 is a within-subject reference, and no real-time, physical-robot, surgical-robot, or clinical claim is made.
- **Software/data DOIs are not journal-publication records.** Manuscript status is shown only when the current paper-repository snapshot explicitly states it.

## Repository map

```text
.github/workflows/validate.yml   # automated registry checks on push and pull request
README.md                        # programme entry point
CITATION.cff                     # citation metadata for HMI v2.0.0
LICENSE / NOTICE.md              # licence and third-party scope notice
CONTRIBUTING.md                  # scientific and registry update rules
RELEASE_CHECKLIST.md              # upload and release procedure
VALIDATION_REPORT.md              # checks performed and remaining limitations
registry/
  papers.json                    # canonical six-paper registry
  outputs.json                   # current, historical, and superseded DOI records
  schema.json                    # JSON Schema for papers.json
  outputs.schema.json            # JSON Schema for outputs.json
programme/                       # charter, synthesis, limitations, history, and migration policy
scripts/                         # dependency-free validation and manifest tools
  windows/                       # safe Windows backup and GitHub upload-preparation scripts
tests/                           # unit tests for registry integrity
BUNDLE_MANIFEST.sha256           # checksums for repository files (excluding itself)
```

## Predecessor repository and historical archive

The predecessor GitHub repository remains at [Qussai-BME/Human-Motor-Intelligence](https://github.com/Qussai-BME/Human-Motor-Intelligence) as a separate historical record. It is not the active programme registry and should be retained as a public read-only archive after the new repository and its GitHub Actions workflow are verified. The immutable predecessor snapshot is [Zenodo v1.2.0 — 10.5281/zenodo.23406267](https://doi.org/10.5281/zenodo.23406267); it has not been overwritten or repurposed. It contains an earlier integration layer and historical P6 C1/C2 material, so it is not the source of truth for current P1–P6 records.

The current programme registry is maintained in this repository, `Qussai-BME/Human-Motor-Intelligence-Programme`. See [`programme/LEGACY_MIGRATION.md`](programme/LEGACY_MIGRATION.md) for the safe cutover order. The Windows upload package contains separate, delta-only link updates for the six paper repositories and the website; apply them on separate branches only after this repository is public.

## Verification

This repository has no third-party Python runtime dependencies. Python 3.11 or newer is required for its registry and integrity checks; the GitHub Actions matrix covers Python 3.11–3.15. Run from the repository root:

```bash
python scripts/validate_registry.py
python scripts/check_internal_links.py
python -m unittest discover -s tests -v
python scripts/build_manifest.py --check
```

A cross-repository check (`python scripts/check_site_mirror.py`) is available when this repository is placed beside the prepared `Website/` and six paper-repository folders in the combined delivery bundle. It is intentionally separate from the standalone checks because those sibling repositories are not dependencies of HMI.

## Updating this programme index

The registry is updated only after checking the relevant current paper-repository snapshot and release metadata. Keep `registry/papers.json`, `registry/outputs.json`, the website mirror, and the affected paper's HMI link consistent. Do not copy paper-level datasets, model code, prediction files, or feature caches into this repository. Preserve historical and superseded DOIs with explicit labels; never silently repoint them. The full editorial rules are in [`CONTRIBUTING.md`](CONTRIBUTING.md).

Before a tagged release, complete [`RELEASE_CHECKLIST.md`](RELEASE_CHECKLIST.md).

## Citation and licence

Cite the individual study repository and its paper-level software/data DOI for any study-specific material reused. Cite HMI only when referring to the programme index or its governance structure. See [`CITATION.cff`](CITATION.cff). Code and original documentation in this registry repository are licensed under Apache-2.0. The licence does not extend to independently hosted paper repositories, datasets, articles, or third-party systems. See [`NOTICE.md`](NOTICE.md). Individual study repositories retain their own licences and upstream datasets retain their own terms.

**Release status:** `v2.0.0` is the current programme-registry release represented by this repository. The predecessor `v1.2.0` Zenodo record remains a historical snapshot; no new HMI programme-level DOI has been minted for `v2.0.0`.
