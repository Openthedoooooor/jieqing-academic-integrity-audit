# RT-06 Independent Hostile Red Team Report — Un-Red-Teamed Source Data Excel Shard 6

**Date:** 2026-12-21  
**Compute Node:** R1 (`~/rt_work/rt06/`, max 6 threads)  
**Manifest:** `unflagged_excel_shard_6.json` (**90** *Nature Communications* 2025–2026 papers: 55 from 2025, 35 from 2026)  
**Live API Coverage:** **90/90** PubMed E-utilities (resolved missing PMID for `10.1038/s41467-025-68270-7` -> `41605919`), **90/90** Crossref, **90/90** Nature Communications OA pages & verbatim notice texts  
**Raw OOXML Coverage:** **89/90** raw `.xlsx`/`.rar`/`.zip` Source Data workbooks directly extracted and parsed (`10.1038/s41467-025-68119-z` is the 90th, already replaced via Author Correction `s41467-026-75190-7`)

## 1. Standardized Verdict Distribution

| Verdict | Count | Share | Notes |
| --- | ---: | ---: | --- |
| `CONFIRMED_PRIORITY_L1` | **88** | **97.8%** | 84 `CLEAN` + 4 with *unrelated* Author Corrections |
| `ALREADY_CORRECTED_OR_EOC` | **2** | **2.2%** | `65355-1` (Fig. 7h) & `68119-z` (Fig. 4c) explicitly replaced |
| `ALREADY_RETRACTED` | **0** | 0.0% | Live Crossref + PubMed verified |
| `NON_MAINLAND_LEAK` | **0** | 0.0% | All 5 `MAINLAND_PLUS_HKTW` papers have Mainland China corresponding PIs |
| `RETRACT_CLAIM_FP` | **0** | 0.0% | Zero false-positive L1 claims in Shard 6 |
| `QUALIFIED_L1_ALT_POSSIBLE` | **0** | 0.0% | — |
| `DEMOTE_TO_L2` | **0** | 0.0% | — |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | **0** | 0.0% | Both `.rar` archives (`68267-2`, `68364-w`) & 74.9 MB `.zip` (`68270-7`) extracted |
| **TOTAL** | **90** | **100.0%** | |

## 2. Critical Red-Team Catches (FP-9, FP-1, Attribution & Metadata Flaws)

### A. FP-9 Reclassifications (`ALREADY_CORRECTED_OR_EOC`: 2 papers)
- **`10.1038/s41467-025-65355-1`** (`https://www.nature.com/articles/s41467-026-78523-8`): Verbatim Author Correction states *"due to data transfer errors, Ct values for Fig. 7h and associated Source Data were incorrect. The figure and Source Data are now updated."* -> **Must be removed from unaddressed L1.**
- **`10.1038/s41467-025-68119-z`** (`https://www.nature.com/articles/s41467-026-75190-7`): Verbatim Author Correction states *"a placeholder image and Source Data for Fig. 4c were published in place of the exact experimental stability data. The figure and Source Data are now replaced."* -> **Must be removed from unaddressed L1.**

### B. 4 Author Corrections Verified **UNRELATED** (Remain `CONFIRMED_PRIORITY_L1`)
- **`10.1038/s41467-025-64597-3`** (`s41467-026-80006-9`): Only fixes sample-size/genotype legend typos (Fig. 8b, 9d, Supp Fig. 2a, 7b, 8f); leaves flagged `1.100000000x` multi-lobe scaling untouched.
- **`10.1038/s41467-025-65333-7`** (`s41467-026-78134-3`): Only fixes text rounding (`0.16` -> `0.14 mmol h-1`).
- **`10.1038/s41467-025-65527-z`** (`s41467-026-76123-0`): Only fixes Supp Fig. 40b & 42b wound areas; leaves flagged `Fig. 6f S. aureus` 5/5 arithmetic midpoint fabrication untouched.
- **`10.1038/s41467-025-66078-z`** (`s41467-026-78177-6`): Only fixes Supp Data 4 motif count, Supp Data 5 labels, Results `1.9` -> `2`; leaves `Fig. 1e` / `Fig. 1b` constant scaling untouched.

### C. Systematic Methodology Flaw: `workbook_total_formulas > 0` in 24/86 (27.9%) Audited Workbooks
- Originating cluster reports repeatedly wrote `"0 formulas"` when they actually meant **`target_range_formulas == 0`**. Across Shard 6, **24/86** audited workbooks contain live XML `<f>` tags (e.g., `AVERAGE`, `STDEV`, `T.TEST`, `SUM`, `VLOOKUP`, `100-B-C-D`, serial dilutions).
- **1 paper confirmed with LIVE FABRICATION FORMULAS:** `10.1038/s41467-026-68813-6` (Qinghua Zhou) retains live `=AH81+6`, `=AH76+6`, `=AH77+6` formulas in `Fig. 4` and `Fig. 5`.
- **1 benign formula cleared (FP-1):** `10.1038/s41467-025-68104-6` `Figure 2h!G4=F4-0.24225` is labeled `OD_Ave- blank` followed by a quadratic ELISA calibration curve (`=336.02*G4*G4-261.3*G4+13.016`). Its L1 status rests on independent keyboard-run fabrication elsewhere in the workbook.

### D. Attribution & Manifest Data-Quality Bugs Caught
- **`10.1038/s41467-025-66293-8` (`PMC12748915`):** Manifest/C204 misattributed to `Hao Yu @ TJU`; verified actual corresponding PI is **`Hongwei Yu`** (`yuhw@email.tjut.edu.cn`) @ **Tianjin University of Technology (TJUT)**. Manifest `evidence_brief` also accidentally pasted text from control paper `PMC11271512`.
- **`10.1038/s41467-025-63456-5`:** Naive HTML notice regex triggered on `"Author Correction"` inside reference `#ref-CR23` (2024 Hodges paper); verified **CLEAN** against live Crossref/PubMed/Nature banner.
- **`10.1038/s41467-025-68270-7` (`PMC12852849`):** Resolved missing PMID -> **`41605919`**; extracted 74.9 MB ZIP (`Table-S24-Figure 5f.xlsx`, `0` formulas) and reproduced `Protein` `C_4..6 == B_4..6` **`20,310/20,310` bit-identically**.

## 3. Rare-Archive & High-Precision Manual Reproduction Highlights
- **`10.1038/s41467-025-63839-8` (`41467_2025_63839_MOESM5_ESM.xlsx`):** `Supplementary Fig. 31` col16 vs col23 (`n=301`, `diff=+0.0015000`, `std=3.20e-18`); `Supp Fig. 32` col17 vs col20 (`+0.0030000`, `std=1.50e-17`); `Supp Fig. 34` col24 vs col28 (`-0.0300000`, `std=4.43e-17`).
- **`10.1038/s41467-025-68267-2` (`MOESM4_ESM.rar`, 7 `.xlsx`):** `Supp Fig. 2c` exact `+1.195860` shift across both `BxPC3` and `PANC1` (`SD=0.204792` identical); `Supp Fig. 2d` exact `+15.53854` shift across both cell lines.
- **`10.1038/s41467-026-68364-w` (`MOESM4_ESM.rar`, 11 `.xlsx`):** `Fig.S2C` `25 μM UTP` `RdRp/VPg / RdRp` constant row scaling (`t=0`: `0.595701/0.595699/0.595685`; `t=1.5`: `0.556634/0.556634/0.556636`).

## 4. Outputs Generated
- `verdicts.json` (90 standardized per-paper records with FP-1..FP-12 checks, formula counts, and notice URLs)
- `summary.json` (machine-readable totals and key findings)
- `redteam_report.md` (this memo)
