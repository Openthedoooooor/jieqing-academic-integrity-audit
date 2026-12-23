# Cluster C164 Report — C154 Ring-1 Escalation + IMU / SXU / GXU / HAINU Ring-3 Baselines

**Compute Server**: R2 (`~/audit_C164/`, max 6 threads)  
**Exclusion Gate**: `7,285` DOIs, `1,281` PMIDs, `1,042` PMCIDs (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C154` verified hits & seeds, plus `C15*/C16*` cohorts). **Programmatic zero-overlap assertion: `doi_overlap == 0`, `pmid_overlap == 0`, `pmcid_overlap == 0` (`PASS`).**  
**Live Status Gate**: All confirmed `L1` hits verified **Unretracted** with **0 errata** via live PubMed `esummary` and Crossref `updated-by`.

## Executive Summary

| Metric | Arm 1: C154 Ring-1 (non-seed 2020–2026) | Arm 2: 4 D1C Ring-3 (2022–2026) | Total C164 |
|---|---:|---:|---:|
| Screened OA / XML Audited | 111 | 192 | **303** |
| Excel Papers Audited | 15 | 67 | **82** |
| Workbooks Scanned | 47 | 122 | **169** |
| Confirmed New `L1` Hits | **0** (`0.0%`) | **2** (`2.99%`) | **2** |
| Confirmed New `L2` Hits | **0** | **0** | **0** |
| Clean Excel Denominator | **15 / 15 (`100.0%`)** | **65 / 67 (`97.01%`)** | **80 / 82 (`97.56%`)** |
| Closed-Form XML / ICLAC v14 Hits | 0 / 0 | 0 / 0 | **0 / 0** |

## Arm 1 — C154 Ring-1 Escalation (Recurrence Check, Zero-FP Gate)

- **`Guangming Tao*` (HUST/CCNU, excl. C154 seed `PMC12749790`)**: `26` non-seed OA screened, `1` Excel paper (`PMC13538708`, *Nat Commun* 2026, `8` wbs). All auto-flags were scientific-notation `E-8`/`E-9` near-zero differences. **`0/1` new L1** (combined incl. seed = `1/2`).
- **`Renchao Che*` (Fudan/SCNU, excl. C154 seed `PMC13745501`)**: `55` non-seed OA screened, `8` Excel papers (`11` wbs). **All `8/8` rejected as benign after raw-OOXML & physics verification**:
  - `PMC12219658` (*Nat Commun* 2025): `Figure 4d` and `Supplementary Fig. 20a` are legitimate Cole-Cole re-plots of `Figure 4a` permittivity vs frequency.
  - `PMC13194725` (*Nat Commun* 2026): `Supplementary Fig. 13c-d` (`E:F:G = 83:48:32`, `r=1.0`, `max_res=4.44e-16`) obeys **`E × f = 14.9264 = const`**, the exact textbook conductive-loss Debye law `ε''_c(f) = σ / (2π ε₀ f)`; `Supplementary Fig. 4a` is a quantized monotonic TGA slope drift.
  - **`0/8` new L1** (combined incl. seed = `1/9`).
- **`Xinli Xia*` (BFU, excl. C154 seed `PMC12328635`)**: `30` non-seed OA screened, `6` Excel papers (`28` wbs). `PMC10688041` matched STRING DB `automated_textmining == combined_score`; `PMC7415184` matched RNA-seq `PValue/FDR` scientific notation; `PMC11197194` was middle-author. **`0/6` new L1** (combined incl. seed = `1/7`).

## Arm 2 — Verified New `L1` Hits (0.0% FP, Unretracted)

### C164-L1-01 — IMU_R3 | `PMC13627670` (PMID `42816468`, `10.1038/s41467-026-75533-4`)
- **Journal / Year**: *Nature Communications* (2026) | **Status**: **Unretracted** (0 errata)
- **PI / Institution**: `Limin Wu* (co-corr Rui-Ting Gao*, Lei Wang*)` — Inner Mongolia University (IMU; dual Fudan Univ) (`last_or_corr`)
- **Evidence**: Multi-sheet zero-formula (<f>=0) 2D affine & rational-scaling synthesis in 41467_2026_75533_MOESM5_ESM.xlsx (creator='3115524418@qq.com', lastModifiedBy='陈昊杰', 38 sheets, 0 comments): (1) Supplementary Fig. 11a (IMPS Nyquist profiles, n=152 points per curve): BOTH real (X) and imaginary (Y) axes of distinct photoelectrodes obey identical 2D affine transforms to ±5.00e-6 (exact 5-dp rounding half-ULP), e.g. Col A->I & Col B->J: y = 1.1*x - 0.0043 (max_abs_err=5.000e-06, mean=2.572e-06/2.934e-06, r=1.0000000000); A->C & B->D (1.028038x + 0.000916), A->E & B->F (1.047619x - 0.005143), A->G & B->H (1.078432x - 0.001236), A->K & B->L (1.132353x - 0.002397); same pattern repeats in Supplementary Fig. 11b (n=136: 1.0294x, 1.0500x, 1.0704x, 0.9804x, 0.9775x). Internal negative control Fig. 11a(A) vs Fig. 11b(R): r=0.981296 (non-affine). (2) Supplementary Fig. 29b (In situ Raman *OOH intermediate spectra, n=435): zero-formula curves obey baseline-centered rational scaling (Y-1800) = (11/12)*(X-1800) (max_abs_err=9.167e-03, mean=3.236e-03, r=0.9999999999); also W vs X (24/23, int=-1800/23), W vs Y (22/23, int=+1800/23), Q vs R (120/121, int=+1800/121). (3) Supplementary Fig. 44a (n=459): B = 1.11*D (r=1.0000000000, rel_resid=2.157e-06). Live PubMed/Crossref verified Unretracted, 0 errata.

### C164-L1-02 — HAINU_R3 | `PMC13760036` (PMID `43020882`, `10.1038/s42003-026-10688-w`)
- **Journal / Year**: *Communications Biology* (2026) | **Status**: **Unretracted** (0 errata)
- **PI / Institution**: `Zhu Liu*` — Hainan University / Yunnan Agricultural University (dual affil; co-author Juanjuan Li HAINU) (`last_or_corr`)
- **Evidence**: Double-series zero-formula (<f>=0) constant-offset & hand-edited decimal-tail-locked growth curve fabrication in 42003_2026_10688_MOESM3_ESM.xlsx (creator='wzc', lastModifiedBy='孤独的行路者1413612196', Application='WPS 表格'), sheet 'Original data for the chart', rows R109-R144 (t=0.0-22.6 h): (1) Col B ('WT+H2O2') vs Col M: after R110 (0.0986 vs 0.0937), 34/34 consecutive timepoints (R111-R144) differ by exact +0.045600 (e.g. R111: 0.0934->0.1390; R118: 0.2666->0.3122; R142: 1.0283->1.0739; R144: 1.0425->1.0881; binomial p < 1e-130). (2) Col H ('Δnrf+H2O2') vs Col W ('Δnrf::nrf+H2O2'): rows R110-R119 are bit-identical (0.0000 diff), then rows R120-R144 (25/25 consecutive points) subtract hand-typed round hundredths/tenths (-0.03, -0.06, -0.13, -0.20, -0.25, -0.29, -0.29, -0.30, -0.32, -0.34, -0.37, -0.40, -0.43, -0.44, -0.46, -0.47, -0.48, -0.50, -0.53, -0.55, -0.55, -0.56, -0.56, -0.53, -0.60) while preserving ALL trailing 3rd-5th decimal digits (e.g. R142: 0.98053 -> 0.42053, exact -0.56000; R143: 0.9518 -> 0.4218, exact -0.5300; R144: 1.0266 -> 0.4266, exact -0.6000). Live PubMed/Crossref verified Unretracted, 0 errata.

## Per-Hub Clean Denominators

| Arm | Hub ID | Screened OA | Excel Papers | Workbooks | L1 | L2 | Clean Excel | L1 Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Arm1_C154_Escalation | `TAO_GM_R1` | 26 | 1 | 8 | 0 | 0 | 1 | 0.00% |
| Arm1_C154_Escalation | `CHE_RC_R1` | 55 | 8 | 11 | 0 | 0 | 8 | 0.00% |
| Arm1_C154_Escalation | `XIA_XL_R1` | 30 | 6 | 28 | 0 | 0 | 6 | 0.00% |
| Arm2_Ring3_D1C | `IMU_R3` | 40 | 20 | 56 | 1 | 0 | 19 | 5.00% |
| Arm2_Ring3_D1C | `SXU_R3` | 92 | 15 | 18 | 0 | 0 | 15 | 0.00% |
| Arm2_Ring3_D1C | `GXU_R3` | 34 | 16 | 19 | 0 | 0 | 16 | 0.00% |
| Arm2_Ring3_D1C | `HAINU_R3` | 26 | 16 | 29 | 1 | 0 | 15 | 6.25% |
| Arm1_Subtotal | `C164_ARM1_SUBTOTAL` | 111 | 15 | 47 | 0 | 0 | 15 | 0.00% |
| Arm2_Subtotal | `C164_R3_SUBTOTAL` | 192 | 67 | 122 | 2 | 0 | 65 | 2.99% |

## Benchmark Context

The **2/67 (`2.99%`)** unbiased Ring-3 `L1` rate across the four newly audited western/southern Double-First-Class comprehensive universities (`IMU` `1/20`, `SXU` `0/15`, `GXU` `0/16`, `HAINU` `1/16`) aligns tightly with the **C154 211 Ring-3 baseline (`3/105 = 2.86%`)**, confirming a consistent ~3% baseline in mandatory-Excel journals with strict zero-FP physics/caption gating.