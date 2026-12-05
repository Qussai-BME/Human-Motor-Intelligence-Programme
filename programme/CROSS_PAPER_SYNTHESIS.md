# Cross-Paper Synthesis

## The common scientific thread

The six studies share a concern with the gap between a model's apparent performance and the reliability of its output under a change in participant, modality, representation, or downstream task. They do not form one homogeneous benchmark.

## Track 01: sEMG

P1 shows that class prevalence can make aggregate accuracy a misleading summary of active-gesture recognition. P2 then evaluates reference MiniROCKET with several UDA conditions under a capped-pool subject-held-out design; it is important that unlabeled target calibration is allowed. P3 returns to strict zero-calibration LOSO and tests adversarial and classical alignment methods. P2 and P3 are conceptually related but differ in representation, protocol, adaptation assumptions, and model family.

## Track 02: EEG and multimodal evidence

P4 evaluates five fixed EEG decoders in a binary OpenBMI task, with Macro-F1 as the primary endpoint and balanced accuracy as a secondary endpoint. P5 evaluates EEG-only, EMG-only, and two fusion strategies in an eleven-class Jeong2020 task. The P5 result does not demonstrate a fusion gain over EEG-only after Holm correction; it must not be translated into a universal claim that fusion is ineffective.

## Track 03: simulated intent-to-action

P6 tests whether decoder accuracy alone characterises simulated control utility. It distinguishes task completion, false-grasp rate, and cue-correct success. Its replay is sample-and-hold rather than continuous EEG control, and the environment is simulated rather than physical.

## What can be concluded at programme level

- Evaluation metrics and task-level outcomes must be interpreted in the context of class balance, participants, protocol, and endpoint definitions.
- Cross-subject generalisation is not one single property: representation, adaptation assumptions, modality, and held-out participant distribution all matter.
- Additional modalities or more complex models do not automatically improve the tested task.
- Decoder classification performance alone does not establish downstream control utility.

## What cannot be concluded

- That all six studies use strict zero-calibration.
- That sEMG, EEG, and EEG–EMG results are directly comparable.
- That a negative result in one dataset rules out a method family generally.
- That simulated P6 outcomes establish a real-time, physical-robot, surgical, patient-facing, or clinical capability.
- That the six studies jointly prove a deployable motor-intent system.
