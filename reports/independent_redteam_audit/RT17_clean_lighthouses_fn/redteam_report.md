# RT-17 Hostile Red Team Audit: "Clean Lighthouses" & Top-18 Flagship Hospitals (`0/300` & `2/436 = 0.46%`)

**Overall Verdict: `FALSIFIED_AND_MATERIAL_MISREPORTING`**

We independently audited **2,817 raw cached files** (`2,697` valid `.xlsx`, `56` OLE2 `.xls`, `9` oversized `.xlsx`, `7` corrupt/bad OOXML) across **11 clusters** on **R2** (9 clusters, 1,925 files) and **R1** (2 clusters, 892 files), cross-checked every cluster's own `summary.json` / `report.md`, and ran a strict word-boundary cross-check against `live_unique_l1_papers_master.csv` (`1,539` rows).

---

## 1. Fatal Attack #1 — The `"0 / 300 (0.00%)"` Top-10 Flagship Hospital Claim Is Arithmetically & Empirically False

In `scientific_integrity_grand_trends_report_v3.html` (line 246–248), the AI claims:
> **`Top-10 综合旗舰医院 (C216+218+246) → 0 / 300 (0.00% 洁净灯塔)`**

**Raw cluster summaries disprove BOTH the numerator AND the denominator:**

| Cluster | Claimed Papers | Unique DOIs in Manifest | Verified L1 Hits | Novel/Fresh L1 | Post-hoc Overlap |
|---|---:|---:|---:|---:|---:|
| `C216` (WCH, Xiangya, Qilu, FAH-USTC) | 80 | 80 | **2** (`Qilu` 39179537; `FAH-USTC` 41872454) | 0 | 31/80 |
| `C218` (Anzhen/Xuanwu, SMU, NJMU, CQMU) | 80 | 80 | **2** (`SMU` 41951709; `CQMU` 42331829) | 0 | 64/80 |
| `C246` (ZSH, RJH, FAHZU, FAHSYSU) | 80 | **79** (`10.1038/s41467-026-76075-5` dup!) | 0 | 0 | 60/80 |
| **TOTAL (`C216+218+246`)** | **240 (NOT 300!)** | **238 cross-deduped** | **4 (`4/240 = 1.67%`, NOT `0.00%`!)** | 0 | 155/240 |

- **Novelty vs Prevalence Conflation**: v3 reported `novel_zero_overlap_l1 = 0` (`C216`) and `fresh_unseen_l1 = 0` (`C218`) as a `"0.00%"` prevalence rate, silently erasing **4 verified L1 Excel fabrications**.
- **Omitted Cohort**: `C208` (Renji, Huashan, SRRSH, SYSMH — 4 Top flagship hospitals) had **`1/80` verified L1** (`SRRSH` PMID `41554751`, `10.1038/s41467-026-68626-7`), omitted from the Top-18 summary.
- **Cross-Cluster Contamination**: Verified L1 hit `10.1038/s41467-024-51030-4` appears in **both** `C216` and `C218`.
- **Authorship Role Dilution**: `C218`'s `Anzhen_Xuanwu` hub had only **2/20 last-author papers** (9 co-senior, 9 middle co-author).

---

## 2. Fatal Attack #2 — `C193` & `C194` (`0 / 153`) Were **Pre-Subtracted**, NOT Unbiased Baselines

Both `cluster_C193_nibs_ion_szbl_cibr` (`0/78`) and `cluster_C194_top4_lifesci` (`0/75`) were harvested with an explicit **50,110-DOI exclusion pool** (`43,416` PMIDs / `28,426` PMCIDs in `exclusions_C193.json` & `exclusions_C194.json`), which pre-filtered out every previously flagged L1 hit in `live_unique_l1_papers_master.csv`.

Presenting `0/153` as an unbiased institutional prevalence rate is **statistically invalid (circular pre-subtraction bias)**.

---

## 3. Vector 1 — File-Integrity & Denominator Audit (R2 + R1, 2,817 Files)

| Cluster | Total Files | Valid `.xlsx` | OLE2 `.xls` | ZIP Inner XL | `<10` Numeric `.xlsx` | Corrupt/Bad OOXML | Manifest DOIs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `C246` | 234 | 226 | 3 | 0 | 37 (16.4%) | 0 | **79** (vs 80) |
| `C216` | 281 | 267 | 8 | 36 | 66 (24.7%) | 0 | 80 |
| `C218` | 312 | 304 | 0 | 58 | 44 (14.5%) | 0 | 80 |
| `C252` | 317 | 300 | 2 | 67 | 46 (15.3%) | 0 | 78 |
| `C257` | 200 | 185 | 4 | 43 | 40 (21.6%) | **7** (4 corrupt, 3 bad) | **54** (vs 58) |
| `C248` | 94 | 93 | 1 | 0 | 3 (3.2%) | 0 | 61 |
| `C214` | 210 | 193 | 8 | 56 | 27 (14.0%) | 0 | 80 |
| `C206` | 101 | 101 | 0 | 0 | 4 (4.0%) | 0 | 77 |
| `C224` | 176 | 173 | 2 | 0 | 14 (8.1%) | 0 | 80 |
| `C193` (R1) | 509 | 492 | 14 | 0 | 67 (13.6%) | 0 | 96 |
| `C194` (R1) | 383 | 363 | 16 | 0 | 58 (16.0%) | 0 | 102 |
| **TOTAL** | **2,817** | **2,697** | **56** | **260** | **406 (15.1%)** | **7** | — |

- **`C257` has 7 corrupt/bad OOXML files and only 54 unique DOIs in its manifest vs 58 claimed papers** (plus 2 DOIs overlapping `C216`).
- **10 cross-cluster DOI overlap pairs** exist across R2 clusters (e.g., `10.1038/s41467-026-69050-7` is counted in `C248`, `C206`, and `C224`).
- **`C214` (Top-4 TCM/Pharm `0/80`)**: **31/80 (38.8%)** are contributing-affiliation co-authors rather than senior/last authors.
- **`C224` (JLU/XMU/SCU/SDU `0/80`)**: 3 of its 4 post-hoc overlaps are already marked `in_master_l1: true`.

---

## 4. Vector 2 — Independent False-Negative Re-Scan (Confirmed Missed Candidates)

Re-scanning all 2,817 raw files (including in-memory `.zip` extraction, live `<f>` formulas, `CONST_RATIO_K`, `FULL_CONST_OFFSET`, and Rule #7 `PARTIAL_70PCT_OFFSET_R7`) found **2 genuine, zero-formula, unflagged anomalies missed inside `C216`** (and cleared 3 raw alerts as benign):

1. **`RT17-FN-01` — `C216` / `Xiangya` (claimed `0/20 = 0.00%` clean!) / PMID `39462094`** (*Commun Biol* 2024, `42003_2024_7118_MOESM3_ESM.xlsx`, **`workbook_total_formulas = 0`, `sheet_formulas = 0`**):
   - Sheet `Fig.6D`: Two treatment groups show **6/6 exact 8-significant-digit constant scaling** between `B3:B8/C3:C8` and `H6:H11/I6:I11` with **different multipliers per group**:
     - `CP` (`H/B`): **`0.38716666`** (6/6 exact!)
     - `YL109+CP` (`I/C`): **`0.40410000`** (6/6 exact!)
   - Zero formulas, zero unit/normalization header. Verdict: **`QUALIFIED_L1_ALT_POSSIBLE`** (missed by `C216`).
2. **`RT17-FN-02` — `C216` / `FAH-USTC` / PMID `42337255`** (*Nat Commun* 2026, **`41467_2026_74367_MOESM4_ESM.zip::d743fa_DATA_Source-manuscript.xlsx`**, **`workbook_total_formulas = 0`, `sheet_formulas = 0`**):
   - Sheet `Figure5d` (`Energy consumption (kWh)` vs `Time (d)`): `PSA-LOMT` (Col E) == `EED-LOMT` (Col D) **`+ 1.45888 kWh`** EXACTLY across all 5 non-zero timepoints (4, 8, 12, 16, 20 d; both `Bar-Y` and `Line-Y` blocks). Row 4/15 (`t=0`) shows `D4=5.736` vs `E4=1.51624` (`0.05736 + 1.45888`, plausible 100× decimal typo). Verdict: **`QUALIFIED_L1_ALT_POSSIBLE`** (missed by `C216`).

**Benign FP Alerts Explicitly Cleared (Discipline Check):**
- `C214` / `NJUCM` / `PMC12901055`: Exact `1.67×` ratio in `Fig.2I`/`Fig.6D` is explicitly labeled **`*1.67`** in headers `F11`/`F12` (dilution factor).
- `C193` / `CIBR` / `PMC10933337`: `ARITH_CONST_FORMULA` alerts (`E21-0.07`, `D41-0.056`, `E6-0.141`) are explicitly labeled **`minus blank`** OD450 subtraction.
- `C194` / `THU_LifeSci` / `PMC13518894`: `Supp.Fig.4b/c/d` exact clones are the shared default cryo-ET ablation baseline.

---

## 5. Vector 3 — Direct Contradiction With the AI's Own `live_unique_l1_papers_master.csv`

Strict word-boundary search of the `institution` column in `live_unique_l1_papers_master.csv`:
- **Top-10 / Comprehensive Flagship Hospitals**: **`56` unique L1 DOIs** (**`22` `PRIORITY_INVESTIGATION`**) — including WCH (7), Xiangya (6), Qilu (6), FAH-USTC (3), Zhongshan Fudan (4), FAHZU (4), FAHSYSU (1), Renji (1), SRRSH (3), SYSMH (3), PUMCH (2), NJGLH (5), GDPH (2), CQMU1 (4), Anzhen/Xuanwu (5).
- **Top-4 National Cancer Centers**: **`12` unique L1 DOIs** (**`9` `PRIORITY_INVESTIGATION`**) — SYSUCC (6), CHCAMS (4), TMUCIH (2).
- **Top-4 Specialty Hospitals**: **`3` unique L1 DOIs** — SH9H (1), WCHS (2).
- **Elite Life Sciences & Institutes** (claimed `0.00%`): **`21` unique L1 DOIs** (**`7` `PRIORITY_INVESTIGATION`**) — notably **Tsinghua School of Life Sciences (`11` hits, 6 `PRIORITY_INVESTIGATION` incl. 2 *Nature* 2026 papers: `10.1038/s41586-026-10167-6` & `10.1038/s41586-026-10591-8`)**, PKU LifeSci (2), Fudan LifeSci (1), ZJU LSI (1), NIBS (2), CAS ION (1), BIT (1), BUCM (1), GZUCM (1), SPU (1).

---

## Bottom-Line Recommendation for v4 Report
1. **RETRACT** the `"0/300 (0.00%)"` Top-10 Flagship Hospital claim and replace with honest, non-overlapping, zero-pre-sub rates that DO NOT subtract known L1 hits (`C216+C218+C246` = `4/238 = 1.68%` before auditing the 2 newly found missed candidates).
2. **RETRACT** the `"0/153 (0.00%)"` PKU/THU/FD/ZJU + NIBS/ION/SZBL/CIBR claim — explicitly disclose that `C193`/`C194` used a **50,110-DOI pre-exclusion filter** and reconcile with the **18 master-ledger L1 hits** at those exact institutions.
3. **Quarantine / re-fetch** the 7 corrupt/bad OOXML files and 4 missing manifest DOIs in `C257`, deduplicate the internal duplicate DOI in `C246`, and formally adjudicate **`RT17-FN-01` (Xiangya PMID `39462094`)** and **`RT17-FN-02` (FAH-USTC PMID `42337255`)**.
