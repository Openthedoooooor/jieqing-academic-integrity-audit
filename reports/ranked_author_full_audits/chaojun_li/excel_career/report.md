# Modality 1 Audit Report — Rank 57: Chaojun Li (李朝军)

- **ORCID**: `0000-0001-9474-7321` | **OpenAlex**: `A5101543927`
- **Verified Career Trajectory** (from ORCID): Nanjing Univ (B.S./M.S./Ph.D. 1984–1994) → Nanjing Normal Univ (1994–2008) → Nanjing Univ Medical School / MARC (2008–2021) → Nanjing Medical Univ, State Key Lab of Reproductive Medicine (2021–present)
- **Seeds Verified**: `3/3` (`10.1038/s41420-023-01322-3`, `10.1038/s41467-020-14450-6`, `10.1186/s13041-023-01010-4`)

## 1. Career Disambiguation & Clean Denominators
- Total candidates screened (ORCID + EuropePMC + PubMed): **293**
- **Verified Target Papers**: **177** (`2002–2026`)
- Purged homonyms (`EXCLUDED_HOMONYM`, e.g., McGill organic chemistry Chao-Jun Li): **4**
- Excluded unverified (`EXCLUDED_UNVERIFIED`, incl. Shanghai Ninth People's Hospital oral oncology homonym): **112**
- Verified author roles: `{'middle': 68, 'second_last': 25, 'last_senior': 69, 'first': 2, 'unknown': 13}`

## 2. Official Notices Audit (Full Career, 177 Papers)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Unique Original Papers with Author Correction / Erratum**: **3**
  1. `10.1038/s41467-023-36775-8` (*Nat Commun* 2023, `last_senior`) ← Correction `10.1038/s41467-026-75641-1` (2026): fixed Fig. 3b WT H&E panel duplicating Fig. 1b; **did NOT address Figure 7C Source Data duplication** (see L1 Hit #1 below).
  2. `10.1038/s41556-025-01839-y` (*Nat Cell Biol* 2026, `middle`) ← Correction `10.1038/s41556-026-02083-8` (2026): corrected 7 Source Data duplication/calculation errors (Fig. 1i, 2h, 5j, ED Fig. 3a/3b/3c/4l), ED Fig. 9j rounding, and removed grant `82525047`.
  3. `10.1158/0008-5472.can-08-4654` (*Cancer Res* 2009, `middle`) ← Erratum `10.1158/0008-5472.can-69-13-cor2` (2009).

## 3. Legal OA Source Data Excel OOXML Forensics
- OA/PMC candidates screened: **82** (+ 17 remaining `10.1038/` papers checked directly for legal OA ESM)
- **Papers with Source Data Excel harvested & scanned**: **18** (**100** workbooks: `.xlsx/.xlsm=99`, `.xls=1`)
- **Exact Clean Denominator**: **15/18 (83.3% CLEAN)**
- **Verified Hits**: **2 L1** (`last_senior`: 1, `middle`: 1) + **1 L2** (`second_last`: 1); **0** suspicious comments XML, **0** suspicious live `<f>` formulas; **12** benign FP traps rejected.

### Verified L1 / L2 Findings (0% FP Raw-OOXML Verified)

#### [L1 — Half-Patched Erratum] `10.1038/s41467-023-36775-8` (*Nat Commun* 2023, PMID `36964140`, `PMC10038990`, role: **`last_senior`**)
- **Workbook**: `41467_2023_36775_MOESM4_ESM.xlsx` (`Figure 7`, `xl/worksheets/sheet6.xml`)
- **Formula Separation**: `workbook_total_formulas = 26` (all in `sheet3.xml`); **`target_range_formulas = 0`**
- **Finding**: In **Figure 7C** (`liver/body weight`, `g/g`), **5/5 (100%)** of the `6m Trans` values (`G3:G7`: `0.03764, 0.036745, 0.037349, 0.035634, 0.047698`) are **exact 6-decimal-place permuted copies** of `F5:F9` from the `6m` group (`0.047698, 0.03764, 0.036745, 0.037349, 0.035634`). Adjacent panels Figure 7B (body weight), 7D (`Egr-1` mRNA), and 7E (`Cidea` mRNA) are completely distinct.
- **Stats Check**: Two-sided unpaired *t*-test on published Source Data: `6m` vs `6m Trans` *t* = `0.3448`, *p* = `0.7374`; `2m` vs `6m Trans` *t* = `1.8594`, *p* = `0.0959`.
- **Live Notice**: Existing 2026 Author Correction (`10.1038/s41467-026-75641-1`) ONLY fixed the `Fig. 3b` H&E image duplication and **did NOT mention Figure 7C**.

#### [L1 — Priority Investigation] `10.1038/s42003-022-03716-y` (*Commun Biol* 2022, role: **`middle`**)
- **Workbook**: `42003_2022_3716_MOESM3_ESM.xlsx` (`Figure 2`, `xl/worksheets/sheet2.xml`)
- **Formula Separation**: `workbook_total_formulas = 0`; **`target_range_formulas = 0`**
- **Finding**: In **Figure 2f** (U46619 dose-response, `MYPT1-/-`), **6/8** points between two supposedly independent biological replicates (`col R` vs `col T`) are **bit-for-bit identical** (`0.15, 1.7625, 3.0375, 3.1125, 3.2625, 3.4` — including 5 consecutive points from `3e-8 M` to `3e-6 M`), and `1e-8 M` (`R37` vs `T37`) differs by an **exact `+1.0000`** (`0.325` vs `1.325`). Values lie on a `0.0125` discrete grid; also note Figure 2 caption states `n = 5` for `Mypt1ΔSM/ΔSM` in Panel f while Source Data provides 4 columns (`Q–T`). Live status: unretracted, no correction.

#### [L2 — Supplementary Table Copy-Paste] `10.1038/s41420-023-01322-3` (*Cell Death Discov* 2023, PMID `36653336`, `PMC9849264`, role: **`second_last`**)
- **Workbook**: `41420_2023_1322_MOESM2_ESM.xlsx` (strict OOXML namespace, `xl/worksheets/sheet1.xml`, `0` formulas)
- **Finding**: In **Supplementary Table S1** (`Data quality of RNA-seq, ATAC-seq and Hi-ChIP`), **24/24 numeric cells** (all 8 libraries × 3 metrics: `Total reads`, `Mapped reads`, `Mapped rate` for E18.5/P1/P3/P7 rep1 & rep2) in the `ATAC-seq` block (`R12:R19`) are **bit-for-bit identical** to the `RNA-seq` block (`R4:R11`). Graded conservatively as `L2` (QC-table copy-paste/packaging defect).

## 4. Clean Source Data Excel Papers (`15/18 = 83.3% CLEAN`)
- `10.1038/s43587-025-00946-7` (2025 *Nat Aging*, role: `middle`, `18` workbooks) — CLEAN
- `10.1038/s42255-023-00744-8` (2023 *Nat Metab*, role: `second_last`, `17` workbooks) — CLEAN
- `10.1038/s43587-023-00419-9` (2023 *Nat Aging*, role: `middle`, `12` workbooks) — CLEAN
- `10.1038/s41467-025-58366-5` (2025 *Nat Commun*, role: `middle`, `9` workbooks) — CLEAN
- `10.1038/nature25169` (2018 *Nature*, role: `middle`, `9` workbooks) — CLEAN
- `10.1038/s41556-025-01839-y` (2026 *Nat Cell Biol*, role: `middle`, `6` workbooks) — CLEAN
- `10.1038/s42003-026-10116-z` (2026 *Commun Biol*, role: `second_last`, `5` workbooks) — CLEAN
- `10.1038/s41421-022-00447-6` (2022 *Cell Discov*, role: `last_senior`, `5` workbooks) — CLEAN
- `10.1016/j.jcmgh.2022.05.008` (2022 *Cell Mol Gastroenterol Hepatol*, role: `middle`, `4` workbooks) — CLEAN
- `10.1002/advs.76136` (2026 *Adv Sci (Weinh)*, role: `middle`, `2` workbooks) — CLEAN
- `10.1016/j.jbc.2023.105183` (2023 *J Biol Chem*, role: `last_senior`, `2` workbooks) — CLEAN
- `10.1186/1471-2407-14-248` (2014 *BMC Cancer*, role: `middle`, `2` workbooks) — CLEAN
- `10.1186/s13041-023-01010-4` (2023 *Mol Brain*, role: `middle`, `1` workbooks) — CLEAN
- `10.1007/s12264-022-00906-w` (2022 *Neurosci Bull*, role: `middle`, `1` workbooks) — CLEAN
- `10.1038/s41467-020-14450-6` (2020 *Nat Commun*, role: `last_senior`, `1` workbooks) — CLEAN

## 5. Audit Note
- Without raw laboratory notebooks, instrument files, and author responses, these findings establish **reproducible quantitative anomalies and investigation priority tiers** — not proof of intentional misconduct.
- Zero emails or internal server paths are included in synced deliverables.
