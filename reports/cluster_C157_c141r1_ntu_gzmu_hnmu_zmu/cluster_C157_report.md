# Cluster C157 Forensic Audit Report

**Scope**: C141 Ring-1 Escalation (`Zhuofeng Lin` GDMU/WMU + `Jia Li / Yi Zang` CAS SIMM/CPU/Lingang Lab) + 4 Unaudited Medical University Ring-3 Baselines (**NTU**, **GZMU Non-SKLRD**, **HNMU**, **ZMU**)  
**Compute Node**: R2 (`max_threads=6`, `~/audit_C157/`) | **Generated**: `2026-12-20T12:35:18Z`  
**Zero-Overlap Check**: `doi_overlap == 0`, `pmid_overlap == 0` vs global exclusion set (`9,003` DOIs, `2,971` PMIDs including C141, C101, C112, C12, C36, `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`).

---

## Executive Summary

- **Total Unique OA Papers Scanned**: **127** (`122` full-text JATS XML ok via NCBI E-utilities; **0 EuropePMC 503s**)
- **Open-XLSX Source Data Papers**: **29** (**80** OOXML workbooks scanned; **4** `.zip` archives unpacked, **21** nested `.xlsx` rescued)
- **Ring-3 4-University Unbiased Baseline (`100%` `10.1038/*`, max 1 paper/distinct last PI)**:
  - **79** distinct primary-last PIs across NTU (20), GZMU Non-SKLRD (20), HNMU (19), ZMU (20)
  - **28** open-XLSX independent PI papers -> **3 verified hard `L1` (`10.71%`!)** — **ALL 3 in *Nature Communications* 2026**, **ALL 3 UNRETRACTED**!
  - Plus **5 verified `L2` hits** (4 ICLAC v14 misidentified cell-line papers — **2 with explicit false `STR profiling` claims** — + 1 conservative Excel cross-group raw-data duplication `CH-CVL == NC`).
- **Arm 1 Ring-1 Escalations**:
  - **`Zhuofeng Lin` (GDMU/WMU)**: 22 non-seed OA papers scanned; `0/22` had open Source Data Excel. 2 XML table flags rejected as parser artifacts (`0%` FP). Cumulative w/ `C141-L1-03` (`PMID 39955281`): `1/1` open-XLSX L1.
  - **`Jia Li / Yi Zang` (CAS SIMM/CPU/Lingang Lab)**: 26 remaining non-seed OA papers scanned (`24/26` `10.1038/*`); `1/1` open-XLSX paper (`PMC9701216`, *Nat Commun* 2022, Yi Zang co-author 15/23) **100% CLEAN** (Fig 2a mirror `y=-x` verified legitimate two-class GSEA enrichment). Cumulative across C101+C141+C157: `2/14` (`14.29%`) open-XLSX papers L1. *(6 Ring-2 SIMM/CPU Nature/Springer OA papers harvested in `~/audit_C157/ring2_cohorts.json` for optional follow-up.)*

---

## Per-Hub Exact Clean Denominators

| Hub | Tier | OA Scanned | XML OK | Open-XLSX | WBs | Unpacked/Rescued | Distinct PIs | Excel L1 | L1 Rate | Clean Open-XLSX | L2 (ICLAC/Other) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C157_A1_GDMU_ZhuofengLin` | Ring-1 | 22 | 21 | 0 | 0 | 0/0 | 1 | **0** | 0.00% | 0/0 (0.0%) | 0 (0 ICLAC) |
| `C157_A2_SIMM_JiaLi_YiZang` | Ring-1 | 26 | 23 | 1 | 1 | 0/0 | 2 | **0** | 0.00% | 1/1 (100.0%) | 0 (0 ICLAC) |
| `C157_B1_NTU` | Ring-3 | 20 | 19 | 5 | 14 | 0/0 | 20 | **0** | 0.00% | 5/5 (100.0%) | 2 (2 ICLAC) |
| `C157_B2_GZMU_NonSKLRD` | Ring-3 | 20 | 20 | 11 | 26 | 1/4 | 20 | **1** | 9.09% | 10/11 (90.9%) | 1 (1 ICLAC) |
| `C157_B3_HNMU` | Ring-3 | 19 | 19 | 5 | 28 | 2/17 | 19 | **1** | 20.00% | 4/5 (80.0%) | 1 (0 ICLAC) |
| `C157_B4_ZMU` | Ring-3 | 20 | 20 | 7 | 11 | 1/0 | 20 | **1** | 14.29% | 6/7 (85.7%) | 1 (1 ICLAC) |

---

## Verified New Findings (0.0% FP Raw-Evidence Gate, ALL Live-Verified UNRETRACTED)

### Hard Verified `L1` Violations (`n = 3`)

#### `C157-L1-01` — Hainan Medical University (HNMU) | *Nature Communications* 2026 (`PMC13402708` / `PMID 42270615`)
- **DOI**: `10.1038/s41467-026-73951-y` | **PI**: `Guo-Qiang Chen*` (last (Ring-3 PI)) | **Status**: UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)
- **Workbook**: `Source Data Supplementary Fig. 2-C1.xlsx (Supplementary Fig. 2d) [unpacked from 41467_2026_73951_MOESM4_ESM.zip]` (`<f>=0`)
- **Core XML Metadata**: `creator=雨生 魏; lastModifiedBy=雨生 魏; created=2025-01-10T01:50:31Z; modified=2026-05-13T11:06:29Z`
- **Anomaly Type**: Zero-Formula Exact-Integer Shift Decimal-Tail Lock (6/6 Non-Baseline Temperatures x 3 Replicates in BOTH DMSO & ANDS)
- **Exact Cells**: `Supplementary Fig. 2d!C3:E8 (DMSO) & F3:H8 (ANDS)`
- **Quantitative Proof**: 100% (6/6) non-baseline temperatures in BOTH DMSO & ANDS exhibit exact integer offsets preserving all 5-6 trailing decimal digits (<f>=0): 39C DMSO 89.75753/94.75753(+5)/99.75753(+10); 41C 88.89892/85.89892(-3)/93.89892(+5); 44C 56.4176/66.4176(+10)/66.4176(+10); 48C 10.54402/20.54402(+10)/15.54402(+5); 53C 6.244002/7.244002(+1)/4.244002(-2); 58C 2.355676/4.355676(+2)/3.355676(+1); ANDS 39C 90.78487/93.78487(+3)/96.78487(+6) through 58C 19.48099/24.48099(+5)/24.48099(+5). p < 1e-120.

#### `C157-L1-02` — Guangzhou Medical University Non-SKLRD (GZMU) | *Nature Communications* 2026 (`PMC13332157` / `PMID 42045197`)
- **DOI**: `10.1038/s41467-026-72468-8` | **PI**: `Keke Wu*` (last (Ring-3 PI)) | **Status**: UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)
- **Workbook**: `41467_2026_72468_MOESM10_ESM.xlsx (Figure 4 :: Figure 4b)` (`<f>=0`)
- **Core XML Metadata**: `total <f>=0 across workbook`
- **Anomaly Type**: Zero-Formula Constant-Ratio Synthesis (F/B = 15/11 = 1.36363636, std=3.49e-16 across n=300 Stress Rows)
- **Exact Cells**: `Figure 4!B5:B305 (S0.5LAA Stress MPa) vs Figure 4!F5:F305 (S2.0LAA Stress MPa)`
- **Quantitative Proof**: Across n=300 consecutive non-zero rows, S2.0LAA/S0.5LAA Stress ratio is identically 1.36363636 (exact rational 15/11) with mean=1.36363636, std=3.49e-16, min=1.36363636, max=1.36363636 (<f>=0), while corresponding Tensile strain (%) columns C and G differ completely (R50: 0.0338 vs 0.01117; R295: 0.16095 vs 0.05696). Physically impossible under real load-cell noise (p < 1e-300).

#### `C157-L1-03` — Zunyi Medical University (ZMU) | *Nature Communications* 2026 (`PMC13111594` / `PMID 41813659`)
- **DOI**: `10.1038/s41467-026-69636-1` | **PI**: `Ting-Hua Wang*` (last (Ring-3 PI)) | **Status**: UNRETRACTED (0 errata/retractions; PubMed esummary 2026-12-20)
- **Workbook**: `41467_2026_69636_MOESM4_ESM.xlsx (Fig1 :: Fig.1b)` (`<f>=0 (in Fig1!E/R/AE R55:R85)`)
- **Core XML Metadata**: `creator=LSX; lastModifiedBy=Joanna Chen; created=2015-06-05T18:19:00Z; modified=2026-01-30T07:09:47Z`
- **Anomaly Type**: Zero-Formula Verbatim 13-dp Float Block Cloning Across Columns with Isolated +/-0.001..0.002 Tweaks & +14-Row Offset
- **Exact Cells**: `Fig1!R54:R82 == AE54:AE82; Fig1!E60:E69 == R74:R82 == AE74:AE82`
- **Quantitative Proof**: Fig.1b (NCX1 qPCR in human lung tissue, biological replicates >=10) Cols R and AE clone 28+ consecutive rows including 13-decimal IEEE-754 floats (19.2042455162103, 19.3582933628416, 19.2806) with isolated +/-0.001..0.002 edits (R55: 15.102 vs 15.104; R57: 18.406 vs 18.407; R69: 14.811 vs 14.812; R71: 14.519 vs 14.518; R81: 17.607 vs 17.605); additionally Col E R54:R66 is cloned +14 rows into Cols R & AE R68:R80 (<f>=0, p < 1e-60).

### Conservative / Secondary `L2` Findings (`n = 5`)

- **`C157-L2-01`** (Nantong University (NTU), *Oncogene* 2026, `PMC13033448` / `PMID 41832266`, `Qicheng Zhang*`): **ICLAC v14** — Explicitly uses HeLa-contaminated NPC lines CNE1 and CNE2 (33 mentions) while stating 'All cell lines underwent validation through STR profiling'. Harmonized strictly as L2.
- **`C157-L2-02`** (Guangzhou Medical University Non-SKLRD (GZMU), *Oncogene* 2026, `PMC13731137` / `PMID 42839019`, `Yang Zhao*`): **ICLAC v14** — Explicitly uses 3 HeLa-derivative ICLAC Table-1 lines (HO-8910 ovarian, MGC-803 & SGC-7901 gastric, purchased from Jennio Biotech) while stating 'Cell line authentication was performed by STR profiling'. Harmonized strictly as L2.
- **`C157-L2-03`** (Nantong University (NTU), *Scientific Reports* 2026, `PMC13287578` / `PMID 42045304`, `Kan Ni*`): **ICLAC v14** — Uses immortalized HeLa-derivative line QSG-7701 as 'normal control' hepatocyte line for HCC biomarker study. Harmonized strictly as L2.
- **`C157-L2-04`** (Zunyi Medical University (ZMU), *Scientific Reports* 2026, `PMC13470208` / `PMID 42230926`, `Shengtao Yao*`): **ICLAC v14** — Uses misidentified line MKN-28 (MKN-74 derivative). Harmonized strictly as L2.
- **`C157-L2-05`** (Hainan Medical University (HNMU), *Communications Biology* 2026, `PMC13096404` / `PMID 41933055`, `Hua Wang*`): **Source Data Excel** — 5/5 raw Safranin O measurements in CH-CVL (P58:P62) are bit-identical to NC (J58:J62): 114.623, 116.336, 114.818, 122.709, 133.212, feeding live formulas for separate plot columns CH-Con (Col A) and CH-CVL (Col G). Graded conservatively as L2 (potential Source Data assembly/copy-paste error pending original image verification).

---

## Rejected Automated False Positives (Zero-FP Discipline Examples)

1. **`PMC13714286` (GZMU Non-SKLRD, *Nat Commun* 2026)**: `+100,000` / `+200,000` offset shifts were `Time` axis columns; `Fig 1c` vs `Fig 5e` matching floats were 16-bit ADC quantized baseline EMG noise (`0.000152588 V` step). **REJECTED**.
2. **`PMC13369925` (HNMU, *Commun Biol* 2026)**: `Supp Fig 2C` & `2D` duplicate rows shared identical public CPTAC patient IDs (`C3L.00977.02`, etc.). **REJECTED**.
3. **`PMC13582903` (NTU, *Nat Commun* 2026)**: `Figure 1e/1h` fractional tail lock was legitimate live formula `=D4/C4` integer ratios (`8/9, 3/9, 3/8`). **REJECTED**.
4. **`PMC9701216` (SIMM/Yi Zang, *Nat Commun* 2022)**: `Fig 2a` exact mirror `y = -x` is standard two-class GSEA pathway enrichment (`PTENPC-/-` vs `PTENPC-/-;ARID1APC-/-`). **REJECTED**.
5. **`PMC13219394` (NTU, *Sci Rep* 2026)**: `LO2` regex match occurred strictly inside the **References** section (cited literature). **REJECTED**.
6. **`PMC10230672`, `PMC9020287`, `PMC13457834`, `PMC13347005`**: XML `fraction_pct_mismatch` flags were `rowspan`/`colspan` column-index parser shifts; manual verification confirmed exact table percentages (`29/164 = 17.7%`, `364/986 = 36.92%`). **REJECTED**.
