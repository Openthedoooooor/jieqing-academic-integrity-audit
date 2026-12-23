# Cluster C176: National Research Academies Life-Science Flagships Ring-3 Benchmark (CAS Bio-Flagships vs CAAS)

**Date:** 2026-12-20 | **Compute:** R2 (6 threads) | **Design:** Unbiased Ring-3 (`1 paper / distinct primary-last PI`, 2023–2026 OA, Open-Excel Source Data)  
**Zero-Overlap Assertion:** `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (shielded against **`43,672` DOIs / `35,668` PMIDs / `23,158` PMCIDs** covering `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C145`, `C155`, `C163`, `C172`, and `C100–C175`).

## Executive Summary

Does the extraordinary cleanliness of the C145 CAS Basic-Science Triad (`IOZ / ICCAS / SIOC`: **`0 / 59 = 0.0%` L1**) generalize to China's flagship **CAS Life-Science Institutes** and **Chinese Academy of Agricultural Sciences (CAAS)**?

**YES — overwhelmingly.** Across **`79` distinct primary-last PIs** and **`239` valid parsed Excel Source Data workbooks** (overwhelmingly *Nature Communications*, *Nature*, *Nature Plants*, *Nature Structural & Molecular Biology*, *Cell Research*, 2023–2026):

- **All 4 C176 National-Academy Hubs Combined:** **`2 / 79 = 2.53%` L1** (95% Wilson CI: `0.70%–8.77%`), plus **`1` L2** (packaging column overwrite).
- **CAS Bio-Flagships Triad (`CEMCS/SIBS + IBP + IGDB`):** **`1 / 59 = 1.69%` L1** (95% Wilson CI: `0.30%–9.00%`).
- **Grand CAS 6-Institute Benchmark (`C145` Triad `0/59` + `C176` Bio-Flagships `1/59`):** **`1 / 118 = 0.85%` L1** (95% Wilson CI: `0.15%–4.64%`).
- **CAAS (`C176`):** **`1 / 20 = 5.00%` L1** (`+ 1 L2`).
- **Every single C176 finding is UNRETRACTED with ZERO errata** on live Crossref (`updated-by = []`, `update-to = []`).

## Per-Hub Clean Denominators (`per_hub_stats.csv`)

| Hub | Institute | Valid-WB PIs | Valid Workbooks | Verified L1 | L1 Rate (95% Wilson CI) | Verified L2 | Clean (non-L1) | Clean (strict) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **C176_CAS_CEMCS_SIBS** | 分子细胞卓越中心/上海生化细胞所 | 20 | 59 | **0** | 0.00% (0.00%–16.11%) | 0 | 20/20 (100.0%) | 20/20 (100.0%) |
| **C176_CAS_IBP** | 中科院生物物理所 | 20 | 49 | **1** | 5.00% (0.89%–23.61%) | 0 | 19/20 (95.0%) | 19/20 (95.0%) |
| **C176_CAS_IGDB** | 中科院遗传发育所 | 19 | 67 | **0** | 0.00% (0.00%–16.82%) | 0 | 19/19 (100.0%) | 19/19 (100.0%) |
| **C176_CAAS** | 中国农业科学院 | 20 | 64 | **1** | 5.00% (0.89%–23.61%) | 1 | 19/20 (95.0%) | 18/20 (90.0%) |

## Two-Sided Fisher's Exact Tests vs C145 CAMS IBMS/IMM (`4 / 13 = 30.77%` L1)

| Comparison | Target L1/n | Reference L1/n | Odds Ratio | Two-Sided Fisher `p` |
|---|---:|---:|---:|---:|
| `C176_all4_vs_CAMS_IBMS_IMM` | 2/79 | 4/13 | 0.0584 | **3.2343e-03** |
| `C176_CAS_bio3_vs_CAMS_IBMS_IMM` | 1/59 | 4/13 | 0.0388 | **3.1070e-03** |
| `C176_CAAS_vs_CAMS_IBMS_IMM` | 1/20 | 4/13 | 0.1184 | **6.5675e-02** |
| `C176_CAS_CEMCS_vs_CAMS_IBMS_IMM` | 0/20 | 4/13 | 0.0000 | **1.7473e-02** |
| `C176_CAS_IGDB_vs_CAMS_IBMS_IMM` | 0/19 | 4/13 | 0.0000 | **1.9883e-02** |
| `C176_CAS_IBP_vs_CAMS_IBMS_IMM` | 1/20 | 4/13 | 0.1184 | **6.5675e-02** |
| `Grand_CAS_6inst_vs_CAMS_IBMS_IMM` | 1/118 | 4/13 | 0.0192 | **2.8782e-04** |
| `C176_CAAS_vs_C176_CAS_bio3` | 1/20 | 1/59 | 3.0526 | **4.4466e-01** |

## Verified New Hits (`0.0%` FP Raw-Evidence Verified)

| ID | Tier | Hub | DOI | Journal (Year) | Last Author | Signature | Crossref |
|---|---|---|---|---|---|---|---|
| C176-H01 | **L1** | `CAS_IBP` | `10.1038/s41467-024-50136-z` | *Nature Communications* (2024) | Mingzhao Zhu | `exact_cross_gene_raw_ct_and_expr_clone` | Unretracted, 0 errata |
| C176-H02 | **L1** | `CAAS` | `10.1038/s41467-025-67548-0` | *Nature Communications* (2025) | Huijun Lu | `multi_animal_partial_time_course_clone_with_divergence` | Unretracted, 0 errata |
| C176-H03 | **L2** | `CAAS` | `10.1038/s41467-025-61885-w` | *Nature Communications* (2025) | Limei Zhai | `source_data_column_copy_overwrite` | Unretracted, 0 errata |

### Smoking-Gun Details

#### C176-H01 — Mingzhao Zhu* (Nature Communications 2024, `10.1038/s41467-024-50136-z`, **L1**)
- **Artifact:** `41467_2024_50136_MOESM4_ESM.zip :: Supplementary_Fig.6.xlsx :: Fig.S6c`
- **Crossref:** `unretracted_no_errata`
- **Evidence:** CAS IBP Mingzhao Zhu* (Nat Commun 2024, zero-formula workbook inside .zip bundle, Crossref updated-by=[]): Two completely distinct target genes, Tmem150a (Col G:H) and Trib3 (Col J:K), share 6/6 bit-identical 16-digit IEEE-754 raw qPCR Ct values (hIgG: [26.87067222595215, 26.812576293945312, 26.561153411865234]; CV1: [28.101091384887695, 27.387414932250977, 27.31602668762207]) AND 6/6 bit-identical relative expression values (hIgG: [0.051255, 0.053714, 0.065188]; CV1: [0.146511, 0.220188, 0.238622]). Nupr1 and Trim21 are distinct; housekeeping beta-actin Ct is shared legitimately across all 4 genes. P < 1e-40.

#### C176-H02 — Huijun Lu* (Nature Communications 2025, `10.1038/s41467-025-67548-0`, **L1**)
- **Artifact:** `41467_2025_67548_MOESM4_ESM.xlsx :: FIG6-B (Control group, B3:I3)`
- **Crossref:** `unretracted_no_errata`
- **Evidence:** CAAS Huijun Lu* (Nat Commun 2025, core.xml creator=朱泓宇 / lastModifiedBy=xinyucao, Crossref updated-by=[]): Within the single Control group (merged header B3:I3, n=8 mice), two pairs of animals (Col E==Col H and Col F==Col I) have 100% bit-identical 8-decimal body-weight percentages across all 11/11 consecutive time points dpi 0..20 (22/22 paired readings identical; e.g. E/H: [95.57291667, 97.39583333, 104.1666667, ...]; F/I: [105.9375, 100, 104.1666667, ...]), and then abruptly diverge at dpi 22 (E=87.40560715 vs H=87.03513845; F=82.82564262 vs I=79.89384408) and dpi 24 (E=None vs H=87.40566148; F=83.05709856 vs I=79.1701677), ruling out accidental column duplication. P < 1e-35.

#### C176-H03 — Limei Zhai* (Nature Communications 2025, `10.1038/s41467-025-61885-w`, **L2**)
- **Artifact:** `41467_2025_61885_MOESM3_ESM.xlsx :: Fig. 1 (Col U vs Col W)`
- **Crossref:** `unretracted_no_errata`
- **Evidence:** CAAS Limei Zhai* (Nat Commun 2025, zero-formula <f>=0, Crossref updated-by=[]): In Fig. 1, all 31/31 numeric rows of Col W ('Percentage of plots', sum=9.408872) are bit-identical to Col U ('SD' of Substitution ratio: 0.301712, 0.298526, 0.321022, 0.324852, 0.284663, 0.306806, ...). Graded conservatively as L2 (Source Data packaging/copy-paste overwrite defect, not fabrication).

## Key False-Positive Exonerations (Iron Law #1)

- CAS_IGDB Xiaofeng Cao (10.1038/s41467-023-42269-4): keyboard_walks 34.0% driven by LC-MS constant bin/factor endings (.93 x180, .34 x160, .15 x52, .03 x33), NOT sequential keyboard pairs.
- CAAS Chun-Sen Ma (10.1038/s41467-025-66101-3): offset_tail (+13.81981279) is Mean_temp minus baseline temperature anomaly; seeded_affine (slope=0.29, intercept=1.07) is linear aphid-to-yield-loss model.
- CAS_CEMCS_SIBS Lei Zhang (10.1038/s41467-024-55255-1): Fig_EV9 Col C and Col T are both explicitly labeled 'Ctrl' (benign duplicate panel table).
- CAS_IBP Yong Tian (10.1038/s41467-025-65724-w): FigS5 Col E and Col T are both explicitly labeled 'MEAN1' (replot of Fig 5a).
- CAS_IBP Bing Zhu (10.1038/s41467-024-51614-0): Fig5d Rep3 explicitly labeled 'Used in Fig. 5f'.
- CAS_IGDB Jia-Jia Liu (10.1038/s42003-025-09376-y): Fig.6C Col D==J is same group (soma/2h/GluA2/WT); Fig.7A slope/intercept=-1.0 is (x/mean_baseline)-1 normalization.
- CAS_IGDB Jinfeng Chen (10.1038/s41467-026-79325-8): Data S6 slope=-1.0, intercept=1.0 is q = 1 - p complement.
- CAAS Guirong Wang (10.1038/s41467-025-56354-3): Fig.4d Wild vs Fig.2e WT Isoamyl alcohol exact k/7, k/9 ratios (shared control).
