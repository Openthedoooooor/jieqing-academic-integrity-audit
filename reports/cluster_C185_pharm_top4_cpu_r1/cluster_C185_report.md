# Cluster C185 Forensic Audit Report

> **Generated**: `2026-12-20T15:38:12.497943+00:00` | **Compute**: R2 (`max_workers=6`) | **FP Gate**: `0.0%` (raw OOXML + header + internal negative-control + live PubMed/Crossref verification)

## 1. Executive Summary & Clean Denominators

- **Total non-overlapping papers audited**: **`57`** (**`49`** open-Excel distinct primary-last PI papers + **`8`** Ring-1 XML-only OA papers; **`141`** workbooks scanned including recursively unpacked `.zip` archives).
- **Strict zero-overlap shield**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0` against **`146,430`** DOIs, **`248,745`** PMIDs, and **`89,398`** PMCIDs (covering `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `gpu_image_wave1..4`, `C141`, `C148`, and `C100–C184`).
- **Clean denominator**: **`54/57 = 94.74% CLEAN`** (`46/49` Excel-cohort clean excluding XML-only/table L2).
- **Verified NEW UNRETRACTED findings (0.0% FP)**: **`1` `L1`** (`PMC13454174`, *Nature Communications* 2026, `R3_CPU_Pharm`) and **`2` `L2`** (`PMC9046415` ICLAC v14 `L02`, `PMC9358064` Table 2 arithmetic error).
- **Arm 1 Ring-1 Note (`Haiping Hao` & `Liang Jin`)**: Earlier cluster `C141` (`C141_A1_CPU_LiangJin` & CPU sweeps) already harvested and excluded `43/56` of Haiping Hao's and `33/46` of Liang Jin's 2018–2026 PMC papers; the remaining `6` non-seed `Haiping Hao` and `2` non-seed `Liang Jin` OA papers had **0** downloadable Excel Source Data and were **100% clean** on closed-form XML and body-only ICLAC v14 screening.

## 2. Per-Hub Audit Table

| Hub | Arm | Excel Papers | XML-Only (R1) | Workbooks | Raw Excel Cands | Verified L1 | Verified L2 | Clean (`%`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `R1_CPU_HaipingHao` | Arm 1 — Ring-1 Escalation | 0 | 6 | 0 | 0 | **0** | 0 | 6/6 (100.0%) |
| `R1_CPU_LiangJin` | Arm 1 — Ring-1 Escalation | 0 | 2 | 0 | 0 | **0** | 0 | 2/2 (100.0%) |
| `R3_CPU_Pharm` | Arm 2 — Top-4 Pharmacy Ring-3 | 20 | 0 | 38 | 12 | **1** | 0 | 19/20 (95.0%) |
| `R3_Fudan_Pharm` | Arm 2 — Top-4 Pharmacy Ring-3 | 17 | 0 | 77 | 11 | **0** | 1 | 16/17 (94.12%) |
| `R3_PKU_Pharm` | Arm 2 — Top-4 Pharmacy Ring-3 | 7 | 0 | 15 | 5 | **0** | 0 | 7/7 (100.0%) |
| `R3_SYPU_Pharm` | Arm 2 — Top-4 Pharmacy Ring-3 | 5 | 0 | 11 | 4 | **0** | 1 | 4/5 (80.0%) |
| **TOTAL** | **6 Hubs** | **49** | **8** | **141** | **32** | **1** | **2** | **54/57 (94.74%)** |

## 3. Verified Findings (`0.0%` FP Gate)

### `C185_L1_001` — `PMC13454174` (*Nature Communications* 2026) — **`VERIFIED L1` (`NEW_UNCORRECTED`)**
- **DOI / PMID**: `10.1038/s41467-026-74916-x` / `42362562`
- **Title**: *Discovery of an isoflavone biosynthetic pathway in Iridaceae plants*
- **Hub & Fair Attribution**: `R3_CPU_Pharm` — **China Pharmaceutical University** (`State Key Laboratory of Natural Medicines, School of Traditional Chinese Pharmacy`). First/co-corr: `Yucheng Zhao (1/16, CPU / John Innes Centre)`. Co-corr/senior: `Lian-Wen Qi (15/16, CPU)` & **`Minjian Qin (16/16, CPU)`**.
- **Workbook & Metadata**: `41467_2026_74916_MOESM4_ESM.xlsx` (`<f>=0` in `Fig. S40` and `Fig. S62`; `dc:creator=xinyu shi`, `cp:lastModifiedBy=小时`, `dcterms:modified=2026-06-13T06:44:28Z`).
- **Live Status**: **UNRETRACTED** (`retracted=False`, PubMed `CommentsCorrections: []`, Crossref `updated-by: []`).
- **Dual Smoking-Gun Forensic Proof**:
  1. **Cross-Assay Verbatim SD Block Clone (`7/7` consecutive rows + 8th exact match)**: Independent `Temperature (°C)` assay (`Fig. S40` K–N, rows 6–12) and `pH` assay (`Fig. S62` A–D, rows 3–9) share **identical** 4–6 decimal `SD` values row-for-row: `1.25645`, `4.54245`, `7.25615`, `4.5324`, `5.246514`, `4.25695`, `6.245625` (plus `5.224546`).
  2. **Extreme Home-Row `{2,4,5,6}` Keyboard-Mash Trailing-Digit Bias**: In `Fig. S62`, **109/141 (`77.3%` vs `40.0%` uniform null)** trailing digits lie in `{2, 4, 5, 6}` ($\chi^2 = 124.5$, $p = 1.63 \times 10^{-22}$). `Fig. S62` `Mean` column values visibly repeat `25`/`26` and `{2,4,5,6}` (`5.254645, 32.25675, 60.23586, 77.56945, 76.44525, 70.25446, 45.25966, 30.25456, 13.26559`). `Fig. S40` shows the same `{2,4,5,6}` enrichment: **175/332 (`52.7%`)**, $\chi^2 = 35.6$, $p = 4.69 \times 10^{-5}$.

| Fig. S40 Temp (°C) | Fig. S40 Mean | Fig. S40 **SD** | Fig. S62 pH | Fig. S62 **Mean** | Fig. S62 **SD** |
|---:|---:|---:|---:|---:|---:|
| 4 | 13.95583 | **`1.25645`** | 3.5 | `5.254645` | **`1.25645`** |
| 16 | 33.57338 | **`4.54245`** | 6 | `32.25675` | **`4.54245`** |
| 25 | 45.11289 | **`7.25615`** | 7 | `60.23586` | **`7.25615`** |
| 30 | 89.35207 | **`4.5324`** | 7.5 | `77.56945` | **`4.5324`** |
| 35 | 87.03498 | **`5.246514`** | 8 | `76.44525` | **`5.246514`** |
| 40 | 89.82945 | **`4.25695`** | 8.5 | `70.25446` | **`4.25695`** |
| 50 | 88.04722 | **`6.245625`** | 9 | `45.25966` | **`6.245625`** |

### `C185_L2_001` — `PMC9046415` (*Nature Communications* 2022) — **`VERIFIED L2` (`NEW_UNCORRECTED`)**
- **DOI / PMID**: `10.1038/s41467-022-29547-3` / `35477933` | **Hub**: `R3_Fudan_Pharm`
- **Attribution**: `Lin Yuan` (9/9, corr, Hunan Univ); `Lu Wang` (8/9, co-corr, MPI / Fudan School of Pharmacy). **UNRETRACTED**.
- **Finding**: Active wet-lab use of **`L02`** (ICLAC v14 Table-1 **HeLa-contaminated** cell line, referred to as `"normal liver L02 cell line"`) for live-cell ALP imaging with probe `11-ALP` (**Fig. 5i & Supp Fig. 35**). No false ATCC/STR authentication claim.

### `C185_L2_002` — `PMC9358064` (*Applied Health Economics and Health Policy* 2022) — **`VERIFIED L2` (`NEW_UNCORRECTED`)**
- **DOI / PMID**: `10.1007/s40258-022-00750-z` / `35934772` | **Hub**: `R3_SYPU_Pharm` | **UNRETRACTED**.
- **Finding**: Table 2 `Education` block reports `High school: 680 (25%)` out of `N=2008` (true `680/2008 = 33.86%`, off by `+8.86` pp / `+178`); category counts sum to **`2016`** (`+8` vs `2008`), reported percentages sum to **`91%`**. All other Table 2 blocks sum exactly to `2008`.

## 4. Notable 0.0% FP Benign Rejections
- `PMC12992887` (*Nat Commun* 2026, `R3_PKU_Pharm`, `PI=Bo Huang`): **Different Bo Huang** (Beijing StoneWise Technology, AI docking benchmark); repeated `PoseBusters` Weighted F1 curve across `Fig. 2`, `Fig. 7`, `Supp Fig. 4` → **BENIGN**.
- `PMC11751330` (*Nat Commun* 2025, `R3_Fudan_Pharm`, `PI=Wei Lu`): `Fig. 3b` shares tumor-volume columns between paired `CD133+PDL1-` and `CD133+PDL1+` subpopulation fold-change measurements from the same tumors → **BENIGN**.
- `PMC12835108` (*Sci Rep* 2025, `R3_CPU_Pharm`): `Spleen Index` GraphPad Prism copy-paste of `Spleen Weight/Body Weight * 10` → **BENIGN**.
- `PMC12917156` (*Nat Commun* 2026, `R3_CPU_Pharm`): Identical `4b+2c, r.t.` reaction displayed in `Fig. 4d` and `Supp Fig. 3B` → **BENIGN**.
- `PMC13017505` (*Nat Nanotechnol* 2026, `R3_CPU_Pharm`): `Fig. S13` repeats `4T1 LuT` table below itself with `Days` column → **BENIGN**.
- `PMC13323385`, `PMC13346816`, `PMC13280483`, `PMC10104803`, `PMC10516912`, `PMC11973031`, `PMC9636267`, `PMC12102237`, `PMC13254074`, `PMC13658017`, `PMC9700694`: Standard instrument/formula exports (nanoDSF, docking ΔG scaling, proteomics summary copies, log10 dose grids, BLI/SPR timestamps, OD calibration curves) → **BENIGN**.
