# HMI v2.0.0 Release Checklist

Use this checklist after uploading the repository contents to `Qussai-BME/Human-Motor-Intelligence-Programme`. It distinguishes repository publication from Zenodo archiving and from the separate website deployment.

## Before the first push

- [ ] Create and verify a mirror/bundle backup of the predecessor repository before migration.

- [ ] Back up the predecessor Git repository and its refs/tags before the cutover. Keep the predecessor as a separate public archive; do not delete or rename it.
- [ ] Upload the contents of this repository ZIP to the root of the new, empty repository `Qussai-BME/Human-Motor-Intelligence-Programme`.
- [ ] Confirm the default branch contains `README.md`, `CITATION.cff`, `LICENSE`, `NOTICE.md`, `registry/`, `programme/`, `scripts/`, `tests/`, and `.github/workflows/validate.yml` at repository root.
- [ ] Run the local validation commands in the README.
- [ ] Wait for the GitHub Actions `Validate HMI registry` workflow to pass.
- [ ] After the new repository and workflow are verified, commit the supplied archive notice to the predecessor and archive it read-only; do not delete or rename it.
- [ ] Inspect GitHub's rendered README, licence detection, citation metadata, and relative links.

## Before tagging v2.0.0

- [ ] Confirm all six paper repository URLs resolve to the intended public repositories.
- [ ] Confirm the current and historical DOI classifications remain correct.
- [ ] Confirm the website mirror matches `registry/papers.json` and `registry/outputs.json`.
- [ ] Confirm manuscript statuses have not changed; do not infer publication from Zenodo records.
- [ ] Review `programme/P6_LINEAGE_AND_SUPERSESSION.md` and keep R0 explicitly marked not executed in the current P6 record.
- [ ] Create a Git tag/release only after the above checks pass.

## Zenodo (optional, separate action)

- [ ] Decide whether HMI itself needs a new citable archive. It is an index/governance repository, so a Zenodo release is useful but not required for the six paper DOIs to remain citable.
- [ ] If archiving, create a **new** HMI v2.0.0 record. Do not overwrite or reuse the historical v1.2.0 DOI `10.5281/zenodo.23406267`.
- [ ] After Zenodo assigns the new DOI, add it to `CITATION.cff` and the README in a separate reviewed commit, then regenerate `BUNDLE_MANIFEST.sha256`.

## Website deployment (separate repository)

- [ ] Apply the website overlay to the website's own Git clone, preserving its `.git` directory.
- [ ] In a connected Node.js 20 environment, run `npm ci`, `npm run check`, and `npm run build`.
- [ ] Deploy the website only after the production build passes and manually inspect desktop and mobile layouts.
