# Rank 62: Pengfei Tu (屠鹏飞) — Modality 1 Career Disambiguation, Official Notices & Source Data Excel OOXML Audit

- **Affiliation**: School of Pharmaceutical Sciences, Peking University / Beijing University of Chinese Medicine
- **Identifiers**: ORCID `0000-0003-3553-1840` | OpenAlex `A5004244911`
- **Career Denominator**: **`859`** disambiguated papers (from `900` merged candidates; **`41`** purged homonyms where author was absent in PubMed XML).
- **Role Breakdown**: `last_or_corresponding = 383`, `middle = 465`, `first = 11`.
- **Identifiers Coverage**: DOI `816`, PMID `859`, PMCID `154`.
- **Known Seeds Verified**: 3/3 present (`10.1021/acscentsci.2c00107` [last, 2022], `10.3389/fphar.2021.642480` [middle, 2021], `10.18632/aging.102240` [middle, 2019]).

## 1. Full-Career Official Notices (Crossref + PubMed)

- Crossref API checked **`816`** DOIs (`598` HTTP 200); PubMed XML checked **`859`** papers.
- **Retracted Original Papers**: **`2`** (both `last_or_corresponding`!):
  1. `10.1016/j.biopha.2024.117113` (*Biomedicine & Pharmacotherapy*, 2024, `last_or_corresponding`) — **Retracted 2026** (`10.1016/j.biopha.2026.119453`, *sinometumine E*).
  2. `10.2147/ijn.s113882` (*International Journal of Nanomedicine*, 2016, `last_or_corresponding`) — **Retracted May 2024** (`10.2147/ijn.s476443`).
- **Expressions of Concern**: **`0`**.
- **Corrected Original Papers (Corrigenda / Author Corrections)**: **`8`** (notice a pronounced **2024–2026** wave):
  - `10.1002/cbic.202200038` (2022, *Chembiochem : a European journal of chemical biology*, `last_or_corresponding`) -> notice(s): `10.1002/cbic.202400766`
  - `10.1016/j.apsb.2021.01.011` (n/a, *Acta pharmaceutica Sinica. B*, `middle`) -> notice(s): `10.1016/j.apsb.2024.02.013`
  - `10.1016/j.canlet.2023.216364` (2023, *Cancer letters*, `last_or_corresponding`) -> notice(s): `10.1016/j.canlet.2025.217533`
  - `10.1016/j.colsurfb.2015.05.056` (2015, *Colloids and surfaces. B, Biointerfaces*, `last_or_corresponding`) -> notice(s): `10.1016/j.colsurfb.2024.113935`
  - `10.1016/j.ejpb.2016.11.033` (2017, *European journal of pharmaceutics and biopharmaceutics : official journal of Arbeitsgemeinschaft fur Pharmazeutische Verfahrenstechnik e.V*, `last_or_corresponding`) -> notice(s): `10.1016/j.ejpb.2024.114273`
  - `10.1016/j.jep.2019.112336` (2020, *Journal of ethnopharmacology*, `middle`) -> notice(s): `10.1016/j.jep.2024.119265`
  - `10.1016/j.phytochem.2018.03.009` (2018, *Phytochemistry*, `middle`) -> notice(s): `10.1016/j.phytochem.2019.04.009`
  - `10.1038/s41392-020-00447-6` (2021, *Signal transduction and targeted therapy*, `last_or_corresponding`) -> notice(s): `10.1038/s41392-021-00533-3`, `10.1038/s41392-025-02218-7`

## 2. Legal OA Source Data Excel & Raw OOXML Forensics

- **PMCIDs Inspected**: `154` (`107` JATS XML retrieved OK; `47` blocked by NCBI SSL EOF / HTTP 429 from R2).
- **PMCIDs Listing Excel/Zip in JATS XML**: `24` (`9` MDPI `.zip` archives checked & contained no Excel files; `7` papers incl. seed `PMC9413439` blocked by host/SSL on R2).
- **Downloaded & Scanned (Raw OOXML + Full-Width Proteomics Check)**: **`8` papers / `33` workbooks / `105` sheets**.
- **New Hard-Core Excel L1 Hits**: **`0`** (`5` raw heuristic flags all ruled out as benign under 0% FP triage):
  - `PMC13365430` (`10.1038/s41467-026-72779-w`, 2026 *Nat Commun*, 16 workbooks): `MOESM20` has benign MaxQuant summary duplicates, SPR baseline repeats, reused single-cell barcode `Tpi1` column (`Fig 8C` vs `Fig 8G`), and `3,753` `<f>` tags (shared `T.TEST`/`-LOG` formulas in `sheet3.xml`).
  - `PMC11751479` (`10.1038/s41467-025-56243-9`, 2025 *Nat Commun*, 5 workbooks): `MOESM8` shared reaction time/temp/pH x-axes (`col_2 == col_10`).
  - `PMC8764113` (`10.1038/s41467-022-27971-z`, 2022 *Nat Commun*, 1 workbook): `Fig.3c and 3d` flagged columns are `X(Minutes)` retention-time axes with `+0.002 min` stacked-plot offset; `Y(Counts)` intensities are distinct.
  - `PMC8894386` (`10.1038/s41467-022-28799-3`, 2022 *Nat Commun*, 4 workbooks): `MOESM6` SNV `Start_Position == End_Position` & tiny p-value absolute-tolerance triggers.
  - `PMC5911474` (`10.3389/fphar.2018.00370`, 2018 *Front Pharmacol*, 1 workbook): benign repeated theoretical `calc. pI`.
- **Pre-existing Excel Seed (NOT re-counted as new)**: `10.1021/acscentsci.2c00107` (`PMC9413439`, 2022 *ACS Central Science*, `last_or_corresponding`) — previously audited in master ledger (`C27`: `oc2c00107_si_004.xlsx` `CuB3` 243/246 and `Ctrl3` 207/248 symmetric midpoints).

## 3. Blocked OA Excel Papers (Transparent Denominator Disclosure)

- `PMC12747546` / `10.1002/imt2.70089` (2025, *iMeta*, `middle`): 1 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
- `PMC11413663` / `10.1016/j.apsb.2024.04.029` (2024, *Acta pharmaceutica Sinica. B*, `middle`): 1 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
- `PMC10786347` / `10.3389/fimmu.2023.1282996` (2023, *Frontiers in immunology*, `middle`): 3 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
- `PMC9977500` / `10.1172/jci.insight.164793` (2023, *JCI insight*, `middle`): 5 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
- `PMC9413439` / `10.1021/acscentsci.2c00107` (2022, *ACS central science*, `last_or_corresponding`): 5 listed file(s) — Known seed (ACS Central Science L1 in master ledger cluster C27; oc2c00107_si_004.xlsx)
- `PMC9040018` / `10.1016/j.gpb.2020.06.023` (2021, *Genomics, proteomics & bioinformatics*, `middle`): 16 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
- `PMC5974172` / `10.3389/fphar.2018.00514` (2018, *Frontiers in pharmacology*, `middle`): 1 listed file(s) — Host/SSL blocked from R2 (NCBI SSL EOF / Elsevier / Frontiers / JCI / Wiley).
