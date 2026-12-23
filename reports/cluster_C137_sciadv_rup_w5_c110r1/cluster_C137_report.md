# Cluster C137 Audit Report — Science Advances + RUP (JCB/JEM) Wave-5 & C110 Ring-1 Escalation

- **Completed (UTC)**: `2026-12-20T11:19:00Z`
- **Compute**: R2 (`max 6 workers`), `OMP_NUM_THREADS=1`
- **Deduplication**: Programmatically asserted **`0` overlap** (DOI / PMCID / PMID) against `live_unique_l1_papers_master.csv` (`1,211` rows).
- **Zero-FP Verification**: Every automated alert across OOXML (`<f>`, `xl/comments*.xml`, `docProps/core.xml`), `excel_forensics.py`, `excel_formula_rng_hunter.py`, `w4_direct`, `audit.science` addons (`fraction_pct_mismatch`, `arm_sum_mismatch`, `effect_outside_ci`, `seeded_stream_affine`, `any_position_midpoint`), `statcheck`, `ICLAC v14`, and live NCBI omics probes was adversarially verified against raw source artifacts.

## Executive Headline

- **Total Open-Excel Papers Audited**: **`143`** papers (**`540`** workbooks) — **`143/143 (100.0%) CLEAN`**
  - Arm 1A (*Sci Adv* China-senior): **`60/60 CLEAN`** (`126` workbooks)
  - Arm 1B (RUP *JCB* + *JEM* China-senior): **`40/40 CLEAN`** (`20` JCB + `20` JEM, `115` workbooks)
  - Arm 1C (Quarantined US/EU Top-6 Control: 10 *eLife* + 10 *EMBO* + 10 *Sci Adv*): **`30/30 CLEAN`** (`264` workbooks)
  - Arm 2 (6 C110-exposed Ring-1 Hubs): **`13/13 CLEAN`** (`35` workbooks) + **`146` OA PMC XMLs (`207` `<table-wrap>` tables)** — **`0` L1 / `0` L2**
- **Confirmed New Findings**: **`0` L1**, **`0` L2** (5 minor `L3` informational notes logged below).
- **Paywalled / Non-PMC Logged (`need_institutional_pdf.csv`)**: `98` Arm-2 career papers.

## Exact Per-Arm & Per-Hub Denominators

| Arm | Group ID | Description | Excel Papers | Workbooks | OA XMLs | NHST Parsed | statcheck DecErr | ICLAC v14 | Omics Accs | Paywalled | L1 | L2 | CLEAN % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm1A | `Arm1A_SciAdv_China` | Science Advances (China-senior, 2022–2026) | 60 | 126 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm1B | `Arm1B_RUP_JCB_China` | RUP J. Cell Biol. (China-senior, 2021–2026) | 20 | 43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm1B | `Arm1B_RUP_JEM_China` | RUP J. Exp. Med. (China-senior, 2021–2026) | 20 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm1C_IntlCtrl | `Arm1C_IntlCtrl_eLife` | US/EU Top-6 Control: eLife (zero China authors) | 10 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm1C_IntlCtrl | `Arm1C_IntlCtrl_EMBO` | US/EU Top-6 Control: EMBO Press (zero China authors) | 10 | 187 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm1C_IntlCtrl | `Arm1C_IntlCtrl_SciAdv` | US/EU Top-6 Control: Science Advances (zero China authors) | 10 | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H1_RongwenXi_NIBS` | Rongwen Xi (袭荣文, NIBS Beijing) | 2 | 2 | 9 | 0 | 0 | 0 | 5 | 8 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H2_LuoyingZhang_HUST` | Luoying Zhang (张珞颖, HUST) | 2 | 3 | 17 | 2 | 0 | 0 | 2 | 4 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H3_ChenZhang_CCMU_PKU` | Chen Zhang (张晨, CCMU/PKU) | 6 | 17 | 77 | 69 | 0 | 0 | 10 | 35 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H4_QintongLi_SCU` | Qintong Li (李沁桐, SCU West China 2nd Hosp) | 1 | 8 | 16 | 0 | 0 | 0 | 5 | 7 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H5_XiaoLiang_RenjiSJTU` | Xiao Liang (梁晓, Renji Hosp SJTU) | 2 | 5 | 11 | 0 | 0 | 0 | 0 | 22 | 0 | 0 | 100.0% |
| Arm2_Ring1 | `C137_H6_JunyuShi_NinthSJTU` | Junyu Shi (史俊宇, Ninth People's Hosp SJTU) | 0 | 0 | 16 | 0 | 0 | 0 | 5 | 22 | 0 | 0 | N/A% |

## `audit.science` Addon Detectors (`03b_c137_audit_science_addons.py`)

| Detector | Scope | Raw Alerts | Verified L1/L2 | Resolution |
|---|---|---:|---:|---|
| `fraction_pct_mismatch` | 143 Excel papers / 207 XML tables | 0 Excel / 27 XML | 0 | All XML alerts are JATS colspan shifts or explicit subgroup denominators (`n=19/49`, `n=102`) |
| `arm_sum_mismatch` | 143 Excel papers / 207 XML tables | 0 Excel / 1 XML | 0 | `PMC9823013` XML colspan shift (`1829 = 351 + 462 + 1016`) |
| `effect_outside_ci` / `reversed_ci` | 143 Excel papers / 207 XML tables | 0 | 0 | Clean |
| `seeded_stream_affine` | 143 Excel papers (`<f>==None`) | 2 papers | 0 | `PMC13600246` (`GFE = -28.5*NOSC + 60.3`) & `PMC13715695` linear age-depth model |
| `any_position_midpoint` | 143 Excel papers (`<f>==None`) | 4 papers | 0 | All labeled mean summary columns (`baseMean`, `KO`, `WT`, `ExpMean`, `avg_log2`) |

## Key Adversarial Zero-FP Rejections

| Detector | Papers Verified | Why Rejected as Benign |
|---|---|---|
| `formula_perturb_direct` | `PMC13544226`, `PMC13801711`, `PMC9381809` | Genuine live qRT-PCR ΔΔCt formulas (=E5-13.605, =L5-13), geochemistry stoichiometry (FeO = 0.8998 * Fe2O3T), and Western blot control-mean normalization (=C12/1.9748). |
| `seeded_stream_affine` | `PMC13600246`, `PMC13715695` | Thermodynamic linear identity (GFE = -28.5*NOSC + 60.3) and stratigraphic age-depth model (age = -0.0079661*height + 251.941). |
| `any_position_midpoint` | `PMC12755866`, `PMC9884582`, `PMC13693651`, `PMC13693653` | Explicitly labeled mean summary columns (baseMean, KO, WT, ExpMean, avg_log2). |
| `fraction_pct_mismatch / arm_sum_mismatch (XML)` | `PMC7461925`, `PMC9063954`, `PMC9823013`, `PMC11949621`, `PMC12925073` | JATS XML colspan shifts or explicitly labeled subgroup denominators (e.g., RHC n=19/49, cultured patients n=102, 1829=351+462+1016). |
| `keyboard_seq_hits (calibrated p<1e-10)` | `PMC13544238` | Exact rational fractions k/648 (648 = 8*81) whose repeating decimal is 0.0015432098765... |
| `mod3_digit_hits` | `PMC13588193`, `PMC13186567`, `PMC13261057` | Experimental group counts divisible by 6 (N=114, 162, 204, 198) and GO/count tables. |
| `excel_hardcoded_override` | `PMC13496201`, `PMC8127007`, `PMC13186567` | Stacked sub-tables (lizard cooling times), division-by-zero safe value 1.0, and header read-depth counts above formula rows. |
| `excel_tier2_offset_duplicate` | `PMC12893710`, `PMC12005116` | Exact statistical identity BIC - AIC = k*(ln(n)-2) = +162.134 and sorted -log10(p) column. |
| `w3_frh / w2_ef exact & linear` | `PMC9647903`, `PMC13488892`, `PMC13418735`, `PMC13781094` | Genomic start/end coordinates, climate/meta-analysis tables, and IMPC statistical threshold column (d_08 = 0.8*WT_sd). |
| `w1_comments` | `PMC13496201`, `PMC13831881` | Benign Metascape GO clustering note and WorldClim 2.1 °C/mm unit tooltip. |

## Minor `L3` Informational Notes (Non-Violations)

| PMCID | Group | Type | Detail |
|---|---|---|---|
| `PMC8076685` | `C137_H6_JunyuShi_NinthSJTU` | `data_availability_typo` | Data Availability Statement cites PRJNA70700 (5 digits, 404); Methods text right above cites correct PRJNA707007. |
| `PMC9856750` | `Arm1B_RUP_JEM_China` | `ooxml_timestamp_inversion` | JEM_20220440_TableS2.xlsx & TableS5.xlsx show modified time 3–4h earlier than created time (timezone/export artifact; zero numerical anomalies). |
| `PMC12005116` | `Arm1B_RUP_JCB_China` | `excel_gene_date_conversion` | jcb_202407198_tables4.xlsx R88 displays '4-Mar' (classic Excel auto-conversion of gene MARCH4); data values intact. |
| `PMC12092253` | `C137_H3_ChenZhang_CCMU_PKU` | `statcheck_rounding` | F(1,24)=1.969, reported p=0.170 vs recomputed p=0.17336 (diff=0.00336; no decision error). |
| `PMC13773890` | `C137_H3_ChenZhang_CCMU_PKU` | `statcheck_rounding` | F(1,29)=8.266, reported p=0.008 vs recomputed p=0.007492 (diff=0.000508; no decision error). |
