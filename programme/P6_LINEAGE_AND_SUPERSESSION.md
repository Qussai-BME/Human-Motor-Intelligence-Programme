# P6 Lineage and Supersession Note

## Current authority

For the current P6 study record, use the standalone repository `P6-EEGMMIDB-Research` and its current supplied version `v1.0.1` (see its `CITATION.cff` and `RELEASE_NOTES_v1.0.1.md`). The current repository CFF identifies software `v1.0.1`; its Concept DOI is `10.5281/zenodo.24759804`. The version-specific `v1.0.0` record (`10.5281/zenodo.24759805`) is retained as a historical version record, not the current release. Derived data/provenance is `10.5281/zenodo.24761201`.

## What the current P6 record supports

- EEGMMIDB v1.0.0, runs R04/R08/R12; 109 initial participants, 105 retained, 4,725 epochs.
- D1–D4 are cross-subject configurations. D5 is a within-subject reference and is not directly comparable with D1–D4.
- Arm E: 27,000 controlled emulator episodes.
- Arm R1: 19,750 EEG-derived paired replay episodes. Each epoch-level prediction is held for ten 100-ms windows; this is sample-and-hold replay, not continuous or online EEG.
- Arm S: 25,600 exploratory sensitivity episodes.
- X0: 100 preflight episodes, excluded from the 72,350 analytical episode total.
- **R0 was not executed** because zero of the 60 required historical C1 trace files were available. No R0 results are reported or imputed.
- No clean-room end-to-end re-execution from raw EDF files is claimed. The environment is deterministic simulation, not physical robot or surgical robot control.

## Historical HMI v1.2.0 archive

The previous Human Motor Intelligence v1.2.0 archive (`10.5281/zenodo.23406267`) included a larger P6 sequence: C1 registered replay, post-hoc C1 validity audit, and the C2 registered follow-up. Its C1 primary and rerun records reported 0/60 task successes; the subsequent audit found the endpoint unreachable by design and withdrew the exploratory command-correction interpretation. An older C2 README and release changelog listed R0 as 560 episodes.

The current standalone P6 repository's `P6_PROTOCOL_DEVIATIONS.md` explicitly states that R0 was not executed because zero of the 60 historical C1 traces were available. This conflicts with the older HMI v1.2.0 listing. **The current HMI registry follows the latest standalone P6 v1.0.1 record and does not report R0.** The older HMI release remains an immutable historical archive; its old statements are not silently rewritten.

## R03 and other historical material

The previous HMI repository also contained R03 exploratory motor-execution/preflight work. It was explicitly not motor-imagery evidence. It is not included in the current P6 study summary.

## Rule for future updates

Do not merge historical C1/C2 metrics into the current standalone P6 result table. If future work reopens the historical lineage, document a new version, identify the exact input traces, and reconcile the archive-level discrepancy before any new claim is made.
