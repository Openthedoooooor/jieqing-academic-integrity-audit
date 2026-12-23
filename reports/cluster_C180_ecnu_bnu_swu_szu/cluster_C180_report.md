# Cluster C180 — Final Forensic Audit Report

**Scope:** M15 & C170 Ring-1 Escalation + 4 Major Unaudited Comprehensive/Normal Universities Ring-3 (**ECNU**, **BNU**, **SWU**, **SZU**)  
**Server:** R2 (`~/audit_C180_ecnu_bnu_swu_szu/`, `max_workers=6`)  
**Date:** 2026-12-20  
**Zero-Overlap Shield:** `82,070` PMIDs | `41,415` PMCIDs | `77,383` DOIs (`pmid_overlap = 0`, `pmcid_overlap = 0`, `doi_overlap = 0`, `internal_dup = 0`)

---

## Executive Summary

- **Clean Cohort Screened:** **`116` unique non-overlapping papers** (`36` Arm 1 Ring-1 OA XMLs + **`80/80` Arm 2 Ring-3 Open-Excel papers**, `20` distinct primary-last PIs per university, **`118` workbooks** scanned via 12-detector OOXML/BIFF8 suite + **`96` `.xlsx` workbooks** rescanned with header-free, body-only `r_diff`/`r_ddiff` verification).
- **Verified L1 Hits:** **`2` LIVE, UNRETRACTED *Nature Communications* papers** (**`2/80 = 2.50%`** of Arm 2 Open-Excel PIs; `0` L2):
  1. **`SWU` — `PMC11986143` / `PMID 40210849` / `10.1038/s41467-025-58746-x`** (*Nature Communications*, 2025, PI: **`Chong Li`**, Southwest University): Zero-formula exact scalar-scaling fabrication (`/1.1`, `/1.1`, `/1.2`) across `137` FRET titration wavelengths (`Supplementary Fig. 4d`, visually confirmed).
  2. **`ECNU` — `PMC11470939` / `PMID 39396084` / `10.1038/s41467-024-53154-z`** (*Nature Communications*, 2024, PI: **`Zhonghai Zhang`**, East China Normal University): Zero-formula `1,799/1,800` (`99.944%`) bit-identical curve duplication across distinct electrode materials (`Fig. 3h` `Cu1-TiO2-x/TET` vs `Fig. 3i` `Cu1-TiO2-x/Z-MOF/TET/BSA`, visually confirmed).
- **Arm 1 Ring-1 Escalation:** `R1_HZ1H_XuShang` (`33` non-seed OA XMLs, `0` closed-form/ICLAC hits; `PMC12226313` `.xls` HTML-gated at host) and `R1_SNNU_XiaolinZhu` (`3` non-seed OA XMLs, `0` closed-form/ICLAC hits; `PMC12308412` `.xlsx` HTML-gated at host).

---

## Per-Hub Clean Denominators

| Hub | Arm | Institution | Window | XML Papers | Open-Excel Papers | Distinct PIs | Workbooks | Raw Excel Alerts | CF XML | ICLAC (Raw/Ver) | L1 | L2 | L1 Rate (Excel) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_HZ1H_XuShang` | Arm 1 | Hangzhou First People's Hosp (Westlake/ZJU) | 2019–2026 | 33 | 0 | 2 | 0 | 0 | 0 | 0/0 | 0 | 0 | N/A |
| `R1_SNNU_XiaolinZhu` | Arm 1 | Shaanxi Normal Univ (SNNU) | 2019–2026 | 3 | 0 | 1 | 0 | 0 | 0 | 0/0 | 0 | 0 | N/A |
| **`ECNU`** | Arm 2 | East China Normal Univ (985) | 2022–2026 | 20 | **20** | **20** | 25 | 4,975 | 0 | 0/0 | **1** | 0 | **5.00%** |
| **`BNU`** | Arm 2 | Beijing Normal Univ (985) | 2022–2026 | 20 | **20** | **20** | 40 | 10,946 | 0 | 1/0 | 0 | 0 | 0.00% |
| **`SWU`** | Arm 2 | Southwest Univ (211) | 2022–2026 | 20 | **20** | **20** | 27 | 883 | 0 | 0/0 | **1** | 0 | **5.00%** |
| **`SZU`** | Arm 2 | Shenzhen Univ | 2022–2026 | 20 | **20** | **20** | 26 | 6,331 | 0 | 0/0 | 0 | 0 | 0.00% |
| **Total** | — | **6 Hubs** | — | **116** | **80** | **83** | **118** | **23,135** | **0** | **1/0** | **2** | **0** | **2.50%** |

---

## Verified L1 Forensic Autopsies

### L1 #1 — `SWU` / `PMC11986143` / `PMID 40210849` / `10.1038/s41467-025-58746-x`
- **Title:** *Allosteric targeted drug delivery for enhanced blood-brain barrier penetration via mimicking transmembrane domain interactions*
- **Journal / Date:** *Nature Communications*, 2025 Apr 10 (**Unretracted** — Crossref `updated-by=0`; PubMed `pubtype=['Journal Article']`)
- **Primary Last Author / PI:** `Chong Li` (Southwest University, Chongqing)
- **Source File:** `41467_2025_58746_MOESM7_ESM.xlsx` (workbook total `<f> = 0`; `core.xml` creator/lastModifiedBy=`kaicheng tang`, modified=`2025-03-22T07:40:43Z`)
- **Sheet:** `Supplementary Fig. 4` (internal panel label `Fig. S5d`, FRET titration spectra `430–560+ nm`, `n = 137` wavelengths)
  - **`AH (0 nM)` → `AI (400 nM)`**: `mean_ratio = 0.90908867` (exact `1/1.1 = 0.90909091`), `sd = 1.32e-5`, `CV = 1.45e-5`, **`137/137` (`100.0%`) exact 2-dp match** (`round(x/1.1, 2) == y`).
  - **`AI (400 nM)` → `AJ (800 nM)`**: `mean_ratio = 0.90908967` (exact `1/1.1`), `sd = 2.06e-5`, `CV = 2.27e-5`, **`137/137` within `±0.011` (`105/137` exact 2-dp match)**.
  - **`AJ (800 nM)` → `AK (1600 nM)`**: **`48/137` within `±0.011` (`40/137` exact 2-dp match)** for `round(x/1.2, 2)`, then jumps to a different spectrum at `R50` (`err = +20.0017`).
- **Visual Verification:** Confirmed in [SWU_PMC11986143_SuppFig4-14.png](file:///d:/coding/论文审查/reports/cluster_C180_ecnu_bnu_swu_szu/evidence/SWU_PMC11986143_SuppFig4-14.png) (`Supplementary Fig. 4d`, page S14), directly feeding panel `e` (`KD = 9.50 µM`).

### L1 #2 — `ECNU` / `PMC11470939` / `PMID 39396084` / `10.1038/s41467-024-53154-z`
- **Title:** *Atomically dispersed recognition unit for selective in vivo photoelectrochemical medicine*
- **Journal / Date:** *Nature Communications*, 2024 Oct 12 (**Unretracted** — Crossref `updated-by=0`; PubMed `pubtype=['Journal Article', "Research Support, Non-U.S. Gov't"]`)
- **Primary Last Author / PI:** `Zhonghai Zhang` (East China Normal University, Shanghai)
- **Source File:** `41467_2024_53154_MOESM6_ESM.xlsx` (workbook total `<f> = 0`; `core.xml` creator=`Fiona Gillespie`, lastModifiedBy=`中海 张`, modified=`2024-09-26T02:56:27Z`)
- **Sheet:** `Figure 3` — `Figure 3h` col `C` (`Cu1-TiO2-x/TET`, uncoated/BSA-free) vs `Figure 3i` col `I` (`Cu1-TiO2-x/Z-MOF/TET/BSA`, Z-MOF-coated + BSA-incubated)
  - **`1,799 / 1,800` (`99.944%`) bit-identical IEEE-754 floating-point values** across `R3–R1801` (`1,168` unique values), differing **only at `R2` (`t = 0.1 s`: `0.5673` vs `0.8190`)**.
- **Visual Verification:** Confirmed in [ECNU_PMC11470939_Fig3_p5-05.png](file:///d:/coding/论文审查/reports/cluster_C180_ecnu_bnu_swu_szu/evidence/ECNU_PMC11470939_Fig3_p5-05.png) (`Fig. 3h` black curve vs `Fig. 3i` red curve, page 5) — identical transient spike, sloping plateau (`60–120 s`), and light-off undershoot (`t = 120 s`), directly underpinning the paper's core antifouling claim in `Fig. 3j`.

---

## 0.0% FP Gate Exclusions (Verified Benign)

- `BNU PMC13469592` ICLAC `"222"` → citation superscript on `Mg3(Bi,Sb)2` (`Mg3(Bi,Sb)222,25,27`).
- `BNU PMC13168333` `const_ratio_affine` → header-row scan-rate outlier; actual CV curves (`R4–R1203`/`R1403`) are independent (`r_diff = 0.894–0.987`).
- `BNU PMC13181028` `body_scalar_scaling` → shifted `Time (ns)` x-axis columns; actual photon-counting decays are independent.
- `ECNU PMC13720032` `const_ratio_affine` → `R3` `Time/fs` header outlier; actual TA spectra are independent (`r_diff = 0.25–0.58`).
- `SZU PMC13796323` `const_ratio_affine` → exact `count / percentage` ratio (`152.79`, `118.93`).
- `ECNU PMC11014942`, `BNU PMC13478288`, `SZU PMC13518900`, `SZU PMC12715192` `live_fab_formula` → legitimate denominator proportion (`E3/1968`), scoring conversion (`I3*25%*100`), unit conversion (`C3*0.005`), and genome coordinate span (`J513+22`).
