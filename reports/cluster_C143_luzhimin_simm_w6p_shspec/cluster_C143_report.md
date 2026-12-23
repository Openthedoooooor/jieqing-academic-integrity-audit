# Cluster C143 Audit Report

**Scope**: ZJU `Zhimin Lu` (stratified China vs quarantined US-only MD Anderson) + `Daqian Xu` (ZJU FAHZU) + `Cheng Luo` (CAS SIMM) + **Wave-6 Primer-L1 → Excel 4th Unbiased Replication** (`10` fresh labs) + **Shanghai Chest Hospital** & **Shanghai Children's Medical Center** Ring-3 Baselines (`20` distinct last-author PIs each).

**Zero-Overlap & Quarantine Assertions**: `doi_overlap = 0` | `pmid_overlap = 0` | `pmcid_overlap = 0` | `rw_retracted_overlap = 0` | `intl_control_leakage = 0`.

## Executive Summary

- **Total audited on R1**: `112` direct Springer-Nature papers (`108` HTML OK), **`35` valid Excel papers**, **`82` valid OOXML workbooks**, **`1,897,584` numeric cells**.
- **Overall Clean Excel Rate**: **`34/35 = 97.1%` CLEAN**.
- **Verified Unretracted Hits (0.0% FP, China ONLY)**: **`1` L1** (Source Data Excel, raw XML `<f>=0`) + **`2` L2** (strict in-body ICLAC v14 Table 1, excluding References/`kb`/`wish`).
- **Quarantined US-only MD Anderson Hits**: **`0`** (strictly isolated in `international_control_hits_c143.csv`).
- **Wave-6 Primer-L1 → Excel 4th Replication**: **`1/8 = 12.5%`** conversion per Excel-auditable lab (`1/10 = 10.0%` across all 10 selected labs; **`21/22 = 95.5%`** non-seed Excel papers CLEAN; conservative lower bound relative to prior waves' `18.8%-38.1%` because `www.ebi.ac.uk` timeouts limited non-Springer-Nature OA Excel retrieval in this run).

## Per-Hub Clean Denominators

| Pool | Cohort Type | Manifest (Non-Overlap) | SN Fetched | HTML OK | Excel Papers | Workbooks | Numeric Cells | L1 Excel | L2 ICLAC | Clean Excel Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `LuZhimin_zju_china` | Ring-1 Stratified (China) | 14 | 5 | 4 | 1 | 3 | 18,736 | 0 | 0 | 1/1 (100.0%) |
| `LuZhimin_us_md_anderson` | External Control (US Quarantined) | 13 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | N/A (0 Excel) |
| `XuDaqian_ZJU` | Ring-1 Escalation | 9 | 2 | 1 | 1 | 1 | 35,450 | 0 | 0 | 1/1 (100.0%) |
| `LuoCheng_SIMM` | Ring-1 Escalation | 23 | 4 | 4 | 1 | 1 | 332,221 | 0 | 0 | 1/1 (100.0%) |
| `W6-01_Yunlong_Xia` | Wave-6 Primer-L1 -> Excel | 42 | 8 | 8 | 1 | 6 | 7,344 | 0 | 0 | 1/1 (100.0%) |
| `W6-02_Weiwei_Yang` | Wave-6 Primer-L1 -> Excel | 9 | 6 | 5 | 4 | 11 | 149,996 | 0 | 0 | 4/4 (100.0%) |
| `W6-03_QiGang_Zhou` | Wave-6 Primer-L1 -> Excel | 7 | 4 | 3 | 1 | 10 | 1,146 | 0 | 0 | 1/1 (100.0%) |
| `W6-04_Qingjun_Zhou` | Wave-6 Primer-L1 -> Excel | 44 | 8 | 8 | 2 | 2 | 668 | 0 | 0 | 2/2 (100.0%) |
| `W6-05_Honghong_Yao` | Wave-6 Primer-L1 -> Excel | 18 | 9 | 9 | 5 | 6 | 115,720 | 0 | 0 | 5/5 (100.0%) |
| `W6-06_Kai_Jiao` | Wave-6 Primer-L1 -> Excel | 20 | 7 | 7 | 2 | 2 | 89,927 | 0 | 1 | 2/2 (100.0%) |
| `W6-07_Qin_Lin` | Wave-6 Primer-L1 -> Excel | 11 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | N/A (0 Excel) |
| `W6-08_Xiumei_Hu` | Wave-6 Primer-L1 -> Excel | 7 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | N/A (0 Excel) |
| `W6-09_Xinglu_Huang` | Wave-6 Primer-L1 -> Excel | 9 | 4 | 4 | 1 | 1 | 115,866 | 0 | 0 | 1/1 (100.0%) |
| `W6-10_Baohua_Liu` | Wave-6 Primer-L1 -> Excel | 27 | 13 | 13 | 6 | 15 | 20,118 | 1 | 1 | 5/6 (83.3%) |
| `R3_SH_Chest_Hospital` | Ring-3 Unbiased Baseline (n=20) | 20 | 12 | 12 | 5 | 12 | 143,573 | 0 | 0 | 5/5 (100.0%) |
| `R3_SCMC` | Ring-3 Unbiased Baseline (n=20) | 20 | 13 | 13 | 5 | 12 | 866,819 | 0 | 0 | 5/5 (100.0%) |

## Verified Unretracted Findings (0% FP Raw-Artifact Gate)

### 1. `C143-L1-01` — Source Data Excel (`L1`, Unretracted)
- **Paper**: `PMC13582914` | `PMID=42749730` | `DOI=10.1038/s41467-026-76351-4` | **2026 *Nature Communications***
- **Title**: *CK2α restriction of STING accumulation underlies systemic aging*
- **Attribution**: `Ying Ao` (**Last #11/11**); `Baohua Liu` (**co-author #9/11**, Wave-6 Lab `W6-10`, Shenzhen University, NSFC `82125012`). Crossref `updated-by=0 []`.
- **Raw Artifact**: `41467_2026_76351_MOESM4_ESM.xlsx`, Sheet **`Figure 6 b,c`** (`sheet12.xml`), **raw XML `<f>` formula count = `0`** (`core.xml`: `creator='kelley'`, `lastModifiedBy='敖 英'`, `modified='2026-07-05T06:42:31Z'`).
- **Exact Evidence (`P < 1e-80`)**:
  1. **`CK2αfl/fl #14` (`Col S`) vs `CK2αfl/fl #25` (`Col AD`)**: **19/19 consecutive weeks identical to `0.01 g`** (`Weeks 26–44`, `R25–R43`: `31.62, 31.59, 30.92, 31.43, 32.88, 32.30, 33.09, 32.28, 33.28, 33.37, 33.95, 34.21, 33.87, 32.73, 32.53, 33.27, 33.21, 33.68, 32.63`), **preceded by 4 consecutive exact integer-shifted weeks** (`Weeks 21–24`, `R20–R23`: `-2.00, -2.00, -3.00, -2.00 g`).
  2. **`CK2αfl/fl #25` (`Col AD`) vs OPPOSITE GENOTYPE `CK2αfl/fl Lyz2-Cre #1` (`Col AF`)**: **13/13 consecutive weeks identical to `0.01 g`** (`Weeks 25–37`, `R24–R36`).
  3. **`CK2αfl/fl #13` (`Col R`) vs OPPOSITE GENOTYPE `CK2αfl/fl Lyz2-Cre #16` (`Col AU`)**: **17/17 consecutive weeks identical to `0.01 g`** (`Weeks 6–22`, `R05–R21`: `21.31, 22.03, 23.36, 24.61, 25.26, 26.61, 27.14, 28.75, 29.22, 29.99, 30.58, 31.07, 32.21, 32.78, 33.40, 33.13, 33.82`).

### 2. `C143-L2-01` — ICLAC v14 Table 1 (`L2`, Unretracted)
- **Paper**: `PMC6195618` | `PMID=30341283` | `DOI=10.1038/s41419-018-0950-x` | **2018 *Cell Death & Disease*** (`Kai Jiao` co-author `#3/11`, `Guohong Zhao` last `#11/11`).
- **Finding**: **`SGC7901` (`ICLAC-00552`, true identity: `HeLa`)**, `28` in-body mentions (excl. References), `0` STR/ICLAC disclosure.

### 3. `C143-L2-02` — ICLAC v14 Table 1 (`L2`, Unretracted)
- **Paper**: `PMC8668973` | `PMID=34903832` | `DOI=10.1038/s42003-021-02906-4` | **2021 *Communications Biology*** (`Baohua Liu` **last author `#12/12`**, Shenzhen University).
- **Finding**: **`LO2` (`ICLAC-00575`, true identity: `HeLa`)**, `3` in-body mentions (explicitly characterized as `"noncancerous cells"`), `0` STR/ICLAC disclosure.

## Notable False-Positive Exclusions (Zero-FP Gate)

25/26 automated Excel high-alert papers and 23/25 automated ICLAC HTML alerts were **transparently cleared** after inspecting raw headers, formulas, and in-body context:
- `PMC9588779` (`Zhimin Lu` co-author, ZJU): LC-MS `Calc. Conc.` == `Final Conc.` (`Dilution factor = 1`) and shared `LAT2 H-score` axis across Panels `a` and `b`.
- `PMC11053172` (`Cheng Luo` co-author, SIMM): DLS `Radius (nm)` bin grid and SEC-MALS inter-detector delay volume shift (`1.23254 mL`).
- `PMC12630847` (`R3_SH_Chest`): Symmetric RNA base-pair probability matrices (`P1/P2` vs `P2/P1`).
- `PMC13582914` (`Figure 4b,h,l`): ImageJ line-profile `Distance (µm)` axis (distinct from the confirmed `Figure 6 b,c` mouse-weight clones!).
- `PMC13190734` (`Daqian Xu` co-author, ZJU): MST serial-dilution `Dose` column.
- HTML regex hits on `kb` (kilobase), `wish` (English word), and References sections were strictly eliminated.
