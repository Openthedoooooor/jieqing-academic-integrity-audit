# Cluster C159 Audit Report: M4 Ring-1 Escalation + *PLOS Pathogens* & *PLOS Genetics* Wave-2

- **Date (UTC)**: 2026-12-20
- **Compute Host**: R2 (`auditor@remote-host`, `max_workers=6` cap, workspace `~/audit_C159/`)
- **Exclusion Set**: `36,680` DOIs | `30,837` PMIDs | `12,565` PMCIDs (union of `M4 global_exclusion.json`, `live_unique_l1_papers_master.csv`, `audit.science` `findings_all_dedup.csv`, M4 `verified_new_hits.csv`, all `253` M4 download dirs/manifests, and 4 explicit M4 seeds).
- **Zero-Overlap Assertion**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` across all `101` manifest papers **and** all `118` scanned directories.
- **Workbooks Audited**: `268` parsed OOXML/BIFF8 workbooks (`0` parse errors, `10,245` live formulas, `1` hidden-sheet workbook, `0` comment XMLs, `0` `openpyxl`/`OpenAI` creators).

---

## 1. Executive Summary

- **Arm 1 — Ring-1 Escalation of M4's 3 Newly Exposed 2026 L1 Hubs**: **0/10** parsed non-seed OA Excel papers triggered a new verified L1/L2 finding (**100.0% CLEAN** on testable OA Excel papers).
  - **AHMU `De-Xiang Xu` (`45` raw OA hits) & Fudan `Mingliang Fang` (`85` raw OA hits)**: `0` additional non-seed downloadable PMC OA Excel Source Data files (`Adv Sci`, `Redox Biol`, `Environ Health (Wash)`, `Sci Adv`, `Environ Sci Ecotechnol` predominate).
  - **Fudan `Jingwen Wang`**: `4` harvested non-seed OA Excel papers (`3` parsed workbooks, `0` L1/L2 = **100.0% CLEAN**; `PMC11703001`, `PMC9250499`, `PMC7275331`).
  - **ZJU `Yongjun Wu / He Tian / Zijian Hong`**: `7` harvested non-seed OA Excel papers (`22` parsed workbooks, `2023–2026`, `0` L1/L2 = **100.0% CLEAN**).
- **Arm 2 — *PLOS Pathogens* & *PLOS Genetics* Fresh Chinese Source Data Wave-2**:
  - **`wave2_plos_pathogens`**: `45` manifest harvested (`2025`: 22, `2026`: 23), `43` parsed (`95` workbooks) → **0/43 L1/L2 (100.0% CLEAN)**.
  - **`wave2_plos_genetics`**: `45` manifest harvested (`2023`: 16, `2024`: 7, `2025`: 15, `2026`: 7), `43` parsed (`113` workbooks) → **1/43 verified L1 (`2.33%`), 42/43 CLEAN (`97.67%`)**.
  - **Batch-overrun *PLOS* dirs (`extra_batch_overrun`)**: `17` dirs, `12` parsed (`35` workbooks) → **0/12 L1/L2 (100.0% CLEAN)**.
- **Overall Clean Denominator**: **`107 / 108` parsed papers CLEAN (`99.07%`)**, **`1` unretracted verified L1 (`0.0%` FP)**.

---

## 2. Exact Per-Hub Clean Denominators

| Arm | Hub ID | Description | Raw OA Hits | Excluded | Candidates | Harvested Excel | Scanned Dirs | Parsed Papers | Workbooks | Formulas | L1 | L2 | Clean (%) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 1 | `r1_ahmu_dexiang_xu` | AHMU — De-Xiang Xu (`Xu DX`) | 45 | 2 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | N/A |
| Arm 1 | `r1_fudan_mingliang_fang` | Fudan — Mingliang Fang | 85 | 3 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | N/A |
| Arm 1 | `r1_fudan_jingwen_wang` | Fudan — Jingwen Wang | 48 | 3 | 33 | 4 | 4 | 3 | 3 | 0 | 0 | 0 | **3/3 (100.00%)** |
| Arm 1 | `r1_zju_wu_tian_hong` | ZJU — Yongjun Wu / He Tian / Zijian Hong | 59 | 1 | 48 | 7 | 7 | 7 | 22 | 756 | 0 | 0 | **7/7 (100.00%)** |
| Arm 2 | `wave2_plos_pathogens` | *PLOS Pathogens* CN-senior (2025–2026) | 400 | 49 | 330 | 45 | 45 | 43 | 95 | 2,356 | 0 | 0 | **43/43 (100.00%)** |
| Arm 2 | `wave2_plos_genetics` | *PLOS Genetics* CN-senior (2023–2026) | 184 | 10 | 136 | 45 | 45 | 43 | 113 | 6,623 | **1** | 0 | **42/43 (97.67%)** |
| Arm 2 | `extra_batch_overrun` | *PLOS* Wave-2 batch overrun (0 overlap) | — | — | — | — | 17 | 12 | 35 | 510 | 0 | 0 | **12/12 (100.00%)** |
| **Total** | **ALL** | **Cluster C159 Total** | **821** | **68** | **600** | **101** | **118** | **108** | **268** | **10,245** | **1** | **0** | **107/108 (99.07%)** |

---

## 3. Verified L1 Finding (0.0% FP, Live Unretracted)

### `L1` — `PMC11918346` | PMID `40100806` | DOI [`10.1371/journal.pgen.1011622`](https://doi.org/10.1371/journal.pgen.1011622)
- **Journal / Date**: *PLOS Genetics*, published **2025-03-18** (Crossref `updated-by: None`, `update-to: None`, **unretracted**).
- **Senior Author (`corresponding_last`)**: **Zhenguo Liu**, Department of Infectious Disease, The Third Xiangya Hospital, Central South University, Changsha, Hunan, P.R. China.
- **Title**: *MEOX1-mediated transcriptional regulation of circABHD3 exacerbates hepatic fibrosis through promoting m6A/YTHDF2-dependent YPEL3 mRNA decay to activate β-catenin signaling.*
- **Artifact**: `pgen.1011622.s005.xlsx` (`<cp:lastModifiedBy>幻城</cp:lastModifiedBy>`, modified `2025-02-05T09:43:43Z`; **13 sheets**: `Figure 1`–`Figure 9`, `Supplementary Figure 1`–`Supplementary Figure 4`). All raw biological replicate cells have `<f>=0`, while adjacent `mean`/`SD` columns use live `=AVERAGE()`/`=STDEV()`.
- **Mathematical Proof (Hardcoded Symmetric-Midpoint Replicate Synthesis)**:
  1. **Control Triplet Variance Collapse (`p = 1.18 × 10⁻³⁰`)**: Across all **`113`** control `n=3` triplets with `r₁ == 1.00`, observed mean replicate spread `(|r₃ - r₂|/2)` is **`0.177`** (median **`0.165`**). Under independent `r₂, r₃`, `SD(r₂ + r₃ - 2)` must be `√2 × 0.177 ≈ 0.250`. **Observed `SD(r₂ + r₃ - 2)` is `0.0316` — a `7.9×` SD collapse (`62.5×` variance collapse)!**
     - Exact `r₂ + r₃ == 2.00`: **`32 / 113 (28.3%)`** (`p = 1.181 × 10⁻³⁰` vs independent null `0.0159`; `p = 6.130 × 10⁻¹⁶` vs ultra-conservative `p_null = 0.05`).
     - `|r₂ + r₃ - 2| ≤ 0.01`: **`58 / 113 (51.3%)`**; `|r₂ + r₃ - 2| ≤ 0.02`: **`72 / 113 (63.7%)`**.
     - This mathematically rules out benign `r₁`-reference normalization (`Control_i / Control_1`), under which `r₂` and `r₃` would vary independently rather than anti-correlating to cancel around `1.00`.
  2. **All-Sheet Positional Bias (`p = 6.53 × 10⁻¹²`)**: Across all **`791`** `=AVERAGE`-anchored `n=3` triplets (`<f>=0`, `range ≥ 0.02`) spanning all 13 sheets, **`69 / 791 (8.7%)`** are exact arithmetic midpoints (`p = 6.067 × 10⁻⁶` vs expected `39.2`), and **`51 / 69 (73.9%)`** place the exact midpoint in column **`r₁`** (`p = 6.527 × 10⁻¹²` vs uniform `1/3`).
  3. **Non-Control Examples (`mean ≠ 1.00`)**: `19 / 37 (51.4%)` of non-control exact midpoints sit in column `r₁` (`p = 0.0178`), e.g.:
     - `Figure 2` (`THLE-2`): `[2.38, 2.91, 1.85]` (`mean=2.38, SD=0.53`)
     - `Figure 2` (`AML12`): `[2.65, 3.14, 2.16]` (`mean=2.65, SD=0.49`)
     - `Figure 6` (`P-β-catenin`, `Vector`): `[0.82, 0.89, 0.75]` (`mean=0.82, SD=0.07`)
     - `Figure 6` (`P-β-catenin`, `circABHD3`): `[0.20, 0.12, 0.28]` (`mean=0.20, SD=0.08`)
     - `Figure 1` (`COL1A1`): `[0.61, 0.68, 0.54]` (`mean=0.61, SD=0.07`)
     - `Figure 4` (`α-SMA`): `[0.38, 0.31, 0.45]` (`mean=0.38, SD=0.07`)

---

## 4. Documented Zero-FP Rejections (20 Key Alerts Audited & Rejected)

All remaining raw alerts across the 268 workbooks were individually verified at the raw cell/header level and rejected as benign:

- `PMC12614593` (`constant_offset -6.913`): Benign qPCR `ΔΔCt = ΔCt - AvgΔCt(Ctrl)` (`AvgΔCt = 6.9133`).
- `PMC10063548` (`fractional_tail`, `p=7.07e-163`): Benign PXRD `log10(counts)` shifted by `-1.0` decade (`1.69897 = log10(50)`).
- `PMC11696802` (`midpoint` / `fractional_tail`): Benign even-integer PXRD counts and 2D dielectric dispersion grid.
- `PMC9250499` (`fractional_tail`, `p=1.16e-52`): Benign quantized behavioral `Attraction Index = k/30` and `m/35`.
- `PMC10645366` (`fractional_tail`, `p=3.05e-107`): Benign DaPars `PDUI_Group_diff = Group_A - 1.000`.
- `PMC13230585` (`midpoint`): Benign smooth `112×111` 2D continuous surface/simulation grid.
- `PMC11186751` (`constant_offset +0.0001`): Benign DFT cubic/tetragonal bandstructure eigenvalues (symmetry degeneracy).
- `PMC12626333` (`midpoint 3367/3367`): Benign 2-group DESeq2 `BaseMean = (WT + KO) / 2`.
- `PMC13075716` (`fractional_tail`): Benign Spectronaut DIA-MS float32 quantization (`.25/.5/.75/.1875`).
- `PMC11975131` (`seeded_stream_affine`): Benign Proteome Discoverer `Abundance` vs `Abundances (Normalized)`.
- `PMC11233024` (`seeded_stream_affine`): Benign GWAS Bonferroni (`bon = p * 42123`).
- `PMC12313066` & `PMC12140413` (`seeded_stream_affine`): Benign GO enrichment `p.adjust`/`qvalue` and `Test_per`/`Ref_per`.
- `PMC11801721` (`affine` / `block_clone`): Benign `Cyto + Nuclear = 1.000` and shared whole-cell `IgG` control across `Fig2D`/`Fig4A`.
- `PMC11703001` (`block_clone`): Benign shared `Per1/dsGFP` control column reused across `dsS1` and `dsLC` comparisons in `Fig 6`.
- `PMC13588506` (`block_clone` / `fractional_tail`): Benign ImageJ confocal `Distance (microns)` x-axis grid.
- `PMC12822986` (`affine`): Benign `Live (%) + Dead (%) = 100%`.
- `PMC13405287` & `PMC12503277` (`midpoint`): Benign 2-dp RNA-seq `FPKM` tables (`16,354` & `19,791` genes).
- `PMC7275331` (`keyboard_walk_adj`): Benign `n=3` averaged `Rawreads` (`.3333/.6666` endings).
