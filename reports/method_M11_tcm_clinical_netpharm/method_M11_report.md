# Method Wave M11 Report: TCM Clinical Trials & Network Pharmacology + Wet-Lab Forensics (2020–2026)

> **Zero-FP Verified Cohort Audit | 100% Exact Clean Denominators | Zero Overlap with Master, M1, M2, M6, M9 & audit.science**

## 1. Executive Summary

- **Total Fresh Chinese PMC OA JATS XML Papers Audited**: **`1,200`** (2020–2026, fetched via batched NCBI E-utilities with zero overlap against `7,923` excluded PMIDs, `7,751` PMCIDs, `8,091` DOIs).
- **Arm A (`TCM_Clinical_Trials`, `N = 600`, 100% with `<table-wrap>`)**: **`7/600` (`1.17%`) `L1`** (`4` closed-form + `3` within-paper table cloning), **`12/600` (`2.00%`) `L2`**, **`19/600` (`3.17%`) total verified**, **`581/600` (`96.83%`) CLEAN**.
- **Arm B (`TCM_NetPharm_WetLab`, `N = 600`, `374` with `<table-wrap>`)**: **`0/600` (`0.00%`) `L1`**, **`19/600` (`3.17%`) `L2`** undisclosed **ICLAC v14 Table-1** HeLa-contaminated cell lines (`23` line instances, including **`PMC12914111`** falsely claiming `LO2` from `ATCC`), **`581/600` (`96.83%`) CLEAN**.
- **Combined M11 (`N = 1,200`)**: **`7/1,200` (`0.58%`) `L1`**, **`31/1,200` (`2.58%`) `L2`**, **`38/1,200` (`3.17%`) total**, **`1162/1,200` (`96.83%`) CLEAN**.
- **Live PubMed Status Gate**: `74/74` candidate PMIDs verified live (`0` retracted, **`1` erratum-linked segregated**: `PMC9871901` / `PMID 36704329`, `doi:10.3389/fnmol.2023.1174810`).
- **Cross-Paper Row Collision Zero-FP Result**: `16/16` raw multi-decimal cross-paper collisions were **100% benign shared TCMSP phytochemical database descriptors** (`MOL000354 Isorhamnetin`, `MOL000422 Kaempferol`, etc.) — **`0` fabricated cross-paper clones**.

## 2. Anti-Confirmation-Bias Benchmark: M11 TCM vs M1 & M9

| Cohort | N Scanned | Closed-Form `L1` | Closed-Form `L1+L2` | Cloning `L1` | ICLAC v14 `L2` | Total Clean | Fisher p (vs Arm A CF `L1`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **M11 Arm A (TCM Clinical)** | 600 | 4 (0.67%) | 16 (2.67%) | 3 (0.50%) | 0 (0.00%) | 581/600 (96.83%) | — |
| **M11 Arm B (TCM NetPharm)** | 600 | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | 19 (3.17%) | 581/600 (96.83%) | — |
| **M1 China Top-12 Clinical** | 900 | 12 (1.33%) | 37 (4.11%) | — | — | 863/900 (95.89%) | `p = 0.306212` |
| **M1 US/EU Top-12 Control** | 456 | 0 (0.00%) | 11 (2.41%) | — | — | 445/456 (97.59%) | `p = 0.138279` |
| **M9 Provincial Hospitals** | 1,200 | 21 (1.75%) | 64 (5.33%) | — | — | 1,136/1,200 (94.67%) | `p = 0.085529` |

**Key Insight**: TCM clinical trials do **NOT** exhibit elevated closed-form table error rates relative to Chinese Top-12 Western-medicine hospitals (`0.67%` vs `1.33%`, `p = 0.306212`) or provincial/municipal hospitals (`1.75%`, `p = 0.085529`). Instead, M11 uncovers **modality-specific risk profiles**: Arm A carries **within-paper cloning `L1` defects** (`3/600 = 0.50%`), while Arm B's primary risk is **reagent cross-contamination (`ICLAC v14 Table-1`, `19/600 = 3.17%`)**, not mathematical errors.

## 3. All 7 Verified `L1` Findings (Arm A: `TCM_Clinical_Trials`)

| PMCID | PMID | Year | Journal | Institution | Rule | Verified Summary |
|---|---|---:|---|---|---|---|
| `PMC8414891` | `34483881` | 2021 | Frontiers in Aging Neuroscience | Guangzhou_Univ_CM_GZUCM | `effect_outside_ci` | Table 3 contains 2 adjusted HRs strictly outside their own 95% CIs (Age >=80: HR=0.18 [0.23-0.36], p=0.000; Cerebral hemisphere: HR=1.10 [0.12-1.01], p=0.905) alongside structural column/unit corruption (Yes Total Person-Years=1,512 vs component sum 151,281; Mental disorder Yes Crude HR=0.14 [0.14-0.42]). |
| `PMC11060228` | `38694293` | 2024 | Annals of Medicine and Surgery | Beijing_Univ_CM_BUCM | `effect_outside_ci` | Main text reports VSG VAS MD=2.9 (95% CI: -1.89 to 1.17; P=0.11) — point estimate strictly outside its own 95% CI by 1.73 units — immediately followed by APG MD=0.36 (95% CI: -0.64 to 1.36; P=0.04, significant despite CI crossing 0). |
| `PMC11288905` | `39086957` | 2024 | Frontiers in Medicine | Comprehensive_Med_Univ_Other | `statcheck_p` | Main text claims 'no significant difference' despite two severe decision-flipping statcheck contradictions: expiratory CO Z=7.015, p=0.071 (exact two-tailed p=2.30e-12) and FTND score Z=3.558, p=0.313 (exact two-tailed p=0.00037). |
| `PMC8971676` | `35370712` | 2022 | Frontiers in Pharmacology | CACMS_China_Acad_CM | `fraction_pct_mismatch` | Table 1 medical history rows contradict header sample sizes BYHW (n=40) and Control (n=40) across all 6 cells: BYHW divides by 29 (13 [44.80%], 8 [27.60%], 5 [17.20%]) while Control divides by 41 (> header n=40! 20 [48.80%], 9 [22.00%], 7 [17.10%]). |
| `PMC12767416` | `41496773` | 2025 | Pain Research & Management | Shanghai_Univ_TCM_SHUTCM | `within_paper_row_clone` | Table 1 (Multicenter RCT ITT baseline) reports identical Mean (SD) across BOTH arms for two distinct range-of-motion metrics — Left lateral flexion: 26.61 (6.35) vs 25.92 (6.87), p=0.148; Right lateral flexion: 26.61 (6.35) vs 25.92 (6.87), p=0.502 — impossible to yield distinct p-values from identical distributions. |
| `PMC11231956` | `38984037` | 2024 | Frontiers in Neurology | Comprehensive_Med_Univ_Other | `within_paper_row_clone` | Table 5 verbatim clones all 5 multi-decimal p-values (T0-T4: 0.870, 0.006, 0.001, 0.002, 0.656) between two completely different hormones — adrenaline (E, pmol/L) and cortisol (Cor, ng/ml) — with completely distinct group means and SDs. |
| `PMC8161732` | `34126419` | 2021 | Phytomedicine | Shanghai_Univ_TCM_SHUTCM | `within_paper_row_clone` | Table 2 (COVID-19 RCT adverse events) contains two distinct multi-column verbatim duplicate rows: Nausea == Vomiting (5 [4.5], 4 [7.4], 1 [1.8], OR=4.48 [0.49-41.42], p=0.198) and Increased WBC count == Respiratory failure/ARDS (66 [59.5], 43 [79.6], 23 [40.4], OR=5.78 [2.48-13.49], p<0.001#). |

## 4. Top Institution Denominators (100% Exact Clean Counts)

| Institution / Hub | N Scanned | `L1` | `L2` | Total Verified | CLEAN | Clean % |
|---|---:|---:|---:|---:|---:|---:|
| `Comprehensive_Med_Univ_Other` | 311 | 2 | 9 | 11 | 300/311 | 96.46% |
| `Beijing_Univ_CM_BUCM` | 139 | 1 | 3 | 4 | 135/139 | 97.12% |
| `Shanghai_Univ_TCM_SHUTCM` | 121 | 2 | 5 | 7 | 114/121 | 94.21% |
| `Guangzhou_Univ_CM_GZUCM` | 111 | 1 | 3 | 4 | 107/111 | 96.40% |
| `Chengdu_Univ_TCM_CDUTCM` | 85 | 0 | 1 | 1 | 84/85 | 98.82% |
| `Other_CN_Institution` | 76 | 0 | 2 | 2 | 74/76 | 97.37% |
| `Zhejiang_CM_Univ_ZCMU` | 62 | 0 | 1 | 1 | 61/62 | 98.39% |
| `Nanjing_Univ_CM_NJUCM` | 56 | 0 | 1 | 1 | 55/56 | 98.21% |
| `CACMS_China_Acad_CM` | 34 | 1 | 1 | 2 | 32/34 | 94.12% |
| `Shandong_Univ_TCM` | 30 | 0 | 2 | 2 | 28/30 | 93.33% |
| `Tianjin_Univ_TCM_TUTCM` | 29 | 0 | 0 | 0 | 29/29 | 100.00% |
| `Hunan_Univ_CM` | 27 | 0 | 0 | 0 | 27/27 | 100.00% |
| `Changchun_Univ_CM` | 25 | 0 | 0 | 0 | 25/25 | 100.00% |
| `Hubei_Univ_CM` | 17 | 0 | 0 | 0 | 17/17 | 100.00% |
| `Anhui_Univ_CM` | 14 | 0 | 0 | 0 | 14/14 | 100.00% |
| `Heilongjiang_Univ_CM` | 13 | 0 | 0 | 0 | 13/13 | 100.00% |
| `Henan_Univ_CM` | 13 | 0 | 1 | 1 | 12/13 | 92.31% |
| `Shaanxi_Univ_CM` | 11 | 0 | 0 | 0 | 11/11 | 100.00% |
| `Southern_Med_Univ` | 10 | 0 | 1 | 1 | 9/10 | 90.00% |
| `Fujian_Univ_TCM` | 8 | 0 | 0 | 0 | 8/8 | 100.00% |
| `Jiangxi_Univ_CM` | 4 | 0 | 0 | 0 | 4/4 | 100.00% |
| `Liaoning_Univ_TCM` | 4 | 0 | 1 | 1 | 3/4 | 75.00% |

## 5. Verified Undisclosed ICLAC v14 Table-1 Cell Lines (Arm B, Harmonized as `L2`)

| PMCID | PMID | Year | Journal | Institution | Aggravating | Details |
|---|---|---:|---|---|---|---|
| `PMC10289198` | `37361599` | 2023 | Frontiers in Oncology | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) SGC-7901 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC11434836` | `39338323` | 2024 | Pharmaceuticals | Chengdu_Univ_TCM_CDUTCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) QSG-7701 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC11514502` | `39473858` | 2024 | World Journal of Clinical Oncology | Shandong_Univ_TCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) MGC-803 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC11577362` | `39678804` | 2024 | World Journal of Gastrointestinal Oncology | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) BGC-823, MGC-803, SGC-7901 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC11970285` | `40190808` | 2025 | Drug Design, Development and Therapy | Liaoning_Univ_TCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) MGC-803, SGC-7901 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC12310586` | `40746726` | 2025 | Frontiers in Pharmacology | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) HONE-1 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC12832263` | `41601832` | 2026 | Frontiers in Medicine | Shanghai_Univ_TCM_SHUTCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) HEp-2 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC12914111` | `41716635` | 2026 | Genes & Diseases | Comprehensive_Med_Univ_Other | `false_ATCC_claim` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. [AGGRAVATING: false_ATCC_claim] |
| `PMC7154565` | `32246704` | 2020 | Medical Science Monitor : International Medical Journal of Experimental and Clinical Research | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) QBC-939 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC7193275` | `32382534` | 2020 | BioMed Research International | Shanghai_Univ_TCM_SHUTCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) MGC-803 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC7700081` | `33262572` | 2020 | Drug Design, Development and Therapy | Other_CN_Institution | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) BGC-823, MGC-803 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC7753939` | `33415161` | 2020 | BioMed Research International | Shanghai_Univ_TCM_SHUTCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC7830678` | `33505310` | 2021 | Frontiers in Pharmacology | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) SGC-7901 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC8193673` | `34122092` | 2021 | Frontiers in Pharmacology | Guangzhou_Univ_CM_GZUCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC8281251` | `34276360` | 2021 | Frontiers in Pharmacology | Nanjing_Univ_CM_NJUCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC8493075` | `34630116` | 2021 | Frontiers in Pharmacology | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC8635660` | `34808067` | 2021 | Pharmaceutical Biology | Shanghai_Univ_TCM_SHUTCM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) L-02 / LO2 / HL-7702 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC9372199` | `35966306` | 2022 | Translational Cancer Research | Henan_Univ_CM | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) SMMC-7721 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
| `PMC9671734` | `36404910` | 2022 | Computational and Mathematical Methods in Medicine | Comprehensive_Med_Univ_Other | `none` | Active undisclosed wet-lab use of ICLAC v14 Table-1 misidentified cell line(s) SGC-7901 (HeLa-contaminated) in TCM network pharmacology experimental validation. |
