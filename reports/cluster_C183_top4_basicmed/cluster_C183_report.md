# Cluster C183 — China's Top-4 University Basic Medical Schools Ring-3 Benchmark (`2023–2026`)

**Date:** 2026-12-20 | **Compute:** R1 (`~/audit_C183_top4_basicmed/`, `max_workers=6`) | **Zero-Overlap Shield:** `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`, `bo_huang_hust_overlap=0`

## Executive Summary

- **Scope:** **51** pure `10.1038/` Nature-portfolio Open-Excel papers (**48** cleanly parsed with `>0` numeric cells; **129** Excel workbooks, **1,164** sheets, **2,826,347** numeric cells, **583** formula cells), 1 distinct primary-last PI per paper, clinical hospitals strictly excluded.

- **Verified New `L1` Hit (0.0% FP Gate):** **`1`** brand-new, live, un-retracted *Nature Communications* (`2026-02-23`) paper at **SYSU Zhongshan School of Medicine** (`10.1038/s41467-026-69959-z`, `PMID: 41730908`, `PMCID: PMC13039115`, PI: **Yang CY**).

- **Pooled Top-4 Basic Medical Schools L1 Rate:** **`1/48 = 2.08%`** (95% Wilson CI: `0.37%–10.90%`; sensitivity on all 51 harvested: `1/51 = 1.96%`, CI `0.35%–10.30%`).

- **HUST Tongji Basic Med (strictly excl. Bo Huang & core lab):** **`0/10 = 0.00%`** (`0/11` harvested, 95% CI: `0.00%–27.75%`) — **completely clean outside Bo Huang's lab!**

- **Comparison vs CAMS IBMS/IMM (`4/13 = 30.77%`):** Pooled Top-4 Basic Med is **14.8× lower** (**Fisher two-sided `p = 5.9852e-03`**, OR = `0.0479`; vs all 51: `p = 4.9514e-03`). **CAMS IBMS/IMM remains an extreme, statistically unmistakable institutional outlier even among China's elite Basic Medical Schools!**

- **Comparison vs Grand CAS 6-Institutes (`1/118 = 0.85%`):** Pooled Top-4 Basic Med is **statistically indistinguishable** from CAS 6-Institutes (**Fisher two-sided `p = 4.9595e-01`**, OR = `2.4894`; vs all 51: `p = 5.1374e-01`).


## Per-School Benchmark Table

| School | Harvested | Clean Parsed Excel | Workbooks | Sheets | Numeric Cells | L1 Hits | L1 Rate (95% Wilson CI) | Fisher *p* vs CAMS (`4/13`) | Fisher *p* vs CAS (`1/118`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HUST Tongji Basic Med (excl. Bo Huang & core lab) | 11 | 10 | 27 | 191 | 556,721 | 0 | 0.00% (0.00%–27.75%) | `1.0446e-01` | `1.0000e+00` |
| Fudan SHMC Basic Med | 16 | 15 | 52 | 407 | 1,288,188 | 0 | 0.00% (0.00%–20.39%) | `3.4921e-02` | `1.0000e+00` |
| SYSU Zhongshan School of Medicine | 16 | 15 | 33 | 369 | 902,720 | 1 | 6.67% (1.19%–29.82%) | `1.5278e-01` | `2.1360e-01` |
| SJTU SM Basic Med | 8 | 8 | 17 | 197 | 78,718 | 0 | 0.00% (0.00%–32.44%) | `1.3116e-01` | `1.0000e+00` |
| **Pooled China Top-4 Basic Medical Schools** | 51 | 48 | 129 | 1,164 | 2,826,347 | **1** | **2.08% (0.37%–10.90%)** | `5.9852e-03` | `4.9595e-01` |

## Verified New `L1` Hit — Smoking-Gun Forensic Dossier

### `C183-L1-01` — `10.1038/s41467-026-69959-z` (`PMID: 41730908`, `PMCID: PMC13039115`)

- **Title:** *The transcription factor EHF promotes the maturation and immunosuppression of conventional dendritic cells.*
- **Journal / Date:** *Nature Communications* (`2026-02-23`)
- **Institution / PI:** Zhongshan School of Medicine, Sun Yat-sen University — Last author: **Yang CY** (`Department of Immunology and Microbiology, Zhongshan School of Medicine, Sun Yat-sen University, Guangzhou, China (yangkeli6@mail.sysu.edu.cn)`)
- **Source Data Workbook:** `41467_2026_69959_MOESM4_ESM.xlsx (sheet: Figure 5; <f>=0; WPS; creator=耗子, lastModifiedBy=孜艳)`
- **Live Status:** `no_notice (live, un-retracted, no correction as of 2026-12-20)`
- **Zero-Overlap Verification:** `NEW (0 overlap with master L1 / findings_all_dedup / BH-1..5 / C100-C182)`

#### Evidence Summary (`Figure 5`, `Fig. 5f`, hardcoded `<f>=0`)

1. **Exact Constant-Ratio Fabrication — `Cd200` (`R16–R21`, `n=6` independent mice):** Every single `Ehf △CD11C` value equals **`round(Ehf fl/fl / 4.2, 5)`** with **`mean(C4/C5) = 4.199999481`**, **`SD = 9.994e-7`**, **`CV = 2.380e-7`**:
   | Row | IgG | `Ehf fl/fl` (C4) | `Ehf △CD11C` (C5) | `C4 / C5` | `C4 / 4.2` | `C5 − C4/4.2` |
   |---:|---:|---:|---:|---:|---:|---:|
   | R16 | 1.074437 | 62.76992 | 14.94522 | 4.199999732 | 14.945219 | `+0.0000010` |
   | R17 | 1.206397 | 55.58227 | 13.23388 | 4.199998035 | 13.233874 | `+0.0000062` |
   | R18 | 1.255872 | 71.61755 | 17.05180 | 4.199999414 | 17.051798 | `+0.0000024` |
   | R19 | 0.934293 | 54.58254 | 12.99584 | 4.200000923 | 12.995843 | `-0.0000029` |
   | R20 | 1.049041 | 48.33241 | 11.50772 | 4.199998783 | 11.507717 | `+0.0000033` |
   | R21 | 1.092063 | 62.27613 | 14.82765 | 4.200000000 | 14.827650 | `+0.0000000` |

2. **Corroborating Exact Ratios & Keyboard-Typed Tails (`Ccr7`, `Cd274`):**
   - `Ccr7`: `R05` (`620.115 / 133.3581 = 4.649998763`) and `R10` (`836.3616 / 179.8627 = 4.650000250`) — **exact `4.65`**.
   - `Cd274`: `R27` (`149.9867 / 29.29428 = 5.119999536`) and `R29` (`179.207 / 35.00137 = 5.119999589`) — **exact `5.12`**, while `R30–R32` suddenly drop precision and show sequential keyboard tails (`1.214`, `0.894`, `220.123`, `31.0124`, `26.4123`).

3. **Exact `-0.50` / `-1.00` Offsets & Verbatim Cross-Gene Cloned Replicates (`Fig. 5f` Dual-Luciferase Blocks, `R61–R105`, `5` genes × `n=5`):**
   - **`Original motif`:** `Ccr7 = [3.25, 2.85, 3.01, 2.54, 2.41]`; `Cd200 = [2.75, 2.85, 2.51, 2.94, 2.41]` (exact **`-0.50`** on R1/R3 + verbatim `2.85, 2.41`); `Cd274 = [2.25, 1.85, 2.01, 1.94, 2.41]` (exact **`-1.00`** from `Ccr7` on R1–R3, exact **`-1.00`** from `Cd200` on R4, verbatim `2.41` on R5!).
   - **`Empty vector`:** `Irf4 = [1.16, 0.85, 0.93, 1.04, 1.28]` vs `Rel = [1.16, 0.85, 1.42, 1.04, 1.28]` (**4/5 values verbatim identical**!).
   - **`Mutated motif`:** `Ccr7 = [1.23, 1.56, 0.98, 1.32, 1.21]` vs `Cd200 = [1.23, 0.98, 1.32, 1.26, 1.09]` (**3/5 verbatim identical**, shifted down 1 row); `Irf4 = [0.93, 1.26, ...]` vs `Rel = [0.93, 1.26, ...]`.

## 0.0% FP Gate — Verified Benign Negative Controls

- 10.1038/s41398-024-03202-5 (Fudan, Table S14): D7_live_formula_offset = RT-qPCR ddCt subtraction (=J3-10.7036, K5=AVERAGE(J3:J5)).
- 10.1038/s41467-026-71436-6 (Fudan, Figure 4E): D7_live_formula_offset = Time (ns) axis (=B3+0.02).
- 10.1038/s41598-025-00553-x (Fudan, Fig.1): D7_live_formula_offset = BCA blank subtraction (=D25-484).
- 10.1038/s41467-023-36837-x (SYSU, S3 & S8): D3 k=44.444444 = unit conversion (200 uL, 30 min -> pmol/min); D2 delta=-20.282 = ddCt.
- 10.1038/s41467-026-69969-x (SYSU, Fig 6D & S2F): D4 midpoint = symmetric 95% CI (OR/lower/upper & logOR/CI_low/CI_high); D2=-1.0 = frac-1.
- 10.1038/s41467-025-59308-x (HUST): D3 = p.adjust vs qvalues and RichFactor vs FoldEnrichment identities.
