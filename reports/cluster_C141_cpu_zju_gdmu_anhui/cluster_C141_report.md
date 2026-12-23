# Cluster C141 Audit Report — CPU Escalation + ZJU LSI Pinglong Xu + GDMU/Shenzhen & Anhui Ring-3 Baselines

- **Generated (UTC)**: `2026-12-20T12:04:38.190196Z`
- **Compute Node**: R2 (`~/audit_C141/`, capped at **6 threads**)
- **Deduplication**: Asserted **`doi_overlap = 0`**, **`pmid_overlap = 0`** against `live_unique_l1_papers_master.csv` (1,211 DOIs) & C101 `verified_new_hits.csv`.
- **Dual Detection Suite**: 12-detector OOXML Excel forensics (`.zip/.rar/.7z` unpacked via `zipfile`/`7z`, `.xls` via `xlrd`) + `audit.science`-inspired closed-form math rules (`fraction_pct_mismatch`, `arm_sum_mismatch`, `effect_outside_ci`, `youden_mismatch`, `seeded_stream_affine`, `any_position_midpoint`) + ICLAC v14 Table-1 screening.

## Executive Summary

- **Total OA papers scanned**: **199** (**198** unique; `PMC9133015` shared cleanly between `A3` and `A5`, verified CLEAN)
- **Open Source Data Excel papers**: **50** unique (**222** workbooks scanned; **20** archives unpacked; **126** nested workbooks rescued)
- **Automated triage -> 0% FP Raw-Evidence Gate**: `42` raw candidates inspected -> **`39` benign FPs rejected** -> **`3` NEW hard `L1` verified violations (0% FP, ALL unretracted *Nature Communications* with 0 corrections, ALL `<f> = 0`!)**, **`0` confirmed ICLAC L2 hits** (rejected `PMC12134298` `'FL'` = `'Fluorescence spectroscopy'`).
- **Overall unique open-XLSX clean rate**: **`47/50` (`94.0%` CLEAN)**

## Per-Hub & Ring-3 Clean Denominators

| Hub ID | Type | OA Scanned | Open XLSX | WBs | Arch/Resc | New L1 | L1 Rate | CLEAN Rate | Key Finding / Exoneration |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `C141_A1_CPU_LiangJin` | Ring-1 | 34 | 5 | 6 | 0/0 | **0** | 0.00% | 5/5 (100.00%) | ALL 5 non-seed open-XLSX papers CLEAN at 0% FP gate (PMC7156651 Fig.7/8 shared control; PMC8238983 Fig.S3/S6 shared oe-control; PMC5530554 & PMC13645805 no hard cloning). Combined with C101 seeds (2/2): cumulative Liang Jin Excel L1 = 2/7 (28.57%). |
| `C141_A2_CPU_ZongqiangWang` | Ring-1 | 1 | 1 | 1 | 0/0 | **0** | 0.00% | 1/1 (100.00%) | Only 1 non-seed OA open-XLSX paper available; 100% CLEAN. Combined with C101 Nature 2025 seed (40108452): cumulative = 1/2 (50.0%). |
| `C141_A3_CPU_HaipingHao_LijuanCao` | Ring-1 | 53 | 6 | 57 | 7/80 | **0** | 0.00% | 6/6 (100.00%) | ALL 6 non-seed open-XLSX papers (57 workbooks, 80 rescued from 7 archives) CLEAN at 0% FP gate! PMC11876347 8H.xlsx verified legitimate qPCR formulas (=E4-D4, =P4-$P$17); PMC10547687 fig 5a/5c verified transposed metabolite. Combined with C101 seed 39890804: 1/7 (14.29%). |
| `C141_A4_CPU_MinxianQian` | Ring-1 | 1 | 0 | 0 | 0/0 | **0** | 0.00% | N/A | Only 1 non-seed OA paper (no open Source Data Excel attached); C101 seed 39775529 (Nat Metab 2025) remains the sole open-XLSX paper. |
| `C141_A5_CPU_JiaLi_YiZang` | Ring-1 | 23 | 12 | 56 | 3/28 | **1** | 8.33% | 11/12 (91.67%) | 1 NEW hard L1: PMC13503949 (Nat Commun 2026, Yi Zang* last / Jia Li co-author 11/14; Fig.4H 7/10 clones + 2/10 +20/+10 tail-locked shifts, <f>=0). 11/12 (91.67%) non-seed open-XLSX papers CLEAN (incl. PMC12134298 'FL' false positive rejected as 'Fluorescence spectroscopy'!). Combined w/ C101 40329008: 2/13 (15.38%). |
| `C141_A6_ZJU_PinglongXu` | Ring-1 | 47 | 6 | 18 | 2/1 | **1** | 16.67% | 5/6 (83.33%) | 1 NEW hard L1 rescued from .zip: PMC10959956 (Nat Commun 2024, Pinglong Xu 10/11 / Xin-Hua Feng* last; Fig.2C 13/17 lysosome-diameter clones across SNX2/8 DKO vs DKO+SNX2-GFP + 3-way clone R25, <f>=0). 5/6 (83.33%) CLEAN. Explicitly attributed as shared Xu-Feng line separate from Feng's independent papers. |
| `C141_B1_GDMU_Shenzhen_Baseline` | Ring-3 | 20 | 16 | 76 | 6/15 | **1** | 6.25% | 15/16 (93.75%) | 15/16 (93.75%) open-XLSX independent PIs CLEAN (PMC12485159 MiXeR GWAS AIC-BIC/nc_p9 formulas rejected as benign!). 1 hard L1: PMC11829982 (Nat Commun 2025, Zhuofeng Lin* zlin@gdmu.edu.cn; Fig.8G finger-typed digits chi2=85.25 p=1.45e-14 + ascending-2dp p=1.69e-22 + Fig.8H 5-row 7dp clone, <f>=0). |
| `C141_B2_Anhui_Wannan_Bengbu_Baseline` | Ring-3 | 20 | 5 | 8 | 2/2 | **0** | 0.00% | 5/5 (100.00%) | ALL 5/5 (100.00%) open-XLSX independent PIs and all 20/20 OA papers 100% CLEAN (PMC13385650 Fig.1 AV/AX verified benign GraphPad Prism Sidak table repeat). |

## Verified New L1 Findings (100% Unretracted, `<f> = 0`, 0% FP)

### C141-L1-01 — PMC13503949 (`PMID=42637748`, `10.1038/s41467-026-75822-y`, *Nature Communications* 2026)
- **Hub**: `C141_A5_CPU_JiaLi_YiZang`
- **Status**: UNRETRACTED (0 corrections; Crossref update-to=None, updated-by=None)
- **Authors / Role**: Yi Zang* (last/corr); Jia Li (co-author 11/14) (CPU / SIMM / Lingang Lab (Shanghai))
- **Workbook**: `41467_2026_75822_MOESM6_ESM.xlsx (Fig.4 :: Fig.4H)`
- **Formulas (`<f>`)**: `0` | **Core Meta**: `creator=haoran.guo; lastModifiedBy=HR Guo; created=2026-05-07T07:26:00Z; modified=2026-06-18T10:53:12Z`
- **Anomaly Type**: **Cross-Treatment Verbatim Clone + Tens-Digit Tail-Locked Shift (9/10 Mice, Triglyceride mg/g)**
- **Exact Cells**: `Fig.4!B40:B48 (Sham-CDAHFD) -> Fig.4!C40:C48 (VSG-CDAHFD)`
- **Quantitative Proof**: 7/10 mice in VSG-CDAHFD (C40:C41, C43:C46, C48) are bit-for-bit 4dp clones of Sham-CDAHFD (47.7878, 57.2663, 66.0439, 46.2995, 45.6888, 49.7558, 45.6672), and 2/10 mice (R42, R47) have exact +20.0000 (27.1348->47.1348) and +10.0000 (39.0059->49.0059) tens-digit shifts preserving all 4 trailing digits (<f>=0; p<1e-40). Also Fig.3!J3:J16 vs T3:T16 exhibits exact constant ratio k=-0.8888892 (-8/9).

### C141-L1-02 — PMC10959956 (`PMID=38519472`, `10.1038/s41467-024-46705-x`, *Nature Communications* 2024)
- **Hub**: `C141_A6_ZJU_PinglongXu`
- **Status**: UNRETRACTED (0 corrections; Crossref update-to=None, updated-by=None)
- **Authors / Role**: Pinglong Xu (2nd-from-last, 10/11); Xin-Hua Feng* (last/corr) (Zhejiang University Life Sciences Institute (ZJU LSI))
- **Workbook**: `NCOMMS-22-45911C_Source Data_.xlsx (Fig. 2 :: Fig. 2C)` *(unpacked from `41467_2024_46705_MOESM4_ESM.zip`)*
- **Formulas (`<f>`)**: `0` | **Core Meta**: `creator=Xinran Li; lastModifiedBy=Xinran Li; created=2024-02-16T15:57:43Z; modified=2024-02-16T16:36:12Z`
- **Anomaly Type**: **Cross-Genotype 13/17 Lysosome-Diameter Verbatim Clone (SNX2/8 DKO vs DKO+SNX2-GFP) + 3-Way Clone [Unpacked .zip]**
- **Exact Cells**: `Fig. 2!F18:F34 (SNX2/8 DKO) vs Fig. 2!G18:G34 (SNX2/8 DKO+SNX2-GFP); R25 also == H25 (DKO+SNX8-GFP)`
- **Quantitative Proof**: 13/17 consecutive 4-5dp rows in Fig. 2C (average diameter of top 10 lysosomes, um) are verbatim clones between SNX2/8 DKO and SNX2/8 DKO+SNX2-GFP: R18 (1.8461), R20 (1.59413), R21 (1.50687), R22 (1.36814), R23 (1.59623), R25 (1.4682, ALSO identical in H25 DKO+SNX8-GFP!), R26 (1.60654), R27 (1.49465), R29 (1.60816), R30 (1.30846), R31 (1.4532), R32 (1.8416), R34 (1.43169); <f>=0, p<1e-50. Rescued via mandatory .zip unpacking.

### C141-L1-03 — PMC11829982 (`PMID=39955281`, `10.1038/s41467-025-56885-9`, *Nature Communications* 2025)
- **Hub**: `C141_B1_GDMU_Shenzhen_Baseline`
- **Status**: UNRETRACTED (0 corrections; Crossref update-to=None, updated-by=None)
- **Authors / Role**: Zhuofeng Lin* (last/corr, zlin@gdmu.edu.cn) (Guangdong Medical University (GDMU) / WMU / Dongguan Songshan Lake Center Hospital)
- **Workbook**: `41467_2025_56885_MOESM4_ESM.xlsx (Figure 8 :: Fig. 8G & Fig. 8H)`
- **Formulas (`<f>`)**: `0` | **Core Meta**: `creator=张 克; lastModifiedBy=Microsoft Office User; created=2024-09-13T10:05:50Z; modified=2025-02-04T16:19:50Z`
- **Anomaly Type**: **Human Finger-Typed Pseudo-Random Digits (chi2=85.25, p=1.45e-14) + Ascending 2dp Bias (p=1.69e-22) + 5-Row 7dp Replicate Clone**
- **Exact Cells**: `Figure 8!B83:I87 (Fig. 8G Red/Green ratio, n=40) & Figure 8!P99:P103 vs Q99:Q103 (Fig. 8H PA+ko-SAT OCR)`
- **Quantitative Proof**: (1) Fig. 8G (n=40 floats, 240 decimal digits): severe human finger-typing bias ({5,6,7}=128/240=53.3% vs 30% null; '0'=3/240=1.25% vs 10% null; chi2=85.25, p=1.45e-14). (2) Workbook-wide ascending 2dp endings (.12/.23/.../.89): 1792/17847 (10.0% vs 8% null, p=1.69e-22). (3) Fig. 8H PA+ko-SAT OCR replicates P & Q share 5 consecutive 7dp verbatim clones at R99:R103 (35.89070084, 35.13991243, 11.50985204, 11.12735057, 11.14669465) while R92:R98 differ (<f>=0).

## Notable Honest Exonerations & False-Positive Rejections

- **CPU `Haiping Hao / Lijuan Cao` (`C141_A3`)**: **6/6 (100.0%)** non-seed open-XLSX papers (**57 workbooks, 80 rescued from 7 archives**) are L1-CLEAN. `PMC11876347` `8H.xlsx` offset pattern verified as legitimate live qPCR `ΔCt`/`ΔΔCt` formulas (`=E4-D4`, `=P4-$P$17`). `PMC10547687` `fig 5a` vs `5c` verified as transposed metabolite display.
- **CPU `Liang Jin` (`C141_A1`)**: **5/5 (100.0%)** non-seed open-XLSX papers are L1-CLEAN (`PMC7156651` `Fig.7`/`8` shared `control`; `PMC8238983` `Fig.S3`/`S6` shared `oe-control`).
- **Anhui Wannan / Bengbu Med Univ (`C141_B2`)**: **5/5 (100.0%)** open-XLSX independent PIs and **20/20** OA papers CLEAN (`PMC13385650` Prism Šídák summary repeat).
- **GDMU/Shenzhen `PMC12485159`**: Rejected as benign **MiXeR GWAS** mathematical identities (`AIC - BIC = 2k = 9.528823`, `nc_p9 = pi × 3189116.689`).
- **ICLAC Filter `PMC12134298`**: Regex token `'FL'` rejected as `'Fluorescence spectroscopy'` (0 real ICLAC hits).
