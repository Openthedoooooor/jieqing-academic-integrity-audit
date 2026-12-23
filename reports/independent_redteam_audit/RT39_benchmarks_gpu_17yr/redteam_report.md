# RT-39 Independent Hostile Red-Team Memo: Benchmarks, GPU Waves, and 17-Year Jieqing Cohort

**Date:** 2026-12-21  
**Auditor:** `RT39_benchmarks_gpu_17yr`  
**Target Artifacts:** `benchmarks/`, `configs/`, `src/*/test_*.py`, `gpu_runs/`, `reports/gpu_image_wave1..6`, `ledger/macro_analysis/jieqing_17yr_primer_iclac_timeseries_v2.csv`, `reports/sweep_seq_jieqing*`.

---

## Executive Verdict

The **downstream reconciled numbers** (GPU W2–W6 master reconciliation and 17-year Jieqing arithmetic/deduplication) **HOLD UP cleanly**. However, the **upstream detector calibration claims ("0.0% FPR", "100% recall") do NOT survive hostile scrutiny**: every single benchmark claiming `0.0% FPR` is **tiny (`N=1`–`N=3`), tuned in-sample on the exact same papers it reports on, and has zero held-out blind test set**. In live production runs, raw automated detectors generate **94%–99.4% false positives**, meaning the project's low final FP rate depends entirely on downstream manual/LLM triage rather than intrinsically low-FPR detectors.

---

## 1. Benchmarks & Calibration Audit (`benchmarks/`, `test_*.py`)

| Modality / Suite | Real Sample Size | Blind Holdout? | Pre-Tune Result | Post-Tune Claim | Red-Team Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`benchmark_manifest.json`** | `16` papers total | No | — | — | **TINY** (`1` Excel pos, `4` clean controls) |
| **Case 1: Excel (`excel_forensics.py`)** | `1` fraud (21 xlsx) vs `1` clean (4 xlsx) | **No** | Missed horizontal rows; 434 integer Tier-2 noise | `100%` recall, `0.0%` FPR | **IN-SAMPLE OVERFIT** (`n<12` cap & `periodic_tiled_axis` tailored to these exact 2 papers) |
| **Case 2: Image (`phase3_real_pdf_calibration`)** | `10` retracted vs `5` clean (389 panels) | **No** | — | **`80.0%`** recall (`8/10`), `0.0%` photo L1 FPR | **NOT 100% RECALL** (missed `PMC3823921` & 1 other) |
| **Case 3: `seq_reagent v1.1`** | `4` retracted vs `3` clean (140 seqs) | **No** | `3/3` clean had FPs (`2`, `3`, `15`) | `100%` recall, `0.0%` FPR | **IN-SAMPLE OVERFIT** (hardcoded aliases for exact clean-control strings) |
| **Case 4: PDF Vector (`pdf_vector_spectra.py`)** | `1` real vector fraud + `2` clean | **No** | **`100.0%` FPR** (`64` & `147` FPs) | `100%` recall, `0.0%` FPR | **IN-SAMPLE OVERFIT** (4 of 5 retracted PLOS PDFs were raster) |
| **`src/*/test_*.py` suites** | Synthetic / mock | N/A | — | PASS | **UNIT TESTS ONLY** (`real_paper_refs=False` on `image_gpu`, `omics`, `seq_reagent`, `vector_excel`) |

### Live Production Precision Reality Check (vs "0.0% FPR" Claim)
- **`seq_reagent` (W1–W4 live sweeps):**
  - Wave 1: `244` raw L1 candidate sequences manually triaged (`verified_true_l1` field is not recorded separately in that key; `9` verified papers).
  - Wave 2 (`v1.1`): **`430` raw L1 seqs → `26` verified (`6.05%` precision / `93.95%` raw FP rate)**.
  - Wave 3 (`v1.1`): **`1,690` raw L1 seqs → `50` verified (`2.96%` precision / `97.04%` raw FP rate)**.
  - Wave 4 (`v1.1`): **`2,404` raw L1 seqs → `41` verified (`1.71%` precision / `98.29%` raw FP rate)**.

---

## 2. GPU Waves 1–6 Audit (`gpu_runs/` & `reports/gpu_image_wave*`)

| Wave | Hubs | Papers Audited | Raw L1 Candidates (Photo + Chart) | Verified New L1 | Raw Precision | In Master CSV? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **W2** | 7 | 163 | `212` | `1` | **`0.47%`** | `1/1` |
| **W3** | 6 | 174 | `606` (`181`+`425`) | `2` | **`0.33%`** | `2/2` |
| **W4** | 6 | 173 | `513` (`389`+`124`) | `3` | **`0.58%`** | `3/3` |
| **W5** | 8 | 101 | `206` (`90`+`116`) | `5` | **`2.43%`** | `5/5` |
| **W6** | 8 | 117 | `691` (`501`+`190`) | `3` | **`0.43%`** | `3/3` |
| **Total W2–W6** | **35** | **728** | **`2,228`** | **`14`** | **`0.63%`** | **`14/14` (`0` dropped, `0` excluded)** |

- **Reconciliation:** **PASS.** All `14/14` GPU-verified new L1 hits are accurately present in `live_unique_l1_papers_master.csv`, with `0` dropped and `0` in `retracted_fp_exclusions.json`.
- **Cross-wave deduplication:** **PASS.** `0` duplicate PMCIDs across W4–W6 (`391` audited PMCIDs).
- **Downstream visual verification (`ADV-6`):** `39` visual L1 papers audited → `31` priority confirmed, `6` qualified, `2` already EOC/retracted, **`0` `RETRACT_CLAIM_FP`**.
- **Risk noted:** With `2,228` raw L1 candidates producing only `14` verified hits (`99.37%` raw FP rate), manual triage fatigue is the primary false-negative risk.

---

## 3. 17-Year Jieqing BLAST & ICLAC Cohort Audit

- **Arithmetic (`jieqing_17yr_primer_iclac_timeseries_v2.csv`):** **PASS (8/8 columns exact match).**
  - `papers_scanned = 1,184`, `papers_with_sequences = 512`, `iclac_t1_papers = 36` (`58` instances), `l1_hard_papers = 47` (`9.18%` of seq papers; `74` reagent units), `l1_all_papers = 51` (`79` units).
  - Pre-2020 (2010–2019): `21/258` ICLAC (`8.14%`), `15/169` L1 hard (`8.88%`).
  - Post-2020 (2020–2026): `15/926` ICLAC (`1.62%`), `32/343` L1 hard (`9.33%`).
- **Cross-wave deduplication (`sweep_seq_jieqing` waves 1–6):** **PASS.** `123` unique L1 paper IDs (**`0` duplicates across waves**) and `131` unique ICLAC paper IDs (**`0` duplicates across waves**).
- **Non-Mainland leak check:** **PASS.** Only keyword match (`PMC7494909`, `10.1038/s41467-020-18379-8`) is confirmed Mainland China (`TargetA_C26_C50`, `C26b_YuGuoChen_Qilu`). Wave 6 quarantined its `100` US/EU controls in `intl_blast_control_hits.csv`.
- **Sampling caveat (`QUALIFIED`):** Annual sample sizes span **157×** (`2010: N=2`, `2011: N=13`, `2022: N=43` vs `2026: N=315`), stitched from 5 cohorts (`C1`–`C5`). Pre-2020 represents only `21.8%` (`258/1,184`) of the total corpus, producing wide annual CIs. Era-level pooled comparisons are robust; individual annual points (especially 2010–2017) should not be over-interpreted.

---

## Required Disclosure Recommendations
1. Stop citing `"0.0% FPR"` or `"100% recall"` as **detector** benchmarks without disclosing **`N=1–3` in-sample tuning and zero blind holdout**.
2. Report **raw automated precision** (`0.63%` GPU, `1.7%–6.1%` `seq_reagent v1.1`) transparently alongside **post-triage verified precision**.
3. Keep the `9.18%` / `8.14% → 1.62%` 17-year Jieqing conclusions anchored to **pooled eras (`2010–2019` vs `2020–2026`)**, not sparse single years.
