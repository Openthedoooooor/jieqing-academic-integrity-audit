# RT-18 Independent Statistical Re-computation & Claim Consistency Audit

**Auditor:** RT-18 (Independent Hostile Red Team)  
**Date:** 2026-12-21  
**Scope:** Full independent recomputation and cross-document consistency audit of `scientific_integrity_grand_trends_report_v3.html`, `live_interim_synthesis_report.md`, `live_interim_synthesis_metrics.json`, `live_unique_l1_papers_master.csv`, `retracted_fp_exclusions.json`, `jieqing_17yr_primer_iclac_timeseries_v2.csv`, `M34`, `C227`, `C240`, `C226`, `C245/C247`, and `audit-project-memory/SKILL.md`.

---

## Executive Verdict

The **underlying arithmetic of most core Fisher exact tests and the 17-year BLAST/ICLAC v2 time series reproduces accurately**. However, the synthesis layer (`v3.html`, `live_interim_synthesis_report.md`, and `SKILL.md`) suffers from **1 CRITICAL seed-inclusion bias**, **4 HIGH-severity internal contradictions / stale-sync errors**, and **multiple misleading headline framings**:

| ID | Severity | Claim / Metric | Verdict | Key Finding |
|---|---|---|---|---|
| **RT18-C01** | **CRITICAL** | HMU Pharm `27.3% vs 0%, p=0.0367*` | **RETRACT (Seed Bias)** | `3/11` **includes 2 prior explicit seeds**! Excluding seeds: **`1/7 (14.29%) vs 0/20 (0.00%)`, Fisher `p = 0.2593` (NOT significant)**. Also `7/9` Crossref checks in `C227/summary.json` hit `err:ReadTimeout`. |
| **RT18-C02** | **HIGH** | `M34` Clinical Regression & Med-AI | **Reg Confirmed; AI Stale** | Reg `15/700 (2.14%) vs 0/350 (0.00%)`, **`p = 0.003853`** survives cleanly (`0/15` in exclusions). **Med-AI**: `10.4274/dir.2023.232386` is `CONFIRMED_L1` in M34 but **`RETRACTED_FP`** in `retracted_fp_exclusions.json`! Removing it shifts CN AI from `4/300 (1.33%)` to **`3/300 (1.00%)`** (`p = 0.2287` vs `0.4498`). |
| **RT18-C03** | **HIGH** | C1–C11 Ring-3 Campus `0/58` vs Hosp `9/98` (`p=0.026857`) / `12/104` (`p=0.004524`) | **Qualified (Post-hoc Pooling)** | Exact math reproduces. **Fragility**: removing just 3 of 9 hospital hits yields `p = 0.0849` (NS). **Selection bias**: post-hoc pools only `C1+C4` vs `C3+C5+C11`, omitting `C2` (`1/20`), `C7` (`2/60`), and later Top-18 flagship hospitals (`2/436 = 0.46%`). `1` C5 hit (`10.1002/advs.202512494`) has a published Correction. |
| **RT18-C05** | **HIGH** | `live_interim_synthesis_report.md` Omics `208` vs `198` separated | **Stale Contradiction** | Modality table (line 20) & metrics JSON (line 70) still list **Omics L1 = `208`**, while `live_unique_l1_papers_master.csv` contains only **`10`** co-tagged Omics rows (`9` with Excel, `1` with BLAST). The 6 hard-core modalities sum to `1,551` (`1,539 + 12` multi-modal overlaps). |
| **RT18-C07** | **HIGH** | `1,539` "unretracted L1" headline | **Notice Bundling** | `60/1,539` have live journal notices (`36 CORRECTION`, `21 ALREADY_CORRECTED_OR_EOC`, `2 EOC`, `1 CORRECTION_FIXES_ANOMALY`), leaving **`1,479` `CLEAN`**. |
| **RT18-C08** | **HIGH** | "`381` empty briefs backfilled" (`SKILL.md`) / `v3.html` backfilled table | **False Completion** | **`464 / 1,539 (30.15%)`** rows in `live_unique_l1_papers_master.csv` still have **EMPTY `evidence_brief`**, including **`254/254 (100%)` of Closed-Form Clinical/ML** and **`2/2 (100%)` of PDF-Vector**. |
| **RT18-C04** | **MEDIUM** | 17-Yr BLAST & ICLAC v2 | **v2 Exact; v1 Stale in MD** | `v2` reproduces to 4 decimals (`47/512 = 9.18%`, trend `p = 0.7926`; Med `13.42%` vs LifeSci `2.88%`, `p = 2.79e-5`; ICLAC `8.14% -> 1.62%`, `p = 1.42e-6`; 2026 `0.63%`). **BUT** `live_interim_synthesis_report.md` line 230 still prints the obsolete `v1` numbers (`N=616`, `8.33% -> 1.40%`, `6.0×`, `9.03%`). |
| **RT18-C06** | **MEDIUM** | `72` exclusions (`62+3+8+1`) | **Arithmetic Misstatement** | `62 + 3 + 8 = 73` with **1 overlap** (`10.3389/fimmu.2024.1476479`) = `72` unique. Adding `1` demoted L2 (`10.1038/s41586-025-08656-1`) = **`73` total unique actions**, not `72`. |
| **RT18-C09** | **MEDIUM** | Top-100 = `98/99 (99.0%)` | **Metric Bundling** | `99 = 100 - 1 PENDING`. Of `98`: **`74` 🔴 `PRIORITY` (`74.7%`)** + `22` 🟠 `QUALIFIED` + `2` 🔵 `ALREADY_CORRECTED` + `1` ❌ FP (`rank 16`). |
| **RT18-C10** | **MEDIUM** | `C9 Phys/Eng 6.88%`, `ZZU 10.26%`, `NatChem 10.0%` | **Rate Discrepancy** | `C240/summary.json` is **`5/80 = 6.25%`**, not `6.88%` (Fisher `p = 1.00` either way vs `10/156 = 6.41%`). `ZZU 4/39 = 10.26%` & `NatChem 4/40 = 10.0%` arithmetic OK (compare `C247` chem flagship replication: `3/80 = 3.75%` new / `4/80 = 5.0%` total). |
| **RT18-C11** | **MEDIUM** | Auto-discovered cluster table in MD | **Broken Rendering** | >100 rows render as `180/0 (0.0%)`, `13/0 (0.0%)`, `11/0 (0.0%)` due to unjoined denominators in `build_live_meta_analysis.py`. |
| **RT18-C12** | **LOW** | `Nature` main `27` + flagships `163` | **Confirmed (Minor Hygiene)** | Exact match in master CSV (`27` + `163` = `190`). Minor casing split: `Nature Biomedical Engineering` (4) vs `Nature biomedical engineering` (2). |

---

## Key Multiple-Testing & Methodological Risks

1. **Seed-Inclusion Bias (`C227` HMU Pharm)**: Never include pre-selected discovery seeds in the numerator/denominator of a Fisher exact test claiming school-wide escalation (`p = 0.0367` collapses to `p = 0.2593`).
2. **Post-Hoc Pooling & Selective Subgroup Highlighting**: Across 259 clusters and 41 methodology waves, reporting unadjusted two-sided Fisher exact p-values (`p = 0.027`, `p = 0.037`, `p = 0.044`) without Benjamini-Hochberg/Bonferroni correction inflates false discovery risk. Only tests with `p < 1e-4` (e.g., 17-yr ICLAC drop `p = 1.42e-6`, Med vs LifeSci BLAST `p = 2.79e-5`) and pre-registered comparisons (`M34` regression `p = 0.00385` survived FP audit) are robust.
3. **Unretracted vs Already-Corrected Separation**: All `60` papers with journal notices (especially `21` `ALREADY_CORRECTED_OR_EOC` and `1` `CORRECTION_FIXES_ANOMALY`) must be presented separately from the `1,479` `CLEAN` (unaddressed) L1 count.

## Required Remediation Before Publication

1. **Retract or correct** the HMU Pharmacology `27.3%, p=0.0367*` claim to `1/7 (14.3%) vs 0/20 (0%), p=0.2593 (NS, seeds excluded)` and re-run the 7 timed-out Crossref checks.
2. **Sync `M34` Med-AI** after purging `10.4274/dir.2023.232386` (`3/300 = 1.00% vs 4/150 = 2.67%, p=0.2287`).
3. **Regenerate `live_interim_synthesis_report.md` & `metrics.json`** so Dimension 1 shows Omics = `10` (co-tagged) / `198` (separated), Dimension 4 uses `v2` (`N=1,184`), and auto-discovered clusters do not print `/0 (0.0%)`.
4. **Backfill or transparently label** the `464` empty `evidence_brief` rows in `live_unique_l1_papers_master.csv` and `v3.html`.
5. **Fix the `C240` `6.88%` → `6.25%`** discrepancy and explicitly state the `1` overlap in `72` exclusions (`+1` demoted L2 = `73` total).
