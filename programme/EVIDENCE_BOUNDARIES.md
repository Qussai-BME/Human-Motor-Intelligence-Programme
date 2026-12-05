# Evidence Boundaries

| Study | Source and evaluation | Public reproduction starts from | Important limit |
|---|---|---|---|
| P1 | NinaPro DB2/DB3/DB7; 73 participants; strict zero-calibration LOSO | Research code and released result/validation files; raw datasets remain upstream | CNN-1D is a naive from-scratch comparator, not a general deep-learning benchmark |
| P2 | NinaPro DB2/DB3/DB7; capped-pool subject-held-out; unlabeled target calibration | The archived v2.0.0 code/results and accessible upstream NinaPro data | Not full-source-pool LOSO and not strict zero-calibration; v1.0.0 superseded |
| P3 | NinaPro DB2/DB3/DB7; strict zero-calibration LOSO; 657 fits | Source code/configuration and per-fold released results; raw data/features need separate provisioning | Raw data and multi-GB feature caches are not redistributed |
| P4 | OpenBMI NEMAR derivative; 54 participants; strict zero-calibration LOSO | 54,000 retained predictions | Re-analysis from predictions; no raw BDF preprocessing, feature extraction, or model fitting |
| P5 | Jeong2020 NEMAR derivative; 24 analysed participants; strict LOSO | 24 derived feature caches | Cache-to-model-to-prediction-to-statistics; no raw BDF/TSV-to-feature reproduction |
| P6 | EEGMMIDB; 105 retained participants; offline decoder/replay/emulator study | Released software and derived-data/provenance archive | No clean-room full raw-EDF-to-control rerun; R1 sample-and-hold; Arm S exploratory; simulated only |

## Required wording discipline

- Say **strict zero-calibration** only for the study protocols that actually exclude held-out-participant calibration (P1, P3, P4).
- Describe P2 as **capped-pool subject-held-out UDA with unlabeled target calibration**.
- For P4, say **statistical re-analysis from retained predictions** rather than raw-to-result reproduction.
- For P5, say **cache-to-model-to-prediction-to-statistics reproduction**.
- For P6, say **offline EEG-derived sample-and-hold replay and simulated control**; do not say online, real-time, physical robot, or surgical robot.
- Distinguish P6 task completion from cue-correct success and keep D5 (within-subject) separate from D1–D4 (cross-subject).
