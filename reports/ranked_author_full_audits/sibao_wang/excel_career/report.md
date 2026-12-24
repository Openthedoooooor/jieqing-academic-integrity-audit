# Full-Career Scientific Integrity Audit — Sibao Wang (R40, Batch 8 #5)

- **ORCID**: `0000-0002-5880-0815`
- **Primary OpenAlex ID**: `A5012376501` (secondary CEMPS splits merged: `A5124140226`, `A5138232906`, `A5133053180`; homonym IDs rejected: `A5102783048` Chongqing Univ, `A5157746659` CAS CCDC chemist)
- **Primary Affiliation**: CAS Key Laboratory of Insect Developmental and Evolutionary Biology, Center for Excellence in Molecular Plant Sciences (CEMPS) / SIPPE, Chinese Academy of Sciences, Shanghai

## 1. Identity Disambiguation
- Raw harvests: ORCID `59`, OpenAlex `99`, EuropePMC `130`, PubMed `69`
- Merged unique total: **112**
- **Kept career papers**: **88**
- **Purged homonyms**: **24** (including Qingdao Women and Children's Hospital pediatric cardiology/Kawasaki disease papers polluted inside `A5012376501`, Chongqing Univ mechanical transmission, Hebei Univ nursing/hematology, CCDC crystal structures, etc.)
- **Seed retention**: 3/3 (`10.1038/s41467-025-57343-2`, `10.1038/s41467-025-65407-6`, `10.1038/s41564-021-00899-8`)
- **Role breakdown**: `corresponding_last`: 32, `co_corresponding`: 10, `first`: 13, `middle`: 29, `unknown`: 4

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrigenda / Errata**: **0**
- **Other**: 1 Crossref `new_version` metadata record on `10.1371/journal.pntd.0008542` (2020-08-28)

## 3. Full-Career Legal OA Source Data Excel Forensic Audit
- **Total papers with downloadable Source Data Excel**: **10** (**32 `.xlsx`** via raw OOXML + **14 `.xls`** via `xlrd 2.0.2`)
- **Confirmed L1**: **3** (all 3 seeds, all `corresponding_last`)
- **Qualified L2**: **0**
- **Audited CLEAN**: **7** (0 new non-seed L1s)
- **Split by role**:
  - `corresponding_last` / `co_corresponding`: **3/9 L1 (33.3%)**, 0 L2, 6 CLEAN
  - `middle`: **0/1 L1 (0.0%)**, 0 L2, 1 CLEAN

### Confirmed L1 Findings (All 3 Seeds Reproduced Cell-for-Cell)
1. **`10.1038/s41467-025-57343-2`** (*Nat Commun* 2025, `corresponding_last`, `41467_2025_57343_MOESM4_ESM.xlsx`, `<f>=0`):
   - Cross-species & different-strain survival table copy between `Supplementary Fig.1` (`SF1f`, *Ae. aegypti*, Control/AS1/AS1-TK) and `Supplementary Fig.6` (`SF6c`, *Aedes albopictus*, Control/AS1-Vector/AS1-TK).
   - Day 5: `L41:T41 == R7:Z7` (**9/9** cages identical: `[98, 98, 100, 98, 100, 96, 98, 98, 100]`).
   - Day 24: `L48:T48 == R12:Z12` (**9/9** cages identical: `[70, 68, 70, 66, 70, 68, 68, 70, 70]`).
   - Day 18 vs Day 17: `L47:T47` vs `R11:Z11` (**7/9** cages identical).
2. **`10.1038/s41467-025-65407-6`** (*Nat Commun* 2025, `corresponding_last`, `41467_2025_65407_MOESM3_ESM.xlsx`, `<f>=0`):
   - `Supplementary Data 1`: **413/413 non-NA lipids (1,239 floating-point cells)** verbatim identical between `AI:AK` (`18h_dsdesat1_Sugarmeal vs 18h_dsGFP_Sugarmeal`) and `AR:AT` (`72h_dsdesat1_Bloodmeal vs 72h_dsGFP_Bloodmeal`).
   - Row 235 (`TG 46:0`): `AI235 = AR235 = 2.0875903710458799`, `AJ235 = AS235 = 2.12881381708983E-8`, `AK235 = AT235 = 1.79023130773557E-6`.
3. **`10.1038/s41564-021-00899-8`** (*Nat Microbiol* 2021, `corresponding_last`, BIFF8 `.xls` parsed via `xlrd 2.0.2`):
   - `MOESM9_ESM.xls` [`Source Data Fig.5`, Fig.5b]: `J4:J17` (*Larva Su_YN1*) == `N4:N17` (*Adult Male*), **14/14 unsorted CFU counts identical**: `[50, 20, 8, 50, 800, 900, 700, 250, 150, 700, 120, 200, 130, 700]`.
   - `MOESM11_ESM.xls` [`Source Data Extended data Fig.5`]: **4 full 7-day survival curves** copied cross-species from *An. sinensis* (`ED Fig.2a`, rows 4–10) into *An. stephensi* (`ED Fig.2b`, rows 16–22): Control `C4:C10 == B16:B22`, Su_YN1 `D4:D10 == D16:D22`, Sf_JS1 `I4:I10 == H16:H22`, Su_JS3 `M4:M10 == L16:L22`.

### Non-Seed Source Data Papers Audited CLEAN (7/7)
- `10.1038/s41467-026-72631-1` (2026 *Nat Commun*, `corresponding_last`): `Fig.1e` `W3:W34 == AD3:AD34` verified as **shared `NC` baseline control** (benign FP trap).
- `10.1038/s41422-026-01220-0` (2026 *Cell Res*, `co_corresponding`): 8 `.xlsx` files, 0 formulas, **0 alerts**.
- `10.1038/s43587-024-00641-z` (2024 *Nat Aging*, `co_corresponding`): `ST2/ST3` col D = `|col C|` (ERC absolute value); `ST1` taxonomy integer IDs.
- `10.1038/s41467-023-40887-6` (2023 *Nat Commun*, `corresponding_last`): `MOESM5` summary-vs-class tabs; `MOESM12` (16 figure tabs) 0 alerts; `MOESM4_ESM.xls` unreadable legacy BIFF8 SST corruption.
- `10.1038/s41467-019-12323-1` (2019 *Nat Commun*, `corresponding_last`): 0/48 alerts involve non-control columns (all shared `WT`/`Triton` controls).
- `10.1007/s11427-017-9101-3` (2017 *Sci China Life Sci*, `corresponding_last`): KEGG pathway `Number in genome` reference column repeated across stages.
- `10.1038/s41422-019-0252-6` (2020 *Cell Res*, `middle`): OTU integer counts.
