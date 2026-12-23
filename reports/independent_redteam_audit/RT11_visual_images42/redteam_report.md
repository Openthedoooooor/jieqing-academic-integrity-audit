# RT-11 Hostile Independent Red-Team Re-Audit: All 42 Visual Image Forensics L1 Papers

**Scope**: All **42** Visual Image Forensics L1 papers (`manifests/images_42.json`): the **39** audited by `ADV-6` plus the **3 `API_LOCKED_UNFLAGGED` papers missed completely by `ADV-6`**.
**Method**: Direct visual inspection via `read_file` of **42/42 (100%)** local evidence plates/diffmaps + live parallel Crossref & PubMed XML (`efetch`) verification of retraction/erratum/EoC status and full author affiliations.

## 1. Verdict Summary (Challenge to ADV-6's `"39/39 = 0.0% FP"` Claim)

| Standardized Verdict | Count | % of 42 | Change vs Prior |
|---|---:|---:|---|
| `CONFIRMED_PRIORITY_L1` | **31** | 73.8% | −1 (`PNAS 2026` → `NON_MAINLAND_LEAK`), +1 (`Cell Death Dis 2021` from unflagged 3) |
| `QUALIFIED_L1_ALT_POSSIBLE` | **7** | 16.7% | +1 (`Cell Death Dis 2018` from unflagged 3) |
| `ALREADY_CORRECTED_OR_EOC` | **2** | 4.8% | Unchanged (both confirmed via live PubMed/Crossref) |
| `NON_MAINLAND_LEAK` (**FP-10**) | **2** | 4.8% | **NEW!** ADV-6 missed UIUC (`PNAS 2026`) AND never audited Tufts (`Commun Biol 2022`) |
| `RETRACT_CLAIM_FP` (visual FP-8) | **0** | 0.0% | **0/42** visual false positives; all 42 image duplications are physically real |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` (FP-11) | **0** | 0.0% | **0/42** missing evidence plates |
| **Total** | **42** | **100.0%** | Active Mainland survival (`CONFIRMED + QUALIFIED`): **38/42 (90.5%)** |

> **Bottom Line on ADV-6**: ADV-6's **visual forensics** precision holds up remarkably well (**0/42 visual false positives**, **0/42 missing plates**, and all 8 "half-patched" errata verified via live API). However, ADV-6's headline **"0.0% FP / 39/39 Mainland China"** claim fails **FP-10 (jurisdictional attribution)** and completeness: **2/42 (4.8%)** are **US-led (`NON_MAINLAND_LEAK`)**, **1 additional paper** has US/NIH first & last authors, and ADV-6 completely skipped **3 `API_LOCKED_UNFLAGGED` papers**.

## 2. Critical Red-Team Catches

### A. FP-10 `NON_MAINLAND_LEAK` (2 Papers — Must Be Quarantined Out of Mainland China L1)
1. **`#4` `10.1073/pnas.2504976123`** (*PNAS* 2026, `PMC13099676`, `PMID 41984833`) — **missed by ADV-6!**:
   - **Visual**: **REAL** (`Fig. 1P` `N/P 10:1` vs `5:1` GFP overlap + 1.44× gain shift + shifted scale bar).
   - **Live PubMed XML**: **18/19 authors are at UIUC (USA)**, including first author `Joonsu Han`, co-corresponding `Xing Wang` (UIUC), and last/senior author `Hua Wang` (UIUC). Only middle co-author `[15/19] Jian Liu` is at ZJU-UoE Institute (Haining, China).
2. **`#19` `10.1038/s42003-022-03597-1`** (*Commun Biol* 2022, `PMC9233706`, `PMID 35752711`) — **one of the 3 unflagged papers skipped by ADV-6!**:
   - **Visual**: **REAL** (`Fig. 7e` Day 64 vs `Fig. 8d` Day 39 DAPI/TUNEL overlay).
   - **Live PubMed XML**: First author `Nil Vanli` (**Tufts Medical Center, Boston**), co-first/2nd `Jinghao Sheng` (Tufts + ZJU), last/corresponding author `Guo-Fu Hu` (`guo-fu.hu@tufts.edu`, **Tufts Medical Center, Boston, USA**).

### B. Adjudication of the 3 `API_LOCKED_UNFLAGGED` Papers Skipped by ADV-6
1. **`#19` `10.1038/s42003-022-03597-1`** (*Commun Biol* 2022) → **`NON_MAINLAND_LEAK`** (Tufts Medical Center lead; visual dup real).
2. **`#21` `10.1038/s41419-021-04315-1`** (*Cell Death Dis* 2021, `PMC8566582`, `PMID 34732693`) → **`CONFIRMED_PRIORITY_L1`** (unmistakable 90°-rotated crystal-violet colony-formation well `Fig. 2E` `shNC` vs `Vector`; live Crossref/PubMed CLEAN; Mainland China affiliated).
3. **`#34` `10.1038/s41419-018-0708-5`** (*Cell Death Dis* 2018, `PMC5986788`, `PMID 29867110`) → **`QUALIFIED_L1_ALT_POSSIBLE`** (exact same MitoTracker confocal field + tilted green ROI box in `Fig. 2g` and `Fig. 4c`, **both labeled `Succinate 200 uM`** — undisclosed same-condition reuse; live Crossref/PubMed CLEAN; Mainland China affiliated).

### C. Notable Borderline / Attribution Caveats Inside `QUALIFIED_L1_ALT_POSSIBLE` (7 Papers)
- **`#12` `10.1002/hep.32538`** (*Hepatology* 2023, `PMID 35460276`): **Borderline FP-10 warning** — first author `Tingting Yan` and last author `Frank J. Gonzalez` are at **NCI/NIH (Bethesda, MD, USA)**, collaborating with PKU HSC (`Changtao Jiang`), CCMU (`Aijuan Qu`), CPU (`Haiping Hao`), and Tongji (`Weiwei Liu`). Already conservatively downgraded to `QUALIFIED_L1_ALT_POSSIBLE`.
- **`#25` `10.1038/s41423-019-0313-2`** (*CMI* 2020, `PMID 31649305`): Extremely small, low-texture Day 1 single spheroid (`Con` vs `IgG`, ~1.08× zoom) — properly kept `QUALIFIED_L1_ALT_POSSIBLE`.
- **`#39` `10.18632/oncotarget.9709`** (*Oncotarget* 2016, `PMID 27270316`): Visually confirmed 90° CCW rotation (`Fig. 1A T/H/H-B16F0 control` vs `Fig. 7D uninoculated control`). Kept `QUALIFIED_L1_ALT_POSSIBLE` conservatively because both are labeled `control`.
- **`#7` `10.2337/db24-0701`** (*Diabetes* 2025): Identical tube-formation image + inset (`Fig. 4K NC` vs `Fig. 5H NC mimics`), contradictory bar charts (~55 vs ~22 mm/mm²; ~48 vs ~180 tubes/field). Kept `QUALIFIED_L1_ALT_POSSIBLE`.
- **`#9` `10.7554/elife.104028`** (*eLife* 2025): Identical *C. elegans* brightfield with yellow tint (`WT on SS`, `n=77` vs `n=94`). Live PubMed refs are only `UpdateOf` preprint/version records (no Erratum/Correction). Kept `QUALIFIED_L1_ALT_POSSIBLE`.
- **`#27` `10.1016/j.apsb.2018.11.004`** (*APSB* 2019): Identical liver TUNEL IHC field (`Ctrl` vs `Ctrl`). Kept `QUALIFIED_L1_ALT_POSSIBLE`.

### D. Verified `ALREADY_CORRECTED_OR_EOC` (2) & Half-Patched Errata (8)
- Live PubMed/Crossref confirms **`#29` `10.1038/s41419-019-1437-0`** (Correction `10.1038/s41419-019-2096-x`, `PMID 31719521`) and **`#42` `10.1038/ncomms2282`** (EoC `10.1038/s41467-025-62941-1`, `PMID 40817264`, 2025-08-15; also confirms ADV-6's `Fig. 1e → Fig. 1f` subpanel correction).
- All **8** "half-patched" errata kept in `CONFIRMED_PRIORITY_L1` are confirmed via live API to leave the flagged image duplication untouched.

## 3. Deliverables
- [verdicts.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT11_visual_images42/verdicts.json) (all 42 papers)
- [summary.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT11_visual_images42/summary.json) (exact counts & rates)
- [redteam_report.md](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT11_visual_images42/redteam_report.md) (this memo)
