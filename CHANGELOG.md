# Changelog

## 2026-12-21 — documentation-only reconciliation (no data change)

- The prior private candidate's builder was recovered (an unreleased,
  two-source county candidate, edition census-pep-v2025-county-2026-03-26;
  the 2026-12-20 entry's "unrecoverable" no longer holds for its scope).
  Both of its pinned sources are byte-identical to this build's pins, and
  every replayable recovered control matches this published database exactly
  (see `evidence/recovered-candidate-reconciliation.json`).
- Card wording corrected accordingly; the database at revision
  `fb06cefaa584c3653c32a6eb15bbad9427eba19f` is unchanged.

## 2026-12-20 — initial release (Vintage 2025)

- Fresh implementation (the prior private package is unrecoverable; export list
  selected anew and documented in README).
- Seven Vintage 2025 exports ingested: NST-EST2025-ALLDATA,
  NST-EST2025-POPCHG2020-2025, co-est2025-alldata, nc-est2025-agesex-res,
  cbsa-est2025-alldata, csa-est2025-alldata, sub-est2025.
- Eight companion controls (seven file-layout PDFs + Vintage 2025 release notes)
  hashed and recorded in the `sources` table.
- GATE A (pinned SHA-256/bytes for all 15 files) and GATE B (cross-file
  reconciliation) both enforced; receipt in `evidence/validation.json`.
