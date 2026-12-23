# Changelog

## 2026-12-23 — Vintage 2026 state/national addition

- Added `state_totals_v2026` (NST-EST2026-ALLDATA.csv, 66 rows) and
  `state_popchg_v2026` (NST-EST2026-POPCHG2020-2026.csv, 66 rows), the two
  Vintage 2026 state-totals exports posted December 17, 2026 and retrieved
  December 23, 2026; both carry `vintage = 2026`.
- All seven Vintage 2025 tables are logically identical to the previous release
  (verified row-for-row against revision `fb06cefa` before publication); the
  Vintage 2025 `sources` rows are unchanged and five Vintage 2026 rows were
  added (2 exports + 2 file layouts + release notes), all pinned by SHA-256.
- GATE A extended to all 20 pinned files; a new Vintage 2026 GATE B mirrors the
  state checks (SUMLEV structure, states+DC sum to the US July 1, 2026 total
  342,294,771, POPCHG/ALLDATA cell agreement, 'X' ranks only for nation and PR)
  and records the cross-vintage revision summary (456 overlapping estimate cells
  revised; max absolute revision 181,993).
- Vintage 2026 county, metro (CBSA/CSA), subcounty and national age-sex files
  are **not yet released** (each directory individually checked on 2026-12-23;
  all 404). Those geographies remain Vintage 2025 only; documented in the
  dictionary rather than claimed.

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
