# Changelog

## 2.0.0 — 2026-12-04

- Reframed HMI as the master research-programme registry for P1–P6.
- Replaced the earlier integrated research-stack model with three programme tracks and six independent paper records.
- Added canonical paper and output registries, evidence boundaries, manuscript-status policy, and P6 lineage reconciliation.
- Removed duplicated/older result payloads, unlinked exploratory extensions, the stale external P3 copy, and obsolete runtime/integration code from the active tree.
- Reconciled the programme registry against the supplied current P1–P6 repository snapshots and mirrored the same study metadata to the website content layer.
- Retained HMI v1.2.0 as an immutable historical Zenodo archive and preserved the predecessor GitHub URL as a separate archive; no new HMI DOI has been minted for v2.0.0.
- Prepared the current registry for a new repository slug, `Qussai-BME/Human-Motor-Intelligence-Programme`, so the predecessor URL and historical citations remain intact.
- Added automated registry, internal-link, and file-integrity checks plus GitHub Actions validation using current checkout/setup-python v7 actions and supported Python 3.11–3.15 runners.
- Updated the Windows upload preflight to require supported Python 3.11+ and verify the selected interpreter before creating the initial commit.
