# Modality 2 Audit Report — Rank 106: Hao Wang (`王浩`, NCNST / CAS)

- **ORCID**: `0000-0002-1961-0787`
- **OpenAlex**: `A5100446107` (reported `works_count: 418`; `/works` rate-limited HTTP 429)
- **Institution**: National Center for Nanoscience and Technology (NCNST), CAS
- **Seed DOIs**: `10.1038/s41467-023-44665-2` (`PMC10784468`, *Nat Commun* 2024; live Crossref `updated_by=0`), `10.1038/s41565-026-02355-2` (*Nat Nanotechnol* 2026; live Crossref `updated_by=0`)
- **Overall Modality 2 Verdict (Accessible JATS XML Scope)**: **CLEAN — 0 verified `L1` oligo defects, 0 verified `L2` ICLAC v14 Table-1 primary-use hits, 0 verified `L2` statcheck/math errors across 27/27 full-body PMC JATS XMLs.**

## 1. Corpus Disambiguation & Extreme Homonym Firewall

| Metric | Count |
|---|---:|
| Raw unique EuropePMC records merged (ORCID + NCNST + seeds) | 251 |
| **Purged homonyms** (18 external non-NCNST + 2 other-NCNST no bio anchor) | **20** |
| Notices excluded (`10.1021/acsnano.1c04929`, *ACS Nano* 2021) | 1 |
| **Clean non-notice papers** (`2013–2026`, `0` retracted) | **230** |
| Clean papers with PMCID | 32 |
| JATS XMLs downloaded / with `<body>` scanned | 28 / **27** |

- **Geography (all clean non-notice)**: `{'NCNST_China': 229, 'other_verified_orcid': 1}`
- **Author role (all clean non-notice)**: `{'middle': 87, 'corresponding_last': 143}`
- **Scanned body-XML geography / role**: `{'NCNST_China': 27}` / `{'corresponding_last': 11, 'middle': 16}`
- **Missed PMCIDs (`4`)**: `['PMC13471770', 'PMC7385434', 'PMC8302598', 'PMC9363434']` (`PMC13471770` non-OA; `PMC7385434`, `PMC8302598`, `PMC9363434` unavailable via XML endpoint). `PMC9050484` lacked `<body>`.

## 2. Oligonucleotide / BLAST & ESM `.docx/.xlsx` Findings

- **Main-text JATS XML oligo sequences extracted**: `0` across `27` full-body XMLs (`0` `L1` verified defects; `27/27 = 100.0% CLEAN`).
- **Assay keywords in body text (`5` papers)**: `PMC13115431` (`siRNA`, `aptamer`), `PMC10707962` (`siRNA`), `PMC12521527` (`siRNA`), `PMC6929632` (`siRNA`, `sgRNA`), `PMC5667348` (`aptamer`).
- **ESM Coverage Gap (Explicitly Disclosed)**: `0` office ESM files (`.docx`/`.xlsx`/`.doc`) could be retrieved on R1 because `static-content.springer.com` returned HTTP 502 and EuropePMC `supplementaryFiles` timed out (`<=20s`). In particular, `PMC12521527` (*Signal Transduct Target Ther* 2025, `MOESM1_ESM.docx`), `PMC10784468` (*Nat Commun* 2024, `MOESM4_ESM.zip`), `PMC8776730` (*Nat Commun* 2022, `MOESM4_ESM.xlsx`), and `PMC9281129` (*J Nanobiotechnology* 2022, `MOESM1_ESM.doc`) remain **pending ESM retrieval** and are NOT claimed as BLAST-cleared.

## 3. ICLAC v14 Misidentified Cell Lines (`608` entries: `560` T1 + `48` T2)

- **Verified `L2` Table-1 primary-use hits**: **`0 / 27` (`100.0%` CLEAN)**.
- **Rejected automated alerts (`4/4` = 0% FP gate)**:
  1. `PMC10707962` (*Molecules* 2023, `10.3390/molecules28237750`, middle author `3/4`, live Crossref `updated_by=0`): `LO2` (`ICLAC-00575`) occurs inside an `article-type="review-article"` summarizing a third-party PD-L1 degradation paper in 4T1 vs LO2 cells (NOT primary lab culture).
  2. `PMC9977173` (*Sci Adv* 2023, corresponding_last): tumor volume `1483 ± 138 mm3` matched numeric ICLAC line `1483` (`ICLAC-00435`).
  3. `PMC6929632` (*Theranostics* 2020, middle): bibliography page `183–91` matched `183` (`ICLAC-00436`).
  4. `PMC6929632` (*Theranostics* 2020, middle): bibliography page `195–207` matched `207` (`ICLAC-00162`).
- **Informational `L3` Table-2 mentions (`U87`, `authentic_stock_known`)**: `2` papers (`PMC8664541` *Front Bioeng Biotechnol* 2021, corresponding_last; `PMC4893318` *ACS Nano* 2016, middle).

## 4. Statistical / Clinical / ML Math Checks

- XMLs containing `p`-values: `16 / 27`
- Formal `statcheck` expressions checked: `0` | fraction-pct checked: `0` | OR/HR/RR CI checked: `0`
- **Verified `L2` math alerts**: **`0 / 27` (`100.0%` CLEAN)**.

## 5. Hygiene Confirmation

- Compute placement: 100% executed on R1.
- Temp XML/ESM directories removed on R1 before reporting.
- Deliverable hygiene: `0` server home-directory paths, `0` raw email addresses.
