# Methodology Wave M27: *The Journal of Clinical Investigation (JCI)* `sdval.xlsx` Blinded Head-to-Head Benchmark (CN vs US/EU, 2023–2026)

> **Protocol**: Strictly **ZERO pre-subtraction** (`seed=20261224`), pure corresponding/last-author regions (dual CN+US/EU and HKTW excluded), **strictly blinded** 12-detector OOXML/BIFF8 Excel suite (`M27-001`..`M27-120`), raw OOXML cell verification + **0.0% FP gate**, grades **LOCKED** in `blind_grades_locked.json` **before** unblinding. Post-hoc overlap tagging against local `master`, `audit.science`, and `BH-6`.

## 1. Headline Prevalence Comparison

| Arm | Pure Pool | Attempted | Enrolled (`sdval.xlsx`) | Yield | **L1** | L1 % (95% Wilson CI) | **L2** | **L1+L2** | L1+L2 % (95% Wilson CI) |
|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| **Mainland China** | 213 | 76 | 60 | 78.9% | **0** | 0.00% (0.00–6.02%) | **2** | **2** | 3.33% (0.92–11.36%) |
| **US / EU (Control)** | 805 | 80 | 60 | 75.0% | **1** | 1.67% (0.29–8.86%) | **1** | **2** | 3.33% (0.92–11.36%) |

- **Two-sided Fisher exact test (L1: CN vs US/EU)**: `p = 1.0000`
- **Two-sided Fisher exact test (L1+L2: CN vs US/EU)**: `p = 1.0000`
- **Post-hoc overlaps across all 120 enrolled papers**: `in_local_master = 0`, `in_audit_science = 0`, `in_bh6 = 0`
- **Cross-journal L1 benchmark references**: *EMBO Press* `1.67%` | *Nature Communications* (`M16`) `8.75%` | *JCI* CN `0.00%` | *JCI* US/EU `1.67%`

## 2. Publication Year Distribution
- **Mainland China (`n=60`)**: `2023=6`, `2024=12`, `2025=16`, `2026=26`
- **US/EU (`n=60`)**: `2023=4`, `2024=16`, `2025=19`, `2026=21`

## 3. All Unblinded Findings (`all_unbiased_hits_m27.csv`, Quarantine Enforced)

| Blind ID | Tier | Region | DOI | PMID | Year | Last Author | Live Status | Overlap | Forensic Summary |
|---|---|---|---|---|---:|---|---|---|---|
| `M27-010` | **L2** | US_EU | `10.1172/jci178446` | `40955663` | 2025 | Andrew E Aplin | `LIVE_UNRETRACTED_ZERO_ERRATA` | master=False, bh6=False | JCI178446.sdval.xlsx, sheet 'Fig. 5B' (sheet <f>=0): Incucyte live-cell imaging time-course (1205LuTR-NR2F1, BRAFi+MEKi+DOX). Replicates K and L are completely distinct for t=0..166 h, then suddenly become byte-for-byte identical to 5 decimal places for 155 consecutive 2-hour rows starting at t=168 h (59.34033==59.34033, 58.97887==58.97887, 59.95992==59.95992, 51.08837==51.08837, 57.01738==57.01738...); L==M for 66 consecutive rows. Graded conservatively L2 (major replicate duplication error in source data). |
| `M27-049` | **L2** | Mainland_China | `10.1172/jci203386` | `43019015` | 2026 | Juejin Wang | `LIVE_UNRETRACTED_ZERO_ERRATA` | master=False, bh6=False | JCI203386.sdval.xlsx, sheet 'Figure-8E' (workbook <f>=0): 50/351 rows (14.25% vs 0.1% null, binomial p<1e-88) between distinct protein line-scans HSP90beta (col E) and C/EBP-beta (col F) differ by exact integers (-28, -11, -15, -17, -18, -32, -20, -25, -9, -29, -13, -35, -3, -39, -37) preserving all 3 decimal digits (e.g., 17.017->8.017, 16.272->5.272, 16.074->5.074, 15.828->4.828, 20.564->9.564, 19.299->6.299). Graded conservatively L2 pending confocal figure-curve overlay check. (Note: Figure 3E midpoints were inspected and REJECTED as benign unlabeled 2-replicate mean columns.) |
| `M27-073` | **L1** | US_EU | `10.1172/jci201385` | `42096281` | 2026 | Kurt W Prins | `LIVE_UNRETRACTED_ZERO_ERRATA` | master=False, bh6=False | JCI201385.sdval.xlsx, sheet 'Langendorff Findings (Sup Fig 2' (<f>=0): FOUR independent column pairs across separate animal groups/replicates exhibit exact multiples of 100.000 integer shifts preserving all 3 decimal digits: U->V = -100.000 on 9/9 rows (100%: 2202.951->2102.951, 2211.847->2111.847, 2249.259->2149.259, 2318.043->2218.043, 2373.629->2273.629, 2330.484->2230.484, 2272.205->2172.205, 2293.687->2193.687, 2300.618->2200.618); J->P = +100.0 (7/9 rows); K->Q = +200.0 (6/9 rows); L->R = +300.0 (7/9 rows). Total 29/36 cells shifted by exact multiples of 100.000 (p << 1e-80). |
| `M27-111` | **L2** | Mainland_China | `10.1172/jci186052` | `41090362` | 2025 | Pengcheng Bu | `LIVE_UNRETRACTED_ZERO_ERRATA` | master=False, bh6=False | JCI186052.sdval.xlsx, sheet 'Supplemental Figure 4A' (workbook <f>=0): 180/180 paired cells (90/90 'Normal' cols A==D and 90/90 'Primary tumor' cols B==E) duplicated byte-for-byte to 7 significant digits between Left and Right groups, with 37 unpaired Left-only rows confirming partial manual copy-paste rather than a formula mirror. Graded conservatively L2 (major cross-condition duplication pending editorial check). |

## 4. Quarantine Verification
- `verified_new_hits.csv` (novel Mainland China L1/L2 ONLY): **2 rows**
- `international_control_hits_m27.csv` (US/EU control hits, strictly quarantined): **2 rows**
- `all_unbiased_hits_m27.csv` (all unbiased hits): **4 rows**

## 5. Key Benign Rejects (0.0% FP Gate)
- `M27-049` `Figure 3E`: Unlabeled 2-replicate mean columns (`(col1+col2)/2` across consecutive rows in `R,S,T`, `Y,Z,AA`, `AB,AC,AD`).
- `M27-062` `S. Fig. 4A`: Explicit computed formula mean column (`sheet_<f>=160`).
- `M27-050` `Supp. Fig. 1C` & `Fig. 1A`: Repeated weekly clinical scores & last-observation-carried-forward (dead mice).
- `M27-107` `Fig. 4I`: Summary rows explicitly labeled `Basal OCR` and `Maximal OCR` copying `0:00:00` and `0:36:00`.
- `M27-005` `Figure 5`: Overlapping burden-test gene masks (`M5_genic` vs `M6_all`, `M1_cds` vs `M2_coding`).
- `M27-071` `Figure 4I`: Electrophysiology voltage-step axis (`-56.72, -55.72, ...`, 1 mV increment).
- `M27-113` `Fig S2`: Patient cohort `OS_MONTHS` vs `DSS_MONTHS`.
- `M27-102`, `M27-032`, `M27-116`, `M27-025`: Repeating rational fractions (`k/81`, `k/600`, `k*0.0032`).
- `M27-012`, `M27-004`, `M27-046`, `M27-023`: Complementary percentage pairs (`x + y = 100%` or `180`).
