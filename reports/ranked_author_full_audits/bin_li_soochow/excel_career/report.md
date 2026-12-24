# Modality 1 Audit Report — Rank 89: Bin Li (李斌, Soochow University Orthopedic Institute)

- **ORCID**: `0000-0001-8516-9953`
- **OpenAlex**: `A5100365127` (*Warning: heavily conflated with 894 works across unrelated institutions — NOT trusted raw*)
- **Institution Anchor**: Orthopedic Institute, Medical College, Soochow University (Suzhou) (prior career verified via ORCID: University of Pittsburgh Orthopaedics, 2005–; IMRE Singapore, 2001–; Tsinghua Univ Chem Eng, 1991–1996)
- **Homonym Guardrail**: Strictly purged Rank 94 `Bin Li` (SJTU/Tongji immunologist, ORCID `0000-0002-7640-8884`) and all non-Soochow-Orthopedic / other-department Soochow `Bin Li` homonyms.

## 1. Career Disambiguation & Clean Denominators

| Metric | Count |
|---|---:|
| Total unique candidates screened (ORCID + EuropePMC + PubMed) | 431 |
| **Total homonyms purged** | **192** |
| — `non_soochow_homonym` | 98 |
| — `soochow_other_department_homonym` | 30 |
| — `soochow_non_orthopedic_ambiguous` | 21 |
| — `other_institution_homonym` | 17 |
| — `no_aff_ambiguous_homonym` | 12 |
| — `sjtu_tongji_immunologist_homonym` | 7 |
| — `not_exact_bin_li_author` | 7 |
| **Clean kept works (total)** | **239** |
| — Articles | **236** |
| — Preprints | 2 |
| — Official notice records | 1 |

### Role Breakdown (Clean Articles, n = 236)

| Role | Count |
|---|---:|
| `last_corresponding` | 87 |
| `co_corresponding` (JATS XML confirmed) | 6 |
| `first` | 13 |
| `middle` | 119 |
| `unknown` | 11 |

> **JATS XML confirmed co-corresponding articles (6)**: `10.1016/j.mtbio.2026.102880` (11/12), `10.1038/s41467-026-72683-3` (9/11), `10.1186/s12951-026-04228-1` (10/11), `10.1186/s12951-025-03401-2` (12/13), `10.1016/j.bioactmat.2020.05.004` (8/10), `10.1016/j.jot.2019.04.007` (9/11).

### Known Seed Papers

- `10.1038/s41467-025-58059-z` (PMID `40113809`, `PMC11926226`, *Nature Communications*, 2025, `middle 5/8`) — **PRESENT & Source Data Excel audited**
- `10.1186/s12951-024-02823-8` (PMID `39300539`, `PMC11411996`, *Journal of Nanobiotechnology*, 2024, `middle 5/7`) — **PRESENT** (no OA Excel Source Data posted)

## 2. Official Notices Audit (PubMed + Crossref)

- **Crossref coverage**: `221 / 231` DOIs checked successfully (`10` unreachable/error).
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Distinct Corrections / Errata**: **5** (`11` notice rows across PubMed + Crossref cross-links — **all 5 are middle-author papers**):

| Target DOI | Year | Journal | Role (Pos) | Type | Notice DOI / Ref |
|---|---:|---|---|---|---|
| `10.1016/j.engmed.2025.100057` | 2025 | *EngMedicine* | middle (7/8) | Erratum | `10.1016/j.engmed.2026.100135` |
| `10.1039/d3mh01910a` | 2024 | *Materials Horizons* | middle (10/12) | Correction | `10.1039/d4mh90047b` |
| `10.1039/d2bm01535h` | 2023 | *Biomaterials Science* | middle (10/11) | Correction | `10.1039/d3bm90004e` |
| `10.7554/elife.92142` | 2023 | *eLife* | middle (14/15) | Correction | `10.7554/elife.98284` |
| `10.1021/ja501664f` | 2014 | *J. Am. Chem. Soc.* | middle (6/8) | Erratum | `2014;136(29):10545` |

## 3. Legal OA Source Data Excel OOXML Forensics

- **Targeted articles screened**: `71` (all `10.1038/*`, `10.1186/*`, `10.1007/*`, `10.7554/*`, `10.1073/*`, `10.1371/*`, plus all `has_suppl_epmc=True`).
- **Harvested workbooks scanned**: **4 `.xlsx` workbooks across 3 *Nature Communications* papers** (`48.38 MB` total, streaming OOXML `<f>` / `comments*.xml` / `docProps/core.xml` / hidden sheets / duplicate numeric series).
- **Workbook-total formulas (`<f>`)**: **1** (`Fig.7c!F5 = D5/E5`, benign B-cell proportion).
- **Suspicious formulas**: **0** | **`xl/comments*.xml`**: **0** | **Hidden sheets**: **0**.
- **Verified anomalies (0% FP gate)**: **0**.

### Raw Duplicate-Series Flag Audit (All 4 Benign — 0% FP)

1. `10.1038/s41467-025-58059-z` (`41467_2025_58059_MOESM4_ESM.xlsx`, seed):
   - `Fog.7F` cols A & C (`n=2000`): XRD 2θ angle x-axis (`15.00436, 15.02107, ...`). **BENIGN.**
   - `Supplementary Fig.4` cols A, C, E (`n=14`): DLS logarithmic diameter bin axis (`1.117, 1.294, 1.499, ...`) across day 1/7/14. **BENIGN.**
2. `10.1038/s41467-026-72683-3` (`41467_2026_72683_MOESM4_ESM.xlsx`, co-corresponding 9/11):
   - `Fig.2` cols E/G/I & `Fig.S4` cols A/C (`n=2000`): FTIR wavenumber x-axis (`399.6748, 400.1569, ...`). **BENIGN.**
   - `Fig.6h` (`X5:X9`) vs `Fig.S10F` (`B39:B43`) (`n=5`): `[2.82, 3.15, 2.88, 2.83, 2.74]` — explicitly labeled as the **same experimental arm (`TA-GelMA`) and same metric (`MAR`, mineral apposition rate, μm/d)** plotted against Mg/MPN/GelMA in Fig. 6h and against Ti control in Fig. S10F. **BENIGN same-group reference reuse.**
3. `10.1038/s41467-026-77684-w` (`MOESM3_ESM.xlsx`, `MOESM6_ESM.xlsx`): **0 formulas, 0 comments, 0 hidden sheets, 0 duplicate series.**

All personal email addresses inside `docProps/core.xml` and metadata have been redacted to `[REDACTED_EMAIL]`. No local server paths appear in deliverables.
