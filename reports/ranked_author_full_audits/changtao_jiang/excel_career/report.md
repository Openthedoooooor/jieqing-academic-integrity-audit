# Modality 1 Audit Report — Rank 56: Changtao Jiang (姜长涛)

**Institution**: Peking University Health Science Center (earlier NCI Frank J. Gonzalez lab)  
**ORCID**: `0000-0002-5206-2372` | **OpenAlex**: `A5004463159`  
**Scope**: Full-career disambiguation + official notices + legal OA Source Data Excel OOXML forensics (0% false-positive adjudication)

---

## 1. Career Disambiguation Summary

| Metric | Count |
|---|---:|
| Raw unique DOIs scanned (ORCID + EuropePMC + PubMed + Seeds) | **539** |
| Excluded homonyms / non-matching affiliations | **335** |
| Disambiguated total records | **204** |
| Disambiguated primary research/review papers | **196** |
| Official notice documents in ledger | **8** |
| Nature Portfolio primary papers (`10.1038/*`) | **32** |
| Open Access / PMC-indexed primary papers | **94** |

### Era Breakdown (196 primary papers)
- **PKU HSC era**: 147
- **NCI Frank J. Gonzalez era**: 42
- **Early PKU or NCI (<=2016, unattributed affiliation string)**: 7

### Author Role Breakdown (metadata-derived)
- `last/corresponding`: **45**
- `first`: **5**
- `middle`: **144** *(Note: PubMed/Crossref XML lacks a structured `is_corresponding` flag; several co-senior/co-corresponding papers at position `n-2` or `n-1` — e.g., `10.1038/s41586-025-08792-8` pos 24/26, `10.1038/s41586-024-08329-5` pos 22/27, `10.1038/s42255-024-01036-5` pos 13/14, `10.1038/s44161-023-00364-1` pos 17/19 — appear as `middle` in structured metadata and should be cross-checked against the published PDF corresponding-author star for final attribution.)*
- `unknown`: **2**

### Shared Collaborator Overlap (196 primary papers)
- **Frank Gonzalez**: **42**
- **Wei Kong**: **15** (includes seeds `10.1038/s41586-025-08792-8` and `10.1038/s44161-023-00364-1`)
- **Jie Qiao**: **9**
- **Jin-Peng Sun**: **7** (includes seed `10.1038/s41586-025-08792-8`)
- **Xiao Yu**: **7**

### Known Seed Verification
- `10.1038/s41586-022-05299-4` (*Nature*, 2022, PMID `36261549`, `PMC9589931`) — pos **24/24** (`last/corresponding`), collab: Frank Gonzalez.
- `10.1038/s41586-025-08792-8` (*Nature*, 2025, PMID `40049228`) — pos **24/26** (`middle` in metadata), collabs: Jin-Peng Sun; Wei Kong.
- `10.1038/s44161-023-00364-1` (*Nature Cardiovascular Research*, 2023, PMID `39196139`) — pos **17/19** (`middle` in metadata), collab: Wei Kong. **Has official Author Correction `10.1038/s44161-025-00720-3` (2025).**

*Data source note*: ORCID Public API returned 124 DOIs and 7 employments; EuropePMC returned 166 records; PubMed E-utilities returned 538 XML records; Crossref resolved 333 DOIs. OpenAlex returned 0 works during this run (endpoint/rate behavior), with no loss of seed or core career coverage.

---

## 2. Official Notices Audit (Crossref + PubMed)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Errata / Corrections**: **8 unique correction documents** (36 relation rows in `official_notices.csv`):

| Original DOI | Journal (Year) | Notice DOI (Year) | Type |
|---|---|---|---|
| `10.1038/s44161-023-00364-1` (seed) | *Nat. Cardiovasc. Res.* (2023) | `10.1038/s44161-025-00720-3` (2025) | Author Correction |
| `10.1038/s41586-024-08329-5` | *Nature* (2025) | `10.1038/s41586-025-08693-w` (2025) | Author Correction |
| `10.1038/s41564-023-01570-0` | *Nat. Microbiol.* (2024) | `10.1038/s41564-026-02436-x` (2026) | Author Correction |
| `10.1038/s42255-024-01036-5` | *Nat. Metab.* (2024) | `10.1038/s42255-026-01553-5` (2026) | Author Correction |
| `10.1038/s41591-019-0509-0` | *Nat. Med.* (2019) | `10.1038/s41591-019-0562-8` (2019) | Publisher Correction |
| `10.1016/j.cmet.2024.07.004` | *Cell Metab.* (2024) | `10.1016/j.cmet.2025.01.028` (2025) | Erratum |
| `10.1016/j.apsb.2024.09.010` | *Acta Pharm. Sin. B* (2024) | `10.1016/j.apsb.2024.12.022` (2025) | Erratum |
| `10.1021/jacs.3c11914` | *J. Am. Chem. Soc.* (2024) | `10.1021/jacs.4c01944` (2024) | Correction |

---

## 3. Legal OA Source Data Excel OOXML Forensics

| Metric | Count |
|---|---:|
| Primary papers checked | **196** (32 Nature-family, 72 other PMC) |
| Papers with legally accessible Excel Source Data | **16** (all Nature Portfolio) |
| Valid OOXML `.xlsx` workbooks inspected | **185** (0 legacy `.xls`) |
| Total cells inspected (raw XML) | **961,065** |
| Workbook-total `<f>` formulas inspected | **608** |
| `xl/comments*.xml` notes inspected / flagged | **0 / 0** |
| `docProps/core.xml` timestamp inversions (`modified < created`) | **0** |
| Raw formula candidates flagged → **Verified after 0% FP check** | **48 → 0** |
| Raw duplicate-series candidates → **Verified after 0% FP check** | **13 → 3 verified high-confidence findings** (+1 shared-control visual-review cluster) |

### Verified High-Confidence Source Data Excel Findings (0% FP Adjudicated)

1. **`EXCEL-001` — `10.1038/s41586-025-08792-8` (*Nature*, 2025; shared w/ Jin-Peng Sun & Wei Kong)**
   - **File / Sheet**: `Source Data SI Fig.3.xlsx`, sheet `d`
   - **Location**: `cols 33–38` (header starting `C18:1`) vs `cols 43–48` (header starting `C24:1`)
   - **Evidence**: **6 consecutive numeric columns** (8 rows each) are exact floating-point duplicates across differently labeled lipid species headers (e.g., `col 33` `C18:1` == `col 43` `C24:1`: `[-0.00064, -0.00191, -0.0024, -0.00037, 0.002006, -0.00068, 0.001465, ...]`).
   - **Fair Attribution**: Consistent with a block copy-paste or mislabeling error during Source Data assembly; warrants author review/clarification.

2. **`EXCEL-002` — `10.1038/s41586-025-08792-8` (*Nature*, 2025; shared w/ Jin-Peng Sun & Wei Kong)**
   - **File / Sheet**: `Source Data SI Fig.9.xlsx`, sheet `f`
   - **Location**: `col 8` (replicate 3 of **`Y1233.37A`**) vs `col 9` (replicate 1 of **`Y1273.41A`**)
   - **Evidence**: Adjacent boundary columns belonging to two distinct receptor point mutants contain bit-for-bit identical 8-row dose-response values: `[-0.00072, -0.00028, -0.00217, -0.00031, 0.000904, 0.000753, -0.00088, 0]`.
   - **Fair Attribution**: Classic adjacent-column boundary duplication between mutant replicate blocks; warrants author clarification/corrigendum review.

3. **`EXCEL-003` — `10.1038/s41467-020-16918-x` (*Nature Communications*, 2020)**
   - **File / Sheet**: `41467_2020_16918_MOESM5_ESM.xlsx`, sheet `supple 8`
   - **Location**: `col 118` (**`PE(18:1p/22:4)`**, WT) vs `col 192` (**`PE(38:3e)`**, WT)
   - **Evidence**: Two chemically distinct PE lipid species annotations share identical 6-replicate normalized WT values (7 significant digits), identical `Mean` (`1.00000005`), identical `SD` (`0.152203485349699`), and identical `P value (Mann Whitney test)` (`0.0411`): `[1.339018, 0.9030965, 0.9394714, 0.9428157, 0.937402, 0.9381967]`.
   - **Fair Attribution**: Could reflect duplicate peak annotation or copy-paste error during Supplementary Figure 8 table compilation.

### Pending Visual Header Review (Held out of Verified Count)
- **`EXCEL-REV-001` — `10.1038/s41586-025-08792-8`**, `Source Data SI Fig.3.xlsx`, sheets `c`, `d`, `e`, `f`: `cols 7 vs 12` (repeated across all four sheets) and sheet `c` `cols 17 vs 23` (`C18:0 Ceramide`). Likely reused shared vehicle/control curve; held pending visual header inspection.

### Benign / Rejected Candidates (0% FP Enforcement)
- **`10.1038/s44161-023-00364-1`** (`44161_2023_364_MOESM3_ESM.xlsx`, sheet `Figure 1f  `, **46 formula hits `=C21*1.25`**): **REJECTED (BENIGN)** — explicitly labeled uniform dilution factor converting `Cell suspension samples determined concentration (nM)` (rows 21–66) to `Cell suspension samples calculated concentration (nM)` (rows 67–112).
- **`10.1038/s41467-025-60969-x`** (`41467_2025_60969_MOESM6_ESM.xlsx`, sheet `figure2j`, **2 formula hits**): **REJECTED (BENIGN)** — simple cluster change fractions (`=-4.2/28.4`, `=5.1/27.1`, `=-4.9/14.9`, `=-1.5/23`, `=2.5/6.6`).

---

## 4. Cleanliness & Sync Verification
All 5 compact deliverables (`summary.json`, `career_ledger.csv`, `official_notices.csv`, `excel_verdicts.json`, `report.md`) are synced to the local audit directory with zero remote-home paths and all email addresses redacted as `[REDACTED_EMAIL]`. All downloaded binary `.xlsx`/`.zip` temp files on R2 have been deleted.
