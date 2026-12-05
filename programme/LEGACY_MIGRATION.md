# HMI repository transition and preservation policy

## Current source of truth

The active programme registry is maintained at:

- https://github.com/Qussai-BME/Human-Motor-Intelligence-Programme

This repository is the current programme index for P1–P6. Each study's dedicated repository remains authoritative for its own code, protocol, results, and paper-level archives.

## Predecessor repository

The predecessor repository remains at:

- https://github.com/Qussai-BME/Human-Motor-Intelligence
- Historical Zenodo snapshot: https://doi.org/10.5281/zenodo.23406267

The predecessor should be retained as a public read-only GitHub archive. It documents an earlier integration-oriented structure and contains historical material that is not part of the current programme registry. It must not be deleted, silently rewritten into the current registry, or treated as the source of truth for P1–P6.

## Separation of responsibilities

- This repository: programme identity, six-paper index, DOI catalog, cross-paper synthesis, publication-status policy, and evidence boundaries.
- P1–P6 repositories: study-level code, protocols, results, tests, and version-specific releases.
- Zenodo: immutable, versioned software and derived-data records.
- Personal website: public presentation layer, not a scientific source of truth.

## Cutover order

1. Back up the predecessor Git repository including all refs and tags, and verify the portable Git bundle.
2. Create `Qussai-BME/Human-Motor-Intelligence-Programme` as a new, empty public repository.
3. Publish this repository and verify that the GitHub Actions validation workflow passes.
4. Only after the new repository is live, add the archive notice supplied with the migration kit to the predecessor and commit it.
5. Archive the predecessor repository without deleting or renaming it.
6. Apply the HMI link overlays to P1–P6 and the personal website, then deploy the website only after its own production build passes.

This separation preserves the old GitHub URL and the v1.2.0 Zenodo DOI while establishing a clean current repository.
