# Restructure Audit: v1.2.0 to v2.0.0

## Source set inspected

The supplied `all.zip` contained the current snapshots of P1, P2, P3, P4, P5, P6, the previous HMI repository, and the personal website. The unrelated `platform-tools-latest-windows.zip` was not included in the programme delivery.

## Structural decision

The new HMI repository is a programme index, registry, and evidence-governance layer. It does not duplicate paper-level code, raw data, prediction tables, feature caches, simulations, or result archives. Those remain in the six independent paper repositories and their Zenodo records.

## Material excluded from the current HMI active tree

| Previous HMI path / material | Previous footprint / role | v2.0.0 treatment |
|---|---|---|
| `results/extensions/` | Approximately 232 MB of older exploratory P4/P5 extensions and R3/Q1-upgrade analyses | Excluded from current programme claims because these materials are not part of the current independent P4/P5 paper release repositories. Not described as final paper results. |
| `p6/` historical C1/C2/R03 payloads | Approximately 58 MB of P6 experiment records, raw archives, audits and exploratory baselines | Excluded from current active evidence tables; replaced by links to the current standalone P6 v1.0.1 repository and its derived-data archive. Historical lineage and the R0 discrepancy are documented. |
| `external/p3_litedan_v1_0_0/` | Approximately 40 MB duplicate/stale P3 snapshot | Excluded; current P3 source is the dedicated LiteDAN repository and protocol v1.1 archive. |
| `results/real/` | Older copies of result material | Excluded to avoid a second copy of evidence; use current per-paper archives. |
| `src/`, `tests/`, `scripts/`, `configs/`, `artifacts/`, integrated demo and old runtime contracts | Earlier HMI integration/runtime implementation | Removed from the current HMI programme index. These components are not required for a repository whose function is indexing and evidence governance. |
| Dated audits, workstation-bound legacy scripts, quarantined files, and older paper snapshots | Historical and superseded material | Not carried into the active tree. The v1.2.0 DOI remains the immutable historical access point. |

## Website corrections

- Replaced P2 v1.0.0 results and claims with the P2 v2.0.0 record and its actual capped-pool UDA protocol.
- Replaced P4 claims about extensions absent from the current P4 repository with the verified v1.0.2 release findings.
- Replaced the previous P5 narrative with the current v1.0.1 Jeong2020 result and its non-improvement over EEG-only after Holm correction.
- Replaced the obsolete P6 initial-state-robustness page with the current EEGMMIDB confidence-gated simulated-control study.
- Replaced the two-track programme structure with three tracks (P1–P3, P4–P5, P6).
- Removed the blanket zero-calibration description from programme-level copy and defined UDA separately.
- Replaced the previous HMI v1.0.0 DOI link (22288272) with the historical v1.2.0 record (23406267), explicitly labelled historical; no new HMI DOI is invented.
- Reclassified MyoControl, MyoAdapt, BioSignal-FM, and MyoSim as independent research tools rather than a claimed unified HMI software stack.

## What was not changed

- Paper-specific experimental code, numerical result files, source licences, protocol files, or individual Zenodo records were not deliberately rewritten.
- Each study remains an independent repository.
- Historical DOI records remain unchanged.
- No raw datasets were copied into the HMI index.

## Release checks to complete after upload

1. Confirm the current manuscript status for P2, P4, P5, and P6 before adding submission/acceptance badges.
2. Confirm whether any separately released P6 v1.0.1 version-specific DOI should be added alongside the existing Concept DOI and v1.0.0 version record.
3. Review the site presentation of independent software projects (MyoControl, MyoAdapt, BioSignal-FM, MyoSim) separately from the six paper tracks.
4. Run the website dependency-aware type-check and production build in an internet-connected environment before deploying GitHub Pages.
