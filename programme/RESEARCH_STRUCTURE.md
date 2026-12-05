# Research Structure

```text
Human Motor Intelligence
│
├── Track 01 · sEMG Motor Decoding
│   ├── P1 · Rest-class metric integrity (strict zero-calibration LOSO)
│   ├── P2 · Reference MiniROCKET + UDA (capped-pool LOSO with unlabeled target calibration)
│   └── P3 · Lite-DAN and covariance alignment (strict zero-calibration LOSO)
│
├── Track 02 · EEG and Multimodal Motor Decoding
│   ├── P4 · OpenBMI EEG participant-held-out validation
│   └── P5 · Jeong2020 EEG–EMG fusion comparison
│
└── Track 03 · Reliable Intent-to-Action Systems
    └── P6 · EEGMMIDB + confidence-gated simulated control
```

## Relationship between the tracks

The tracks form a research progression, not a single combined experiment:

1. P1 establishes why accuracy alone is insufficient in sEMG motor-gesture recognition.
2. P2 evaluates classical UDA on a reference MiniROCKET representation under a capped source-pool protocol.
3. P3 tests adversarial domain confusion and alignment with strict zero-calibration LOSO.
4. P4 asks how fixed EEG decoders behave on an external participant-held-out cohort.
5. P5 tests whether EEG–EMG fusion improves the tested fixed pipelines.
6. P6 moves from decoder metrics to simulated task-level and control-level outcomes.

## No cross-paper pooling

Do not pool accuracy, Macro-F1, balanced accuracy, or success rates across P1–P6. The cohorts, label spaces, tasks, calibration assumptions, inference units, and endpoints differ. Cross-paper synthesis should compare research questions, methodological choices, and evidence boundaries rather than produce a combined performance metric.
