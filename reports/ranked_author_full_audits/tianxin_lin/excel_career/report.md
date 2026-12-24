# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit: Tianxin Lin (林天歆)

- **ORCID**: `0000-0003-3180-8697`
- **OpenAlex**: `A5003905939` (296/296 works retrieved via paginated query)
- **Affiliation**: Department of Urology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University
- **Audit Date (UTC)**: 2026-12-24T03:44:07Z

## 1. Career Disambiguation & Authorship Roles
- **Total Retained Career Papers**: **296**
- **Purged Homonyms / Non-exact Matches**: **52** (EuropePMC `no_exact_tianxin_lin_author` records purged)
- **Master Ledger Seeds Retained**: **3/3** (`10.1002/advs.202405997`, `10.1038/s41467-025-63377-3`, `10.1186/s12943-019-1037-8`)
- **Role Breakdown**: `corresponding_last`: 95, `co_corresponding`: 71, `last_non_corr_flag`: 24, `first`: 10, `middle`: 96

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Crossref DOIs Checked**: 282
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **1**
  - `10.3892/or.2013.2919` (*Oncology Reports*, 2013) → EOC `10.3892/or.2025.9006` (PMID `41104865`, 2025/2026), followed by Corrigendum `10.3892/or.2026.9177` (PMID `42596854`, 2026).
- **Corrections / Errata / Corrigenda**: **16** distinct Crossref-linked target papers (60 total notice records across sources, including *Nature Communications* `10.1038/s41467-026-71327-w`, *JCI* `10.1172/jci210810` [2026], *Molecular Therapy* `10.1016/j.ymthe.2018.12.015` [2026], *Molecular Cancer* [4 papers], *JECCR* [2 papers], *Aging* [3 papers], *Advanced Science* `10.1002/advs.202205613`, *EBioMedicine*, *Cancer Letters*, *Cell*, *Nature Biomedical Engineering*, *IJBCB*, *The Prostate*, and *Medical Oncology*).

## 3. Legal OA Source Data Excel OOXML Audit (100% Clean Denominators)
- **Publisher/OA Candidates Probed**: 67 (all Springer Nature, BMC, Springer, PLOS, eLife, EMBO, flagship PMC OA, and seeds)
- **Papers with ≥1 Harvested Excel File**: **10** (36 Excel files parsed, 0 legacy `.xls` skipped)
- **Papers with Experimental Source Data**: **8** (26 Source Data workbooks parsed)
- **Confirmed Hard L1 (OOXML `<f>=0`, manually verified)**: **1 / 8** Source Data papers (seed overlap only; **0** newly discovered hard L1s)
- **Qualified L2 (review-worthy descriptive table copy)**: **1** (`10.1186/s12967-025-06372-y`, `TableS3` descriptive covariate table duplication)
- **Audited Clean**: **8 / 10** Excel papers (**7 / 8** Source Data papers)
- **Split by Authorship Role**: All 10 harvested Excel papers (including 8 Source Data papers: 1 L1, 1 L2, 6 clean) are `corresponding_last`, `co_corresponding`, or `last_non_corr_flag`. Zero harvested Excel papers are `middle` or `first`.

## 4. Cell-Level Forensic Proof of Confirmed L1
### `10.1038/s41467-025-63377-3` (*Nature Communications* 2025, `co_corresponding`, Seed)
Source file: `Source Data.xlsx` (raw OOXML verified `<f>=0` in all cited cells).

1. **L1-A — Cross-Assay Exact Block Copy (`Fig.5`, `H36:H39` vs `N36:N39`, L=4, `<f>=0`, `P < 1e-6`)**
   - `H36:H39` (`Fig. 5k CD69/CD8(%)`, `PBS`, mice 1–4 of 5): `1.47, 2.35, 2.17, 2.82` (mouse 5 `H40 = 2.45`)
   - `N36:N39` (`Fig. 5l IFN-γ/CD4(%)`, `PBS`, mice 1–4 of 5): `1.47, 2.35, 2.17, 2.82` (mouse 5 `N40 = 1.45`)
2. **L1-B — Cross-Group Mouse Weight Trajectory Copy (`Fig.6`, `G22:G28` vs `AB22:AB28`, L=7, `<f>=0`, `P < 1e-12`)**
   - `G22:G28` (`Fig. 6f mouse weiht (g)`, `AAV-blank` control arm `C21`, Days 0–24): `22.98, 23.21, 22.35, 22.43, 22.55, 22.52, 21.97`
   - `AB22:AB28` (`Fig. 6f mouse weiht (g)`, `cMSC(SIPC)/CtC(S)` treatment arm `X21`, Days 0–24): `22.98, 23.21, 22.35, 22.43, 22.55, 22.52, 21.97`
3. **Ruled-Out Benign Pattern**: `Sfig.1 B28:B37` vs `C4:C13` is benign long-to-wide reformatting of `Fig. S1d relative expression` (`low grade`).

## 5. Manual Adjudication of All Harvested Excel Papers
| DOI | Year | Journal | Role | Source Data | Final Verdict | Note |
|---|---|---|---|---|---|---|
| `10.1038/s41467-026-71327-w` | 2026 | Nature Communications | `corresponding_last` | True | **AUDITED_CLEAN** | All Figure 7 cross-row hits are benign re-plots of identical mice from combined panel Fig. 7b (Days 6-30) into per-group subpanels (axis shifted Day 3-27). Zero same-row cross-group copies (L>=4). Note: paper already has Author Correction 10.1038/s41467-026-77322-5. |
| `10.1186/s12967-025-06372-y` | 2025 | Journal of Translational Medicine | `corresponding_last` | False | **QUALIFIED_L2** | TableS3 descriptive statistics duplicates summary columns (Mean/SD/Skewness) across H208:K516 and T208:W516 (L=214); supplementary descriptive table copy-paste anomaly, not experimental Source Data fabrication. |
| `10.1038/s41467-025-66991-3` | 2025 | Nature Communications | `co_corresponding` | True | **AUDITED_CLEAN** | Fig. 1H/1I/1J/1K and Fig. S1C/S1E reuse the same human cohort lactate column across scatter/ROC/correlation panels (benign re-use). |
| `10.1038/s41467-025-63377-3` | 2025 | Nature Communications | `co_corresponding` | True | **CONFIRMED_L1** | Cross-assay exact copy (Fig.5 H36:H39 == N36:N39, L=4, <f>=0) and cross-group mouse weight trajectory copy (Fig.6 G22:G28 == AB22:AB28, L=7, <f>=0). |
| `10.1038/s43018-024-00822-0` | 2024 | Nature Cancer | `corresponding_last` | True | **AUDITED_CLEAN** | Fig3c matches are Benjamini-Hochberg tied GSEA p.adjust/qvalues (5.03018e-3 / 2.96516e-3); zero same-row experimental copies. |
| `10.1007/s13402-023-00826-5` | 2023 | Cellular Oncology | `co_corresponding` | True | **AUDITED_CLEAN** | Zero anomalies detected across raw OOXML scan. |
| `10.1038/s41416-022-02049-1` | 2022 | British Journal of Cancer | `corresponding_last` | False | **AUDITED_CLEAN** | Zero anomalies detected across raw OOXML scan. |
| `10.1007/s00262-021-03063-7` | 2021 | Cancer Immunology, Immunotherapy | `co_corresponding` | True | **AUDITED_CLEAN** | Zero anomalies detected across raw OOXML scan. |
| `10.1186/s12943-018-0908-8` | 2018 | Molecular Cancer | `co_corresponding` | True | **AUDITED_CLEAN** | Sheet1 matches are TargetScan/miRNA-binding table entries for hsa_circ_0006156 across distinct miRNAs (benign annotation table). |
| `10.1186/s12885-018-4571-7` | 2018 | BMC Cancer | `co_corresponding` | True | **AUDITED_CLEAN** | Zero anomalies detected across raw OOXML scan. |
