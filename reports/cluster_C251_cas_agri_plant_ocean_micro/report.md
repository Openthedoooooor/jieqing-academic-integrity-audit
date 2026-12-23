# Cluster C251 — CAS Plant/Micro/Ocean + CAAS 4-Institute Zero-Pre-Sub Source Data Excel Benchmark

- **Compute Node**: R2 (`~/audit_C251_cas_agri_plant_ocean_micro/`)
- **Target Scope**: Strictly stratified, zero-pre-subtraction, distinct last-author PI cohorts across 4 national agricultural/biological academies (*Nature Communications*, *Nature Plants*, *Communications Biology*; expanded Nature/BMC OA for IOCAS top-up to preserve Qingdao-only purity).
- **Sample Size**: **`N = 75` distinct last-author PIs (`212` manifest workbooks, `193` `.xlsx/.xlsm` scanned)**. Note: IOCAS reached `15/20` distinct last-author PIs with verified OOXML Source Data workbooks under strict Qingdao-only exclusion (no South China Sea Institute dilution).
- **Post-Hoc Overlap Check** (against prior `~/audit_*/harvest_manifest.json` clusters):
  - **1 / 75** background paper overlapped (`PMC13473451` / `PMID 42414299` / `DOI 10.1038/s41467-026-75179-2`, CAAS ↔ `audit_C207_top4_agri_cau_hzau_njau_nwafu`), retained honestly to preserve zero-pre-sub denominators.
  - **0 / 3** verified hits overlapped any prior cluster (**100% net-new findings**).
- **Hardened Adversarial Rules (`SKILL.md` Section 5)**:
  - All `(DOI ↔ PMID ↔ Title ↔ Last Author ↔ Crossref updated-by)` verified programmatically via live NCBI E-utilities + Crossref API (`curl`).
  - Both `workbook_total_formulas` and `target_range_formulas` reported separately.
  - Verbatim row/column headers printed alongside exact Excel cell coordinates.
  - All 11 benign FP traps ruled out (including x-axis dispersion/XPS binding-energy shifts, `Label Ratio` grids, sparse presence-absence fractions, unit/stoichiometric conversions, `True_positive_rate` vs `Sensitivity`, shared sample-size `n.CK`/`n.P` integers, `FPKM` vs `read_count` linear scaling, and cross-figure re-plots).
  - All 3 candidate evidence plates rendered and visually inspected at 300 DPI.

## 1. Per-Institute Denominators & Results

| Institute | Cohort (`N`) | Workbooks | 🔴 L1 (`PRIORITY_INVESTIGATION`) | 🟠 L2 (`QUALIFIED_PASTE_OR_MINOR`) | Clean (`%`) | Post-hoc Overlap |
|---|---:|---:|---:|---:|---:|---:|
| **CAAS** (Chinese Academy of Agricultural Sciences, 2026) | 20 | 80 | 1 | 0 | 19/20 (95.0%) | 1 |
| **IMCAS** (CAS Institute of Microbiology, Beijing, 2024–2026) | 20 | 36 | 1 | 0 | 19/20 (95.0%) | 0 |
| **IBCAS** (CAS Institute of Botany, Beijing, 2023–2026) | 20 | 68 | 0 | 0 | 20/20 (100.0%) | 0 |
| **IOCAS** (CAS Institute of Oceanology, Qingdao, 2018–2026) | 15 | 28 | 0 | 1 | 14/15 (93.3%) | 0 |
| **Total** | **75** | **212** | **2** | **1** | **72/75 (96.0%)** | **1** |

## 2. Verified Findings (All Unretracted, `crossref updated-by: []`)

### 2.1 🔴 `PRIORITY_INVESTIGATION (L1)` — `IMCAS` | `PMC11847002` (`PMID 39987186`, `DOI 10.1038/s41467-025-57073-5`)
- **Paper**: *A rational multi-target combination strategy for synergistic improvement of non-ribosomal peptide production.* (*Nature Communications*, 2025 Feb 22, Last Author: **Weishan Wang**)
- **Workbook**: `41467_2025_57073_MOESM4_ESM.xlsx` (`workbook_total_formulas = 1` [`s2d!M486 = --0.236499`], `target_range_formulas = 0`)
- **Location**: `2e!C2:E8206` vs `2e!K2:M8206`
- **Verbatim Headers (`r1`)**: `'Srdi/1139'` (`B:D`) | `'Srdi/kasOdpt'` (`E:G`) | `'Srdi/OatrA'` (`H:J`) | `'Srdi/ObldD'` (`K:M`)
- **Quantitative Evidence**: All 3 biological replicates of `Srdi/ObldD` (`K:M`) are **bit-identical to 4 decimal places** across **7,369–7,370 / 8,205 nonzero genes** to the **+1-column-shifted trio** `Srdi/1139` rep 2 (`C`), `Srdi/1139` rep 3 (`D`), and `Srdi/kasOdpt` rep 1 (`E`). Only `610–627 / 8,205` genes differ (`378` differing in all 3 replicates; `817` union; `0/610` with relative diff `< 1e-4`), forming two symmetric off-diagonal bands (`~3–5×` up/down) separated by a clean gap around `y = x` (e.g., `SSIG_RS07515`: `3301.52 → 11223.8411`; `SSIG_RS24470`: `2401.0707 → 482.2265`).
- **Evidence Plate**: [evidence_PMC11847002_2e.png](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/evidence/evidence_PMC11847002_2e.png)

### 2.2 🔴 `PRIORITY_INVESTIGATION (L1)` — `CAAS` | `PMC13507083` (`PMID 42642414`, `DOI 10.1038/s41467-026-75900-1`)
- **Paper**: *IFI208, an interferon-stimulated gene, promotes host antiviral responses through liquid-liquid phase separation of MDA5.* (*Nature Communications*, 2026 Jul 24, Last Author: **Changjiang Weng**)
- **Workbook**: `41467_2026_75900_MOESM7_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`)
- **Location**: `Fig S8!C18:E18`, `C20:E20`, `C23:E23`
- **Verbatim Headers**: `r1: 'N= 3 biological replicates.'` | `r14: 'Fig S8C'` | `r15: [None, 'HMW-poly(I:C)', 'Exp.1', 'Exp.2', 'Exp.3']`
- **Quantitative Evidence**: **3 out of 8 rows** in the same panel are **exact 7-decimal-place arithmetic midpoints** with zero formulas:
  - `r18` (`Full`, `+`): `[351.4014307, 312.1036373, 331.752534]` (`Exp.3 - (Exp.1 + Exp.2)/2 = 5.68e-14`)
  - `r20` (`F2`, `+`): `[129.8441489, 137.020068, 133.4321084]` (`Exp.3 - (Exp.1 + Exp.2)/2 = -5.00e-08`)
  - `r23` (`F5`, `+`): `[237.5700005, 230.8580327, 244.2819683]` (`Exp.1 - (Exp.2 + Exp.3)/2 = 0.00`)
- **Evidence Plate**: [evidence_PMC13507083_FigS8C.png](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/evidence/evidence_PMC13507083_FigS8C.png)

### 2.3 🟠 `QUALIFIED_PASTE_OR_MINOR (L2)` — `IOCAS` | `PMC13526803` (`PMID 42669679`, `DOI 10.1038/s41467-026-76253-5`)
- **Paper**: *Multi-omics and cultivation reveal laminarin-degrading PVC bacteria in the deep sea.* (*Nature Communications*, 2026 Jul 31, Last Author: **Chaomin Sun**)
- **Workbooks**: `41467_2026_76253_MOESM5_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`) and `41467_2026_76253_MOESM3_ESM.xlsx` (`workbook_total_formulas = 0`, `target_range_formulas = 0`)
- **Location**: `MOESM5 Fig. 2!B5:B50` vs `Z5:Z50`; `MOESM3 Supplementary Data 3!B4:B49` vs `Supplementary Data 4!B4:B49`
- **Verbatim Headers**: `r2: 'Protein' (B)` vs `'Polysaccharides' (Z)` | `r3: 'Extracellular peptidases'` vs `'Extracellular CAZYmes'`
- **Quantitative Evidence**: **46 / 46 phyla (20 / 20 nonzero values)** are bit-identical across both independent workbooks (e.g., `Bacteroidota(18): 84 == 84`, `Pseudomonadota(49): 58 == 58`, `Actinomycetota(6): 21 == 21`, `Calditrichota(8): 15 == 15`). Graded conservatively as `L2` (qualified column-paste / overwrite anomaly) pending author clarification and raw annotation outputs.
- **Evidence Plate**: [evidence_PMC13526803_Fig2.png](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/evidence/evidence_PMC13526803_Fig2.png)

## 3. Deliverables
- [verified_new_hits.csv](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/verified_new_hits.csv)
- [per_hub_stats.csv](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/per_hub_stats.csv)
- [summary.json](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/summary.json)
- [report.md](file:///d:/coding/论文审查/reports/cluster_C251_cas_agri_plant_ocean_micro/report.md)

*Forensic Language Note*: Without access to laboratory notebooks, raw instrument files, or author replies, these findings represent **reproducible quantitative anomalies and investigation priority tiers**, not legal conclusions regarding intent.
