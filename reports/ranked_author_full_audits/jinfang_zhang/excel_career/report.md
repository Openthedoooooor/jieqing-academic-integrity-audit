# Modality 1 Audit Report — Rank 76: Jinfang Zhang (张金方)

- **Canonical Identity**: Jinfang Zhang (张金方), Medical Research Institute, Wuhan University (武汉大学医学研究院)
- **ORCID**: `0000-0001-8487-6007` | **OpenAlex**: `A5100692119`
- **Verified Career Timeline (ORCID)**:
  - **2019–present**: Professor, Medical Research Institute, Wuhan University (independent PI era)
  - **2015–2018**: Instructor, Department of Pathology, Harvard Medical School (Wenyi Wei lab)
  - **2013–2015**: Post-doctoral Research Fellow, Department of Pathology, Beth Israel Deaconess Medical Center (BIDMC, Wenyi Wei lab)
- **Seeds Retained**:
  - `10.1038/s41467-025-59621-5` (*Nature Communications* 2025, `corresponding_last`, shared w/ **Gang Chen**) — **Retained**
  - `10.1038/s41590-024-02047-w` (*Nature Immunology* 2025, `corresponding_last`, shared w/ **Chengqi Yi** & **Gang Chen**) — **Retained**

## 1. Career Disambiguation Denominators

| Metric | Count |
|---|---:|
| Raw ORCID Public API works | 10 |
| Raw EuropePMC unique records | 201 |
| Raw PubMed E-utilities PMIDs | 70 |
| Merged unique candidates | 201 |
| Purged homonyms / non-target records (incl. CUHK orthopedics & non-bio) | 129 |
| Kept total (incl. notices & preprints) | 72 |
| **Kept primary peer-reviewed papers** | **65** |
| Kept official notice records | 6 |
| Kept preprints | 1 |

### Primary Papers by Author Role
- `co_corresponding`: **1**
- `corresponding_last`: **18**
- `first`: **7**
- `middle`: **39**

### Primary Papers by Career Stage
- `bidmc_wenyi_wei_postdoc`: **30**
- `wuhan_collab_wenyi_wei`: **10**
- `wuhan_independent`: **21**
- `wuhan_shared_gang_chen`: **1**
- `wuhan_shared_seed_gang_chen`: **1**
- `wuhan_shared_seed_yi_and_chen`: **1**
- `wuhan_transition_bidmc_wei`: **1**

### Shared Collaborator Papers (Explicit Attribution)
- **Chengqi Yi (R58) & Gang Chen**: `10.1038/s41590-024-02047-w` (*Nat Immunol* 2025, `corresponding_last`)
- **Gang Chen**: `10.1038/s41467-025-59621-5` (*Nat Commun* 2025, `corresponding_last`); `10.1038/s41467-022-29401-6` (*Nat Commun* 2022, `corresponding_last`)

## 2. Official Notices Audit (Crossref + PubMed)

- **Retractions**: **1 total** (**0** in Wuhan University independent PI era; **1** in earlier BIDMC/Wenyi Wei postdoc era as **middle author**)
- **Expressions of Concern**: **0**
- **Author Corrections / Errata**: **7 total** (**4** in Wuhan University PI era; **3** in earlier BIDMC/Wenyi Wei postdoc era)

| Target DOI | Year | Role | Career Stage | Notice Type | Notice DOI | Notice Date |
|---|---:|---|---|---|---|---|
| `10.1016/j.molcel.2017.12.024` | 2018 | `middle` | `bidmc_wenyi_wei_postdoc` | **RETRACTION** | `10.1016/j.molcel.2025.08.011` | [[2025, 8, 13]] |
| `10.1016/j.molcel.2017.12.024` | 2018 | `middle` | `bidmc_wenyi_wei_postdoc` | **ERRATUM** | `10.1016/j.molcel.2025.07.011` | [[2025, 8, 7]] |
| `10.1073/pnas.2315541121` | 2024 | `corresponding_last` | `wuhan_independent` | **CORRECTION** | `10.1073/pnas.2409669121` | [[2024, 6, 6]] |
| `10.1038/s41467-023-38605-3` | 2023 | `corresponding_last` | `wuhan_collab_wenyi_wei` | **CORRECTION** | `10.1038/s41467-025-61049-w` | [[2025, 6, 20]] |
| `10.1038/s41418-022-00960-x` | 2022 | `middle` | `wuhan_collab_wenyi_wei` | **CORRECTION** | `10.1038/s41418-022-00978-1` | [[2022, 4, 19]] |
| `10.1038/s41422-020-0372-z` | 2021 | `middle` | `wuhan_collab_wenyi_wei` | **CORRECTION** | `10.1038/s41422-020-00406-4` | [[2020, 8, 28]] |
| `10.1038/nature25015` | 2018 | `first` | `bidmc_wenyi_wei_postdoc` | **CORRECTION** | `10.1038/s41586-019-1351-8` | [[2019, 7, 3]] |
| `10.1016/j.tibs.2018.09.004` | 2018 | `first` | `bidmc_wenyi_wei_postdoc` | **ERRATUM** | `10.1016/j.tibs.2019.03.004` | [[2019, 6, 1]] |

> [!IMPORTANT]
> **Attribution Note on Retraction**: `10.1016/j.molcel.2017.12.024` (*Molecular Cell* 2018, *Phosphorylation of EZH2 by AMPK Suppresses PRC2 Methyltransferase Activity and Oncogenic Function*) was officially **RETRACTED on 2025-08-13** (`10.1016/j.molcel.2025.08.011`, *"WITHDRAWN: ..."*), six days after an Erratum (`10.1016/j.molcel.2025.07.011`, 2025-08-07). Jinfang Zhang was a **middle author** during his **BIDMC/Wenyi Wei postdoc era**, not corresponding/senior author in his Wuhan University independent PI era.

## 3. Legal OA Source Data Excel OOXML Forensics

- **Papers scanned**: 65 primary papers
- **Papers with downloaded OA Source Data**: **14** (13 with parsed `.xlsx` workbooks; 1 non-xlsx zip archive)
- **Excel files audited**: **76 `.xlsx` + 1 `.xls` = 77 total**
- **Raw OOXML `<f>` formulas inspected**: **1109**
- **Editor comments (`xl/comments*.xml`)**: **0**
- **Confirmed L1 / Qualified L2 hits**: **0 Confirmed L1, 0 Qualified L2** (13/13 `AUDITED_CLEAN`, 0% false-positive discipline)

| DOI | Year | Journal | Role | Career Stage | `.xlsx` | Formulas | Verdict |
|---|---:|---|---|---|---:|---:|---|
| `10.1038/s43018-025-01100-3` | 2026 | Nature cancer | `corresponding_last` | `wuhan_independent` | 19 | 0 | `AUDITED_CLEAN` |
| `10.1038/s41467-026-77495-z` | 2026 | Nature communications | `middle` | `wuhan_independent` | 8 | 2 | `AUDITED_CLEAN` |
| `10.1038/s41467-026-76201-3` | 2026 | Nature communications | `middle` | `wuhan_independent` | 1 | 0 | `AUDITED_CLEAN` |
| `10.1038/s41590-024-02047-w` | 2025 | Nature immunology | `corresponding_last` | `wuhan_shared_seed_yi_and_chen` | 13 | 4 | `AUDITED_CLEAN` |
| `10.1038/s41467-025-59621-5` | 2025 | Nature communications | `corresponding_last` | `wuhan_shared_seed_gang_chen` | 1 | 16 | `AUDITED_CLEAN` |
| `10.1038/s41422-025-01186-5` | 2025 | Cell research | `corresponding_last` | `wuhan_collab_wenyi_wei` | 4 | 0 | `AUDITED_CLEAN` |
| `10.1038/s41467-023-38605-3` | 2023 | Nature communications | `corresponding_last` | `wuhan_collab_wenyi_wei` | 2 | 0 | `AUDITED_CLEAN` |
| `10.3389/fimmu.2022.1006145` | 2022 | Frontiers in immunology | `middle` | `wuhan_independent` | 0 | 0 | `NON_XLSX_ONLY` |
| `10.1038/s41467-022-29401-6` | 2022 | Nature communications | `corresponding_last` | `wuhan_shared_gang_chen` | 1 | 165 | `AUDITED_CLEAN` |
| `10.1038/s41418-022-00960-x` | 2022 | Cell death and differentiation | `middle` | `wuhan_collab_wenyi_wei` | 6 | 0 | `AUDITED_CLEAN` |
| `10.1038/s41467-021-25700-6` | 2021 | Nature communications | `middle` | `bidmc_wenyi_wei_postdoc` | 3 | 22 | `AUDITED_CLEAN` |
| `10.1038/s41556-020-0562-4` | 2020 | Nature cell biology | `middle` | `bidmc_wenyi_wei_postdoc` | 8 | 707 | `AUDITED_CLEAN` |
| `10.1038/nature25015` | 2018 | Nature | `first` | `bidmc_wenyi_wei_postdoc` | 6 | 193 | `AUDITED_CLEAN` |
| `10.1038/nature22344` | 2017 | Nature | `middle` | `bidmc_wenyi_wei_postdoc` | 4 | 0 | `AUDITED_CLEAN` |

### Key Verified False-Positive Exclusions
1. **`10.1038/nature25015`** (`41586_2018_BFnature25015_MOESM9_ESM.xlsx`, *Source Data for Fig. 3o*): `=F5/0.0625` converts average intraepithelial CD8+ TIL counts per field of view (0.0625 mm²) to density per mm². Legitimate.
2. **`10.1038/s41467-022-29401-6`** (`41467_2022_29401_MOESM3_ESM.xlsx`, *Supplementary Fig. 3b*): `=C31/0.13315` normalizes values to the `PCMV6` control (`0.13315`). *Fig. 6a* vs *Supp Fig. 6b* share the same tumor volume cohort (Days 0–16 vs Days 0–22). 4 `#DIV/0!` cells are benign empty-denominator artifacts.
3. **`10.1038/s41556-020-0562-4`** (`MOESM16_ESM.xlsx`, *Extended Data Fig. 4*): `=(E7/170559.3)*100` computes percentage-of-total PD-L1 intensity across subcellular fractions. 20 `#NAME?` cells in *Supp Table 4* are benign Excel compatibility errors.
4. **`10.1038/s41590-024-02047-w`** (`MOESM14_ESM.xlsx`, `MOESM17_ESM.xlsx`): Identical B16-F10/CAR-T tumor volume blocks appear across paired Extended Data panels (`5m`/`5o` and `8i`/`8k`), consistent with same-cohort summary vs individual-curve reporting; flagged for image/panel cross-check in Modality 2 rather than Excel manipulation.
