# Cluster C158 Audit Report

**Scope**: Ring-1 Escalation of SDFMU/Shandong Provincial Hospital `Zhiming Lu*` (C147 *Commun Biol* 2026 L1 seed excluded) + Shanghai University `Qingxun Hu*` (C132 *Nat Metab* 2026 `+0.04329` L1 seed excluded, polite NCBI retry) + 3 Unaudited 985 University Ring-3 Baselines (`CQU`, `NWPU`, `CSU Basic` strictly excluding Xiangya Hospitals).

**Compute**: R2 (`~/audit_C158/`, polite `0.45s` NCBI E-utilities rate lock, direct `static-content.springer.com` Source Data links).  
**Zero-Overlap Assertion**: `doi_overlap = 0`, `pmid_overlap = 0` against C132, C147, `live_unique_l1_papers_master.csv`, and `audit.science` (`findings_all_dedup.csv`).

## Executive Summary

- **Total Clean Denominator**: **94 non-overlapping papers** (`90` full-text XMLs, `20` Excel-bearing papers, `32` OOXML workbooks scanned including 4 large-file deep passes).
- **Verified New Hits**: **`0` L1**, **`1` L2** (`93/94 = 98.94% CLEAN` overall; `19/20 = 95.0% CLEAN` on Excel papers).
- **Key Ring-1 Finding (`C158-H01`, `L2`)**: Polite retry successfully captured **Qingxun Hu***'s non-seed *Nature Communications* 2025 workbook (`PMC12583496` / `PMID 41184229` / `10.1038/s41467-025-64652-z`, **UNRETRACTED**), bearing the **EXACT SAME OOXML metadata (`creator='Dan and Q'`, `lastModifiedBy='Qingxun Hu'`)** as his C132 *Nature Metabolism* 2026 L1 (`+0.04329` constant shift). Inside `Figure s2l` (0 formulas, 194-sheet workbook), `Col C` (`Cyto-cpYFP+Control`, `n=98`) contains **7/8 consecutive 6-decimal floats duplicated verbatim** (`C44:C48 == C70:C74` and `C50:C51 == C75:C76`, `C49` skipped; `P < 1e-35`), while `Cols A/B/D` have `0` duplicates. Conservatively graded **`L2`** (not `L1`) because it occurs in a single negative-control panel (`cpYFP`) and does **not** flip significance (`Welch t ALL p=0.5988 -> DEDUP p=0.3516`).
- **SDFMU `Zhiming Lu*` Ring-1**: `30/30 = 100.0% CLEAN` across all retrievable non-seed OA papers (`29` XML, `0` non-seed Excels available; targeted Excel-journal query confirmed only 2 PMIDs, one being his C147 L1 seed). One automated `fraction_pct_mismatch` (`PMC12188080`) was verified as a table-regex artifact (`260/989` fused row label `2` + `60/989 = 6.1%`).
- **3 Unaudited 985 University Ring-3 Baselines (0 L1 / 0 L2 — ALL 100.0% CLEAN!)**:
  - **Chongqing University (`CQU`)**: `20/20 = 100.0% CLEAN` (`17` XML, `6` Excel papers / `13` workbooks).
  - **Northwestern Polytechnical University (`NWPU`)**: `20/20 = 100.0% CLEAN` (`20` XML, `9` Excel papers / `13` workbooks).
  - **Central South University Campus Basic (`CSU Basic`, strictly excl. Xiangya)**: `14/14 = 100.0% CLEAN` (`14` XML, `4` Excel papers / `5` workbooks).

## Per-Hub Exact Denominators

| Hub ID | Stratum | Papers | XML | Excel Papers | Workbooks | Triaged Alerts | L1 | L2 | Clean % (All) | Clean % (Excel) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `C158_A1_SDFMU_ZhimingLu` | `Ring1_C147_H01_SDFMU` | 30 | 29 | 0 | 0 | 1 | **0** | **0** | 100.0% | N/A |
| `C158_A2_SHU_QingxunHu` | `Ring1_C132_H03_SHU` | 10 | 10 | 1 | 1 | 1 | **0** | **1** | 90.0% | 0.0% |
| `C158_B1_CQU_Ring3` | `Ring3_Baseline_CQU` | 20 | 17 | 6 | 13 | 3 | **0** | **0** | 100.0% | 100.0% |
| `C158_B2_NWPU_Ring3` | `Ring3_Baseline_NWPU` | 20 | 20 | 9 | 13 | 6 | **0** | **0** | 100.0% | 100.0% |
| `C158_B3_CSUBasic_Ring3` | `Ring3_Baseline_CSU_Basic` | 14 | 14 | 4 | 5 | 1 | **0** | **0** | 100.0% | 100.0% |

## Verified New Hits

| Hit ID | Tier | Hub | PMID | PMCID | DOI | Journal (Year) | PI (Role) | Status | Key Evidence |
|---|---|---|---|---|---|---|---|---|---|
| `C158-H01` | **`L2`** | `C158_A2_SHU_QingxunHu` | 41184229 | PMC12583496 | `10.1038/s41467-025-64652-z` | Nature Communications (2025) | Qingxun Hu (`last_author`) | UNRETRACTED | Zero-formula within-column single-cell duplication in negative-control biosensor panel Figure s2l of unretracted Nature Communications 2025 (Ring-1 escalation of Qingxun Hu*, C132 Nat Metab 2026 +0.04329 L1): 7/8 consecutive 6-decimal floats in Col C (Cyto-cpYFP+Control, n=98) repeat verbatim later in the same column — C44:C48 == C70:C74 (0.791328, 0.695395, 0.646680, 0.547085, 0.546703) and C50:C51 == C75:C76 (0.472044, 0.454060; C49 skipped; P<1e-35), while Cols A (n=104), B (n=108), and D (n=101) have 0 duplicates. Conservatively graded L2 (not L1) because it occurs inside a single negative-control panel (cpYFP) and does NOT flip significance (Welch t ALL p=0.5988 -> DEDUP p=0.3516; mean 0.4938 -> 0.4862 vs Col D 0.5033). |

## Honest Exonerations (Zero-FP Raw-Evidence Gate)

| Hub | PMCID | Journal | Automated Flag | Raw-Evidence Verdict |
|---|---|---|---|---|
| `C158_A1_SDFMU_ZhimingLu` | PMC12188080 | J Alzheimers Dis Rep (2025) | `fraction_pct_mismatch (XML)` | CLEAN — Table regex fused row label '2' onto '60 / 989 (6.1%)'; true arithmetic is 60/989 = 6.07% = 6.1% (11+49=60). |
| `C158_B1_CQU_Ring3` | PMC13083892 | Scientific Reports (2026) | `SEEDED_STREAM_AFFINE` | CLEAN — Constant step d=8 [0,8,16,24,32,40] is a benign X-axis grid. |
| `C158_B1_CQU_Ring3` | PMC13253848 | Nature Communications (2026) | `ANY_POSITION_MIDPOINT` | CLEAN — Low-precision 1–2 dp discrete values (AS14=0.3, AS15=0.45, AS16=0.6) in fig S10 summary block. |
| `C158_B1_CQU_Ring3` | PMC13470405 | Nature Communications (2026) | `SEEDED_STREAM_AFFINE` | CLEAN — ImageJ line-profile Distance (µm) X-axes across sheets 4o/4p/8b/s11a. |
| `C158_B1_CQU_Ring3` | PMC13260807 | Nature Communications (2026) | `TIMEOUT-SHIFT / TIMEOUT-CLONE` | CLEAN — Stacked offset plotting curves (+6.2/+12.9 for different foot lifting heights in Fig. 5k) and 8-bit quantized ramp X-axis (9.96094=255/256*10). |
| `C158_B2_NWPU_Ring3` | PMC13544226 | Science Advances (2026) | `ICLAC_TABLE1_UNDISCLOSED (WISH)` | CLEAN — Acronym collision: 'WISH' = 'Whole-mount in situ hybridization', NOT HeLa-contaminated WISH cell line (ICLAC-00172). |
| `C158_B2_NWPU_Ring3` | PMC13243650 | Nature Communications (2026) | `AFFINE_1D_SYNTHESIS` | CLEAN — Column A (EV concentration: 1e10–5e12) serial-dilution axis; Subtype 1/2/3 recovery rates in B:J are completely distinct. |
| `C158_B2_NWPU_Ring3` | PMC12913717 | Nature Communications (2026) | `EXACT_CLONE_BLOCK` | CLEAN — Identical Time (ns) X-axis in Fig. 2b (560 nm vs 602 nm). |
| `C158_B2_NWPU_Ring3` | PMC13500718 | Nature Communications (2026) | `AFFINE_1D_SYNTHESIS / ANY_POSITION_MIDPOINT` | CLEAN — Pressure and Cycle X-axes in Fig. 4a / Supp Fig. 8. |
| `C158_B2_NWPU_Ring3` | PMC13493991 | Nature Communications (2026) | `EXACT_CLONE_BLOCK` | CLEAN — Identical Wavelength (nm) X-axis between Fig. 2f and Fig. 4d. |
| `C158_B2_NWPU_Ring3` | PMC11928484 | Nature Communications (2025) | `CONST_OFFSET_SHIFT / AFFINE_1D_SYNTHESIS` | CLEAN — XRD 2θ(deg) X-axis (Fig. 1d) and Theoretical H2 vs O2 2:1 water-splitting stoichiometry (y=0.5x, Fig. 4h). |
| `C158_B2_NWPU_Ring3` | PMC11950193 | Nature Communications (2025) | `TIMEOUT-CLONE (15.7 MB)` | CLEAN — Sensor baseline quantization near 0 (~1e-6 floor noise) and fitted vs raw curve overlay (Fig. 5c). |
| `C158_B3_CSUBasic_Ring3` | PMC11439031 | Communications Biology (2024) | `EXACT_CLONE_BLOCK` | CLEAN — Shared TCGA-STAD cohort MAPK_SIGNALING_PATHWAY X-axis across Fig. 4f (vs IFNG) and Fig. 4g (vs FOXP3). |
| `C158_B3_CSUBasic_Ring3` | PMC11747120 | Communications Biology (2025) | `TIMEOUT-CLONE (Fig9)` | CLEAN — Relative-abundance compositional data (zeros / small-integer k/N microbial/ecological counts). |
