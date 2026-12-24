# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Yong Tian (田勇)

- **Subject**: Yong Tian (田勇), Institute of Biophysics, Chinese Academy of Sciences (中国科学院生物物理研究所)
- **ORCID**: `0000-0002-8790-1148` | **OpenAlex**: `A5006758650`
- **Verified Prior Training**: Postdoctoral Fellow, St. Jude Children's Research Hospital, Memphis, TN (July 2002 – December 2008); joined IBP CAS in 2009.
- **ORCID Research Focus**: Gene editing & laboratory animal models (`gene editig`, `laboratory animal`).
- **Audit Scope**: Full career (`2004–2026`), PubMed + Crossref official notice census, and legal Open-Access Source Data Excel raw OOXML (`xl/worksheets/*.xml`) forensics.
- **Ranking Reference**: Listed at `overall_rank: 28` (`batch_number: 5`) in [author_ranking_batches_of_5.csv](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/author_ranking_batches_of_5.csv) with 4 confirmed L1 seeds (`l=0` last-author, `c=4` corresponding).

---

## 1. Executive Summary

| Metric | Value |
|---|---|
| Raw unique candidates (OpenAlex + PubMed + ORCID API) | 214 |
| Homonyms purged (incl. 2 St. Jude conference abstracts) | 143 |
| **True career corpus (primary + review)** | **69** (59 IBP CAS `2012–2026` + 10 St. Jude `2004–2009`) |
| Notice records separated in IBP CAS corpus | 2 (`total ledger rows = 71`) |
| IBP CAS authorship stratification | **34** with Zusen Fan · **9** independent Yong Tian last-author (no Fan) · **16** other non-Fan collaborations |
| Confirmed L1 seeds (all 4 co-corresponding w/ Zusen Fan last) | 4 (2 re-verified verbatim XML; 1 `MOESM3` blots only; 1 non-Excel BLAST) |
| Official **Retractions / EOC** | **0 / 0** |
| Official **Confirmed Author Corrections / Errata** | **3** (plus **1 rejected PubMed mislink**) |
| Legal OA Nature/Springer Excel papers audited verbatim | **9** (**26** `.xlsx` OOXML workbooks; 3 PMC-gated *NAR* zips noted unaudited) |
| **New non-seed L1 Excel papers discovered** | **1** (`10.1038/s41467-019-11274-x`, *Nat Commun* 2019, **Yong Tian first author 1/21**) |
| Clean non-seed Nature Excel controls | **6 / 7** (`10.1038/s41467-025-65724-w` independent YT last-author is **1 / 1 clean**) |

### Key Attribution Finding
1. **OpenAlex `A5006758650` is severely homonym-polluted**: OpenAlex lists `ZheJiang Academy of Agricultural Sciences` as last known institution and merges unrelated papers across `Journal of Craniofacial Surgery` (17), `Poultry Science` (5), `British Poultry Science` (4), `Materials Science in Semiconductor Processing` (3), etc. Disambiguation therefore ignored OpenAlex's inherited profile ORCID and relied strictly on the ORCID public API (`42 DOIs / 32 PMIDs`), PubMed per-author ORCID XML, explicit IBP CAS affiliation, and verified St. Jude postdoc history (`2002–2008`).
2. **All 4 confirmed L1 seed papers are Zusen Fan last-author collaborations** on which Yong Tian is a **co-corresponding author**, **not** last author (`0/4` independent).
3. **Crucial New Independent-of-Fan Signal (`10.1038/s41467-019-11274-x`)**: Auditing all 7 non-seed Nature OA Excel papers uncovered **1 new, unretracted, non-seed L1 Source Data Excel anomaly** in a *Nature Communications* (2019) paper where **Yong Tian is FIRST author (`pos 1/21`)**, with Alfred S. L. Cheng and Pengyuan Yang as corresponding authors (**no Zusen Fan**).
4. **Independent Yong Tian last-author record**: His sole accessible independent last-author Nature Source Data paper (`10.1038/s41467-025-65724-w`, *Nat Commun* 2025, `6/6` last, co-corresponding with Fei Zhang) is **clean (0 L1 anomalies across 4 workbooks, 59 formulas)** after rejecting discrete `sqrt(n)` / `1/3` / 2-dp IEEE-754 artifacts.

---

## 2. Seed Attribution Check (Exact Publisher `Correspondence to`)

| Seed DOI | Year / Journal | YT Pos | Last Author | Publisher `Correspondence to` | Excel Audit Status |
|---|---|---|---|---|---|
| `10.1038/s41467-018-03008-2` | 2018 *Nat Commun* | 18/19 | Zusen Fan | Yong Tian or Zusen Fan | Non-Excel L1 seed (Primer/shRNA BLAST); 0 MOESM Excel |
| `10.1038/s41556-018-0194-0` | 2018 *Nat Cell Biol* | 20/21 | Zusen Fan | Yong Tian or Zusen Fan | **Re-verified verbatim**: `MOESM6::Fig.5` WT rows `R3:R7, R9:R11` (8/10 rows, 0 formulas) have exact `C = 1.15 * B` and `D = 0.85 * B` to IEEE-754 machine precision |
| `10.1038/s41467-021-26718-6` | 2021 *Nat Commun* | 11/13 | Zusen Fan | Yanying Wang, Yong Tian, Chengqi Yi or Zusen Fan | Prior confirmed L1 seed; currently hosted `MOESM3_ESM.zip` (12.4 MB) contains 21 uncropped blot JPEGs only (no `.xlsx` inside) |
| `10.1038/s41467-022-32322-z` | 2022 *Nat Commun* | 9/11 | Zusen Fan | Yong Tian, Benyu Liu or Zusen Fan | **Re-verified verbatim**: `MOESM4::Fig. S1!C41:E45 == Fig. S4!C18:E22` (**15/15** sample cells bit-for-bit identical, 0 formulas) |

---

## 3. Official Notice Census (Crossref + PubMed)

- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Confirmed Errata / Author Corrections (`3`)**:
  1. `10.1038/ni.3356` (PMID `26829768`) → Erratum `10.1038/ni0416-469e` (PMID `27002845`, *Nat Immunol* 2016 Apr) — Zusen Fan* collab.
  2. `10.1038/s41422-020-0312-y` (PMID `32367039`) → Correction `10.1038/s41422-020-0352-3` (PMID `32541864`, *Cell Res* 2020 Jul) — Zusen Fan* collab.
  3. `10.1038/s41422-022-00645-7` (PMID `35379903`) → Author Correction `10.1038/s41422-022-00734-7` (PMID `36333466`, *Cell Res* 2022 Dec) — Zusen Fan* collab.
- **Rejected PubMed Mislink (`1`)**:
  - `10.1038/s41422-020-0339-0` (PMID `32451456`) appears under `ErratumIn` for `s41422-020-0312-y` in PubMed only, but actually corrects an unrelated paper (*"Author Correction: N6-methyladenine is incorporated into mammalian genome by DNA polymerase"*). Excluded.

---

## 4. Verbatim OOXML Audit — New Non-Seed L1 Finding

### `10.1038/s41467-019-11274-x` (*Nature Communications*, 2019; Unretracted, No Notice)
- **Authorship**: **Yong Tian (pos 1/21, FIRST author)**; Corresponding authors: **Alfred S. L. Cheng** & **Pengyuan Yang** (no Zusen Fan).
- **Workbooks**: `Source_Data-main.xlsx` (41 sheets, 11 formulas total, 0 in `5B`; `core.xml` creator/lastModifiedBy blank, `created=2015-06-05T18:19:34Z`, `modified=2019-06-02T14:00:08Z`) and `Source_Data-sup.xlsx` (36 sheets, 0 formulas; `modified=2019-04-29T13:58:26Z`).
- **Verbatim Raw `xl/worksheets/sheet30.xml` Evidence (`Source_Data-main.xlsx :: 5B`, 0 formulas)**:
  - **`RAB7` vs `Overlap` — `shCtrl` (4/4 rows exact integer shifts preserving full 4-dp mantissa)**:
    - `A3 = 628.97400000000005` → `G3 = 549.97400000000005` (`Δ = −79.00000000000000`)
    - `A4 = 690.15570000000002` → `G4 = 602.15570000000002` (`Δ = −88.00000000000000`)
    - `A5 = 783.69` → `G5 = 729.69` (`Δ = −54.00000000000000`)
    - `A6 = 593.21900000000005` → `G6 = 498.21899999999999` (`Δ = −95.00000000000000`)
  - **`RAB7` vs `Overlap` — `shNogo-B` (4/4 rows near-exact integer shifts preserving 4-dp mantissa within `≤ 2e-5`)**:
    - `B3 = 630.06200000000001` → `H3 = 34.062010000000001` (`Δ = −595.99999`)
    - `B4 = 487.7824` → `H4 = 21.782399999999999` (`Δ = −466.00000`)
    - `B5 = 528.26549999999997` → `H5 = 59.265520000000002` (`Δ = −468.99998`)
    - `B6 = 738.29319999999996` → `H6 = 48.293210000000002` (`Δ = −689.99999`)
  - **Cross-workbook propagation**: `Source_Data-sup.xlsx :: 5D` (`xl/worksheets/sheet24.xml`, labeled `co-localization area`, 0 formulas) reproduces the exact same 8 `Overlap` floats verbatim in `B2:C5`.
  - **Rejected FP candidates in same paper**: `1D` vs `1F` (354 exact matches) is intentional replotting of the same `Nogo-B` tumor expression vector by survival status; `2K` and `7C` reuse control/marker columns across pairwise scatter plots.

---

## 5. Clean Non-Seed Controls (`6 / 7`) & Unaudited Gated Supplements

| DOI | Year / Journal | Stratum / YT Role | WBs (`.xlsx`) | Verdict & Anti-FP Notes |
|---|---|---|---|---|
| `10.1038/s41467-025-65724-w` | 2025 *Nat Commun* | **Independent YT last (6/6)**, co-corr w/ Fei Zhang | 4 (59 formulas) | **CLEAN_FP_EXCLUDED**: `6.32455532034 = √40`, `4.89897948557 = √24`, discrete `1/3` means, 2-dp IEEE-754 artifacts |
| `10.1038/s41467-020-17944-5` | 2020 *Nat Commun* | With Zusen Fan (10/11, co-corr) | 1 (0 formulas) | **CLEAN_FP_EXCLUDED**: Only 2-dp IEEE-754 artifacts (`1.11`–`1.14`, `2.2`, `4.9`) |
| `10.1038/s41422-022-00645-7` | 2022 *Cell Res* | With Zusen Fan (10/11, co-corr) | 3 (0 formulas) | **CLEAN_WITH_AUTHOR_CORRECTION** (`s41422-022-00734-7`): 0 high-precision Excel anomalies |
| `10.1038/s41421-022-00514-y` | 2023 *Cell Discovery* | Other collab, Lei Gao last (11/14, co-corr) | 1 (0 formulas) | **CLEAN_FP_EXCLUDED**: ChIP/CUT&RUN genomic signal densities (`0.0001`–`0.0004`); 0 shifts/cross-sheet dups |
| `10.1038/s41467-024-51614-0` | 2024 *Nat Commun* | Other collab, Bing Zhu last (9/12, non-corr) | 3 (0 formulas) | **CLEAN_FP_EXCLUDED**: Proteomics MS peptide `m/z` & adduct mass tables |
| `10.1038/s41556-021-00696-9` | 2021 *Nat Cell Biol* | Other collab, Yuanchao Xue last (15/19, non-corr) | 7 (21 formulas) | **CLEAN_FP_EXCLUDED**: RNA-seq/proteomics matrices; `ED Fig. 8b/8c` share one normalized NC triple `[0.965938, 1.001952, 1.032110]` (mean `1.000000`), noted transparently |
| `10.1093/nar/gkac099`, `gkad995`, `gkaf694` | 2022, 2023, 2025 *NAR* | **Independent YT last (7/7)** | 0 (PMC HTML gate) | **SUPP_ZIP_PMC_GATED_UNAUDITED**: Direct PMC `/bin/` links returned HTML interstitials |

---

## 6. Deliverables Index
- [career_ledger.csv](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/yong_tian/excel_career/career_ledger.csv)
- [official_notices.csv](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/yong_tian/excel_career/official_notices.csv)
- [excel_verdicts.json](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/yong_tian/excel_career/excel_verdicts.json)
- [summary.json](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/yong_tian/excel_career/summary.json)
- [report.md](file:///d:/coding/%E8%AE%BA%E6%96%87%E5%AE%A1%E6%9F%A5/reports/ranked_author_full_audits/yong_tian/excel_career/report.md)
