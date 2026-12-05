# Registry files

- `papers.json`: canonical programme metadata and six study records.
- `outputs.json`: paper-level software, derived-data, and historical DOI records.
- `schema.json`: JSON Schema for `papers.json`.
- `outputs.schema.json`: JSON Schema for `outputs.json`.

The validation script also enforces programme-specific invariants that are intentionally stricter than the generic JSON Schemas (track membership, DOI history, P2 protocol wording, and P6 execution boundaries).
