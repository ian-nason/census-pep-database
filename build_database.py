#!/usr/bin/env python3
"""Build the Census PEP Vintage 2025 population-estimates database from the seven
official Vintage 2025 export CSVs on www2.census.gov.

This is a FRESH implementation. A prior private workstream materialized "seven
actual exports plus hashes/bytes, including companion controls" for the same
program, but its file list and code are unrecoverable; the seven core exports
below were selected anew and are documented as a fresh scope decision, not a
reproduction. No byte-level identity with the lost package is claimed.

In-scope exports (Vintage 2025, www2.census.gov/programs-surveys/popest/):

* NST-EST2025-ALLDATA.csv          nation / regions / divisions / states totals + components
* NST-EST2025-POPCHG2020-2025.csv  state population change and ranks
* co-est2025-alldata.csv           county totals + components
* nc-est2025-agesex-res.csv        national resident population by age and sex
* cbsa-est2025-alldata.csv         metropolitan/micropolitan (CBSA) totals + components
* csa-est2025-alldata.csv          combined statistical area totals + components
* sub-est2025.csv                  incorporated places / minor civil divisions totals

Companion controls (hashed, recorded in the `sources` table, not parsed into rows):
the seven matching file-layout PDFs plus the Vintage 2025 release notes.

Semantics preserved:
* FIPS/geo codes are VARCHAR with leading zeros intact (STATE '01', COUNTY '001', ...).
* POPESTIMATEyyyy is the July 1, yyyy estimate of Vintage 2025; ESTIMATESBASE2020 is
  the April 1, 2020 estimates base. Every table carries vintage = 2025: the vintage
  (release series) is distinct from the estimate date (the yyyy in each column).
* Rank columns in the POPCHG file contain 'X' for non-ranked rows (nation, regions,
  divisions, Puerto Rico); they are stored as INTEGER with NULL for 'X' and the 'X'
  count is asserted to equal the non-state row count (GATE B) so nothing is silently
  dropped.
* Component columns for 2020 cover April 1 - June 30, 2020 (a partial period); rate
  columns (R*) start in 2021. Nothing is imputed.

Usage:
    python build_database.py --data-dir downloads/census-pep --out data/census-pep.duckdb \
        --validation-out evidence/validation.json
    python build_database.py --download --data-dir data/source  # fetch pinned sources first
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

SOURCE_PAGE = "https://www.census.gov/programs-surveys/popest.html"
DATASET_ROOT = "https://www2.census.gov/programs-surveys/popest/"
CITATION_PAGE = "https://www.census.gov/about/policies/citation.html"
VINTAGE = 2025

# Pinned identity of every in-scope file (retrieved 2026-12-20 from www2.census.gov).
# role: export = parsed into a table; control = companion file-layout / release notes,
# hashed and recorded but not parsed.
SOURCES = [
    # seven core exports
    ("NST-EST2025-ALLDATA.csv", "export", "state_totals",
     "datasets/2020-2025/state/totals/NST-EST2025-ALLDATA.csv",
     "92188e29cb0a67dcf95afa7d6c47359409782f086478b70ea4128eb70e223ca9", 53555,
     "Tue, 27 Jan 2026 13:45:29 GMT"),
    ("NST-EST2025-POPCHG2020-2025.csv", "export", "state_popchg",
     "datasets/2020-2025/state/totals/NST-EST2025-POPCHG2020-2025.csv",
     "c36012c501fbd22ed45db5216eecf9d86bccc58235582840366d8f2fd667260e", 16696,
     "Tue, 27 Jan 2026 13:45:29 GMT"),
    ("co-est2025-alldata.csv", "export", "county_totals",
     "datasets/2020-2025/counties/totals/co-est2025-alldata.csv",
     "4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5", 2071735,
     "Thu, 26 Mar 2026 12:15:28 GMT"),
    ("nc-est2025-agesex-res.csv", "export", "national_agesex",
     "datasets/2020-2025/national/asrh/nc-est2025-agesex-res.csv",
     "6436d4f6972d415caf14cb20776807bc031fc9f1bfc9d6ff26055d592a2b0230", 18282,
     "Thu, 09 Apr 2026 13:46:11 GMT"),
    ("cbsa-est2025-alldata.csv", "export", "cbsa_totals",
     "datasets/2020-2025/metro/totals/cbsa-est2025-alldata.csv",
     "bf6fad83753456413d047d1acebeb434bd067eba9d6d0be62b3f737ad1301852", 827252,
     "Thu, 26 Mar 2026 12:30:28 GMT"),
    ("csa-est2025-alldata.csv", "export", "csa_totals",
     "datasets/2020-2025/metro/totals/csa-est2025-alldata.csv",
     "91fd3621ba852de9970739451e4b539b47e72da5afe31458778c41ac0450210f", 632859,
     "Thu, 26 Mar 2026 12:30:28 GMT"),
    ("sub-est2025.csv", "export", "subcounty_totals",
     "datasets/2020-2025/cities/totals/sub-est2025.csv",
     "e3508f5201465913476d4ddf91740f191f7977c9f2614a2a7e30b5fd22027934", 7464556,
     "Thu, 14 May 2026 12:45:32 GMT"),
    # companion controls: file layouts + release notes
    ("NST-EST2025-ALLDATA.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/NST-EST2025-ALLDATA.pdf",
     "20b35f224039faf1f0a09a281b53ece071a31d3a963943046917d6ee5a81c7f2", 104772,
     "Tue, 27 Jan 2026 13:45:30 GMT"),
    ("NST-EST2025-POPCHG2020-2025.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/NST-EST2025-POPCHG2020-2025.pdf",
     "493dda79fad64cb91cfb5a6454116386e4ea54b84e9ff816bfb0c3c26e63587c", 95538,
     "Tue, 27 Jan 2026 13:45:30 GMT"),
    ("CO-EST2025-ALLDATA.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/CO-EST2025-ALLDATA.pdf",
     "e4505092c49ce54a3b73867f446b341655c8cc137e3d61ed7cce6b4423e6fb90", 77003,
     "Thu, 26 Mar 2026 12:30:32 GMT"),
    ("NC-EST2025-AGESEX-RES.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/NC-EST2025-AGESEX-RES.pdf",
     "98a8e75c364ef4289a3a549efcb43de42eeb0e188e71753518bf37e9d5ed5cde", 134688,
     "Thu, 09 Apr 2026 14:01:13 GMT"),
    ("CBSA-EST2025-ALLDATA.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/CBSA-EST2025-ALLDATA.pdf",
     "002c5fe389c18a52b5534cc79e4c74a9231c51bf86e79e30437ecb8fa3f30408", 132098,
     "Thu, 26 Mar 2026 12:30:32 GMT"),
    ("CSA-EST2025-ALLDATA.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/CSA-EST2025-ALLDATA.pdf",
     "514b3b2c1800446c09be4cbc65c333dc5bb82243977d3c7d5610e7a74a598e9f", 132136,
     "Thu, 26 Mar 2026 12:30:32 GMT"),
    ("SUB-EST2025.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2025/SUB-EST2025.pdf",
     "f1d57a5742df4b8c48acba69458c46ff72340c6504f8ba519ec3d0f50cdebbf9", 65947,
     "Thu, 14 May 2026 12:45:33 GMT"),
    ("2025-est-relnotes.pdf", "control", None,
     "technical-documentation/methodology/2020-2025/2025-est-relnotes.pdf",
     "506d7422552b1a622fa1b3d1e7e4d2a426469c54c9185852cbd1e3e81b7e5893", 301730,
     "Thu, 14 May 2026 12:45:33 GMT"),
]

RETRIEVED = "2026-12-20"

# Vintage 2026 ADDITION (retrieved 2026-12-23). As of that date the Census Bureau
# has released Vintage 2026 for the NATION/STATE level only: the two state-totals
# exports below (posted Dec 17, 2026). The county, metro (CBSA/CSA), subcounty and
# national age-sex Vintage 2026 directories were checked individually on 2026-12-23
# and all returned 404 (not yet released). The Vintage 2025 tables above are kept
# unchanged and remain selectable (vintage = 2025).
VINTAGE_2026 = 2026
RETRIEVED_2026 = "2026-12-23"
SOURCES_2026 = [
    ("NST-EST2026-ALLDATA.csv", "export", "state_totals_v2026",
     "datasets/2020-2026/state/totals/NST-EST2026-ALLDATA.csv",
     "cacbfeec147ad84e830597f231ded7dfce786e671deb5fa7372be3463ab08aec", 62800,
     "Thu, 17 Dec 2026 13:31:30 GMT"),
    ("NST-EST2026-POPCHG2020-2026.csv", "export", "state_popchg_v2026",
     "datasets/2020-2026/state/totals/NST-EST2026-POPCHG2020-2026.csv",
     "1bafe24800f0f4db1df865745f1c9ee991687560303cef89900e79a957a413c3", 19113,
     "Thu, 17 Dec 2026 13:31:30 GMT"),
    ("NST-EST2026-ALLDATA.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2026/NST-EST2026-ALLDATA.pdf",
     "ee0f1371cb4a543193e764612c888e6d116341b942373a5f3af7c2f3a4e2fbca", 300225,
     "Thu, 17 Dec 2026 13:31:31 GMT"),
    ("NST-EST2026-POPCHG2020-2026.pdf", "control", None,
     "technical-documentation/file-layouts/2020-2026/NST-EST2026-POPCHG2020-2026.pdf",
     "dfcd46b473d48b0b93f875107c80ec6bee71a06773283c3b886e1d1c83efd79c", 295689,
     "Thu, 17 Dec 2026 13:46:30 GMT"),
    ("2026-est-relnotes.pdf", "control", None,
     "technical-documentation/methodology/2020-2026/2026-est-relnotes.pdf",
     "d97876a8c1a6b1fcf143de5a541a3ba3e18e6d62de5d0f03c2ffe6e1f9aac842", 315812,
     "Thu, 17 Dec 2026 13:46:30 GMT"),
]

# (vintage, retrieved, source-tuple) for every pinned file of both vintages.
def all_sources():
    for s in SOURCES:
        yield VINTAGE, RETRIEVED, s
    for s in SOURCES_2026:
        yield VINTAGE_2026, RETRIEVED_2026, s


class BuildError(RuntimeError):
    pass


def sha256_file(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    n = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
            n += len(chunk)
    return h.hexdigest(), n


def validate_sources(data_dir: Path) -> dict:
    """GATE A: every pinned source file present with the pinned sha256 + bytes."""
    report, failures = {}, []
    for _v, _r, (name, role, table, rel, sha, size, _lm) in all_sources():
        p = data_dir / name
        if not p.exists():
            failures.append(f"missing source file: {name}")
            report[name] = {"present": False}
            continue
        actual_sha, actual_size = sha256_file(p)
        ok = actual_sha == sha and actual_size == size
        report[name] = {"present": True, "expected_sha256": sha, "actual_sha256": actual_sha,
                        "expected_bytes": size, "actual_bytes": actual_size, "match": ok}
        if not ok:
            failures.append(f"hash/size mismatch for {name}")
    if failures:
        raise BuildError("GATE A failed - sources do not match the pinned Vintage 2025 "
                         "edition:\n  " + "\n  ".join(failures))
    return report


def decode(raw: bytes) -> tuple[str, str]:
    """Census ships UTF-8 or cp1252/latin-1 depending on the file."""
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("cp1252"), "cp1252"


def read_csv_rows(path: Path) -> tuple[list[str], list[list[str]], str]:
    text, enc = decode(path.read_bytes())
    rows = [r for r in csv.reader(io.StringIO(text)) if r and any(c.strip() for c in r)]
    return rows[0], rows[1:], enc


# ---------------------------------------------------------------------------
# Column typing. Columns are typed by exact pinned headers; anything unexpected
# fails loudly so a re-posted edition cannot be silently mistyped.

GEO_VARCHAR = {
    "SUMLEV", "REGION", "DIVISION", "STATE", "COUNTY", "PLACE", "COUSUB", "CONCIT",
    "PRIMGEO_FLAG", "FUNCSTAT", "NAME", "STNAME", "CTYNAME", "CBSA", "MDIV", "STCOU",
    "CSA", "LSAD",
}


def column_type(col: str) -> str:
    """Return the DuckDB type for a pinned source column name."""
    if col in GEO_VARCHAR:
        return "VARCHAR"
    if col in ("SEX", "AGE"):
        return "INTEGER"
    if col.startswith("NRANK_"):
        return "RANK"  # INTEGER, 'X' -> NULL (counted)
    if col.startswith(("RBIRTH", "RDEATH", "RNATURALCHG", "RINTERNATIONALMIG",
                       "RDOMESTICMIG", "RNETMIG")) or col.startswith("PPOPCHG"):
        return "DOUBLE"
    if col.startswith(("ESTIMATESBASE", "POPESTIMATE", "NPOPCHG", "BIRTHS", "DEATHS",
                       "NATURALCHG", "INTERNATIONALMIG", "DOMESTICMIG", "NETMIG",
                       "RESIDUAL", "GQESTIMATESBASE", "GQESTIMATES")):
        return "BIGINT"
    raise BuildError(f"unpinned column name: {col!r}")


EXPECTED_HEADERS = {
    "state_totals": None,  # checked structurally below (95 columns)
    "state_popchg": None,
    "county_totals": None,
    "national_agesex": ["SEX", "AGE", "ESTIMATESBASE2020", "POPESTIMATE2020",
                        "POPESTIMATE2021", "POPESTIMATE2022", "POPESTIMATE2023",
                        "POPESTIMATE2024", "POPESTIMATE2025"],
    "cbsa_totals": None,
    "csa_totals": None,
    "subcounty_totals": ["SUMLEV", "STATE", "COUNTY", "PLACE", "COUSUB", "CONCIT",
                         "PRIMGEO_FLAG", "FUNCSTAT", "NAME", "STNAME",
                         "ESTIMATESBASE2020", "POPESTIMATE2020", "POPESTIMATE2021",
                         "POPESTIMATE2022", "POPESTIMATE2023", "POPESTIMATE2024",
                         "POPESTIMATE2025"],
}


def convert_cell(col: str, typ: str, v: str, stats: dict):
    v = v.strip()
    if typ == "VARCHAR":
        return v
    if v == "":
        raise BuildError(f"blank value in typed column {col}")
    if typ == "RANK":
        if v == "X":
            stats["rank_x"] = stats.get("rank_x", 0) + 1
            return None
        return int(v)
    if typ == "INTEGER" or typ == "BIGINT":
        return int(v)
    if typ == "DOUBLE":
        return float(v)
    raise BuildError(f"unknown type {typ}")


def parse_table(table: str, path: Path, report: dict) -> tuple[list[str], list[str], list[list]]:
    header, rows, enc = read_csv_rows(path)
    header = [h.strip() for h in header]
    exp = EXPECTED_HEADERS.get(table)
    if exp is not None and header != exp:
        raise BuildError(f"{table}: unexpected header {header!r}")
    types = [column_type(c) for c in header]
    stats: dict = {}
    out = []
    for r in rows:
        if len(r) != len(header):
            raise BuildError(f"{table}: row with {len(r)} cells (expected {len(header)}): {r[:4]!r}")
        out.append([convert_cell(c, t, v, stats) for c, t, v in zip(header, types, r)])
    report[table] = {"file": path.name, "encoding": enc, "rows": len(out),
                     "columns": len(header), **stats}
    return header, types, out


# ---------------------------------------------------------------------------
# GATE B: structural + cross-file consistency checks (fresh baseline, recorded).

def reconcile(tables: dict, report: dict) -> None:
    checks = {}

    def col(tbl, name):
        header = tables[tbl]["header"]
        i = header.index(name)
        return [r[i] for r in tables[tbl]["rows"]]

    def rows_where(tbl, name, value):
        header = tables[tbl]["header"]
        i = header.index(name)
        return [r for r in tables[tbl]["rows"] if r[i] == value]

    # state_totals: 1 US + 4 regions + 9 divisions + 51 states/DC + PR = 66 rows
    st = tables["state_totals"]["rows"]
    sumlev = col("state_totals", "SUMLEV")
    from collections import Counter
    checks["state_totals_sumlev"] = dict(Counter(sumlev))
    if Counter(sumlev) != Counter({"010": 1, "020": 4, "030": 9, "040": 52}):
        raise BuildError(f"state_totals SUMLEV counts unexpected: {Counter(sumlev)}")

    h = tables["state_totals"]["header"]
    i_pop25, i_state, i_name = h.index("POPESTIMATE2025"), h.index("STATE"), h.index("NAME")
    us = [r for r in st if r[h.index("SUMLEV")] == "010"][0]
    us_pop25 = us[i_pop25]
    states = [r for r in st if r[h.index("SUMLEV")] == "040"]
    sum_states = sum(r[i_pop25] for r in states if r[i_state] != "72")
    checks["us_popestimate2025"] = us_pop25
    checks["sum_states_dc_popestimate2025"] = sum_states
    if sum_states != us_pop25:
        raise BuildError(f"states+DC 2025 sum {sum_states} != US total {us_pop25}")
    if not any(r[i_state] == "72" for r in states):
        raise BuildError("Puerto Rico (STATE=72) missing from state_totals")

    # state_popchg agrees with state_totals on every shared estimate column.
    # Geography key: STATE alone is '00' for the nation, regions and divisions,
    # so key on (SUMLEV, REGION, DIVISION, STATE).
    pc = tables["state_popchg"]
    hp = pc["header"]
    shared = [c for c in hp if c in h and c.startswith(("ESTIMATESBASE", "POPESTIMATE", "NPOPCHG_"))]

    def geo_key(row, header):
        return tuple(row[header.index(c)] for c in ("SUMLEV", "REGION", "DIVISION", "STATE"))

    st_geo = {geo_key(r, h): r for r in st}
    st_key = {r[i_state]: r for r in st if r[h.index("SUMLEV")] == "040"}
    if len(st_geo) != len(st):
        raise BuildError("state_totals geography key is not unique")
    mismatches = 0
    for r in pc["rows"]:
        srow = st_geo.get(geo_key(r, hp))
        if srow is None:
            raise BuildError("state_popchg geography missing from state_totals")
        for c in shared:
            if r[hp.index(c)] != srow[h.index(c)]:
                mismatches += 1
    checks["popchg_shared_columns"] = len(shared)
    checks["popchg_vs_totals_shared_cell_mismatches"] = mismatches
    if mismatches:
        raise BuildError(f"{mismatches} shared cells differ between POPCHG and ALLDATA")
    # Rank 'X' appears only for the nation and Puerto Rico (regions and divisions
    # ARE ranked within their own level in this file); each such row is all-X.
    rank_cols = [c for c in hp if c.startswith("NRANK_")]
    x_rows = []
    for r in pc["rows"]:
        nx = sum(1 for c in rank_cols if r[hp.index(c)] is None)
        if nx:
            if nx != len(rank_cols):
                raise BuildError(f"partially ranked row: {r[hp.index('NAME')]}")
            x_rows.append((r[hp.index("SUMLEV")], r[hp.index("STATE")]))
    checks["rank_x_rows"] = x_rows
    checks["rank_x_cells"] = report["state_popchg"].get("rank_x", 0)
    if sorted(x_rows) != [("010", "00"), ("040", "72")]:
        raise BuildError(f"unexpected 'X'-ranked rows: {x_rows}")

    # county_totals: state rows (SUMLEV 040) must equal state_totals; county rows
    # (SUMLEV 050) must sum to their state on POPESTIMATE2025.
    ct = tables["county_totals"]
    hc = ct["header"]
    c_sumlev = Counter(r[hc.index("SUMLEV")] for r in ct["rows"])
    checks["county_totals_sumlev"] = dict(c_sumlev)
    if set(c_sumlev) != {"040", "050"}:
        raise BuildError(f"county_totals SUMLEV values unexpected: {set(c_sumlev)}")
    co_state = {r[hc.index("STATE")]: r[hc.index("POPESTIMATE2025")]
                for r in ct["rows"] if r[hc.index("SUMLEV")] == "040"}
    bad = []
    from collections import defaultdict
    co_sum = defaultdict(int)
    for r in ct["rows"]:
        if r[hc.index("SUMLEV")] == "050":
            co_sum[r[hc.index("STATE")]] += r[hc.index("POPESTIMATE2025")]
    for s, total in co_state.items():
        if co_sum[s] != total:
            bad.append(s)
        st_row = st_key.get(s)
        if st_row is None or st_row[i_pop25] != total:
            bad.append(s + "(vs state_totals)")
    checks["county_sum_mismatch_states"] = bad
    if bad:
        raise BuildError(f"county sums do not reconcile for states: {bad}")
    checks["counties_050"] = c_sumlev["050"]

    # national_agesex: both-sexes all-ages row equals the US resident total
    na = tables["national_agesex"]
    hn = na["header"]
    allrow = [r for r in na["rows"] if r[hn.index("SEX")] == 0 and r[hn.index("AGE")] == 999]
    if len(allrow) != 1:
        raise BuildError("national_agesex: expected exactly one SEX=0/AGE=999 row")
    checks["agesex_total_2025"] = allrow[0][hn.index("POPESTIMATE2025")]
    if checks["agesex_total_2025"] != us_pop25:
        raise BuildError(f"agesex US total {checks['agesex_total_2025']} != {us_pop25}")
    ages = Counter(r[hn.index("SEX")] for r in na["rows"])
    if ages != Counter({0: 102, 1: 102, 2: 102}):
        raise BuildError(f"national_agesex SEX x AGE structure unexpected: {ages}")

    # subcounty_totals: its SUMLEV 040 state rows equal state_totals
    sb = tables["subcounty_totals"]
    hs = sb["header"]
    checks["subcounty_sumlev"] = dict(Counter(r[hs.index("SUMLEV")] for r in sb["rows"]))
    bad = []
    for r in sb["rows"]:
        if r[hs.index("SUMLEV")] == "040":
            srow = st_key.get(r[hs.index("STATE")])
            if srow is None or srow[i_pop25] != r[hs.index("POPESTIMATE2025")]:
                bad.append(r[hs.index("STATE")])
    checks["subcounty_state_mismatches"] = bad
    if bad:
        raise BuildError(f"subcounty state rows do not match state_totals: {bad}")

    # cbsa/csa: LSAD vocabulary recorded; totals are overlapping aggregates, not
    # summed to the nation (metro areas do not partition the US).
    for t in ("cbsa_totals", "csa_totals"):
        ht = tables[t]["header"]
        checks[f"{t}_lsad"] = dict(Counter(r[ht.index("LSAD")] for r in tables[t]["rows"]))

    report["reconciliation"] = checks


def reconcile_v2026(tables: dict, report: dict) -> None:
    """GATE B for the Vintage 2026 state-level addition, mirroring the Vintage 2025
    state checks, plus a recorded (not failing) cross-vintage revision summary:
    Vintage 2026 re-estimates 2020-2025, so overlapping years may legitimately
    differ from the Vintage 2025 tables."""
    from collections import Counter
    checks: dict = {}

    st = tables["state_totals_v2026"]["rows"]
    h = tables["state_totals_v2026"]["header"]
    sumlev = [r[h.index("SUMLEV")] for r in st]
    checks["state_totals_sumlev"] = dict(Counter(sumlev))
    if Counter(sumlev) != Counter({"010": 1, "020": 4, "030": 9, "040": 52}):
        raise BuildError(f"state_totals_v2026 SUMLEV counts unexpected: {Counter(sumlev)}")
    i_pop26, i_state = h.index("POPESTIMATE2026"), h.index("STATE")
    us = [r for r in st if r[h.index("SUMLEV")] == "010"][0]
    us_pop26 = us[i_pop26]
    states = [r for r in st if r[h.index("SUMLEV")] == "040"]
    sum_states = sum(r[i_pop26] for r in states if r[i_state] != "72")
    checks["us_popestimate2026"] = us_pop26
    checks["sum_states_dc_popestimate2026"] = sum_states
    if sum_states != us_pop26:
        raise BuildError(f"v2026 states+DC sum {sum_states} != US total {us_pop26}")
    if not any(r[i_state] == "72" for r in states):
        raise BuildError("Puerto Rico (STATE=72) missing from state_totals_v2026")

    # popchg agrees with alldata on every shared estimate column
    pc = tables["state_popchg_v2026"]
    hp = pc["header"]
    shared = [c for c in hp if c in h and c.startswith(("ESTIMATESBASE", "POPESTIMATE", "NPOPCHG_"))]

    def geo_key(row, header):
        return tuple(row[header.index(c)] for c in ("SUMLEV", "REGION", "DIVISION", "STATE"))

    st_geo = {geo_key(r, h): r for r in st}
    if len(st_geo) != len(st):
        raise BuildError("state_totals_v2026 geography key is not unique")
    mismatches = 0
    for r in pc["rows"]:
        srow = st_geo.get(geo_key(r, hp))
        if srow is None:
            raise BuildError("state_popchg_v2026 geography missing from state_totals_v2026")
        for c in shared:
            if r[hp.index(c)] != srow[h.index(c)]:
                mismatches += 1
    checks["popchg_shared_columns"] = len(shared)
    checks["popchg_vs_totals_shared_cell_mismatches"] = mismatches
    if mismatches:
        raise BuildError(f"v2026: {mismatches} shared cells differ between POPCHG and ALLDATA")

    rank_cols = [c for c in hp if c.startswith("NRANK_")]
    x_rows = []
    for r in pc["rows"]:
        nx = sum(1 for c in rank_cols if r[hp.index(c)] is None)
        if nx:
            if nx != len(rank_cols):
                raise BuildError(f"v2026 partially ranked row: {r[hp.index('NAME')]}")
            x_rows.append((r[hp.index("SUMLEV")], r[hp.index("STATE")]))
    checks["rank_x_rows"] = x_rows
    if sorted(x_rows) != [("010", "00"), ("040", "72")]:
        raise BuildError(f"v2026 unexpected 'X'-ranked rows: {x_rows}")

    # Cross-vintage revision summary (recorded, never failing): compare the
    # overlapping POPESTIMATE2020..2025 columns per geography with Vintage 2025.
    h25 = tables["state_totals"]["header"]
    st25 = {geo_key(r, h25): r for r in tables["state_totals"]["rows"]}
    overlap_cols = [c for c in h if c in h25 and c.startswith(("ESTIMATESBASE", "POPESTIMATE"))]
    revised_cells = 0
    max_abs = 0
    for k, r in st_geo.items():
        r25 = st25.get(k)
        if r25 is None:
            raise BuildError(f"v2026 geography {k} missing from Vintage 2025 state_totals")
        for c in overlap_cols:
            d = r[h.index(c)] - r25[h25.index(c)]
            if d:
                revised_cells += 1
                max_abs = max(max_abs, abs(d))
    checks["cross_vintage_overlap_columns"] = len(overlap_cols)
    checks["cross_vintage_revised_cells"] = revised_cells
    checks["cross_vintage_max_abs_revision"] = max_abs
    report["reconciliation_v2026"] = checks


# ---------------------------------------------------------------------------

TABLE_DESCRIPTIONS = {
    "state_totals": "NST-EST2025-ALLDATA: annual resident population estimates (July 1, 2020-2025), April 1 2020 estimates base, components of change (births, deaths, migration, residual), group-quarters population and rates for the nation, 4 regions, 9 divisions, 50 states, DC and Puerto Rico",
    "state_popchg": "NST-EST2025-POPCHG2020-2025: numeric and percent population change per year plus national ranks (NRANK_* NULL where the source prints 'X': nation, regions, divisions, Puerto Rico)",
    "county_totals": "CO-EST2025-ALLDATA: county-level (SUMLEV 050) and state-level (SUMLEV 040) estimates, components of change, group quarters and rates; FIPS codes keep leading zeros",
    "national_agesex": "NC-EST2025-AGESEX-RES: national resident population by single year of age (0-100, 999 = all ages) and sex (0 both, 1 male, 2 female)",
    "cbsa_totals": "CBSA-EST2025-ALLDATA: metropolitan and micropolitan statistical areas, metropolitan divisions and their component counties (see LSAD); overlapping aggregates, not a partition of the US",
    "csa_totals": "CSA-EST2025-ALLDATA: combined statistical areas and their component CBSAs/divisions/counties (see LSAD)",
    "subcounty_totals": "SUB-EST2025: incorporated places, minor civil divisions, consolidated cities, county parts and state rows (see SUMLEV); total population only, no components at this level",
    "state_totals_v2026": "NST-EST2026-ALLDATA (Vintage 2026 addition, posted 2026-12-17, retrieved 2026-12-23): annual resident population estimates (July 1, 2020-2026), April 1 2020 estimates base, components of change, group quarters and rates for the nation, 4 regions, 9 divisions, 50 states, DC and Puerto Rico. Vintage 2026 re-estimates the whole 2020-2026 series; overlapping years may differ from the Vintage 2025 tables, which are preserved unchanged. As of 2026-12-23 the Census Bureau has released Vintage 2026 for the nation/state level ONLY: the county, metro (CBSA/CSA), subcounty and national age-sex Vintage 2026 files are not yet published (each directory checked individually; all 404), so those geographies exist here only at Vintage 2025",
    "state_popchg_v2026": "NST-EST2026-POPCHG2020-2026 (Vintage 2026 addition): numeric and percent population change per year 2020-2026 plus national ranks (NRANK_* NULL where the source prints 'X': nation, Puerto Rico); agrees cell-for-cell with state_totals_v2026 on shared columns",
    "sources": "Provenance: the seven parsed Vintage 2025 exports plus eight Vintage 2025 companion controls (file-layout PDFs, release notes), and the Vintage 2026 addition (two parsed state exports, two file layouts, release notes), each with URL, SHA-256, bytes, Last-Modified, retrieval date and vintage",
}


def build_db(tables: dict, out: Path, report: dict) -> dict:
    import duckdb
    from datapond_build.metadata import (build_columns_table, ensure_metadata,
                                         export_dictionary, user_tables)

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    con = duckdb.connect(str(out))
    con.execute("SET memory_limit='2GB'")
    con.execute("SET threads=2")

    for tname, t in tables.items():
        cols = []
        for c, typ in zip(t["header"], t["types"]):
            sql_t = {"RANK": "INTEGER"}.get(typ, typ)
            cols.append(f'"{c.lower()}" {sql_t}')
        cols.append("vintage INTEGER NOT NULL")
        con.execute(f'CREATE TABLE {tname} ({", ".join(cols)})')
        ncols = len(t["header"]) + 1
        tup = "(" + ",".join("?" for _ in range(ncols)) + ")"
        rows = t["rows"]
        chunk = max(1, 60000 // ncols)
        for start in range(0, len(rows), chunk):
            batch = rows[start:start + chunk]
            params: list = []
            for r in batch:
                params.extend(r)
                params.append(t.get("vintage", VINTAGE))
            con.execute(f"INSERT INTO {tname} VALUES " + ",".join([tup] * len(batch)), params)

    con.execute("""
        CREATE TABLE sources (
            file_name VARCHAR PRIMARY KEY,
            role VARCHAR NOT NULL,
            db_table VARCHAR,
            url VARCHAR NOT NULL,
            sha256 VARCHAR NOT NULL,
            bytes BIGINT NOT NULL,
            last_modified VARCHAR,
            retrieved DATE NOT NULL,
            vintage INTEGER NOT NULL
        )""")
    for vint, retr, (name, role, table, rel, sha, size, lm) in all_sources():
        con.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?)",
                    [name, role, table, DATASET_ROOT + rel, sha, size, lm, retr, vint])

    join_hints = {
        "state": "state_totals.state",
        "sumlev": "state_totals.sumlev",
    }
    tbls = user_tables(con)
    ensure_metadata(con, descriptions=TABLE_DESCRIPTIONS, tables=tbls,
                    source_url=SOURCE_PAGE,
                    license="Public domain (US government work); cite the US Census Bureau",
                    replace=True)
    build_columns_table(con, join_hints=join_hints, tables=tbls, quiet=True)
    export_dictionary(con, Path(__file__).resolve().parent / "DICTIONARY.md",
                      title="Census PEP Vintage 2025 Data Dictionary",
                      tables=tbls, style="registry")
    counts = {t: con.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in tbls}
    con.execute("CHECKPOINT")
    con.close()
    return counts


def download_all(data_dir: Path) -> None:
    import requests
    data_dir.mkdir(parents=True, exist_ok=True)
    for _v, _r, (name, role, table, rel, sha, size, _lm) in all_sources():
        url = DATASET_ROOT + rel
        print(f"downloading {url}")
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        (data_dir / name).write_bytes(r.content)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=Path("data/source"))
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--out", type=Path, default=Path("data/census-pep.duckdb"))
    ap.add_argument("--validation-out", type=Path, default=None)
    a = ap.parse_args(argv)

    report: dict = {"vintage": VINTAGE, "source_page": SOURCE_PAGE,
                    "citation_page": CITATION_PAGE, "retrieved": RETRIEVED}
    try:
        if a.download:
            download_all(a.data_dir)
        report["sources"] = validate_sources(a.data_dir)
        tables: dict = {}
        for vint, _r, (name, role, table, rel, sha, size, _lm) in all_sources():
            if role != "export":
                continue
            header, types, rows = parse_table(table, a.data_dir / name, report)
            tables[table] = {"header": header, "types": types, "rows": rows,
                             "vintage": vint}
        reconcile(tables, report)
        reconcile_v2026(tables, report)
        report["table_counts"] = build_db(tables, a.out, report)
        report["output"] = str(a.out)
        report["status"] = "ok"
        rc = 0
    except BuildError as e:
        report["status"] = "failed"
        report["error"] = str(e)
        rc = 1
    if a.validation_out:
        a.validation_out.parent.mkdir(parents=True, exist_ok=True)
        a.validation_out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "sources"}, indent=2)[:8000])
    print("BUILD OK ->" if rc == 0 else "BUILD FAILED", a.out if rc == 0 else "", file=sys.stdout if rc == 0 else sys.stderr)
    return rc


if __name__ == "__main__":
    sys.exit(main())
