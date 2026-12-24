# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit — Wen Liu (刘文)

- **Affiliation**: School of Pharmaceutical Sciences / State Key Laboratory of Cellular Stress Biology, Xiamen University (formerly Sanford-Burnham Xiao-Kun Zhang lab & UCSD Michael G. Rosenfeld postdoc)
- **Verified ORCID**: `0000-0003-3434-4162`
- **OpenAlex Author IDs**: `A5100320351` (primary, heavily polluted with homonyms) + `A5123198418` (2026 XMU split profile)

## 1. Full-Career Disambiguation & Seed Homonym Check
- **Raw unified candidates** (OpenAlex + PubMed union): **`414`**
- **Homonyms & non-articles purged**: **`297`**
- **True peer-reviewed career corpus (2005–2026)**: **`115`**
- **Author role distribution**: `3` first | `59` last/corresponding (`39` last, `56` corresponding) | `53` middle
- **Seed homonym adjudication**:
  - `10.1038/s41419-026-08499-2` (*Cell Death & Disease* 2026): **TRUE WEN LIU** (`Xiamen University`, ORCID `0000-0003-3434-4162`, `is_corresponding=True`, split OpenAlex ID `A5123198418`).
  - `10.3389/fimmu.2026.1921455` (*Frontiers in Immunology* 2026): **HOMONYM PURGED** (`Shandong University / Qilu Hospital`, ORCID `0000-0002-7364-0469`, OpenAlex `A5124109983`).

## 2. Official Notice Census (PubMed + Crossref)
- **Crossref checked**: `109/115` (`6` API errors)
- **Retractions**: **`0`** | **Expressions of Concern**: **`0`** | **Errata / Corrigenda**: **`5`**

| Year | Journal | Target DOI | Notice DOI | Notice Date | What Was Corrected |
|---:|---|---|---|---|---|
| 2011 | Cell | `10.1016/j.cell.2011.08.054` | `10.1016/j.cell.2013.09.024` | 2013-10-10 | Cell 155(2):478 erratum (paywalled full text; metadata verified via PubMed CommentsCorrectionsList + Crossref updated-by). |
| 2012 | Molecular Cell | `10.1016/j.molcel.2012.05.014` | `10.1016/j.molcel.2018.08.024` | 2018-09-06 | Fig. 3C middle panel: accidentally included one extra last lane (SRPK1-51A mutant with no functional impact) due to gel cropping error. |
| 2020 | Advanced Science | `10.1002/advs.202001129` | `10.1002/advs.202509004` | 2025-07-17 | Fig. S8b: representative images for 'TO' and 'TC' groups at 48 h time point were mistakenly duplicated. |
| 2023 | Non-coding RNA Research | `10.1016/j.ncrna.2022.12.004` | `10.1016/j.ncrna.2025.02.002` | 2025-02-11 | Corrigendum notice published (PMID 40124961 / PMC11929946); XML body empty in NCBI efetch (requires publisher PDF). |
| 2022 | Life Metabolism | `10.1093/lifemeta/loac003` | `10.1093/lifemeta/loag036` | 2026-11-30 | Supplementary Fig. S5 panel f: representative H&E image of BAT for 'Cul4b f/y' was wrongly chosen. |

## 3. Legal OA Source Data Excel OOXML Forensics
- **Papers with downloaded legal OA `.xlsx` workbooks**: **`13`** (**`65`** `.xlsx` workbooks scanned via raw `xl/worksheets/*.xml`, `xl/comments*.xml`, and `docProps/core.xml`)
- **Summary**: **`1`** Priority Investigation (`L1`) | **`1`** Prior Seed Qualified | **`11/13` Clean OA Excel Controls** (incl. 5 FP-trap-rejected papers)

### Major NEW Unflagged L1 Findings in *Nature Cancer* 2025 (`10.1038/s43018-025-00958-7`, last + corr)
1. **`MOESM9_ESM.xlsx` (`Fig. 4e` & `Fig. 4f`, `<f>=0`) — NEW**:
   - `Fig. 4e`: **11 exact symmetric `n=2→3` midpoint triplets** (e.g., `1.565224, 1.548942, 1.557082`; `243.7396, 222.5332, 233.1364`; `177.41554, 192.17968, 184.79760`).
   - `Fig. 4f`: **9 exact symmetric `n=2→3` midpoint triplets** (e.g., `L,M,N` DMSO `160.93020 = (156.34078 + 165.51962)/2`; `I,J,K` NFκBi `182.68918 = (183.90904 + 181.46932)/2`) **plus** 4× `3/3` bit-identical `Mock` rows (`DMSO 0.17819436`, `NFκBi 0.1404572`, `NFATi 0.18508042`, `JNKi 0.14730138`).
2. **`MOESM23_ESM.xlsx` (`Extended Data Fig. 8b`, `<f>=0`) — NEW**:
   - Mouse tumor-volume curve **`Col K` (`EGFR CAR-T`) vs `Col AA` (`Anti-PILRα Ab (C21mut)`)**: **5 consecutive days (Days 6, 9, 12, 18, 23) bit-for-bit identical** (`154.638`, `228.2665`, `227.8125`, `389.344`, `539.4632`), Day 15 diff `+0.000008`, while Day 1 (`92.16` vs `107.911`) and Day 27 (`584.7448` vs `601.126`) differ.
3. **`MOESM13_ESM.xlsx` (`Fig. 6m`, `<f>=0`) & `MOESM14_ESM.xlsx` (`Fig. 7f`, `<f>=0`) — REVERIFIED**:
   - Exact `+100,000` / `+110,000` / `+986` / `+17,268` / `+47,000` integer offsets preserving 4-decimal-place `.6667/.3333/.583/.711` mantissas across distinct antibody stains (`CD8`, `IFNγ`, `GzmB`), treatment arms (`Mock` vs `C126`), and figures (`Fig. 6m` vs `Fig. 7f`).

### Per-Paper Excel OOXML Verdicts (`13` Papers / `65` Workbooks)
| Year | Journal | DOI | Role | `.xlsx` | Verdict | Notes |
|---:|---|---|---|---:|---|---|
| 2026 | Signal transduction and targeted therapy | `10.1038/s41392-026-02742-0` | last/corr | 9 | `CLEAN_EXCEL_FP_REJECTED` | 9 xlsx workbooks scanned. Raw alerts cleanly rejected: MOESM5 RGPD5 vs RGPD8 T1177 identical phosphosite row is a benign paralog (FP Trap #9); MOESM6 POLA2 vs AHNAK (HR=1.219e-8, beta=-18.2227) is benign Cox PH complete-separation boundary convergence. (Note: paper still carries separate prior BLAST L1 RAD51 F==R primer error outside Excel scope.) |
| 2026 | Cell death & disease | `10.1038/s41419-026-08499-2` | last/corr | 1 | `CLEAN_EXCEL` | 1 xlsx workbook scanned; 0 Excel anomalies. (Confirmed true Xiamen University Wen Liu ORCID 0000-0003-3434-4162; carries separate prior BLAST L1 IFIT1->IFIT2 primer error.) |
| 2026 | Cell discovery | `10.1038/s41421-026-00888-3` | last/corr | 1 | `CLEAN_EXCEL` | 1 xlsx workbook scanned; 0 anomalies. |
| 2025 | Nature cancer | `10.1038/s43018-025-00958-7` | last/corr | 15 | `L1_PRIORITY_INVESTIGATION` | 4 distinct Source Data workbooks (<f>=0 each, creator=workbook_author_redacted) exhibit severe reproducible anomalies: (1) KNOWN+REVERIFIED MOESM13 Fig. 6m & MOESM14 Fig. 7f: exact +100,000 / +110,000 / +986 / +17,268 / +47,000 integer offsets preserving 4-decimal mantissas (.6667/.3333/.583/.711) across distinct antibodies (CD8, IFNgamma, GzmB), treatment arms, and figures; (2) NEW UNFLAGGED MOESM9 Fig. 4e (11 exact symmetric n=2->3 midpoint triplets) & Fig. 4f (9 exact symmetric n=2->3 midpoint triplets + 4x 3/3 identical Mock rows); (3) NEW UNFLAGGED MOESM23 Extended Data Fig. 8b: 5 consecutive days (Days 6, 9, 12, 18, 23) bit-for-bit identical between Col K ('EGFR CAR-T') and Col AA ('Anti-PILRalpha Ab (C21mut)'), Day 15 diff = +0.000008, while Day 1 and Day 27 differ completely. |
| 2024 | Cellular and molecular life sciences : CMLS | `10.1007/s00018-024-05172-9` | last/corr | 6 | `CLEAN_EXCEL_FP_REJECTED` | 6 xlsx workbooks scanned. MOESM7 RNA-seq table duplicate rows reflect standard identical low/filtered-count edgeR/DESeq2 outputs (FP Trap #4), not manual fabrication. |
| 2022 | Nature communications | `10.1038/s41467-022-34209-5` | middle | 1 | `CLEAN_EXCEL_FP_REJECTED` | 1 xlsx workbook scanned (total_f=2,182). Fig. 5 / Supp Fig. 5 identical columns (0.14, 1.16, 2.18, 2.22...) are benign x-axis/coordinate grids (FP Trap #5). |
| 2022 | Molecular cancer | `10.1186/s12943-022-01539-3` | last/corr | 5 | `CLEAN_EXCEL` | 5 xlsx workbooks scanned; 0 anomalies. |
| 2021 | Nature communications | `10.1038/s41467-021-21963-1` | last/corr | 12 | `PRIOR_SEED_QUALIFIED_RECHECK` | 12 xlsx workbooks scanned. MOESM10 ('Raw data for hnRNPA1', total_f=6) shows identical normalized columns Q vs S across 51 rows (likely duplicated display/calculation column) and R10 vs R19 both belong to P09651 (hnRNPA1). Retains prior seed status for Supplementary Data 7 manual MS-spectrum review; no new independent synthetic offset/midpoint found. |
| 2021 | Nature communications | `10.1038/s41467-021-25202-5` | last/corr | 7 | `CLEAN_EXCEL_FP_REJECTED` | 7 xlsx workbooks scanned. MOESM10 Fig. 6b repeated column 'FC (S2 vs S1)' and Fig. 5c '0 uM' control row are benign shared baseline controls (FP Trap #1). MOESM7 contains 4 benign clinical cause-of-death comments (anonymized, no fabrication note). |
| 2021 | Theranostics | `10.7150/thno.45302` | last/corr | 3 | `CLEAN_EXCEL` | 3 xlsx workbooks scanned; 0 anomalies. |
| 2020 | Communications biology | `10.1038/s42003-020-0983-4` | middle | 2 | `CLEAN_EXCEL_FP_REJECTED` | 2 xlsx workbooks scanned. MOESM3 ('SRPK1 wt tryp peptide') repeated floats (17.92, 28.57, 31.96...) are mass-spectrometry peptide/ion values (FP Trap #4/#5). |
| 2020 | Theranostics | `10.7150/thno.39241` | last/corr | 3 | `CLEAN_EXCEL` | 3 xlsx workbooks scanned; 0 anomalies. |
| 2018 | Nature communications | `10.1038/s41467-018-06968-7` | middle | 0 | `CLEAN_EXCEL` | 2 xlsx workbooks scanned; 0 anomalies. |

> **Coverage Note**: `20+` additional OA PMC papers (including `10.1002/advs.202206663`, `10.1073/pnas.2607452123`, `10.1371/journal.pbio.3003729`, `10.15252/embj.2022112408`, and `10.1158/1078-0432.ccr-22-3836`) declare `.xlsx` supplements in PMC XML, but returned HTTP 404/403 on legacy PMC `bin/` and `oa.fcgi` endpoints from R2; zero paywall bypasses were attempted.
> **PII & Ethics Note**: Clinical cause-of-death Excel comments in `10.1038/s41467-021-25202-5` (`MOESM7`) were confirmed benign and fully anonymized; zero owner/patient PII or server credentials appear in this report.
