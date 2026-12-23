# Method Wave M18 — Elite Medical-AI / Radiomics Journal Firewall Test (Triple Firewall Trilogy #3)

> **Zero-Overlap Shield**: `doi_overlap = 0`, `pmcid_overlap = 0`, `pmid_overlap = 0`, `cross_arm_overlap = 0` against `15,885` PMIDs / `22,725` PMCIDs / `16,060` DOIs (M1, M2, M6, M8, M9, M11, M12, M13, M17, `live_unique_l1_papers_master.csv`, and `findings_all_dedup.csv`).
> **Live PubMed QA**: `48/48` surviving L1+L2 PMIDs checked live (`0` retracted, `0` EoC, `0` errata). **Strict External-Control Quarantine**: `quarantine_overlap = 0`.

## 1. Executive Headline

- **Total Fresh 2021–2026 PMC OA Papers Screened**: **`5,114`** (`CN: 2,193` | `US/EU: 2,921`)
- **Clean Denominators (WITH parseable ML performance tables)**: **`560`** (`CN: 356` | `US/EU: 204`)
- **M18 Elite Medical-AI (All 9 Venues, 0.0% FP Raw-XML Verified)**:
  - **China (`CN`)**: **`11/356 (3.09%)` L1**, **`27` L2**, **`38/356 (10.67%)` L1+L2** (`318/356 = 89.33%` CLEAN)
  - **US/EU External Control (`USEU`, strictly quarantined)**: **`3/204 (1.47%)` L1**, **`5` L2**, **`8/204 (3.92%)` L1+L2** (`196/204 = 96.08%` CLEAN)
  - **M18 CN vs US/EU Fisher Exact**: `L1`: `OR = 2.136`, **`p = 0.2764`** | `L1+L2`: `OR = 2.928`, **`p = 0.005966`**
- **Firewall Effect vs M2 Mid-Tier Medical-AI (`CN 102/1378 = 7.40%`, `US/EU 14/307 = 4.56%`)**:
  - **CN (All 9 Elite vs M2 Mid-Tier)**: `7.40% -> 3.09%` (**`2.40×` drop**, `OR = 2.507`, **`p = 0.002413`**); `L1+L2`: `17.56% -> 10.67%` (`p = 0.001564`)
  - **US/EU (All 9 Elite vs M2 Mid-Tier)**: `4.56% -> 1.47%` (`OR = 3.201`, `p = 0.07635`); `L1+L2`: `8.79% -> 3.92%` (`p = 0.03306`)
  - **Pooled (Elite vs Mid-Tier)**: `L1`: `OR = 2.883`, **`p = 5.889e-05`** | `L1+L2`: `OR = 2.123`, **`p = 2.22e-06`**

### Key Discovery — Where the Medical-AI Firewall Breaks
- **Core-8 Flagship Journals** (*npj Digital Medicine*, *Nature Communications*, *Nature Medicine*, *Lancet Digital Health*, *eClinicalMedicine*, *European Radiology*, *Radiology: AI*, *JAMA Network Open*): **`CN = 4/191 (2.09%)` L1** (**`71.7%` reduction vs M2 Mid-Tier, `OR = 3.74`, `p = 0.003276`!**) and **`US/EU = 2/189 (1.06%)` L1**!
- ***Insights into Imaging* alone (CN)**: **`7/165 (4.24%)` L1** — **accounting for `7/11 (63.6%)` of ALL CN L1 hits in M18**, matching mid-tier rates rather than flagship digital-health rates!

## 2. The Complete Triple Editorial-Firewall Trilogy

| Firewall | Mid-Tier CN L1 | Elite CN L1 | Reduction | Fisher `p` |
|---|---:|---:|---:|---:|
| #1 Wet-Lab Source Data (EMBO Press) | 12.36% | 1.67% | **-86.5%** | `0.0116*` |
| #2 Clinical Regression (M17, IF 10-90) | 7.09% | 1.67% | **-76.4%** | `0.000405***` |
| #3 Medical-AI / Radiomics (M18, 9 Elite) | 7.40% | 3.09% | **-58.3%** | `0.002413` |
| #3b Medical-AI Core-8 Flagships (excl. Insights) | 7.40% | 2.09% | **-71.7%** | `0.003276` |

## 3. Exact Clean Denominators by Venue

| Arm | Venue | Scanned | Perf-Table Denom | CLEAN | L1 | L2 | L1 % | L1+L2 % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CN | All 9 Elite Medical-AI Venues (CN) | 2193 | 356 | 318 | 11 | 27 | 3.09% | 10.67% |
| CN | European Radiology (OA) | 145 | 35 | 33 | 0 | 2 | 0.00% | 5.71% |
| CN | Insights into Imaging | 365 | 165 | 145 | 7 | 13 | 4.24% | 12.12% |
| CN | JAMA Network Open (AI/ML) | 35 | 4 | 4 | 0 | 0 | 0.00% | 0.00% |
| CN | Lancet Digital Health | 5 | 0 | 0 | 0 | 0 | 0.00% | 0.00% |
| CN | Nature Communications (AI/Radiomics) | 1062 | 28 | 24 | 1 | 3 | 3.57% | 14.29% |
| CN | Nature Medicine (AI/ML) | 30 | 0 | 0 | 0 | 0 | 0.00% | 0.00% |
| CN | Radiology: Artificial Intelligence (OA) | 4 | 0 | 0 | 0 | 0 | 0.00% | 0.00% |
| CN | eClinicalMedicine (AI/ML) | 108 | 36 | 31 | 1 | 4 | 2.78% | 13.89% |
| CN | npj Digital Medicine | 439 | 88 | 81 | 2 | 5 | 2.27% | 7.95% |
| USEU | All 9 Elite Medical-AI Venues (USEU) | 2921 | 204 | 196 | 3 | 5 | 1.47% | 3.92% |
| USEU | European Radiology (OA) | 519 | 49 | 49 | 0 | 0 | 0.00% | 0.00% |
| USEU | Insights into Imaging | 217 | 15 | 14 | 1 | 0 | 6.67% | 6.67% |
| USEU | JAMA Network Open (AI/ML) | 92 | 9 | 8 | 1 | 0 | 11.11% | 11.11% |
| USEU | Lancet Digital Health | 46 | 10 | 10 | 0 | 0 | 0.00% | 0.00% |
| USEU | Nature Communications (AI/Radiomics) | 827 | 19 | 19 | 0 | 0 | 0.00% | 0.00% |
| USEU | Nature Medicine (AI/ML) | 155 | 7 | 7 | 0 | 0 | 0.00% | 0.00% |
| USEU | Radiology: Artificial Intelligence (OA) | 11 | 1 | 1 | 0 | 0 | 0.00% | 0.00% |
| USEU | eClinicalMedicine (AI/ML) | 157 | 11 | 10 | 1 | 0 | 9.09% | 9.09% |
| USEU | npj Digital Medicine | 897 | 83 | 78 | 0 | 5 | 0.00% | 6.02% |

## 4. Raw-XML Manual Adjudication (0.0% FP Gate)

- **Purged to `CLEAN`**:
  - `PMC8921428`: colspan=3 header shift in Table 5 (raw XML EVD Acc=0.684 inside [0.635,0.857])
  - `PMC12204963`: exact plausible confusion-matrix symmetry (PVP=214/215,429/430 and DP=214/215,429/430; 1-vs-1 phase swap)
- **Downgraded `L1 -> L2`**:
  - `PMC9123077`: Youden column shows optimal cutoff threshold (DT=1.000) + identical feature-selection subsets across ANOVA/RFE; terminology/redundancy defect (L2), not fabrication

## 5. Verified CN L1 Findings (`verified_new_hits.csv`)

| PMCID | PMID | Journal | Year | Detector | Evidence Summary |
|---|---|---|---|---|---|
| PMC10356736 | 37466728 | Insights into Imaging | 2023 | `accuracy_outside_sens_spec` | [Table 2/LGB] Binary mathematical impossibility: Accuracy=0.806 strictly outside [Sens,Spec]=[0.893, 0.917] by 0.0870. |
| PMC10973314 | 38536542 | Insights into Imaging | 2024 | `accuracy_outside_sens_spec` | [Table 4/Intratumoral] Binary mathematical impossibility: Accuracy=0.85 strictly outside [Sens,Spec]=[0.9, 1.0] by 0.0500. |
| PMC11089023 | 38735009 | Insights into Imaging | 2024 | `accuracy_outside_sens_spec` | [Table 5/12 months] Binary mathematical impossibility: Accuracy=0.944 strictly outside [Sens,Spec]=[0.333, 0.836] by 0.1080. |
| PMC11139827 | 38816553 | Insights into Imaging | 2024 | `accuracy_outside_sens_spec` | [Table 4/E_Intra] Binary mathematical impossibility: Accuracy=0.796 strictly outside [Sens,Spec]=[0.5, 0.648] by 0.1480. |
| PMC11183032 | 38886244 | Insights into Imaging | 2024 | `accuracy_outside_sens_spec` | [Table 3/ResNet50] Binary mathematical impossibility: Accuracy=0.667 strictly outside [Sens,Spec]=[0.538, 0.538] by 0.1290. |
| PMC12686268 | 41359094 | Insights into Imaging | 2025 | `accuracy_outside_sens_spec` | [Table 3/LightGBM] Binary mathematical impossibility: Accuracy=0.707 strictly outside [Sens,Spec]=[0.75, 0.788] by 0.0430. |
| PMC9975141 | 36854872 | Insights into Imaging | 2023 | `accuracy_outside_sens_spec` | [Table 2/Lasso] Binary mathematical impossibility: Accuracy=0.655 strictly outside [Sens,Spec]=[0.769, 0.813] by 0.1140. |
| PMC11467325 | 39389964 | Nature Communications | 2024 | `f1_exceeds_harmonic_bound` | [Table 1/Classifier C] Violates AM-HM theorem: F1=0.788 > AM(P,R)=0.7075 and > max(P,R)=0.739 (HM=0.7061, diff=+0.0819). |
| PMC10474371 | 37662514 | eClinicalMedicine | 2023 | `accuracy_outside_sens_spec` | [Table 2/Radiomics model] Binary Acc=0.786 strictly outside [Sens,Spec]=[0.693, 0.717] by 0.0690 (even in CV table). |
| PMC12336336 | 40784991 | NPJ Digital Medicine | 2025 | `youden_mismatch` | [Table 2/Multi-Task 2: Time-to-event cancer risk ] Youden index mismatch: reported=0.6234 vs Sens+Spec-1=0.6857 (diff=0.0623). |
| PMC13612427 | 42277314 | NPJ Digital Medicine | 2026 | `f1_exceeds_harmonic_bound` | [Table 5/Single-task Learning Models] Violates AM-HM theorem: F1=0.5416 > AM(P,R)=0.375 and > max(P,R)=0.5 (HM=0.33333, diff=+0.2083). |

## 6. Quarantined US/EU External Control L1 Findings (`international_control_hits_m18.csv`)

| PMCID | PMID | Journal | Year | Detector | Evidence Summary |
|---|---|---|---|---|---|
| PMC10811309 | 38270726 | Insights into Imaging | 2024 | `repeated_stat_collision` | [Table 1/InceptionV3] Verbatim 7-metric vector (>=3 decimals) duplicated across distinct models/rows: Table 1/InceptionV3; Table 1/Model ensemble |
| PMC11333987 | 39158907 | JAMA Network Open | 2024 | `f1_exceeds_harmonic_bound` | [Table 2./Decision tree] Violates AM-HM theorem: F1=0.731 > AM(P,R)=0.6995 and > max(P,R)=0.729 (HM=0.69826, diff=+0.0327). |
| PMC13320318 | 42389462 | eClinicalMedicine | 2026 | `f1_exceeds_harmonic_bound` | [Table 2/Balloon angioplasty/stenting/surgery] Violates AM-HM theorem: F1=0.81 > AM(P,R)=0.75 and > max(P,R)=0.82 (HM=0.74347, diff=+0.0665). |
