# Cluster C155 Final Report: Completing the 3-Repository Global Omics Governance Trilogy (NCBI GEO & China NGDC GSA) + 4 Agricultural/Life-Science Universities Ring-3

**Generated (UTC)**: `2026-12-20T12:19:42.294494+00:00`
**Server**: R1 (`<= 6` threads, `~/audit_C155/`)
**Verification Standard**: 0.0% FP raw-evidence gate | Unbiased PMC JATS XML extraction (NO EuropePMC `annotations_api`!) | Strict US/EU control quarantine (`intl_control_leakage = 0`) | Zero overlap (`pmid_overlap = 0`, `doi_overlap = 0`)

---

## Executive Summary

1. **Arm 1 — Completing the Global Omics Governance Trilogy (`>=12` months post-pub, unbiased PMC JATS XML)**:
   - **NCBI GEO (`GSE*`) — `N = 100` China (`245` acc) vs `N = 100` US/EU (`195` acc)**:
     - **Author-generated private/embargoed `>=12m`**: **`0/100` (`0.0%`) China** vs **`0/100` (`0.0%`) US/EU** (Fisher `p = 1.00`, **`100.0%` live public release on both arms!**).
     - Raw `NOT_FOUND_OR_TYPO` alerts (`2` CN: `PMID 39608245`, `40539070`; `1` US/EU: `PMID 40424767`) were all verified as **third-party reused datasets / XML footnote-digit concatenations** (e.g., `GSE202025`+`1`, `GSE126848`+`2`) — cleared at **0.0% FP**. `PMID 39608245`'s own deposited `GSE256447` is **PUBLIC**.
   - **China NGDC GSA (`CRA*` / `PRJCA*` / `HRA*`) — `N = 100` China (`100/100` from Data Availability Statements, `2023: 55`, `2024: 45`)**:
     - Verified live via SecurityCheck-free official public CNCB NGDC endpoints (`gsa/search` and `bioproject/browse`).
     - **`PUBLIC_OPEN`**: **`75/100` (`75.0%`)** — **`101/101` `CRA*` (`100.0%`)** and **`26/26` `PRJCA*` (`100.0%`)** live public!
     - **`CONTROLLED_HUMAN_HRA_BENIGN`**: **`25/100` (`25.0%`)** — `28` `HRA*` controlled-access human accessions (legally compliant under China HGR/PIPL regulations; **NEVER flagged as L1/L2**).
     - **`PRIVATE_OR_MISSING_CRA / PRJCA`**: **`0/100` (`0.0%`)**!
   - **Complete Trilogy Synthesis (with C144)**:
     - **MetaboLights (`MTBLS*`)** is the **sole outlier** suffering systemic HTTP-401 lockouts (`36.0%` US/EU vs `63.7%` China, EBI ISA-Tab curation bottleneck + excess China backlog).
     - **PRIDE/ProteomeXchange (`PXD*`)**, **NCBI GEO (`GSE*`)**, and **China NGDC GSA (`CRA*`/`PRJCA*`/`HRA*`)** ALL achieve **~100.0% compliant availability** across `>=12m` post-pub OA papers!

2. **Arm 2 — 4 Unaudited Agricultural & Life-Science Universities Ring-3 Baselines (`88` distinct primary-last PIs, `29` Excel papers / `99` OOXML workbooks, `0` ICLAC T1)**:
   - **0 hard `L1` fabrication findings** across all 4 universities (`0/29 = 0.0%` L1)!
   - **1 conservative `L2` packaging duplicate** (`verified_new_hits.csv`, China ONLY, `UNRETRACTED`):
     - **`FAFU` (`PMID 42209471`, `PMC13389209`, `10.1038/s41467-026-73656-2`, *Nature Communications* 2026)**: In `41467_2026_73656_MOESM4_ESM.xlsx::Figure 5f`, experimental columns `BADBCz`/`BABCz`/`MeO-BADCz` (`A:F`) are **100% verbatim identical** to `*-fitting` columns (`G:L`, `116–128` rows, `<f>=0`). Smooth fitted curve pasted twice — packaging overwrite, NOT data fabrication.
   - **4/5 auto-alerted papers cleared as 100% benign** on raw-cell inspection (`SDAU 42414892` `=AVERAGE(r1,r2)`; `YZU 42733074` EPR magnetic-field scan shift + baseline offset; `AHAU 43188001` China lat/lon coordinates; `AHAU 43000427` MD simulation `Time (ns)`).

---

## Global Omics Governance Trilogy Table (`>=12m` post-pub OA)

| Repository | Cohort | Extraction / API | N Papers | Unavailable / Locked | Compliant / Public Rate | Notes |
|---|---|---|---:|---:|---:|---|
| **MetaboLights (`MTBLS*`)** *(C144)* | US/EU Control | Unbiased DOI-HTML | 100 | **36 (36.00%)** | 64.00% | EBI ISA-Tab curation backlog |
| **MetaboLights (`MTBLS*`)** *(C144)* | China (C109) | Full-text XML | 278 | **177 (63.67%)** | 36.33% | `OR=3.12, p=2.17e-6` vs US/EU |
| **PRIDE / PXD (`PXD*`)** *(C144)* | US/EU Top-12 | DOI-HTML + Triple-API | 100 | **0 (0.00%)** | **100.00%** | `1` iProX sync-lag save |
| **PRIDE / PXD (`PXD*`)** *(C144)* | China | DOI-HTML + Triple-API | 100 | **0 (0.00%)** | **100.00%** | `p=1.00`; `2` timeouts excluded |
| **NCBI GEO (`GSE*`)** *(C155)* | US/EU Control | Unbiased PMC JATS XML + SOFT | 100 | **0 (0.00%)** | **100.00%** | `1` footnote artifact cleared (`194/195` raw) |
| **NCBI GEO (`GSE*`)** *(C155)* | China | Unbiased PMC JATS XML + SOFT | 100 | **0 (0.00%)** | **100.00%** | `2` third-party/footnote artifacts cleared (`241/245` raw) |
| **NGDC GSA (`CRA*/PRJCA*/HRA*`)** *(C155)* | China | Unbiased PMC JATS XML DAS + NGDC | 100 | **0 (0.00%)** | **100.00%** | `75` open `CRA*` (`101/101`) + `25` benign `HRA*` (`28` acc) |

---

## 4 Unaudited Agricultural & Life-Science Universities (Ring-3, 1 Paper / Distinct Primary-Last PI)

| University | Distinct PIs | Excel Papers | Workbooks | L1 | L2 | ICLAC T1 | Clean Denominator |
|---|---:|---:|---:|---:|---:|---:|---|
| **福建农林大学 FAFU** | 22 | 3 | 3 | 0 | **1** | 0 | **2/3 (66.7% Excel CLEAN; 1 L2 packaging dup)** |
| **扬州大学 YZU** | 22 | 12 | 44 | 0 | 0 | 0 | **12/12 (100.0% Excel CLEAN)** |
| **山东农业大学 SDAU** | 22 | 3 | 12 | 0 | 0 | 0 | **3/3 (100.0% Excel CLEAN)** |
| **安徽农业大学 AHAU** | 22 | 11 | 40 | 0 | 0 | 0 | **11/11 (100.0% Excel CLEAN)** |
| **TOTAL** | **88** | **29** | **99** | **0** | **1** | **0** | **28/29 (96.6% Excel CLEAN)** |

---

## Deliverables Manifest
- [verified_new_hits.csv](verified_new_hits.csv) — China ONLY (`1` L2 packaging dup, `0` L1, `0` overlap)
- [international_control_hits_c155.csv](international_control_hits_c155.csv) — US/EU ONLY (`0` confirmed lockouts; `1` quarantined `L3_ARTIFACT`)
- [per_hub_stats.csv](per_hub_stats.csv) — 100% exact clean denominators
- [cluster_C155_summary.json](cluster_C155_summary.json) — Machine-readable summary & assertions
- [cluster_C155_report.html](cluster_C155_report.html) — Standalone zero-CDN HTML report
