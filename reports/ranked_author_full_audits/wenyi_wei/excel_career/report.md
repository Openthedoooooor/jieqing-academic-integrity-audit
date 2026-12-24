# Modality 1 Audit Report — Rank 64: Wenyi Wei (魏文毅)

- **Institution**: Beth Israel Deaconess Medical Center (BIDMC), Harvard Medical School (Boston, MA, USA)
- **ORCID**: `0000-0003-0512-3811` | **OpenAlex**: `A5005394879` (364 works, 30,470 citations)
- **Seeds**: `10.1038/s41556-023-01170-4`, `10.1038/s41556-025-01610-3`, `10.1038/s41556-026-01926-8`
- **Overseas / Collaborative Context**: US-based PI who entered the master leaderboard via collaborative *Nature Cell Biology* papers with Mainland China labs (e.g., First Affiliated Hospital of Xi'an Jiaotong University, SIOC/CAS, Southwest Hospital/Chongqing).

## 1. Career Disambiguation Summary
- Merged candidates (PubMed + EuropePMC + ORCID + Crossref): **368**
- True primary career corpus (`true_career_corpus_n`): **288** (1998-2026)
- Notice articles separated: **19**
- Purged homonyms: **53** (primarily a separate BIDMC Surgery *Wei Wei* publishing on sepsis/calpain/muscle wasting)
- Preprints excluded: **8**
- Author roles: `{"corresponding_last": 157, "middle": 102, "co_corresponding": 22, "first": 7}`
- Collaboration geography: `{"US_other_intl_collab": 121, "US_China_collab": 138, "China_only": 6, "US_only": 22, "unknown": 1}`
- All 3 seed DOIs confirmed in career ledger (`true`).

## 2. Official Notices Audit (PubMed + Crossref)
- Total notice records in `official_notices.csv`: **56**
- **Retracted papers: 1** — `10.1016/j.molcel.2017.12.024` (*Mol Cell* 2018, *Phosphorylation of EZH2 by AMPK Suppresses PRC2 Methyltransferase Activity and Oncogenic Function*, Wenyi Wei `27/27 corresponding_last`, `US_China_collab`), retracted **2025-08-13** (`10.1016/j.molcel.2025.08.011`), preceded by Erratum `10.1016/j.molcel.2025.07.011` (2025-08-07).
- **Expressions of Concern: 0**
- **Unique papers with Corrections / Errata: 20**

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP)
- Candidate papers probed: **63**
- Papers with legal OA Source Data: **31** (**150** files downloaded, **144** `.xlsx` workbooks parsed)
- **CONFIRMED L1 (0% FP verified): 5** (1 seed + **4 new unflagged**)
- **Audited Clean**: **26** (83.9%) | Benign flags cleared: **12**
- L1 breakdown by role: `{"co_corresponding": 1, "corresponding_last": 3, "middle": 1}`
- L1 breakdown by geography: `{"US_China_collab": 4, "US_other_intl_collab": 1}`

### Confirmed L1 Excel Findings
| DOI | Year | Journal | Seed? | Role | Geography | Workbook / Panel | Category | Verified Evidence |
|---|---|---|---|---|---|---|---|---|
| `10.1038/s41556-025-01610-3` | 2025 | Nat Cell Biol | True | `co_corresponding` | `US_China_collab` | `41556_2025_1610_MOESM19_ESM.xlsx` / Extended Data Figure 1b | `cross_cell_line_and_drug_numeric_duplication` | 24/24 exact 6-7 digit floating-point cell viability (%) values duplicated verbatim between HEK-293T + RSL3 shScr (K6:M13, doses 0–10 uM) and HeLa + IKE shScr (C17:E24, doses 0–100 uM), e.g. 97.85032/100.7166/101.4331 down to 2.786624/0.31847/2.46815. |
| `10.1038/s41467-025-63882-5` | 2025 | Nat Commun | False | `corresponding_last` | `US_other_intl_collab` | `41467_2025_63882_MOESM4_ESM.xlsx` / Sup Fig 8k | `offset_cloned_and_cross_group_duplicated_tumor_volumes` | All 4 treatment groups (PBS, PD-L1, PD-L1 FolTAC, PD-L1/Vista) share identical Day 5 tumor sizes across Mice-1..15 (e.g. 36.78003, 27.13594, 30.09852, 69.83213, 60.64369); within every group, Mice-9..15 equal Mice-1..7 plus an exact +1.00000 arithmetic offset (37.78003, 28.13594, 31.09852, 70.832125, 61.64369, 51.15, 47.1); additionally Day 8 tumor sizes for Mice-10..15 (81.83366, 72.4493, 50.597348, 116.9003, 128.3973, 34.47612) are identical between PD-L1 and PD-L1/Vista. |
| `10.1038/s41467-023-38443-3` | 2023 | Nat Commun | False | `corresponding_last` | `US_China_collab` | `41467_2023_38443_MOESM3_ESM.zip::Source data for bar graph.xlsx` / figure 6g (pancreas) vs figure 6i (small intestine) | `cross_organ_and_drug_numeric_duplication` | 11/11 identical 6-to-12-digit values (including p-value 0.011555681231) duplicated verbatim between figure 6g pancreas Vehicle/MS023 (D12:E17: 0.734583, 2.318013, 0.510535, 0.776799, 0.660069; 4.108932, 3.706788, 5.066939, 3.078615, 9.987175) and figure 6i small intestine PBS/GSK3368715 (D5:E10). |
| `10.1038/s41467-022-28910-8` | 2022 | Nat Commun | False | `middle` | `US_China_collab` | `41467_2022_28910_MOESM4_ESM.xlsx` / FigS4D & FigS8G (Cisp) vs FigS8F (Dox) | `cross_drug_numeric_duplication` | 24/24 identical 10-to-12-digit cell viability values (e.g. 98.737293386, 40.247517291, 32.204042670, 14.604859913) pasted verbatim across both cisplatin (FigS4D C12:H15, FigS8G D17:I20; doses 0/10/20/40) and doxorubicin (FigS8F D26:I29; doses 0/1/2/3). |
| `10.1038/s41556-020-0463-6` | 2020 | Nat Cell Biol | False | `corresponding_last` | `US_China_collab` | `41556_2020_463_MOESM13_ESM.xlsx` / Extended Data Fig. 1f | `hardcoded_stale_group_average_paste` | Group L1 (E4:E17) computes live =AVERAGE(B4:D4), whereas groups M1 (E19:E32) and H1 (E34:E47) contain 28 hardcoded numeric values copied verbatim from L1's Average column (e.g. arginine E19=118868922 vs true M1 mean 114261490.9; E34=118868922 vs true H1 mean 111123060.3; 28/28 cells diverge from B:D mean by >1.0). |

### Seed Papers Status
- **`10.1038/s41556-023-01170-4`** (2023 Nat Cell Biol, `US_China_collab`, `corresponding_last`): **AUDITED_CLEAN** — Seed #1: 16 xlsx parsed, 0 formulas, 0 errors, 0 duplicates; 1 blank author comment ('Daichao Xu:') in MOESM21_ESM.xlsx (benign).
- **`10.1038/s41556-025-01610-3`** (2025 Nat Cell Biol, `US_China_collab`, `co_corresponding`): **CONFIRMED_L1** — 24/24 exact 6-7 digit floating-point cell viability (%) values duplicated verbatim between HEK-293T + RSL3 shScr (K6:M13, doses 0–10 uM) and HeLa + IKE shScr (C17:E24, doses 0–100 uM), e.g. 97.85032/100.7166/101.4331 down to 2.786624/0.31847/2.46815.
- **`10.1038/s41556-026-01926-8`** (2026 Nat Cell Biol, `US_China_collab`, `co_corresponding`): **AUDITED_CLEAN** — Seed #3: 25 xlsx parsed; MOESM5 duplicate column is merged Protein_Mass.x == Protein_Mass.y; MOESM26 duplicate Tscore is same GSE91061 cohort reused from Ext Data Fig 10c to 10d; 8 #N/A missing-value cells (benign).

## 4. Hygiene & Attribution Verification
- Zero remote absolute filesystem paths in synced outputs.
- All email addresses redacted to `[REDACTED_EMAIL]`.
- Every career paper and Excel finding tagged by `collaboration_geography` and `author_role` (with Mainland China co-corresponding institutions recorded where present).
