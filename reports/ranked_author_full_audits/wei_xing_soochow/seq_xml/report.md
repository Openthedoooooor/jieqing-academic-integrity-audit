# Rank 128 Modality 2 Audit Report: Wei Xing (邢伟)

- **ORCID**: `0000-0003-2140-2685` | **OpenAlex**: `A5100786633`
- **Verified Affiliation**: Department of Radiology / Medical Imaging, The Third Affiliated Hospital of Soochow University (Changzhou First People's Hospital), Changzhou, Jiangsu, China
- **Audit Scope**: Full-career OA PMC JATS XMLs — Closed-Form Clinical/ML/Radiomics Table Math, Biomedical `statcheck`, ICLAC v14 (`608` entries), and RT-PCR Primer BLAST
- **Date (UTC)**: `2026-12-24T12:25:40Z`

## 1. Corpus Funnel & Extreme Homonym Firewall

| Stage | Count | Notes |
| --- | ---: | --- |
| Candidate PMIDs (ORCID + anchored PubMed/EuropePMC/OpenAlex) | 152 | Never ran unfiltered `"Wei Xing"` query |
| PubMed EFetch XML parsed | 152 | 100% metadata inspected |
| **Rejected homonyms** | **27** | 22 unverified affiliation, 3 initials-only, 2 other-institution; **0** CIAC electrochemistry (`邢巍`) leaks |
| **Clean verified corpus (2009–2026)** | **125** | 101 full-name Soochow/Changzhou Radiology, 18 exact ORCID, 6 paper-level Soochow/Changzhou Radiology |
| Clean papers with PMCID | 55 | Both seeds retained |
| OA PMC JATS XMLs harvested | **47 / 55** | 35 EuropePMC + 12 NCBI EFetch PMC; 8 unavailable |
| XMLs parsed / tables audited | **47 / 153** | 0 parse errors |

**Live Notice Check**: PubMed reports 2 `Published Erratum` records (`PMID 32775011`; `PMID 38532350` / `10.1186/s12880-024-01243-2` correcting `10.1186/s12880-022-00939-7`). Crossref live API confirmed the same 1 correction (`10.1186/s12880-022-00939-7` -> `10.1186/s12880-024-01243-2`, 2024-03-26). Neither seed nor any of the 4 net-new L1 papers has a retraction, EoC, or correction notice.

## 2. Summary of Confirmed Findings (0% FP Control)

- **Closed-Form Table Math**: **6 unique papers confirmed at L1** (**14 verified impossible cells/rows**): **2 / 2 seeds live re-verified** + **4 net-new L1 papers** (3 senior/last-author, 1 middle-author likely digit transposition).
- **Biomedical `statcheck`**: `5` inline tests parsed, `0` mismatches, `0` decision errors.
- **ICLAC v14 (`608` entries / `620` normalized keys)**: **`0` confirmed misidentified cell line hits** (`3` raw lexical hits all manually falsified as FPs: `HEK 293 T`, MRI `TE 13 ms`, clinical `AKI`).
- **Oligo / Primer BLAST (`blastn-short`)**: **`1` RT-PCR primer pair found** (`PMC10979243`, `MTCH2`) -> **VERIFIED CLEAN** (`100.0%` identity, 0 mm, 234 bp amplicon on `ENST00000302503.8`).

## 3. L1 Closed-Form Table Math Evidence

### 3.1 [SEED] `10.3389/fonc.2023.1118351` (`PMC10036756`, 2023, *Frontiers in Oncology*)
- **Author Role**: Wei Xing `7/7 (last/senior author)` | **Verdict**: `L1_CONFIRMED` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: CT-based radiomics with various classifiers for histological differentiation of parotid gland tumors

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 1 | MPGTs vs BCA | SVM | `accuracy_outside_sens_spec` | `Acc=0.82, Sens=0.84, Spec=0.85` | `[0.84, 0.85]` | 0.020 | 0.005 |
| Table 1 | MPGTs vs BCA | LR | `accuracy_outside_sens_spec` | `Acc=0.85, Sens=0.84, Spec=0.71` | `[0.71, 0.84]` | 0.010 | 0.005 |
| Table 1 | PA vs WT | LR | `accuracy_outside_sens_spec` | `Acc=0.88, Sens=0.84, Spec=0.83` | `[0.83, 0.84]` | 0.040 | 0.005 |
| Table 1 | PA vs BCA | Gnb | `accuracy_outside_sens_spec` | `Acc=0.65, Sens=0.63, Spec=0.59` | `[0.59, 0.63]` | 0.020 | 0.005 |
| Table 1 | WT vs BCA | RF | `accuracy_outside_sens_spec` | `Acc=0.94, Sens=0.83, Spec=0.90` | `[0.83, 0.90]` | 0.040 | 0.005 |

> **Attribution Note**: Five distinct classifier rows in Table 1 violate the prevalence-free bound min(Sens,Spec) <= Acc <= max(Sens,Spec) beyond 2-decimal rounding tolerance (0.005). Cannot be explained by class imbalance.

### 3.2 [SEED] `10.1186/s13244-024-01623-w` (`PMC10973314`, 2024, *Insights into Imaging*)
- **Author Role**: Wei Xing `10/10 (last/senior author)` | **Verdict**: `L1_CONFIRMED` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: Multiparametric MRI-based intratumoral and peritumoral radiomics for predicting the pathological differentiation of hepatocellular carcinoma

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 4 | Clinical | Validation | `accuracy_outside_sens_spec` | `Acc=0.77, Sens=1.0, Spec=0.80` | `[0.80, 1.00]` | 0.030 | 0.005 |
| Table 4 | Intratumoral | Validation | `accuracy_outside_sens_spec` | `Acc=0.85, Sens=1.00, Spec=0.90` | `[0.90, 1.00]` | 0.050 | 0.005 |
| Table 4 | Peritumoral_5mm | Validation | `accuracy_outside_sens_spec` | `Acc=0.77, Sens=1.00, Spec=0.80` | `[0.80, 1.00]` | 0.030 | 0.005 |

> **Attribution Note**: Three validation rows in Table 4 report Sens=1.00 yet Acc strictly below Spec (gap 0.030-0.050). Mathematically impossible for any dataset prevalence because Acc = p*1 + (1-p)*Spec >= Spec.

### 3.3 [NET-NEW] `10.2147/jhc.s434895` (`PMC10693828`, 2023, *Journal of Hepatocellular Carcinoma*)
- **Author Role**: Wei Xing `5/5 (last/senior author)` | **Verdict**: `L1_CONFIRMED` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: Machine Learning-Based CEMRI Radiomics Integrating LI-RADS Features Achieves Optimal Evaluation of Hepatocellular Carcinoma

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 2 | Validation | RF | `accuracy_outside_sens_spec` | `Acc=0.68, Sens=0.77, Spec=0.70` | `[0.70, 0.77]` | 0.020 | 0.005 |
| Table 2 | Validation | XGBoost | `accuracy_outside_sens_spec` | `Acc=0.79, Sens=0.85, Spec=0.80` | `[0.80, 0.85]` | 0.010 | 0.005 |

> **Attribution Note**: Net-new L1 discovery in the same pHCC radiomics program. Both Validation | RF and Validation | XGBoost fall strictly below min(Sens, Spec).

### 3.4 [NET-NEW] `10.1038/s41598-025-00186-0` (`PMC12078595`, 2025, *Scientific Reports*)
- **Author Role**: Wei Xing `8/8 (last/senior author)` | **Verdict**: `L1_CONFIRMED` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: Performance of MRI-based radiomics for prediction of residual disease status in patients with nasopharyngeal carcinoma after chemoradiotherapy

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 2 | SII | Multivariate logistic regression | `effect_outside_ci` | `OR=3.51 (95% CI: 1.37 ~ 0.50), P=0.01` | `[0.50, 1.37]` | 2.140 | 0.010 |
| Table 3 | Test | Clinic | `accuracy_outside_sens_spec` | `Acc=0.828, Sens=0.705, Spec=0.800` | `[0.705, 0.800]` | 0.028 | 0.005 |

> **Attribution Note**: Net-new L1 discovery. Table 2 SII multivariate CI upper bound is inverted/impossible (0.50 vs expected ~9.0, possibly a severe typographical error), AND Table 3 Test | Clinic Acc=0.828 exceeds [0.705, 0.800] by 0.028. (Additionally note Table 2 Clinical Stage IVa multivariate reports OR=1.41 (0.15~32.30) with P=0.03.)

### 3.5 [NET-NEW] `10.5603/cj.98559` (`PMC12221326`, 2025, *Cardiology Journal*)
- **Author Role**: Wei Xing `6/6 (last/senior author)` | **Verdict**: `L1_CONFIRMED` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: Differentiation of non-ST-segment elevation myocardial infarction from unstable angina using coronary computed tomography angiography radiomics

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 2 | KNN | `effect_outside_ci` | `AUC=0.808 (95% CI: 0.849-0.952)` | `[0.849, 0.952]` | 0.041 | 0.001 |

> **Attribution Note**: Net-new L1 discovery. Point estimate AUC=0.808 falls strictly below its own 95% CI lower bound 0.849 (gap 0.041). Note also KNN specificity is 0.750 while all other rows reflect a 20-pos/13-neg test denominator (where 9/13=0.692, 10/13=0.769).

### 3.6 [NET-NEW] `10.3389/fsurg.2025.1598385` (`PMC12263645`, 2025, *Frontiers in Surgery*)
- **Author Role**: Wei Xing `4/5 (middle co-author; last author Jia Shi)` | **Verdict**: `L1_CONFIRMED_TYPO_LIKELY` | **Live Notice**: CLEAN (Journal Article; no retraction/EoC/correction)
- **Title**: White blood cells, monocytes and thrombin time in predicting symptomatic hydrocephalus in patients with aneurysmal subarachnoid hemorrhage

| Table | Row | Check | Reported Values | Valid Bound | Gap | Tol |
| --- | --- | --- | --- | --- | ---: | ---: |
| Table 4 | TT | Age <60 | Model 3 | `effect_outside_ci` | `OR=0.839 (95% CI: 0.862-1.029)` | `[0.862, 1.029]` | 0.023 | 0.001 |

> **Attribution Note**: Net-new L1 closed-form CI bound error on a paper where Wei Xing is middle co-author (4/5). Lower bound 0.862 is very likely a digit transposition typo for 0.682 (compare Model 1: 0.719-1.063, Model 2: 0.695-1.039).

## 4. ICLAC v14 & Primer BLAST Falsification Log

- **`PMC11149539` | `ICLAC-00063 HEK`**: `"HEK 293 T cells were selected"` -> **FP rejected** (authentic HEK 293T cell line).
- **`PMC12078595` | `ICLAC-00274 TE-13`**: `"axial T1WI with parameters TR 830 ms, TE 13 ms"` -> **FP rejected** (MRI echo time parameter).
- **`PMC12602669` | `ICLAC-00172 AKI`**: `"Acute kidney injury (AKI)"` -> **FP rejected** (clinical abbreviation).
- **`PMC10979243` | `MTCH2` RT-PCR primers** (`F: CATGTACGTGAAAGTGCTCATCC`, `R: TCACTCTCCTGGTAATGCTGT`): 100.0% identity (0 mm) to human `MTCH2` (`ENST00000302503.8`, F+ 157-179, R- 390-370, 234 bp amplicon) -> **VERIFIED CLEAN**.
