# Cluster C192 Forensic Audit Report

- **Generated**: 2026-12-20T16:15:13.352015+00:00
- **Server**: R2 (104 CPUs, `max_workers=6`, zero local heavy compute)
- **Zero-Overlap Gate**: `doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0` (against `147,738` DOIs, `250,059` PMIDs, `90,726` PMCIDs across `26` prior sources, excl. `PMC13454174`)
- **FP Gate**: **0.0%** (manual raw OOXML cell inspection, internal negative controls, body-text ICLAC verification, and live Crossref retraction check)

## Executive Summary
- **Total Audited Papers**: **76** (`49` Excel-cohort papers / `109` workbooks + `27` XML-only Ring-1 papers)
- **Arm 1 (`Lian-Wen Qi` / `Minjian Qin`, CPU Ring-1, 2019–2026)**: `29` non-seed OA papers audited (`2` Excel, `27` XML-only). **`0` hits for `docProps/core.xml` signature `'xinyu shi'` / `'小时'`**; **`0` new Excel L1**; **`1` new unretracted L2 (`ICLAC_v14_Table1`: `PMC7396229`, `SMMC-7721`, `Lian-Wen Qi:corr`)**.
- **Verified New Unretracted L1**: **1** (`PMC12331120`, *PLOS One* 2025, `R3_NJMU_Campus` — 35/36 non-missing GBD 2021 QCI cells identical to 15 significant digits between `S5-Rabies` and `S9-Malaria`, `<f>=0`)
- **Verified New Unretracted L2**: **3** (all undisclosed experimental `ICLAC v14 Table-1` hits: `PMC7396229`, `PMC12569157`, `PMC10767110`)
- **Quarantined Already-Retracted**: **`1`** (`PMC9352086`, *PLOS One* 2022, `R3_CMU_Shenyang`, `10.1371/journal.pone.0271769` — live Crossref `retracted=True`, excluded from new L1 count)
- **Clean Papers**: **71/76 (93.42%)**

## Per-Hub Clean Denominators
| Hub | Arm | Excel | XML-Only | Total | Workbooks | Raw Cand. | `xinyu/小时` | Retr. Quar. | L1 | L2 | Clean | Clean % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_CPU_LianWenQi_MinjianQin` | Arm 1 — C185 Ring-1 Escalation | 2 | 27 | 29 | 9 | 1 | 0 | 0 | **0** | **1** | 28 | 96.55% |
| `R3_NJMU_Campus` | Arm 2 — MedUniv Campus Ring-3 | 8 | 0 | 8 | 14 | 4 | 0 | 0 | **1** | **0** | 7 | 87.5% |
| `R3_SMU_Campus` | Arm 2 — MedUniv Campus Ring-3 | 19 | 0 | 19 | 57 | 15 | 0 | 0 | **0** | **1** | 18 | 94.74% |
| `R3_WMU_Campus` | Arm 2 — MedUniv Campus Ring-3 | 9 | 0 | 9 | 10 | 7 | 0 | 0 | **0** | **1** | 8 | 88.89% |
| `R3_CMU_Shenyang` | Arm 2 — MedUniv Campus Ring-3 | 11 | 0 | 11 | 19 | 4 | 0 | 1 | **0** | **0** | 10 | 90.91% |

## Verified New Unretracted Hits (0.0% FP Gate)
### C192_L1_001 — L1 (`R3_NJMU_Campus`): `PMC12331120` (2025, *PLOS One*)
- **DOI**: `https://doi.org/10.1371/journal.pone.0329475` | **Retracted (Crossref)**: `False`
- **Author / PI**: Rongbin Yu (last/corr) | **Affiliation**: Department of Epidemiology, National Vaccine Innovation Platform, Centre for Global Health, School of Public Health, Nanjing Medical University
- **Detector**: `exact_block_clone (f=0, 35/36 cells identical across unrelated GBD diseases)` | **File**: `pone.0329475.s003.xlsx (S5-Rabies vs S9-Malaria)` | **Metadata**: `creator=Lenovo; lastModifiedBy=玖`
- **Evidence**: 35/36 non-missing 1990 and 2021 Quality of Care Index (QCI) cells across Global + High/High-middle/Middle/Low-middle/Low SDI Regions (male/female/both) in sheet S5-Rabies are identical to 15 significant digits in sheet S9-Malaria (e.g., 81.5333542588666, 78.3197180660562, 74.6193289497624, 84.1139634307065; f=0). All 7 other disease sheets (S1-S4, S6-S8) are completely distinct. Crossref retracted=False.

### C192_L2_001 — L2 (`R1_CPU_LianWenQi_MinjianQin`): `PMC7396229` (2020, *Annals of Translational Medicine*)
- **DOI**: `https://doi.org/10.21037/atm-19-3850` | **Retracted (Crossref)**: `False`
- **Author / PI**: Shujun Jiang (last); Lian-Wen Qi (corr, 5/6) | **Affiliation**: State Key Laboratory of Natural Medicines, China Pharmaceutical University, Nanjing, China
- **Detector**: `ICLAC_v14_Table1 (body-only)` | **File**: `PMC7396229.xml (body + Fig. S2A/S2B)` | **Metadata**: `N/A (XML)`
- **Evidence**: Experimentally assays HeLa-contaminated misidentified cell line SMMC-7721 (4 body mentions, treated with APAP/DB, Fig. S2A/S2B) with zero disclosure of misidentification/contamination. Crossref retracted=False.

### C192_L2_002 — L2 (`R3_SMU_Campus`): `PMC12569157` (2025, *Scientific Reports*)
- **DOI**: `https://doi.org/10.1038/s41598-025-21495-4` | **Retracted (Crossref)**: `False`
- **Author / PI**: Zhongxi Huang (last/corr) | **Affiliation**: Cancer Research Institute, School of Basic Medical Sciences, Southern Medical University, Guangzhou, China
- **Detector**: `ICLAC_v14_Table1 (body-only)` | **File**: `PMC12569157.xml (Cell culture + DAC treatment)` | **Metadata**: `N/A (XML)`
- **Evidence**: Experimentally uses HeLa-contaminated nasopharyngeal carcinoma line CNE-1 (3 body mentions, obtained from Cancer Institute of SMU, DAC methylation assay) with zero disclosure of misidentification. Crossref retracted=False.

### C192_L2_003 — L2 (`R3_WMU_Campus`): `PMC10767110` (2024, *Communications Biology*)
- **DOI**: `https://doi.org/10.1038/s42003-023-05664-7` | **Retracted (Crossref)**: `False`
- **Author / PI**: Zhixiong Dong (last/corr) | **Affiliation**: Key Laboratory of Laboratory Medicine, School of Laboratory Medicine and Life Sciences, Wenzhou Medical University
- **Detector**: `ICLAC_v14_Table1 (body-only)` | **File**: `PMC10767110.xml (Fig. 2a/b + Supp. Fig. 5)` | **Metadata**: `N/A (XML)`
- **Evidence**: Experimentally uses HeLa-contaminated line L-02/LO2 mislabeled as 'normal hepatocytes' (5 body mentions, Fig. 2a/b & Supplementary Fig. 5) while stating 'all cell lines were characterized by DNA fingerprinting', with zero disclosure of misidentification. Crossref retracted=False.

## Documented False-Positive Rejections
- PMC8892722 (R1_CPU_MinjianQin): BLAST chloroplast repeat E-values identical across tables (benign conserved repeats)
- PMC9586930 (R3_NJMU_Campus): shared x-axis minutes time vector from instrument export
- PMC10943005 (R3_SMU_Campus): identical BFU-E panel pasted twice on same sheet (1/3 colony count multiples)
- PMC11219733 (R3_SMU_Campus): same miR140-5p dataset re-plotted in Fig 1d; y=0.8*x unit normalization
- PMC12569157 (R3_SMU_Campus, Excel): limma export shifted header duplicating AveExpr col I==J (not fabrication; paper separately verified L2 via ICLAC CNE-1)
- PMC11467212 (R3_WMU_Campus): GTEx NORMAL baseline re-plotted in Fig 1A/1C (f=5860 live formulas)
- PMC11732996 (R3_WMU_Campus): same HC cohort Cit-IGF2BP1 plotted in Fig 1A and Fig 4A correlation
- PMC10767110 (R3_WMU_Campus, Excel): live formula sheet (f=885; paper separately verified L2 via ICLAC L-02/LO2)
- PMC12349724 (R3_NJMU_Campus) / PMC12491459 (R3_SMU_Campus): live formula sheets (f=130, f=1461)
- PMC8001992 / PMC8692158 (R1_CPU): single literature/discussion mention of SMMC-7721 / L02, not experimental use
- PMC8149729 / PMC8266375 (R1_CPU XML closed-form): 2 missing biopsy samples (n=44 vs 46) and p-value col parsed as %
