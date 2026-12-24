# Rank 94 — Bin Li (SJTU Shanghai Institute of Immunology) — Modality 1 Audit Report

- **Target**: Bin Li (ORCID `0000-0002-7640-8884`; OpenAlex `A5108140630`), FOXP3/Treg immunology PI (SJTU School of Medicine / Shanghai Institute of Immunology, Tongji Univ., formerly Institut Pasteur of Shanghai CAS & UPenn Mark Greene lab)
- **Homonym Firewall**: Strictly purged **11** Rank-89 Soochow Univ./orthopedics/titanium-implant collisions (including retracted *Sci Rep* `10.1038/srep42707` / `10.1038/s41598-021-88664-z`), **49** other homonyms, **6** non-biology SJTU dept papers, and **235** non-Bin-Li initial collisions. QC restored **1** genuine SJTU-SII paper (`PMID 38952265`, `10.1093/jleuko/qiae148`) that held a secondary Guanghua Hospital orthopedics affiliation.
- **OpenAlex Note**: OpenAlex API returned HTTP 429 from R2; career construction was anchored on ORCID Public API (169 works) + PubMed XML (518 candidate records) + Crossref.

## 1. Clean Career Denominators
- **Verified primary papers**: **214** (`129` with PMCID, `210` with DOI)
- **Authorship roles**: `corresponding_last=66`, `co_corresponding=91`, `first=7`, `middle=50`
- **Career eras**: `SJTU_Tongji_IPS_China=197`, `UPenn_US=17`
- **Seed DOIs retained**: `10.1038/s41467-023-44391-9` (Source Data Excel), `10.15252/embr.202050308` (Primer BLAST seed)

## 2. Official Notices Audit (Exact Author Match in PubMed XML + Crossref)
- **Retractions**: **0** | **Expressions of Concern**: **0** | **Corrections/Errata**: **9 notices across 8 unique primary papers**

| Year | Journal | Primary DOI | Role | Notice Type | Notice DOI |
|---:|---|---|---|---|---|
| 2025 | Nat Metab | `10.1038/s42255-025-01347-1` | co_corresponding | Correction/Erratum | `10.1038/s42255-026-01608-7` |
| 2024 | J Clin Invest | `10.1172/jci178079` | corresponding_last | ErratumIn | `10.1172/jci191305` |
| 2024 | Cell Oncol (Dordr) | `10.1007/s13402-024-00947-5` | co_corresponding | Correction/Erratum | `10.1007/s13402-026-01208-3` |
| 2023 | Nat Aging | `10.1038/s43587-023-00428-8` | middle | Correction/Erratum | `10.1038/s43587-026-01184-1` |
| 2022 | J Immunother Cancer | `10.1136/jitc-2021-004037` | corresponding_last | Correction/Erratum | `10.1136/jitc-2021-004037corr1` |
| 2019 | J Clin Endocrinol Metab | `10.1210/jc.2018-01626` | co_corresponding | ErratumIn | `10.1210/clinem/dgz154` |
| 2017 | PLoS Pathog | `10.1371/journal.ppat.1006773` | corresponding_last | Correction/Erratum | `10.1371/journal.ppat.1009359` |
| 2017 | PLoS Pathog | `10.1371/journal.ppat.1006773` | corresponding_last | Correction/Erratum | `10.1371/journal.ppat.1007037` |
| 2015 | J Biol Chem | `10.1074/jbc.m115.661611` | corresponding_last | Correction/Erratum | `10.1074/jbc.a115.661611` |

## 3. Legal OA Source Data Excel OOXML Forensics
- **Eligible OA papers probed**: `148` | **Papers with Source Data Excel**: **`11`** | **Total workbooks scanned**: **`112`**
- **Verdict breakdown**: `L1=1` (seed), `L2=1` (net-new), `L3=1` (minor reporting/annotation, middle author), `CLEAN=8/11` (`72.7%`)

| Year | Journal | DOI | Role | Workbooks | Total `<f>` | Tier | Verdict Summary |
|---:|---|---|---|---:|---:|---|---|
| 2026 | Nat Commun | `10.1038/s41467-026-70867-5` | middle | 1 | 65 | **CLEAN** | Raw-header inspection cleared all 15 automated alerts in 41467_2026_70867_MOESM4_ESM.xlsx (middle author): Fig.S11a explicitly labels the sh... |
| 2026 | Cell Mol Immunol | `10.1038/s41423-025-01383-7` | middle | 2 | 0 | **CLEAN** | All 2 Source Data workbooks passed OOXML forensic checks with 0 alerts, 0 comments, and 0 hidden sheets.... |
| 2026 | Br J Cancer | `10.1038/s41416-026-03637-1` | co_corresponding | 1 | 0 | **L2** | Net-new supplementary workbook packaging defect in 41416_2026_3637_MOESM2_ESM.xlsx (workbook_total_formulas=0, target_range_formulas=0). She... |
| 2025 | Nat Metab | `10.1038/s42255-025-01347-1` | co_corresponding | 13 | 0 | **CLEAN** | All 13 Source Data workbooks clean; the sole automated alert in MOESM9 (Fig 4e vs Fig 4f, col A) is the shared "Time (minutes)" axis. Note: ... |
| 2025 | Nat Immunol | `10.1038/s41590-024-02059-6` | middle | 30 | 206 | **L3** | Minor bioinformatics artifacts across 30 workbooks (middle author, pos 27/32). In MOESM21 ("Fig. 5l") and MOESM23 ("Fig. 7i"), the "p.adjust... |
| 2024 | Nat Cancer | `10.1038/s43018-024-00858-2` | co_corresponding | 18 | 0 | **CLEAN** | All 18 Source Data workbooks passed OOXML forensic checks with 0 alerts, 0 comments, and 0 hidden sheets.... |
| 2024 | Nat Immunol | `10.1038/s41590-024-01912-y` | co_corresponding | 14 | 0 | **CLEAN** | All 14 Source Data workbooks passed OOXML forensic checks with 0 alerts, 0 comments, and 0 hidden sheets.... |
| 2024 | Nat Commun | `10.1038/s41467-024-46047-8` | middle | 1 | 232 | **CLEAN** | All 1 Source Data workbooks passed OOXML forensic checks with 0 alerts, 0 comments, and 0 hidden sheets.... |
| 2024 | Nat Commun | `10.1038/s41467-023-44391-9` | corresponding_last | 1 | 40 | **L1** | Confirmed cross-panel single-mouse tumor curve duplication AND identified an additional cross-group WT/cKO value swap in 41467_2023_44391_MO... |
| 2023 | Nat Aging | `10.1038/s43587-023-00428-8` | middle | 17 | 1199 | **CLEAN** | All 17 Source Data workbooks clean; the sole automated alert in MOESM5 (Fig_1b, B11:C13 vs B107:C109) reflects discretized log2(normalized c... |
| 2022 | Nat Metab | `10.1038/s42255-022-00575-z` | co_corresponding | 14 | 0 | **CLEAN** | All 14 Source Data workbooks passed OOXML forensic checks with 0 alerts, 0 comments, and 0 hidden sheets.... |

### Detailed Priority & Qualified Findings
- **L1 — `10.1038/s41467-023-44391-9` (*Nat Commun* 2024, `corresponding_last`, Seed Confirmed + Expanded)**:
  - **A. Cross-panel single-mouse tumor curve duplication**: `Figure6` (`Fig. 6e`, `WT6`, `I39:I43`, labeled Day 9/11/15/19/23) exactly matches `Supplementary Figure9` (`Sup Fig. 9g`, `WT3`, `E40:E44`, labeled Day 7/11/15/19/23): `[24.69, 156.19, 597.34, 644.68, 800.79]`. All other mice in both cohorts differ.
  - **B. Net-new WT/cKO DP cell-number swap**: `Supplementary Figure2` vs `Supplementary Figure7` (`Sup Fig. 7b`): `WT2` and `WT4` match across all 4 subsets (shared control), whereas `Sup Fig. 7b` `WT1 DP = 6.854545` and `WT3 DP = 6.116667` match `Sup Fig. 2` **`cKO4 DP`** and **`cKO3 DP`** respectively, while `DN`, `SP CD4`, and `SP CD8` still match `Sup Fig. 2` `WT1`/`WT3`. Target cells are hardcoded (`target_range_formulas=0`, `workbook_total_formulas=40`).
- **L2 — `10.1038/s41416-026-03637-1` (*Br J Cancer* 2026, `co_corresponding`, Net-New Packaging Defect)**:
  - In `41416_2026_3637_MOESM2_ESM.xlsx` (`workbook_total_formulas=0`), `Table S16` (*Macrophage cluster DEGs*) and `Table S19` (*IC_aggregate cluster DEGs*) are **100% identical across all 1,669 data rows and 6 columns** (`COL1A1` through `FABP1`), indicating a supplementary table overwrite/packaging error.
- **L3 — `10.1038/s41590-024-02059-6` (*Nat Immunol* 2025, `middle`, Minor Reporting Note)**:
  - `MOESM21` (`Fig. 5l`) and `MOESM23` (`Fig. 7i`) duplicate `pvalue` verbatim into `p.adjust` while `qvalue` is properly adjusted; `MOESM18` (`Fig. 2d`) shows identical expression for overlapping locus pair `JSRP1`/`LOC105372240`.

*Calibrated forensic note: Automated and OOXML checks identify reproducible quantitative anomalies and packaging defects; definitive root-cause determination requires original lab notebooks, raw instrument files, and author responses.*
