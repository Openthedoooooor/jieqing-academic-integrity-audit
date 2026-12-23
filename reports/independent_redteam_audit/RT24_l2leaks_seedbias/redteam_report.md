# RT-24 Red Team Report: Full-Ledger L2-to-L1 Pipeline Leaks, Modality Mislabels & Seed-Bias Audit

- **Scope**: All **1,539 / 1,539** rows of [live_unique_l1_papers_master.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_unique_l1_papers_master.csv) traced back across **337** ingested CSVs + JSON streams, plus code audit of [build_live_meta_analysis.py](file:///d:/coding/论文审查/src/collector/build_live_meta_analysis.py) and headline rate checks against [build_grand_trends_report_v3.py](file:///d:/coding/论文审查/src/collector/build_grand_trends_report_v3.py).
- **Hygiene Confirmed**: `0` duplicate DOIs/PMCIDs/PMIDs in master CSV; `0` unmatched UIDs (`1,539 / 1,539` traced); `0` papers in `demote_l1_to_l2_dois` remaining in master CSV.

## 1. Confirmed L2-to-L1 Pipeline Leaks (8 High-Confidence Cases, 2 Root-Cause Bugs)

### Bug A — `norm_tier()` checks `\bL1\b` BEFORE `\bL2\b` (`build_live_meta_analysis.py:125-128`)
Any L2 row whose `tier` string contains `"Excluded from L1 Rate"` or `"L1/L2"` silently matches `\bL1\b` first and is **promoted to L1**:
1. **`10.1038/s41467-024-46025-0`** (`cluster_C61`): `raw_tier = 'L2-Interpolation (Last/Corr — Excluded from L1 Rate)'` -> **L1 leak (`DEMOTE_TO_L2`)**
2. **`10.1038/s41419-023-05814-z`** (`cluster_C61`): `raw_tier = 'L2-Omics Non-Compliance (Excluded from Excel L1 Rate)'` -> **L1 leak + pure-omics (`GSE154395`) disguised as `Source Data Excel` (`DEMOTE_TO_L2`)**
3. **`10.1038/s42255-024-01093-w`** (`cluster_C13`): `raw_tier = 'L1/L2'` -> promoted to **L1** (`QUALIFIED_L1_ALT_POSSIBLE`)

### Bug B — Monotonic `max()` Tier Override Without Downgrade Precedence (`build_live_meta_analysis.py:864-865, 890-891`)
Across `49` papers with mixed L1 + L2/L3 rows across clusters, `deduplicate_findings()` always takes `max(tier)` (`L1 > L2 > L3`), ignoring conservative L2 re-audits and explicit downgrade text:
4. **`10.1038/s42003-026-10332-7`** (`Comms Biol`): `cluster_C2` graded **L2** (`C2-R3-L2-01`, `"严格定级 L2"`), overridden by `cluster_C147` **L1** (`C147-H01`) -> **`DEMOTE_TO_L2`**
5. **`10.1038/s41467-024-48282-5`** (`Nat Commun`): `cluster_C63` graded **L2** (`C63-L2-04`), overridden by `cluster_C235` **L1** -> **`DEMOTE_TO_L2`**
6. **`10.1038/s41467-024-49549-7`** (`Nat Commun`): `cluster_C2` graded **L2** (`C2-R2-L2-01`), overridden by `hunt_c9_hospital_jieqing` **L1** (`L1-04`) -> **`DEMOTE_TO_L2`**
7. **`10.1038/s41467-024-54488-4`** (`Nat Commun`): `hunt_c9_hospital_jieqing` graded **L2** (`L2-01`, `"审慎定级L2"`), overridden by `cluster_C235` **L1** -> **`DEMOTE_TO_L2`**
8. **`10.7150/thno.122009`** (`Theranostics`): `cluster_C215` brief literally says `"Strictly downgraded from L1 to L2 under 0.0% FP policy"` -> **`DEMOTE_TO_L2`** (and mislabeled as `Source Data Excel` despite being a pure BLAST primer typo!)

## 2. Confirmed Modality Mislabels (26 Papers)
Root cause: `infer_modality()` (`build_live_meta_analysis.py:432-452`) suppresses `"omics"`/`"blast"` path fallbacks when `is_cluster_dir=True` and omits `"method_m8_"`, `"method_m11_"`, `"method_m12_"` from the closed-form list:
- **1 pure-omics disguised as `Source Data Excel`**: `10.1038/s41419-023-05814-z` (private `GSE154395` only).
- **2 pure-BLAST mislabeled as `Source Data Excel`**: `10.1038/s44321-026-00469-7`, `10.7150/thno.122009`.
- **12 M8 closed-form papers mislabeled as `Biomedical Statcheck / Recomputed Stats`** (all with empty `evidence_brief`!): entire `method_M8_crosspaper_stat_collision` cohort.
- **11 M11/M12 HTML/XML table Mean±SD clones mislabeled as `Source Data Excel`**: `method_M12_5specialties_rct` & `method_M11_tcm_clinical_netpharm`.

## 3. Unnormalized Journal Names (11 Split Pairs)
`CANON_JOURNALS` misses case/punctuation variants, fragmenting counts across 11 journals including:
- `Nature Biomedical Engineering` (4) vs `Nature biomedical engineering` (2) -> **6**
- `EMBO Reports` (7) vs `EMBO reports` (2) -> **9**
- `Science Advances` (4) vs `Science advances` (1) -> **5**
- `JCI Insight` (2) vs `JCI insight` (2) -> **4**
- `Cell Death Discovery` (4/1), `Cellular & Molecular Immunology` (2/1), `Frontiers in Immunology` (3/1), `BMC Biology` (1/1), `Cell Reports Medicine` (1/1), `Acta Pharmaceutica Sinica B` (2/1), `Discover Oncology` (2/1).

## 4. Seed-Inclusion Bias & Denominator Audit (`v3.html`)
- **CONFIRMED SEED BIAS — HMU Pharmacology (`C227`)**: `v3.html` prints **`3/11 (27.3%)` vs non-pharm `0/20`, `p=0.0367*`**. Raw `C227/summary.json` explicitly reports `arm1_new_L1 = 1` and `arm1_prior_explicit_seeds_excluded = {L1: 2, L2: 2, total: 4}`. Re-excluding the 2 discovery seeds collapses the contrast to **`1/9 (11.1%)` vs `0/20 (0.0%)`, two-sided Fisher exact `p = 0.3103` (NS)**.
- **WARNING — *Nature Chemistry* (`C238+C247`)**: Counts are clean (`2/15 + 2/25 = 4/40`, 0 overlap, 0 seeds), **but** vs the EU/US *Nature* baseline on the same chart (`8/240 = 3.33%`), exact Fisher `p = 0.0753` (NS), NOT `p = 0.0195*`. The comparator for `0.0195*` must be explicitly disclosed.
- **CLEAN (No Seed Inclusion Verified)**: `ZZU1H` (`C11 Ring-3`, `5/32`), `ZZU Chem/Mat` (`C250+C253`, `4/39` — C253 excluded C250's 2 L1 hits), `C9 Phys/Eng/Mat` (`C240+C242`, `11/160`), `211 Chem/Mat` (`C219+C226`, `10/156`; note C226 net-new = `3/68`), `CAS 16 Institutes` (`4/290`), `Top-4 Cancer Centers` (`1/78`), `Top-4 Specialty Hospitals` (`1/58`).
