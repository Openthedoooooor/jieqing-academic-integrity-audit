# Rank 95 — Bin Zhang (`Tianjin University`) Modality 1 Audit Report

**Scope**: Full-career disambiguation (`ORCID 0000-0003-0542-1819`), Crossref/EuropePMC official notices audit, and legal OA Source Data Excel OOXML forensics.
**Homonym Guardrail**: Anchored strictly on `ORCID 0000-0003-0542-1819`, Department of Chemistry / Institute of Molecular Plus, Tianjin University. Excluded **84** unrelated/other-department `Bin Zhang` homonyms (70 from EuropePMC, 14 from Crossref `10.1038/*`).

> **Note on OpenAlex**: OpenAlex `A5100667648` (`445` works) returned `HTTP 429` (shared anonymous daily IP budget exhausted). Full career expansion was completed cleanly using **ORCID (139 DOIs)** + **EuropePMC** + **Crossref**, yielding **209 unique verified DOIs** (including both seed DOIs and **37** Nature Portfolio `10.1038/*` articles).

## 1. Denominators & Summary

| Metric | Count |
|---|---:|
| Verified unique career DOIs | **209** (139 ORCID + 67 EuropePMC/Crossref + 3 seed/known) |
| Purged homonyms / non-chemistry depts | **84** |
| Nature Portfolio (`10.1038/*`) DOIs | **37** (**23** with PMCID) |
| Official Retractions / EoCs | **0 / 0** |
| Official Author Corrections / Corrigenda | **4 unique papers** (5 Crossref notice records; 3 `last`, 1 `middle`) |
| Legal OA Excel harvest targets | **46** (37 Nature Portfolio + 9 other OA+PMCID) |
| Papers with valid `.xlsx`/`.xls` Source Data | **28** (**65** files: **60** `.xlsx` parsed + **5** legacy `.xls` in `10.1038/s41467-023-41947-7`) |
| **Unretracted `L1` (Priority Investigation)** | **2 / 28** (seed #2 `10.1038/s41467-026-71016-8` + known ledger `10.1038/s41467-026-76027-z`) |
| **Existing Correction `L1` (Ground-Truth Recall)** | **1 / 28** (seed #1 `10.1038/s41467-025-65333-7`, corrected by `10.1038/s41467-026-78134-3`) |
| **Net-New `L2` (Qualified / Label Swap / Packaging)** | **4 / 28** |
| **Clean Papers (including 8 benign FP alerts rejected)** | **21 / 28 (75.0%)** |

## 2. Official Notices Breakdown

| Year | Journal | DOI | Role | Status |
|---:|---|---|---|---|
| 2025 | *Nature Communications* | `10.1038/s41467-025-65333-7` | `last` | `CORRECTION` (Author Correction `10.1038/s41467-026-78134-3`, 2026) |
| 2023 | *Angew. Chem. Int. Ed.* | `10.1002/anie.202315109` | `middle(5/6)` | `CORRECTION` |
| 2021 | *Cell Reports Physical Science* | `10.1016/j.xcrp.2021.100378` | `last` | `CORRECTION` |
| 2016 | *Chemical Society Reviews* | `10.1039/c5cs00434a` | `last` | `CORRECTION` |

## 3. Verified Source Data Excel Findings (0%-FP Raw-Evidence Gate)

### 🔴 Priority Investigation (`L1`, Unretracted)

1. **`10.1038/s41467-026-71016-8`** (*Nature Communications* 2026, `last`, **UNRETRACTED**, Seed #2; `41467_2026_71016_MOESM3_ESM.xlsx`, `workbook_total_formulas = 0`)
   - **`Fig. 2h` ("Stability test of Pd PNAs.")**: Cycle 1 (`B3:B36012`) vs Cycle 5 (`J3:J36012`) differs by exact **`+0.031000 V`** on **`36,010/36,010` (`100.0%`)** rows (consecutive step-diff match **`36,009/36,009`**). Cycle 3 (`F3:F36012`) vs Cycle 4 (`H3:H36012`) differs by exact **`-0.050000 V`** on **`35,941/36,010` (`99.81%`)** rows (step-diff **`35,940/36,009`**). Cycle 1 vs Cycle 3 differs by **`+0.028900 V`** on **`33,919/36,010` (`94.19%`)** rows.
   - **Additional panel (`Supplementary Fig. 17` — "LSV curves with iR compensation")**:
     - `HER ‖ EGOR` `w/ iR` (`B6:B256`, `j / mA cm-2`) vs `no iR` (`D5:D255`, `j / mA cm-2`): exact **`-1.740590 mA cm⁻²`** on **`250/251` (`99.60%`)** rows (step-diff **`249/250`**).
     - `HER ‖ OER` `w/ iR` (`G5:G235`, `j / mA cm-2`) vs `no iR` (`I5:I235`, `j / mA cm-2`): exact **`-0.245150 mA cm⁻²`** on **`228/231` (`98.70%`)** rows (step-diff **`225/230`**).
     - *Note*: Physical `iR` compensation shifts potential `E` by `i × R`, not current density `j` by a constant offset.

2. **`10.1038/s41467-026-76027-z`** (*Nature Communications* 2026, `middle(5/7)`, **UNRETRACTED**, Known Ledger; `41467_2026_76027_MOESM3_ESM.xlsx`, `workbook_total_formulas = 0`)
   - **`Fig.4!AZ4:AZ492` (`230s | Intensity/a.u.`) vs `BA4:BA492` (`240s | Intensity/a.u.`)**: **`489/489` (`100.0%`)** exact clone of 3-decimal noisy Raman spectrum (step-diff **`488/488`**) across consecutive timepoints.
   - *FP Control*: Stacked baseline shift (`+95.0`) between `Fig. 4b 0s` and `Fig. 4c 0s` was excluded.

### 🔵 Existing Journal Notice (`L1_EXISTING_CORRECTION`, Ground-Truth Recall)

3. **`10.1038/s41467-025-65333-7`** (*Nature Communications* 2025, `last`, **Author Correction `10.1038/s41467-026-78134-3`**, Seed #1; `41467_2025_65333_MOESM7_ESM.xlsx`, `workbook_total_formulas = 0`)
   - **`Fig. 3f!I3:I243` (`15 min`) vs `K3:K243` (`21 min`)**: **`241/241` (`100.0%`)** exact clone of 5-decimal Raman spectrum (step-diff **`240/240`**).

### 🟠 Net-New Qualified / Label-Swap / Packaging Defects (`L2`, Unretracted)

4. **`10.1038/s41467-026-77912-3`** (*Nat Commun* 2026, `last`): `Supplementary Fig. 10a!B3:B8003` labeled `Cu JCPDS 04-0836` holds 8,001 rows of experimental `Cu` intensity shifted by exact `-3500.000000 a.u.` (reused in `Supplementary Fig. 43!C3:C8003`). Mislabelled reference/packaging defect.
5. **`10.1038/s41467-025-58623-7`** (*Nat Commun* 2025, `last`): Column-label swap between `Figure 4` (4b) and `Supplementary Figure 30` FTIR spectra (`R(1)↔R(4)` and `R(6)↔R(10)`, exact 1,749/1,749).
6. **`10.1038/s41565-025-01934-z`** (*Nat Nanotechnol* 2025, `middle(13/16)`): `Fig 3d!G3:G199` (`-1.2V`) == `L3:L199` (`CuPt after E`), exact 197/197 EXAFS curve (needs author clarification).
7. **`10.1038/s41467-024-49544-y`** (*Nat Commun* 2024, `last`): `Fig.4b!H1:H802` == `J1:J802` (exact 802/802) without column headers.

## 4. Benign / False-Positive Alerts Rejected (8 papers)

- `10.1038/s41467-026-71694-4` (minor `-0.0003` baseline shift & `1.5625` scaling in unnamed Absorbance/Raman columns)
- `10.1038/s41467-026-76066-6` (same `Cell/V` stability curve replotted in Fig. 5e & S42)
- `10.1038/s41467-024-50335-8` (`Raw Intensity` == `Peak Sum`)
- `10.1038/s41467-023-40892-9` (shared baseline LSV replotted across Fig. 4a & 4b)
- `10.1038/s41467-022-33779-8` (shared baseline `LC-Fe` LSV replotted across Fig. 2c & 3a)
- `10.1038/s41467-020-17120-9` (shared `TA-Pb` EXAFS curve replotted in Fig. 1b & 2c)
- `10.1038/s41929-023-01012-4` (benign TEA Balance-of-Plant formula `=G4*0.58`)
- `10.1038/s41893-023-01084-x` (benign TEA acetylene cost formula `=C21*0.3`)
