# HMI Programme Charter

## Identity

**Name:** Human Motor Intelligence (HMI)

**Subtitle:** Cross-Subject Biosignal Decoding, Generalization, and Reliable Intent-to-Action Systems

## Mission

Investigate how motor-related information can be decoded from physiological signals, evaluated across participants and modalities, and responsibly used as input to computational or simulated systems.

## Core research question

How can motor-related information be decoded from physiological signals, evaluated across people and modalities, and translated responsibly into reliable computational and simulated actions?

## Scope

HMI is a programme of six independent studies, not one unified algorithm or software product. Each study has its own dataset, research question, protocol, model family, metrics, outputs, and reproducibility boundary.

### Track 01 — sEMG motor decoding (P1–P3)

- **P1:** Rest-class metric inflation and strict zero-calibration cross-subject sEMG evaluation across three NinaPro cohorts.
- **P2:** Reference MiniROCKET and multi-seed unsupervised domain adaptation under capped-pool subject-held-out evaluation, using unlabeled target calibration repetitions.
- **P3:** Lite-DAN, adversarial-domain-confusion ablations, and multi-source covariance alignment under strict zero-calibration LOSO.

### Track 02 — EEG and multimodal motor decoding (P4–P5)

- **P4:** Five fixed EEG motor-imagery decoders evaluated on 54 held-out OpenBMI participants.
- **P5:** Four fixed EEG-only, EMG-only, early-fusion, and late-fusion pipelines evaluated on 24 Jeong2020 participants.

### Track 03 — Reliable intent-to-action systems (P6)

- **P6:** EEGMMIDB decoder evaluation, controlled emulator episodes, sample-and-hold replay of EEG-derived predictions, and simulated pick-and-place control outcomes.

## Programme-level principles

1. **Study-specific protocol truth:** do not force a shared calibration or validation label across all six studies.
2. **Evidence before synthesis:** cross-paper relationships are conceptual; do not pool metrics across different datasets, tasks, endpoints, or protocols.
3. **Independent source repositories:** the P1–P6 repositories own their code, results, tests, and paper-specific release details.
4. **No silent supersession:** superseded versions and changed interpretations are documented; only current evidence enters active summaries.
5. **Explicit reproduction boundaries:** distinguish raw-to-result reproduction from cache-to-result or prediction-to-statistics re-analysis.
6. **No translational overclaim:** offline benchmarks and simulated control are not clinical validation, real-time BCI, or physical-robot evidence.

## Out of scope

- Claiming one common zero-calibration protocol for all studies.
- Treating P2 as strict zero-calibration; it uses unlabeled target calibration in a UDA setting.
- Merging the independent paper codebases into HMI.
- Redistributing raw NinaPro, OpenBMI, Jeong2020, or EEGMMIDB data through this programme repository.
- Describing P6 as a real-time or physical surgical-robot controller.
- Presenting software/data archives as peer-reviewed article publications.
