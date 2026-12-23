# Cluster C162 — National #1 Specialty Hospital Quartet Ring-3 Benchmark

- **Completed**: `2026-12-20T13:26:53Z`
- **Compute Host**: R1 (`Lu-1`, max 6 threads, `~/audit_C162_specialty_quartet/`)
- **Network Strategy**: Batched NCBI E-utilities (`esearch`/`efetch` `db=pmc`, polite `0.4s` backoff) + direct Springer-Nature (`static-content.springer.com`) / BMC / PMC OA links (0 EuropePMC 503s)
- **Zero-Overlap Gate**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` against **8,585 DOIs / 2,534 PMIDs / 2,043 PMCIDs** (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, C83, C137, C143, C146, M15)
- **Verified Results**: **`0` L1**, **`1` L2** (ICLAC v14 Table-1 `L02`), **`121/122 = 99.18%` CLEAN overall**, **`36/36 = 100.00%` CLEAN Source Data Excel**, **`51/51 = 100.00%` CLEAN Clinical XML Tables**

## 1. Per-Hospital Clean Denominators & Prevalence Rates

| Hub ID | Hospital | Specialty | Ring-3 PIs | Excel Papers (Workbooks) | Excel Cells | Excel L1 | Excel Clean % | XML Table Papers (Tables) | XML Hits | ICLAC v14 L2 | Overall Clean % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `WCHS_SCU` | West China Hospital of Stomatology, Sichuan University (四川大学华西口腔医院) | Stomatology (Oral Medicine) | 41 | 15 (48) | 1,441,217 | 0 | 100.0% | 8 (19) | 0 | 0 (0.0%) | **100.0%** |
| `SH9H_SJTU` | Shanghai Ninth People's Hospital, SJTU School of Medicine (上海第九人民医院) | Oral/Maxillofacial, Plastic & Orthopedics | 42 | 18 (35) | 1,174,920 | 0 | 100.0% | 15 (38) | 0 | 1 (2.4%) | **97.6%** |
| `BJST_ORTHO` | Beijing Jishuitan Hospital (北京积水潭医院) | Orthopedics & Traumatology | 16 | 2 (5) | 11,769 | 0 | 100.0% | 9 (20) | 0 | 0 (0.0%) | **100.0%** |
| `BCH_CCMU` | Beijing Children's Hospital, Capital Medical University (北京儿童医院) | Pediatrics | 23 | 1 (4) | 93,553 | 0 | 100.0% | 19 (42) | 0 | 0 (0.0%) | **100.0%** |
| **TOTAL** | **4 National #1 Specialty Hospitals** | **Quartet** | **122** | **36 (92)** | **2,721,459** | **0** | **100.0%** | **51 (119)** | **0** | **1 (0.8%)** | **99.2%** |

## 2. Verified New Findings (0% FP, Live PubMed & Crossref Verified)

| Tier | Modality | PMCID / PMID | DOI | Journal (Year) | Last/Corr PI | Hospital | Live Status | Summary |
|---|---|---|---|---|---|---|---|---|
| **L2** | ICLAC Misidentified Cell Lines | `PMC13039547` / `41896578` | `10.1038/s41598-026-46137-1` | *Scientific Reports* (2026) | Yongfang Yuan | Shanghai Ninth People's Hospital (`SH9H_SJTU`) | Unretracted (Crossref `updated-by=0`) | 4 in-body wet-lab mentions of **`L02` (`L-02`, `ICLAC-00575`, HeLa)** purchased from Enrich Cell Center (`FH0109`), cultured passages 4–12 as 'human hepatocytes L02', 0 STR/ICLAC disclosure. |

## 3. Contextual Benchmarks & Modality Coverage

- **WCHS_SCU (四川大学华西口腔医院)** pairs cleanly with **C83 PKU Stomatology**: **`15/15 = 100.0%` CLEAN** Source Data Excel (`48` workbooks, `1,441,217` numeric cells), **`8/8`** XML table papers clean, **`41/41 = 100.0%` CLEAN** overall.
- **SH9H_SJTU (上海第九人民医院)**: **`18/18 = 100.0%` CLEAN** Source Data Excel (`35` workbooks, `1,174,920` numeric cells), **`15/15`** XML table papers clean, **`41/42 = 97.6%` CLEAN** overall (`1` unretracted `L2` ICLAC `L02` hit).
- **BJST_ORTHO (北京积水潭医院)**: **`2/2 = 100.0%` CLEAN** Source Data Excel (`5` workbooks, `11,769` cells), **`9/9`** clinical XML table papers (`20` tables) clean, **`16/16 = 100.0%` CLEAN** overall. Lower Nature-family Source-Data Excel volume reflects clinical orthopedic publication mix.
- **BCH_CCMU (北京儿童医院)** pairs cleanly with **C143 Shanghai Children's Medical Center (`5/5 = 100%` CLEAN)**: **`1/1 = 100.0%` CLEAN** Source Data Excel (`4` workbooks, `93,553` cells), **`19/19`** clinical XML table papers (`42` tables) clean, **`23/23 = 100.0%` CLEAN** overall.

## 4. Zero-False-Positive Rejections (922 Raw Excel + 14 Raw ICLAC Alerts Triaged)

- **`ICLAC v14 regex (14 raw hits)`** (PMC13633277, PMC13133405, PMC13069099, PMC12775469, PMC9929076, PMC13782501, PMC13559841, PMC13185783, PMC13092673): Short gene/protein/common-word collisions: YAP, McCoy, grey, NCI, FB2, Ccl3, SH2, AKI (not cell lines).
- **`D6_patient_row_clone / D1_exact_block_clone`** (PMC12808304): Fig 3b ('normal murine eyes at age 3 weeks', n=18) and Fig 3d ('NC', n=9 subset) share the same legitimate normal-control eyes re-plotted for comparison.
- **`D6_patient_row_clone`** (PMC13434305): Fig S6b rows R3 and R27 are both explicitly labeled 'V3mut (Ref)' (shared reference control row).
- **`D6_patient_row_clone`** (PMC13376765): Fig 1N and Fig 1O plot the exact same CCR1 expression x-axis vector against two distinct clinical scores (ICPI vs ICSI).
- **`D6_patient_row_clone`** (PMC12500850): Live summary/replicated calculation rows (formula_count=153 in MOESM6, 132 in MOESM7).
- **`D11_double_upload_diff`** (PMC10938697): Meta-analysis pooled sheets (MOESM5: Pairwise/Single-arm) vs extracted subgroup files (MOESM10-13: Data extracted / COVID vaccine).
- **`D1_exact_block_clone`** (PMC13645793, PMC12317061, PMC13408485): Same underlying healthy cohort (Fig 1c vs 1e), NSG2 stress-strain curve (Fig 3a vs 4a), and shared Control panels re-plotted across sub-figures.
- **`D2_constant_offset_tail_lock`** (PMC13385907, PMC13187191): Live qRT-PCR ΔΔCt formulas (f=52-253) and XRD 2θ scan x-axis step offsets (0.00017-0.00050 deg, f=0).
- **`D12_fractional_tail_null`** (PMC12375029, PMC13187191, PMC13434047, PMC12317061, PMC13184271, PMC13408485): IEEE-754 floating-point trailing-digit artifacts (...999999 / ...000001) and rounded mass-error / physics outputs.
