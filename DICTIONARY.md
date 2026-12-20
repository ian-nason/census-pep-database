# Census PEP Vintage 2025 Data Dictionary

## cbsa_totals

CBSA-EST2025-ALLDATA: metropolitan and micropolitan statistical areas, metropolitan divisions and their component counties (see LSAD); overlapping aggregates, not a partition of the US

Rows: 2,806

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| cbsa | VARCHAR | 0.0% | 10100 |  |
| mdiv | VARCHAR | 0.0% |  |  |
| stcou | VARCHAR | 0.0% |  |  |
| name | VARCHAR | 0.0% | Abbeville County, SC |  |
| lsad | VARCHAR | 0.0% | County or equivalent |  |
| estimatesbase2020 | BIGINT | 0.0% | 100017 |  |
| popestimate2020 | BIGINT | 0.0% | 1001451 |  |
| popestimate2021 | BIGINT | 0.0% | 1000252 |  |
| popestimate2022 | BIGINT | 0.0% | 100185 |  |
| popestimate2023 | BIGINT | 0.0% | 100060 |  |
| popestimate2024 | BIGINT | 0.0% | 1000266 |  |
| popestimate2025 | BIGINT | 0.0% | 100562 |  |
| npopchg2020 | BIGINT | 0.0% | -1 |  |
| npopchg2021 | BIGINT | 0.0% | -1 |  |
| npopchg2022 | BIGINT | 0.0% | -1 |  |
| npopchg2023 | BIGINT | 0.0% | -1 |  |
| npopchg2024 | BIGINT | 0.0% | -1 |  |
| npopchg2025 | BIGINT | 0.0% | -1 |  |
| births2020 | BIGINT | 0.0% | 0 |  |
| births2021 | BIGINT | 0.0% | 1 |  |
| births2022 | BIGINT | 0.0% | 0 |  |
| births2023 | BIGINT | 0.0% | 0 |  |
| births2024 | BIGINT | 0.0% | 0 |  |
| births2025 | BIGINT | 0.0% | 0 |  |
| deaths2020 | BIGINT | 0.0% | 0 |  |
| deaths2021 | BIGINT | 0.0% | 0 |  |
| deaths2022 | BIGINT | 0.0% | 0 |  |
| deaths2023 | BIGINT | 0.0% | 0 |  |
| deaths2024 | BIGINT | 0.0% | 0 |  |
| deaths2025 | BIGINT | 0.0% | 0 |  |
| naturalchg2020 | BIGINT | 0.0% | -1 |  |
| naturalchg2021 | BIGINT | 0.0% | -1 |  |
| naturalchg2022 | BIGINT | 0.0% | -1 |  |
| naturalchg2023 | BIGINT | 0.0% | -1 |  |
| naturalchg2024 | BIGINT | 0.0% | -1 |  |
| naturalchg2025 | BIGINT | 0.0% | -1 |  |
| internationalmig2020 | BIGINT | 0.0% | -1 |  |
| internationalmig2021 | BIGINT | 0.0% | -1 |  |
| internationalmig2022 | BIGINT | 0.0% | -1 |  |
| internationalmig2023 | BIGINT | 0.0% | -1 |  |
| internationalmig2024 | BIGINT | 0.0% | -1 |  |
| internationalmig2025 | BIGINT | 0.0% | -1 |  |
| domesticmig2020 | BIGINT | 0.0% | -1 |  |
| domesticmig2021 | BIGINT | 0.0% | -1 |  |
| domesticmig2022 | BIGINT | 0.0% | -1 |  |
| domesticmig2023 | BIGINT | 0.0% | -1 |  |
| domesticmig2024 | BIGINT | 0.0% | -1 |  |
| domesticmig2025 | BIGINT | 0.0% | -1 |  |
| netmig2020 | BIGINT | 0.0% | -1 |  |
| netmig2021 | BIGINT | 0.0% | -1 |  |
| netmig2022 | BIGINT | 0.0% | -1 |  |
| netmig2023 | BIGINT | 0.0% | -1 |  |
| netmig2024 | BIGINT | 0.0% | -1 |  |
| netmig2025 | BIGINT | 0.0% | -1 |  |
| residual2020 | BIGINT | 0.0% | -1 |  |
| residual2021 | BIGINT | 0.0% | -1 |  |
| residual2022 | BIGINT | 0.0% | -1 |  |
| residual2023 | BIGINT | 0.0% | -1 |  |
| residual2024 | BIGINT | 0.0% | -1 |  |
| residual2025 | BIGINT | 0.0% | -1 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## county_totals

CO-EST2025-ALLDATA: county-level (SUMLEV 050) and state-level (SUMLEV 040) estimates, components of change, group quarters and rates; FIPS codes keep leading zeros

Rows: 3,195

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| sumlev | VARCHAR | 0.0% | 040 | state_totals.sumlev |
| region | VARCHAR | 0.0% | 1 |  |
| division | VARCHAR | 0.0% | 1 |  |
| state | VARCHAR | 0.0% | 01 | state_totals.state |
| county | VARCHAR | 0.0% | 000 |  |
| stname | VARCHAR | 0.0% | Alabama |  |
| ctyname | VARCHAR | 0.0% | Abbeville County |  |
| estimatesbase2020 | BIGINT | 0.0% | 100017 |  |
| popestimate2020 | BIGINT | 0.0% | 10000 |  |
| popestimate2021 | BIGINT | 0.0% | 1000252 |  |
| popestimate2022 | BIGINT | 0.0% | 10003 |  |
| popestimate2023 | BIGINT | 0.0% | 100060 |  |
| popestimate2024 | BIGINT | 0.0% | 100267 |  |
| popestimate2025 | BIGINT | 0.0% | 10002 |  |
| npopchg2020 | BIGINT | 0.0% | -1 |  |
| npopchg2021 | BIGINT | 0.0% | -1 |  |
| npopchg2022 | BIGINT | 0.0% | -1 |  |
| npopchg2023 | BIGINT | 0.0% | -1 |  |
| npopchg2024 | BIGINT | 0.0% | -1 |  |
| npopchg2025 | BIGINT | 0.0% | -1 |  |
| births2020 | BIGINT | 0.0% | 0 |  |
| births2021 | BIGINT | 0.0% | 0 |  |
| births2022 | BIGINT | 0.0% | 0 |  |
| births2023 | BIGINT | 0.0% | 0 |  |
| births2024 | BIGINT | 0.0% | 0 |  |
| births2025 | BIGINT | 0.0% | 0 |  |
| deaths2020 | BIGINT | 0.0% | 0 |  |
| deaths2021 | BIGINT | 0.0% | 0 |  |
| deaths2022 | BIGINT | 0.0% | 0 |  |
| deaths2023 | BIGINT | 0.0% | 0 |  |
| deaths2024 | BIGINT | 0.0% | 0 |  |
| deaths2025 | BIGINT | 0.0% | 0 |  |
| naturalchg2020 | BIGINT | 0.0% | -1 |  |
| naturalchg2021 | BIGINT | 0.0% | -1 |  |
| naturalchg2022 | BIGINT | 0.0% | -1 |  |
| naturalchg2023 | BIGINT | 0.0% | -1 |  |
| naturalchg2024 | BIGINT | 0.0% | -1 |  |
| naturalchg2025 | BIGINT | 0.0% | -1 |  |
| internationalmig2020 | BIGINT | 0.0% | -1 |  |
| internationalmig2021 | BIGINT | 0.0% | -1 |  |
| internationalmig2022 | BIGINT | 0.0% | -1 |  |
| internationalmig2023 | BIGINT | 0.0% | -1 |  |
| internationalmig2024 | BIGINT | 0.0% | -1 |  |
| internationalmig2025 | BIGINT | 0.0% | -1 |  |
| domesticmig2020 | BIGINT | 0.0% | -1 |  |
| domesticmig2021 | BIGINT | 0.0% | -1 |  |
| domesticmig2022 | BIGINT | 0.0% | -1 |  |
| domesticmig2023 | BIGINT | 0.0% | -1 |  |
| domesticmig2024 | BIGINT | 0.0% | -1 |  |
| domesticmig2025 | BIGINT | 0.0% | -1 |  |
| netmig2020 | BIGINT | 0.0% | -1 |  |
| netmig2021 | BIGINT | 0.0% | -1 |  |
| netmig2022 | BIGINT | 0.0% | -1 |  |
| netmig2023 | BIGINT | 0.0% | -1 |  |
| netmig2024 | BIGINT | 0.0% | -1 |  |
| netmig2025 | BIGINT | 0.0% | -1 |  |
| residual2020 | BIGINT | 0.0% | -1 |  |
| residual2021 | BIGINT | 0.0% | -1 |  |
| residual2022 | BIGINT | 0.0% | -1 |  |
| residual2023 | BIGINT | 0.0% | -1 |  |
| residual2024 | BIGINT | 0.0% | -1 |  |
| residual2025 | BIGINT | 0.0% | -1 |  |
| gqestimatesbase2020 | BIGINT | 0.0% | 0 |  |
| gqestimates2020 | BIGINT | 0.0% | 0 |  |
| gqestimates2021 | BIGINT | 0.0% | 0 |  |
| gqestimates2022 | BIGINT | 0.0% | 0 |  |
| gqestimates2023 | BIGINT | 0.0% | 0 |  |
| gqestimates2024 | BIGINT | 0.0% | 0 |  |
| gqestimates2025 | BIGINT | 0.0% | 0 |  |
| rbirth2021 | DOUBLE | 0.0% | 0.0 |  |
| rbirth2022 | DOUBLE | 0.0% | 0.0 |  |
| rbirth2023 | DOUBLE | 0.0% | 0.0 |  |
| rbirth2024 | DOUBLE | 0.0% | 0.0 |  |
| rbirth2025 | DOUBLE | 0.0% | 0.0 |  |
| rdeath2021 | DOUBLE | 0.0% | 0.0 |  |
| rdeath2022 | DOUBLE | 0.0% | 0.0 |  |
| rdeath2023 | DOUBLE | 0.0% | 0.0 |  |
| rdeath2024 | DOUBLE | 0.0% | 0.0 |  |
| rdeath2025 | DOUBLE | 0.0% | 0.0 |  |
| rnaturalchg2021 | DOUBLE | 0.0% | -0.03719354 |  |
| rnaturalchg2022 | DOUBLE | 0.0% | -0.007746539 |  |
| rnaturalchg2023 | DOUBLE | 0.0% | -0.007111836 |  |
| rnaturalchg2024 | DOUBLE | 0.0% | -0.011162022 |  |
| rnaturalchg2025 | DOUBLE | 0.0% | -0.015023587 |  |
| rinternationalmig2021 | DOUBLE | 0.0% | -0.013705765 |  |
| rinternationalmig2022 | DOUBLE | 0.0% | -0.017559108 |  |
| rinternationalmig2023 | DOUBLE | 0.0% | -0.008886203 |  |
| rinternationalmig2024 | DOUBLE | 0.0% | -0.016059269 |  |
| rinternationalmig2025 | DOUBLE | 0.0% | -0.008703107 |  |
| rdomesticmig2021 | DOUBLE | 0.0% | -0.011321848 |  |
| rdomesticmig2022 | DOUBLE | 0.0% | -0.052632964 |  |
| rdomesticmig2023 | DOUBLE | 0.0% | -0.006691727 |  |
| rdomesticmig2024 | DOUBLE | 0.0% | -0.020363385 |  |
| rdomesticmig2025 | DOUBLE | 0.0% | -0.024679628 |  |
| rnetmig2021 | DOUBLE | 0.0% | -0.01541711 |  |
| rnetmig2022 | DOUBLE | 0.0% | -0.023773782 |  |
| rnetmig2023 | DOUBLE | 0.0% | -0.023940723 |  |
| rnetmig2024 | DOUBLE | 0.0% | -0.016749802 |  |
| rnetmig2025 | DOUBLE | 0.0% | -0.026733679 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## csa_totals

CSA-EST2025-ALLDATA: combined statistical areas and their component CBSAs/divisions/counties (see LSAD)

Rows: 2,058

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| csa | VARCHAR | 0.0% | 101 |  |
| cbsa | VARCHAR | 0.0% |  |  |
| mdiv | VARCHAR | 0.0% |  |  |
| stcou | VARCHAR | 0.0% |  |  |
| name | VARCHAR | 0.0% | Abbeville County, SC |  |
| lsad | VARCHAR | 0.0% | Combined Statistical Area |  |
| estimatesbase2020 | BIGINT | 0.0% | 10016 |  |
| popestimate2020 | BIGINT | 0.0% | 10014493 |  |
| popestimate2021 | BIGINT | 0.0% | 1000252 |  |
| popestimate2022 | BIGINT | 0.0% | 100185 |  |
| popestimate2023 | BIGINT | 0.0% | 100060 |  |
| popestimate2024 | BIGINT | 0.0% | 1000266 |  |
| popestimate2025 | BIGINT | 0.0% | 100881 |  |
| npopchg2020 | BIGINT | 0.0% | -1 |  |
| npopchg2021 | BIGINT | 0.0% | -1 |  |
| npopchg2022 | BIGINT | 0.0% | -1 |  |
| npopchg2023 | BIGINT | 0.0% | -1 |  |
| npopchg2024 | BIGINT | 0.0% | -1 |  |
| npopchg2025 | BIGINT | 0.0% | -1 |  |
| births2020 | BIGINT | 0.0% | 10 |  |
| births2021 | BIGINT | 0.0% | 100 |  |
| births2022 | BIGINT | 0.0% | 10 |  |
| births2023 | BIGINT | 0.0% | 100 |  |
| births2024 | BIGINT | 0.0% | 100 |  |
| births2025 | BIGINT | 0.0% | 100 |  |
| deaths2020 | BIGINT | 0.0% | 10 |  |
| deaths2021 | BIGINT | 0.0% | 1001 |  |
| deaths2022 | BIGINT | 0.0% | 100 |  |
| deaths2023 | BIGINT | 0.0% | 1001 |  |
| deaths2024 | BIGINT | 0.0% | 1003 |  |
| deaths2025 | BIGINT | 0.0% | 10003 |  |
| naturalchg2020 | BIGINT | 0.0% | -1 |  |
| naturalchg2021 | BIGINT | 0.0% | -1 |  |
| naturalchg2022 | BIGINT | 0.0% | -1 |  |
| naturalchg2023 | BIGINT | 0.0% | -1 |  |
| naturalchg2024 | BIGINT | 0.0% | -1 |  |
| naturalchg2025 | BIGINT | 0.0% | -1 |  |
| internationalmig2020 | BIGINT | 0.0% | -1 |  |
| internationalmig2021 | BIGINT | 0.0% | -1 |  |
| internationalmig2022 | BIGINT | 0.0% | -1 |  |
| internationalmig2023 | BIGINT | 0.0% | -1 |  |
| internationalmig2024 | BIGINT | 0.0% | -1 |  |
| internationalmig2025 | BIGINT | 0.0% | -1 |  |
| domesticmig2020 | BIGINT | 0.0% | -1 |  |
| domesticmig2021 | BIGINT | 0.0% | -1 |  |
| domesticmig2022 | BIGINT | 0.0% | -10 |  |
| domesticmig2023 | BIGINT | 0.0% | -1 |  |
| domesticmig2024 | BIGINT | 0.0% | -10 |  |
| domesticmig2025 | BIGINT | 0.0% | -10 |  |
| netmig2020 | BIGINT | 0.0% | -1 |  |
| netmig2021 | BIGINT | 0.0% | -1 |  |
| netmig2022 | BIGINT | 0.0% | -1 |  |
| netmig2023 | BIGINT | 0.0% | -1 |  |
| netmig2024 | BIGINT | 0.0% | -1 |  |
| netmig2025 | BIGINT | 0.0% | -1 |  |
| residual2020 | BIGINT | 0.0% | -1 |  |
| residual2021 | BIGINT | 0.0% | -1 |  |
| residual2022 | BIGINT | 0.0% | -1 |  |
| residual2023 | BIGINT | 0.0% | -1 |  |
| residual2024 | BIGINT | 0.0% | -1 |  |
| residual2025 | BIGINT | 0.0% | -1 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## national_agesex

NC-EST2025-AGESEX-RES: national resident population by single year of age (0-100, 999 = all ages) and sex (0 both, 1 male, 2 female)

Rows: 306

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| sex | INTEGER | 0.0% | 0 |  |
| age | INTEGER | 0.0% | 0 |  |
| estimatesbase2020 | BIGINT | 0.0% | 1006197 |  |
| popestimate2020 | BIGINT | 0.0% | 1009408 |  |
| popestimate2021 | BIGINT | 0.0% | 1018548 |  |
| popestimate2022 | BIGINT | 0.0% | 102355 |  |
| popestimate2023 | BIGINT | 0.0% | 1028478 |  |
| popestimate2024 | BIGINT | 0.0% | 1019518 |  |
| popestimate2025 | BIGINT | 0.0% | 1029427 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## sources

Provenance: the seven parsed Vintage 2025 exports plus eight companion control files (file-layout PDFs, release notes) with URL, SHA-256, bytes, Last-Modified and retrieval date

Rows: 15

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| file_name | VARCHAR | 0.0% | 2025-est-relnotes.pdf |  |
| role | VARCHAR | 0.0% | control |  |
| db_table | VARCHAR | 53.3% | cbsa_totals |  |
| url | VARCHAR | 0.0% | https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/tot... |  |
| sha256 | VARCHAR | 0.0% | 002c5fe389c18a52b5534cc79e4c74a9231c51bf86e79e30437ecb8fa3f30408 |  |
| bytes | BIGINT | 0.0% | 104772 |  |
| last_modified | VARCHAR | 0.0% | Thu, 09 Apr 2026 13:46:11 GMT |  |
| retrieved | DATE | 0.0% | 2026-12-20 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## state_popchg

NST-EST2025-POPCHG2020-2025: numeric and percent population change per year plus national ranks (NRANK_* NULL where the source prints 'X': nation, regions, divisions, Puerto Rico)

Rows: 66

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| sumlev | VARCHAR | 0.0% | 010 | state_totals.sumlev |
| region | VARCHAR | 0.0% | 0 |  |
| division | VARCHAR | 0.0% | 0 |  |
| state | VARCHAR | 0.0% | 00 | state_totals.state |
| name | VARCHAR | 0.0% | Alabama |  |
| estimatesbase2020 | BIGINT | 0.0% | 10079362 |  |
| popestimate2020 | BIGINT | 0.0% | 10072294 |  |
| popestimate2021 | BIGINT | 0.0% | 10042362 |  |
| popestimate2022 | BIGINT | 0.0% | 10043906 |  |
| popestimate2023 | BIGINT | 0.0% | 10062124 |  |
| popestimate2024 | BIGINT | 0.0% | 10099962 |  |
| popestimate2025 | BIGINT | 0.0% | 10127884 |  |
| npopchg_2020 | BIGINT | 0.0% | -107159 |  |
| npopchg_2021 | BIGINT | 0.0% | -10782 |  |
| npopchg_2022 | BIGINT | 0.0% | -11918 |  |
| npopchg_2023 | BIGINT | 0.0% | -16354 |  |
| npopchg_2024 | BIGINT | 0.0% | -1201 |  |
| npopchg_2025 | BIGINT | 0.0% | -1255 |  |
| ppopchg_2020 | DOUBLE | 0.0% | -0.007720702 |  |
| ppopchg_2021 | DOUBLE | 0.0% | -0.038068188 |  |
| ppopchg_2022 | DOUBLE | 0.0% | -0.007168112 |  |
| ppopchg_2023 | DOUBLE | 0.0% | -0.045969347 |  |
| ppopchg_2024 | DOUBLE | 0.0% | -0.03973414 |  |
| ppopchg_2025 | DOUBLE | 0.0% | -0.02404434 |  |
| nrank_estbase2020 | INTEGER | 3.0% | 1 |  |
| nrank_popest2020 | INTEGER | 3.0% | 1 |  |
| nrank_popest2021 | INTEGER | 3.0% | 1 |  |
| nrank_popest2022 | INTEGER | 3.0% | 1 |  |
| nrank_popest2023 | INTEGER | 3.0% | 1 |  |
| nrank_popest2024 | INTEGER | 3.0% | 1 |  |
| nrank_popest2025 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2020 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2021 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2022 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2023 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2024 | INTEGER | 3.0% | 1 |  |
| nrank_npchg2025 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2020 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2021 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2022 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2023 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2024 | INTEGER | 3.0% | 1 |  |
| nrank_ppchg2025 | INTEGER | 3.0% | 1 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## state_totals

NST-EST2025-ALLDATA: annual resident population estimates (July 1, 2020-2025), April 1 2020 estimates base, components of change (births, deaths, migration, residual), group-quarters population and rates for the nation, 4 regions, 9 divisions, 50 states, DC and Puerto Rico

Rows: 66

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| sumlev | VARCHAR | 0.0% | 010 | state_totals.sumlev |
| region | VARCHAR | 0.0% | 0 |  |
| division | VARCHAR | 0.0% | 0 |  |
| state | VARCHAR | 0.0% | 00 | state_totals.state |
| name | VARCHAR | 0.0% | Alabama |  |
| estimatesbase2020 | BIGINT | 0.0% | 10079362 |  |
| popestimate2020 | BIGINT | 0.0% | 10072294 |  |
| popestimate2021 | BIGINT | 0.0% | 10042362 |  |
| popestimate2022 | BIGINT | 0.0% | 10043906 |  |
| popestimate2023 | BIGINT | 0.0% | 10062124 |  |
| popestimate2024 | BIGINT | 0.0% | 10099962 |  |
| popestimate2025 | BIGINT | 0.0% | 10127884 |  |
| npopchg_2020 | BIGINT | 0.0% | -107159 |  |
| npopchg_2021 | BIGINT | 0.0% | -10782 |  |
| npopchg_2022 | BIGINT | 0.0% | -11918 |  |
| npopchg_2023 | BIGINT | 0.0% | -16354 |  |
| npopchg_2024 | BIGINT | 0.0% | -1201 |  |
| npopchg_2025 | BIGINT | 0.0% | -1255 |  |
| births2020 | BIGINT | 0.0% | 10277 |  |
| births2021 | BIGINT | 0.0% | 10010 |  |
| births2022 | BIGINT | 0.0% | 102595 |  |
| births2023 | BIGINT | 0.0% | 10049 |  |
| births2024 | BIGINT | 0.0% | 101187 |  |
| births2025 | BIGINT | 0.0% | 10021 |  |
| deaths2020 | BIGINT | 0.0% | 103054 |  |
| deaths2021 | BIGINT | 0.0% | 109407 |  |
| deaths2022 | BIGINT | 0.0% | 110519 |  |
| deaths2023 | BIGINT | 0.0% | 10543 |  |
| deaths2024 | BIGINT | 0.0% | 10299 |  |
| deaths2025 | BIGINT | 0.0% | 10325 |  |
| naturalchg2020 | BIGINT | 0.0% | -10824 |  |
| naturalchg2021 | BIGINT | 0.0% | -10448 |  |
| naturalchg2022 | BIGINT | 0.0% | -12823 |  |
| naturalchg2023 | BIGINT | 0.0% | -1076 |  |
| naturalchg2024 | BIGINT | 0.0% | -1022 |  |
| naturalchg2025 | BIGINT | 0.0% | -10708 |  |
| internationalmig2020 | BIGINT | 0.0% | -1528 |  |
| internationalmig2021 | BIGINT | 0.0% | -4317 |  |
| internationalmig2022 | BIGINT | 0.0% | -28141 |  |
| internationalmig2023 | BIGINT | 0.0% | -54 |  |
| internationalmig2024 | BIGINT | 0.0% | 10063 |  |
| internationalmig2025 | BIGINT | 0.0% | -2779 |  |
| domesticmig2020 | BIGINT | 0.0% | -11063 |  |
| domesticmig2021 | BIGINT | 0.0% | -108364 |  |
| domesticmig2022 | BIGINT | 0.0% | -11105 |  |
| domesticmig2023 | BIGINT | 0.0% | -1074 |  |
| domesticmig2024 | BIGINT | 0.0% | -11252 |  |
| domesticmig2025 | BIGINT | 0.0% | -12100 |  |
| netmig2020 | BIGINT | 0.0% | -10160 |  |
| netmig2021 | BIGINT | 0.0% | -1009 |  |
| netmig2022 | BIGINT | 0.0% | -11401 |  |
| netmig2023 | BIGINT | 0.0% | -11675 |  |
| netmig2024 | BIGINT | 0.0% | -1575 |  |
| netmig2025 | BIGINT | 0.0% | -103 |  |
| residual2020 | BIGINT | 0.0% | -1066 |  |
| residual2021 | BIGINT | 0.0% | -109 |  |
| residual2022 | BIGINT | 0.0% | -10450 |  |
| residual2023 | BIGINT | 0.0% | -1 |  |
| residual2024 | BIGINT | 0.0% | -105 |  |
| residual2025 | BIGINT | 0.0% | -10 |  |
| gqestimatesbase2020 | BIGINT | 0.0% | 109801 |  |
| gqestimates2020 | BIGINT | 0.0% | 1137576 |  |
| gqestimates2021 | BIGINT | 0.0% | 101847 |  |
| gqestimates2022 | BIGINT | 0.0% | 100176 |  |
| gqestimates2023 | BIGINT | 0.0% | 100170 |  |
| gqestimates2024 | BIGINT | 0.0% | 100518 |  |
| gqestimates2025 | BIGINT | 0.0% | 100589 |  |
| rbirth2021 | DOUBLE | 0.0% | 10.00668763 |  |
| rbirth2022 | DOUBLE | 0.0% | 10.042872329 |  |
| rbirth2023 | DOUBLE | 0.0% | 10.042260954 |  |
| rbirth2024 | DOUBLE | 0.0% | 10.182284174 |  |
| rbirth2025 | DOUBLE | 0.0% | 10.115024196 |  |
| rdeath2021 | DOUBLE | 0.0% | 10.05528416 |  |
| rdeath2022 | DOUBLE | 0.0% | 10.040322869 |  |
| rdeath2023 | DOUBLE | 0.0% | 10.099076279 |  |
| rdeath2024 | DOUBLE | 0.0% | 10.116553169 |  |
| rdeath2025 | DOUBLE | 0.0% | 10.023437387 |  |
| rnaturalchg2021 | DOUBLE | 0.0% | -0.03719354 |  |
| rnaturalchg2022 | DOUBLE | 0.0% | -0.058074734 |  |
| rnaturalchg2023 | DOUBLE | 0.0% | -0.03391133 |  |
| rnaturalchg2024 | DOUBLE | 0.0% | -0.076098162 |  |
| rnaturalchg2025 | DOUBLE | 0.0% | -0.018061324 |  |
| rinternationalmig2021 | DOUBLE | 0.0% | -1.319311611 |  |
| rinternationalmig2022 | DOUBLE | 0.0% | -8.681636662 |  |
| rinternationalmig2023 | DOUBLE | 0.0% | -0.016812107 |  |
| rinternationalmig2024 | DOUBLE | 0.0% | 0.6270074557 |  |
| rinternationalmig2025 | DOUBLE | 0.0% | -0.870156603 |  |
| rdomesticmig2021 | DOUBLE | 0.0% | -0.141743985 |  |
| rdomesticmig2022 | DOUBLE | 0.0% | -0.426755428 |  |
| rdomesticmig2023 | DOUBLE | 0.0% | -0.299183414 |  |
| rdomesticmig2024 | DOUBLE | 0.0% | -0.035323443 |  |
| rdomesticmig2025 | DOUBLE | 0.0% | -0.149376594 |  |
| rnetmig2021 | DOUBLE | 0.0% | -0.130436514 |  |
| rnetmig2022 | DOUBLE | 0.0% | -0.023773782 |  |
| rnetmig2023 | DOUBLE | 0.0% | -0.016812107 |  |
| rnetmig2024 | DOUBLE | 0.0% | -1.322693249 |  |
| rnetmig2025 | DOUBLE | 0.0% | -0.054741636 |  |
| vintage | INTEGER | 0.0% | 2025 |  |

## subcounty_totals

SUB-EST2025: incorporated places, minor civil divisions, consolidated cities, county parts and state rows (see SUMLEV); total population only, no components at this level

Rows: 81,353

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| sumlev | VARCHAR | 0.0% | 040 | state_totals.sumlev |
| state | VARCHAR | 0.0% | 01 | state_totals.state |
| county | VARCHAR | 0.0% | 000 |  |
| place | VARCHAR | 0.0% | 00000 |  |
| cousub | VARCHAR | 0.0% | 00000 |  |
| concit | VARCHAR | 0.0% | 00000 |  |
| primgeo_flag | VARCHAR | 0.0% | 0 |  |
| funcstat | VARCHAR | 0.0% | A |  |
| name | VARCHAR | 0.0% | 14925 UT |  |
| stname | VARCHAR | 0.0% | Alabama |  |
| estimatesbase2020 | BIGINT | 0.0% | 0 |  |
| popestimate2020 | BIGINT | 0.0% | 0 |  |
| popestimate2021 | BIGINT | 0.0% | 0 |  |
| popestimate2022 | BIGINT | 0.0% | 0 |  |
| popestimate2023 | BIGINT | 0.0% | 0 |  |
| popestimate2024 | BIGINT | 0.0% | 0 |  |
| popestimate2025 | BIGINT | 0.0% | 0 |  |
| vintage | INTEGER | 0.0% | 2025 |  |
