# RT-23 Independent Red Team Report: Weaponized BUG-08 & Shared-Formula (`<f t="shared"/>`) False-Positive Hunt

**Auditor**: RT-23 (Hostile External Red Team)  
**Date**: 2026-12-21  
**Scope**: Full local (`src/`, `reports/`) + remote (**R1** & **R2**) codebase audit for `f_el.text` shared-formula bugs, plus direct OOXML `<f>` inspection across **972 / 1,037** (`93.7%`) Excel L1 papers on **R2** (`75,074` cached `.xlsx`/`.xlsm` indexed; `7,182` unique files scanned) and **127 / 1,037** on **R1** (`15,853` indexed; `928` unique files scanned), followed by exact `xml.etree.ElementTree` verification of all `137` priority-mechanism / zero-formula-claim candidate papers containing empty `<f t="shared" si="..."/>` child cells.

---

## Executive Verdict

1. **BUG-08 IS REAL, SEVERE, AND SYSTEMIC ACROSS 85+ SCRIPTS (LOCAL + R1 + R2).**
   - `quick_ooxml_triage.py` (`L185, L211, L263`) checks `f_el.text` instead of `f_el is not None`, silently treating Excel dragged shared-formula child cells (`<f t="shared" si="0"/>` with empty text) as **hardcoded zero-formula values** (`hp_exact_zero_formula`).
   - `excel_forensics.py` (`L359–363`) copies the **untranslated master formula string** onto every shared-formula child cell (failing to offset relative cell refs by `row_delta, col_delta`), and `L1150` skips all shared formulas during cache-mismatch checks.
   - The `if f_el is not None and f_el.text:` / `if f_el is None or not f_el.text: continue` template bug propagated across **70 scripts in 41 R2 cluster directories** (`audit_C145`, `C158`, `C163`, `C170`, `C180`, `C181`, `C186`, `C187`, `C191`, `C198`, `C199`, `C201`, `C202`, `C204`, `C205`, `C206`, `C207`, `C213`, `C214`, `C219`, `C222`, `C223`, `C224`, `C225`, `C226`, `C229`, `C232`, `C235`, `C239`, `C240`, `C242`, `C244`, `C246`, `C248`, `C250`, `C251`, `C253`, `C254`, `C256`, `C259`, `BH2`), **3 scripts on R1** (`audit_C155`), and **12 local scripts** (`cluster_c10_audit.py`, `cluster_c26_xmu_audit.py`, `c13_step6_inspect_candidates.py`, `c37_step4c_deep_smoking_guns.py`, `C8`, `C106`, `C155`, `C158`, `C163`, `BH2`).
   - **By contrast**, newer blinded/standardized scanners (`scan_ooxml_12det.py`, `02_scan_m15_blind.py`, `02_scan_m15b_blind.py`, `02_scan_m26/27/28_blind.py`, `02_scan_c210/c238/c247.py`, `adversarial_ooxml_audit_r2.py`) properly handle `t="shared"`.

2. **ACTUAL FP-1 IMPACT ON `live_unique_l1_papers_master.csv`: LOWER THAN FEARED, BUT EXPOSES 12 FALSE `<f>=0` SHEET-LEVEL CLAIMS & UNDER-COUNTS LIVE FABRICATION FORMULAS.**
   - **`0 / 972`** R2 papers (and **`0 / 127`** R1 papers) have `total_f > 0 AND f_with_text == 0` (Excel always emits at least one master `<f>` with text).
   - **`284 / 972` (29.2%)** matched Excel L1 papers on R2 contain empty `<f t="shared" si="..."/>` child cells (`264` with `>= 5` empty shared children).
   - **`74 / 245` (30.2%)** papers whose `evidence_brief` explicitly claims **"0 公式 / `<f>=0` / zero-formula"** actually contain empty `<f t="shared"/>` child cells in their cached workbooks (`88 / 245 = 35.9%` contain *any* `<f>` element).
   - **Exact `ElementTree` verification of all `137` priority-mechanism / zero-formula-claim candidates**:
     - `137 / 137`: Confirmed real empty `<f t="shared" si="..."/>` child cells.
     - `101 / 137`: Non-summary data-column shared formulas (`>= 3` empty children).
     - **`30 / 137`**: Empty shared-formula child cells inside the **exact same Figure sheet** cited in `evidence_brief`.
     - **`13 / 137`**: Non-summary data-column shared formulas on the exact flagged Figure sheet (`5` explicitly claiming `<f>=0`!).
   - **Adjudication of the 30 exact-verified flagged-figure-sheet hits**:
     - **`RETRACT_CLAIM_FP`: 0 / 30** — None of these 30 papers is a pure benign FP-1 where a dragged normalization/ratio shared formula *caused* the synthetic L1 flag.
     - **`QUALIFIED_L1_ALT_POSSIBLE`: 12 / 30** — `evidence_brief` inaccurately writes `<f>=0` / `"0 公式"` at sheet/paper level despite live `<f>` + empty `<f t="shared"/>` child cells existing on the exact flagged Figure sheet (adjacent `AVERAGE/STDEV/SEM`, ratio, `-LOG10`, or `100-B-C` balance columns). These claims must be corrected to cell-range precision (`target_range_formulas = 0`, `sheet_total_formulas > 0`).
     - **`CONFIRMED_PRIORITY_L1`: 18 / 30** — Including **3 papers where the empty `<f t="shared"/>` child cells are themselves LIVE FABRICATION FORMULAS** that `f_el.text` *under-counted*:
       - `10.1038/s41467-024-50611-7` (`Fig. 1`): `BY89:BY99 = CB89+0.5236`, `CE89:CE99 = CB89-2.354` (`sc=26` empty shared children missed by `f_el.text`!).
       - `10.1038/s41467-022-29493-0` (`Suppl. Fig. 14b-c`): `D84:D120 = (B84+C84)/2`, `G84:G120 = (E84+F84)/2` (`sc=360` empty shared children + `10` masters = `370` live midpoint fabrication formulas!).
       - `10.1038/s41467-026-68813-6` (`Fig. 4`, `Fig. 5`): Live `=AH...+6` fabrication formulas (`sc=28` in `Fig. 4`, `sc=79` in `Fig. 5`).

---

## Quantitative Summary Table

| Metric | R2 (Primary Cache) | R1 (Secondary Cache) |
|---|---:|---:|
| Cached `.xlsx`/`.xlsm` indexed | `75,074` | `15,853` |
| Excel L1 target papers matched (of `1,037`) | `972` (`93.7%`) | `127` (`12.2%`) |
| Unique `.xlsx` files scanned | `7,182` | `928` |
| Papers with `total_f > 0` AND `f_with_text == 0` | `0` | `0` |
| Papers with ANY `<f>` element | `367` (`37.8%`) | `47` (`37.0%`) |
| Papers with empty `<f t="shared"/>` child cells | **`284`** (`29.2%`) | **`38`** (`29.9%`) |
| Papers with `>= 5` empty `<f t="shared"/>` child cells | `264` (`27.2%`) | `34` (`26.8%`) |
| Claimed zero-formula (`0 公式`/`<f>=0`) papers | `245` | `20` |
| … of which actually have ANY `<f>` | `88` (`35.9%`) | `10` (`50.0%`) |
| … of which have empty `<f t="shared"/>` | **`74`** (`30.2%`) | **`6`** (`30.0%`) |
| Priority-mechanism papers (`affine/offset/midpoint/SEQ6`) | `291` | `27` |
| … of which have empty `<f t="shared"/>` | `93` (`32.0%`) | `9` (`33.3%`) |
| Exact `ElementTree` verified (flagged Fig sheet, empty shared) | **`30`** | `6` (fast-scan) |
| … non-summary data-col shared on flagged Fig sheet | **`13`** (`5` claim `<f>=0`!) | — |

---

## Notable Affected Papers (Exact `ElementTree` Verified)

| DOI | Cluster(s) | Claimed `<f>=0`? | Flagged Sheet (`sc_empty` / `sm`) | Shared Formula Masters | RT-23 Verdict |
|---|---|---:|---|---|---|
| `10.1038/s41467-026-77923-0` | `C16` | Yes | `sFig 4` (`78` / `11`) | `AVERAGE(D4:M4)`, `_xlfn.STDEV.P(D4:M4)`, `O4/3.162` | `QUALIFIED_L1_ALT_POSSIBLE` (inaccurate sheet `<f>=0`) |
| `10.1038/s41467-024-48200-9` | `C42` | Yes | `Fig. 1` (`9` / `1`) | `100-B274-C274` (`D274:D283`) | `QUALIFIED_L1_ALT_POSSIBLE` (inaccurate sheet `<f>=0`) |
| `10.1038/s41467-020-19061-9` | `C55` | Yes | `fig5e,g,j` (`48` / `15`) | `D4/E4`, `K4/L4`, `R4/S4` | `QUALIFIED_L1_ALT_POSSIBLE` (inaccurate sheet `<f>=0`) |
| `10.1038/s41419-025-08048-3` | `C98` | Yes | `Figure 4H` (`41` / `4`) | `AVERAGE(B2:D2)`, `J3-$K$3` | `QUALIFIED_L1_ALT_POSSIBLE` (inaccurate sheet `<f>=0`) |
| `10.1038/s41589-024-01683-5` | `C27` | Yes | `Supplementary Fig.1` (`11` / `1`) | `-LOG10(AP4)` (`AQ4:AQ15`) | `QUALIFIED_L1_ALT_POSSIBLE` (inaccurate sheet `<f>=0`) |
| `10.1038/s41467-024-50611-7` | `C50; C59` | No | `Fig. 1` (`26` / `3`) | `BY89:BY99: CB89+0.5236`, `CE89:CE99: CB89-2.354` | `CONFIRMED_PRIORITY_L1` (live fab **under-counted**) |
| `10.1038/s41467-022-29493-0` | `C29` | No | `Suppl. Fig. 14b-c` (`360` / `10`) | `(B84+C84)/2`, `(E84+F84)/2` | `CONFIRMED_PRIORITY_L1` (live fab **370 formulas**) |
| `10.1038/s41467-026-68813-6` | `C99` | No | `Fig. 4` (`28`/`7`), `Fig. 5` (`79`/`14`) | `=AH...+6` live fab + summaries | `CONFIRMED_PRIORITY_L1` (live fab) |
| `10.1038/s41467-022-29082-1` | `C81` | No | `Figure 2b..j` (`31` / `1`) | `AJ7:AJ38: AJ6+0.01` (x-axis step) | `CONFIRMED_PRIORITY_L1` (flagged cols `AN5:AP38`) |
| `10.1038/s41467-025-59735-w` | `C36` | No | `Figure 3d` (`81` / `2`), `3e` (`81`/`2`) | `O6:O69: M6/N6`, `N6:N69: L6/M6` | `CONFIRMED_PRIORITY_L1` (raw EC1/EC2 `-3.100`) |

---

## Mandatory Remediation Recommendations

1. **Patch `quick_ooxml_triage.py` immediately**:
   - Line 211: store `has_formula = (f_el is not None)` (boolean!) alongside `ftxt = (f_el.text or "").strip()`.
   - Line 263: skip pairs where `has_f1 or has_f2`, **never** `if f1 or f2:`.
2. **Patch `excel_forensics.py` (`L359–363`)**:
   - Implement proper OOXML shared-formula reference translation (`row_delta`, `col_delta` preserving `$` absolute anchors) instead of copying the untranslated master formula string.
3. **Standardize all future cluster scripts on `f_el is not None`**:
   - Deprecate the buggy R2 clone template (`02_forensics_c*.py`, `04_clean_rescan_c*.py`, `02_comprehensive_audit_c*.py`) and report **both** `workbook_total_formulas` and `target_range_formulas` (counting empty `<f t="shared"/>` tags explicitly).
