# Cluster C160 Audit Report — Serial Hub Cross-Modal Check & 4 Unaudited Engineering-to-Biomedicine Universities Ring-3 (BIT / BUAA / USTB / HFUT)

- **Generated (UTC)**: `2026-12-20T13:13:20Z`
- **Compute Server**: R2 (`max 6 threads`, `~/audit_C160/`)
- **Deduplication**: `60,548` PMIDs / `13,414` PMCIDs / `55,580` DOIs loaded (`pmid_overlap == 0`, `pmcid_overlap == 0`, `doi_overlap == 0`)
- **False-Positive Gate**: 100% raw OOXML (`<f>`, `docProps/core.xml`, headers, captions) + live Crossref retraction/errata check (`0.0% FP`)

## Executive Summary

- **Total Scope**: **199** non-excluded OA papers (**122** Arm 1 serial hubs + **77** Arm 2 distinct primary-last PIs across BIT, BUAA, USTB, HFUT), yielding **75** papers with valid downloaded Source Data (**239** unpacked OOXML/XLS workbooks) and **199** full-text JATS XMLs.
- **New Verified Hits (All Unretracted)**:
  - **`1` L1 Source Data Excel** (`A2_BIT_R3`): **`PMC13500700`** (*Nature Communications* 2026, `Shoujun Zheng`, Beijing Institute of Technology) — zero-formula `1,920`-point SHG spectrum constant-scalar cloning (`r = 1.0000000000`), including bipolar random noise floor (`n = 182`, `I/H = 0.47480 ± 0.00012`, `r = 0.9999999999`).
  - **`1` L2 Source Data Excel (Conservative Borderline)** (`A2_HFUT_R3`): **`PMC13153273`** (*Nature Communications* 2026, `Lei Zheng`, Hefei University of Technology) — `4/131` exact (`d < 1e-7`) + `5` near-exact (`d <= 1e-5`) 5-dp symmetric midpoints in `Fig.S19` (`<f> = 0`, est. exact `p ~ 1.2e-6`), held strictly at `L2` pending raw instrument export.
  - **`7` L2 ICLAC v14 Table-1 Misidentified Cell Lines** (`A1_YingweiXue_HMUCH`, Harbin Medical University Cancer Hospital): **7 distinct non-W6 gastric cancer papers** using HeLa-contaminated **`SGC-7901` / `BGC-823` / `MGC-803`** lines (incl. **`PMC7881658`** with an explicit ATCC/STR authentication statement!).
  - **`0` verified closed-form clinical/ML XML errors** and **`0` oligo structural defects** after raw-XML FP rejection.

## Per-Hub Clean Denominators

| Hub ID | Arm | Cohort / Institution | OA XMLs | Excel Papers | Workbooks | L1 Excel | L2 Excel | L2 ICLAC v14 | Excel L1 Rate | Excel Clean Rate |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `A1_BoHuang_CAMS` | Arm1_SerialHub | Bo Huang (CAMS IBMS / PUMC, non-C131) | 33 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |
| `A1_HuoYan_JSU` | Arm1_SerialHub | Pengwei Huo / Yan Yan (JSU, non-C128/C142) | 3 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |
| `A1_YuzhouZhao_ZZU` | Arm1_SerialHub | Yuzhou Zhao (ZZU Cancer Hosp, non-W6) | 3 | 1 | 1 | 0 | 0 | 0 | 0.0% | 100.0% |
| `A1_YingweiXue_HMUCH` | Arm1_SerialHub | Yingwei Xue (HMU Cancer Hosp, non-W6) | 75 | 1 | 1 | 0 | 0 | 7 | 0.0% | 100.0% |
| `A1_BoYu_Shengjing` | Arm1_SerialHub | Bo Yu (Shengjing Hosp, non-W6) | 8 | 0 | 0 | 0 | 0 | 0 | N/A | N/A |
| `A2_BIT_R3` | Arm2_Ring3 | Beijing Institute of Technology (BIT, 2022-2026) | 20 | 19 | 102 | 1 | 0 | 0 | 5.3% | 94.7% |
| `A2_BUAA_R3` | Arm2_Ring3 | Beihang University (BUAA, 2022-2026) | 20 | 19 | 63 | 0 | 0 | 0 | 0.0% | 100.0% |
| `A2_USTB_R3` | Arm2_Ring3 | Univ. of Sci. & Tech. Beijing (USTB, 2022-2026) | 19 | 18 | 33 | 0 | 0 | 0 | 0.0% | 100.0% |
| `A2_HFUT_R3` | Arm2_Ring3 | Hefei Univ. of Technology (HFUT, 2022-2026) | 18 | 17 | 39 | 0 | 1 | 0 | 0.0% | 94.1% |

**Arm 2 Ring-3 Aggregate (4 Engineering-to-Biomedicine Universities, `1` paper / distinct primary-last PI)**:
- **Excel L1 Prevalence**: **`1 / 73 = 1.4%`** (`72 / 73 = 98.6%` L1-clean)
- **Excel L1+L2 Prevalence**: **`2 / 73 = 2.7%`** (`71 / 73 = 97.3%` fully clean)

## Verified New Hits (All Unretracted)

| Tier | Modality | Hub | PMCID / PMID / DOI | Year / Journal | PI / Role | Live Status | Evidence Summary |
|---|---|---|---|---|---|---|---|
| **`L1`** | `excel_source_data` | `A2_BIT_R3` | `PMC13500700` / `42481519` / `10.1038/s41467-026-75893-x` | 2026 *Nature Communications* | Shoujun Zheng (primary_last) | Unretracted (Crossref updated_by=0) | Zero-formula constant-scalar cloning across 1,920-point experimental SHG spectra in Figure_1.xlsx (sheet 'Fig.1f&g-SHG spectra', <f>=0, core.xml='M.T / WPS_1781604276'): Col I (725K) vs Col H (675K) satisfy r=1.0000000000 across all n=1,920 wavelengths (vs authentic adjacent pairs F vs G r=0.999472, G vs H r=0.997535, F vs H r=0.996935). Decisive bipolar noise-floor proof: on R4..R199 (n=182 non-zero baseline noise readings oscillating around zero), I/H = 0.47479684 (std=1.16e-4, r=0.9999999999), scaling even random positive/negative detector noise identically (+0.02801->+0.0133, -0.014->-0.00665, -0.05601->-0.02659, +0.05601->+0.02659). |
| **`L2`** | `excel_source_data` | `A2_HFUT_R3` | `PMC13153273` / `41851151` / `10.1038/s41467-026-70871-9` | 2026 *Nature Communications* | Lei Zheng (primary_last) | Unretracted (Crossref updated_by=0) | Conservative L2 (borderline symmetric midpoints, NOT elevated to L1 pending raw instrument export): in 41467_2026_70871_MOESM4_ESM.xlsx (sheet 'Fig.S19', <f>=0, core.xml='Administrator / 高胜杰'), 4/131 independent n=3 5-dp replicate triplets are exact arithmetic midpoints (d<1e-7): R7 U-W [0.16716, 0.16536, 0.16626], R13 U-W [0.99992, 0.98944, 1.0104], R14 E-G [0.9143, 0.89969, 0.92891], R28 J-L [1.0001, 0.99357, 0.98704] (plus 5 near-exact d<=1e-5 and R4 R-T [-0.00324, 0.00324, 0.00324]; est. exact p~1.2e-6). |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC7881658` / `33579380` / `10.1186/s13578-021-00548-x` | 2021 *Cell & Bioscience* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified gastric cancer cell lines SGC-7901 (x8 body mentions) and BGC-823 (x8 body mentions) — both HeLa-contaminated — used in cisplatin-resistant GC experiments, paired with an ATCC/STR authentication statement in body text. Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC8024739` / `33247987` / `10.1002/1878-0261.12863` | 2021 *Molecular Oncology* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified cell lines BGC-823 (x32), SGC-7901 (x25), and MGC-803 (x2) (all HeLa-contaminated) used as primary GC cell models. Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC8586678` / `34418240` / `10.1111/cas.15104` | 2021 *Cancer Science* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=1 correction) | ICLAC v14 Table-1 misidentified cell lines BGC-823 (x33), SGC-7901 (x26), and MGC-803 (x4) (all HeLa-contaminated). Note: Crossref records 1 prior correction (unrelated to cell-line ID). Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC7071687` / `32190005` / `10.1186/s12935-020-1122-5` | 2020 *Cancer Cell International* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified cell lines BGC-823 (x3) and MGC-803 (x3) (HeLa-contaminated) used in primary GC assays. Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC9178847` / `35681154` / `10.1186/s12885-022-09594-1` | 2022 *BMC Cancer* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified cell line BGC-823 (x4) (HeLa-contaminated) used in Borrmann type III GC study. Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC9569201` / `36254221` / `10.1155/2022/1315677` | 2022 *Journal of Oncology* | Yingwei Xue (primary_last) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified cell line BGC-823 (x7) (HeLa-contaminated) used as primary GC cell model. Harmonized strictly as L2. |
| **`L2`** | `iclac_v14_cell_line` | `A1_YingweiXue_HMUCH` | `PMC6521490` / `31186633` / `10.1155/2019/4035460` | 2019 *Journal of Oncology* | Tianyi Fang (coauthor: Yingwei Xue) (coauthor) | Unretracted (Crossref updated_by=0) | ICLAC v14 Table-1 misidentified cell lines SGC-7901 (x2) and BGC-823 (x2) (HeLa-contaminated) in GC cell culture panel. Harmonized strictly as L2. |

## Arm 1 Cross-Modal Leakage Assessment

- **`Bo Huang (CAMS IBMS / PUMC)`** (C131 `5/12 = 41.7%` Excel L1): `33` non-C131 OA XMLs scanned -> **`0` additional Source Data Excel** exposed via PMC/Springer OA, **`0` closed-form XML errors**, **`0` ICLAC v14 hits**, **`0` oligo structural defects**. His anomaly signature remains heavily concentrated in mandatory-Excel Source Data.
- **`Pengwei Huo / Yan Yan (JSU)`** (C128+C142 `2/3 = 66.7%` Excel L1): `3` non-C128/C142 OA XMLs scanned -> **`0` additional OA Excel/XML/ICLAC anomalies**.
- **`Yuzhou Zhao (ZZU)` & `Bo Yu (Shengjing)`** (R1 W6 unpatched image hubs): `3` and `8` non-W6 OA XMLs scanned (`1` clean Excel workbook for ZZU) -> **`0` new cross-modal anomalies**.
- **`Yingwei Xue (HMU Cancer Hospital)`** (R1 W6 unpatched image hub): `75` non-W6 OA XMLs scanned (`1` clean Excel workbook) -> **significant cross-modal cell-line hygiene leakage: `7 / 75 = 9.3%` L2 ICLAC v14 Table-1 hits** (`SGC-7901 / BGC-823 / MGC-803` = HeLa, incl. `PMC7881658` with an ATCC/STR authentication statement).

## Rejected False Positives (0% FP Discipline)

- **fractional_tail_null_scored (tail4='9999'/'0001'/'9998'/'0002')**: Binary IEEE-754 floating-point representation noise in Excel XML
- **PMC13389370 (BUAA, Haining Chen, kb_ascending_dec2 52/213)**: x-axis angle/2theta step multiples of 0.72 deg (instrument quantization)
- **PMC13013593 (USTB, Jianzhuang Jiang, constant_offset +45000)**: XRD Rietveld 'Bragg position' plotting tick-mark baseline
- **PMC13518916 (HFUT, Yan Wang, any_position_midpoint 117 hits)**: Smooth monotonic wavenumber sweeps across voltage steps (-0.8 to -1.6 V)
- **PMC12749278 (A1_YingweiXue_HMUCH, KEGG/GSEA ratio)**: Exact mathematical GeneRatio = Count / N column identity
- **PMC9576619 / PMC6378642 / PMC8546636 / PMC9883407 (closed-form XML)**: Unspaced JATS XML table-cell concatenation & cross-sentence regex boundary artifacts
- **PMC10952022 / PMC12518080 / PMC7786002 (auto-ICLAC numeric codes '222'/'1483')**: Substring match inside clinical/HR decimal numbers (e.g., 222.27, 0.1483)
- **PMC11103469 (GES-1 only)**: Not a Table-1 HeLa-contaminated line (excluded to preserve strict Table-1 L2 precision)
