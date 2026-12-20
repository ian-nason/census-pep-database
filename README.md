# Census PEP Vintage 2025 Database

The seven core export CSVs of the U.S. Census Bureau **Population Estimates Program
(PEP), Vintage 2025**, retrieved from `www2.census.gov` on December 20, 2026 and
normalized into a single typed DuckDB database:

| Database table | Official export | Rows |
|---|---|---:|
| `state_totals` | NST-EST2025-ALLDATA.csv | 66 |
| `state_popchg` | NST-EST2025-POPCHG2020-2025.csv | 66 |
| `county_totals` | co-est2025-alldata.csv | 3,195 |
| `national_agesex` | nc-est2025-agesex-res.csv | 306 |
| `cbsa_totals` | cbsa-est2025-alldata.csv | 2,806 |
| `csa_totals` | csa-est2025-alldata.csv | 2,058 |
| `subcounty_totals` | sub-est2025.csv | 81,353 |
| `sources` | provenance of all 15 pinned files | 15 |

The `sources` table records every pinned file — the seven exports above **plus eight
companion controls** (the seven matching file-layout PDFs and the Vintage 2025
release notes) — with URL, SHA-256, byte size, server Last-Modified and retrieval
date. The controls are hashed and recorded, not parsed into rows.

## A fresh implementation

A prior private workstream packaged "seven actual exports plus hashes/bytes,
including companion controls" for this program; that package and its file list are
unrecoverable. This repository is a **new, from-source implementation**: the seven
exports here were selected anew as the most defensible core of Vintage 2025
(nation/region/division/state totals and components, state change and ranks, county
totals and components, national age-sex, CBSA, CSA, and subcounty totals). No
byte-level identity with the lost package is claimed, and none should be assumed.

## Semantics

- **Vintage vs estimate date.** All data are Vintage 2025 (the 2025 release series,
  superseding earlier vintages for 2020–2025). Within each table,
  `popestimateYYYY` is the **July 1, YYYY** resident-population estimate and
  `estimatesbase2020` is the **April 1, 2020** estimates base. Every table carries
  a `vintage` column (= 2025) so later vintages can be unioned without ambiguity.
- **FIPS codes keep leading zeros.** `state`, `county`, `place`, `cousub`,
  `concit`, `sumlev`, `region`, `division`, `cbsa`, `mdiv`, `stcou`, `csa` are
  VARCHAR exactly as published (`'01'`, `'001'`, …).
- **Components of change.** `*2020` component columns cover April 1 – June 30,
  2020 only (a partial period, by Census design); rate columns (`rbirth…`,
  `rnetmig…`, …) begin in 2021. Nothing is imputed.
- **Ranks.** In `state_popchg`, `nrank_*` columns are INTEGER; the source prints
  `X` for the nation and Puerto Rico and those cells are NULL here (the build
  asserts `X` appears on exactly those two rows). Regions and divisions are ranked
  within their own level in the source and keep their numeric ranks.
- **Aggregation grain.** `cbsa_totals`/`csa_totals` mix area totals, metropolitan
  divisions and component counties — distinguish by `lsad`. `subcounty_totals`
  mixes state, county, place, county-subdivision and consolidated-city rows —
  distinguish by `sumlev` (040, 050, 061, 071, 157, 162, 170, 172). These levels
  overlap; do not sum across them blindly.

## Validation gates

The build hard-fails unless:

- **GATE A** — every one of the 15 pinned files matches its recorded SHA-256 and
  byte size (a re-posted Census edition stops the build instead of silently
  building different data);
- **GATE B** — structural and cross-file identities hold: states+DC sum to the US
  total (341,784,857 for July 1, 2025); county SUMLEV 050 rows sum to their state
  rows and to `state_totals`; `state_popchg` shared cells equal
  `state_totals`; the national age-sex all-ages row equals the US total; the
  SUMLEV/LSAD vocabularies are exactly the expected sets.

The real-run receipt is `evidence/validation.json`.

## Build

```bash
# against pre-downloaded sources
python build_database.py --data-dir data/source --out data/census-pep.duckdb \
    --validation-out evidence/validation.json
# or let the script fetch the pinned files first
python build_database.py --download --data-dir data/source
```

Requires `duckdb`, `requests` and
[`datapond-build`](https://github.com/datapond-db/datapond-build) 0.1.5 (for the
`_metadata` / `_columns` dictionary tables and `DICTIONARY.md`).

## Query examples

```sql
ATTACH 'census-pep.duckdb' AS db;
-- fastest-growing states, 2024 -> 2025
SELECT name, popestimate2025 - popestimate2024 AS chg
FROM db.state_totals WHERE sumlev = '040' ORDER BY chg DESC LIMIT 10;
-- county with components
SELECT ctyname, popestimate2025, netmig2025, naturalchg2025
FROM db.county_totals WHERE sumlev = '050' AND state = '06'
ORDER BY popestimate2025 DESC LIMIT 10;
```

## License and citation

U.S. Census Bureau data are a U.S. government work (public domain). Cite the
U.S. Census Bureau, Population Estimates Program, Vintage 2025, per the Bureau's
[citation guidance](https://www.census.gov/about/policies/citation.html). Program
page: <https://www.census.gov/programs-surveys/popest.html>.

## Limitations

- Vintage 2025 supersedes earlier vintages but will itself be superseded by
  Vintage 2026; estimates are not census counts.
- Puerto Rico appears in `state_totals`/`state_popchg` (and PR municipios are not
  in `county_totals`; PR CBSA files exist separately and are out of scope).
- Demographic detail beyond national age-sex (state/county ASRH by race/ethnicity,
  single-year-of-age files, housing units) is out of scope here.
- The 2020 component columns cover a quarter-year; comparisons of 2020 component
  values with later full years are not like-for-like.
