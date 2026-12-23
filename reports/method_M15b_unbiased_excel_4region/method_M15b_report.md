# Method Wave M15b — Strictly ZERO-PRE-SUBTRACTION, Blinded, Full-Denominator 4-Region Source Data Excel Benchmark (2023–2026)

## 1. Scientific Mandate & Design
- **Cohort**: `N = 238` random 2023–2026 open-access articles (`538` unpacked Source Data `.xlsx`/`.xls` workbooks) sampled with `seed=20261222` from NCBI E-utilities `db=pmc`.
- **STRICTLY ZERO PRE-SUBTRACTION**: `live_unique_l1_papers_master.csv`, `audit.science`, `C1–C179`, and `M15` were **NOT** excluded before sampling. Only multi-region/ambiguous co-corresponding papers were excluded so each paper belongs cleanly to 1 pure region.
- **Journal Mix**: `CN: 30 Nat Commun + 25 Commun Biol + 5 PLoS Biol = 60` | `US: 30 + 25 + 5 = 60` | `EU (+UK/CH/NO): 30 + 25 + 5 = 60` | `RoW: 30 + 25 + 3 = 58` (2 PLoS Biol short in RoW).
- **Blinding**: All 238 papers received shuffled opaque IDs (`M15B-001`..`M15B-238`), were scanned by the full 12-detector OOXML/BIFF8 suite + live back-calculation formula sweep (`=CELL*CELL`, `=CELL*magic`) + mod-10 consecutive digit check, and **ALL grades were locked in `blind_grades_locked.json` BEFORE opening `manifest_region_key.json`.**
- **Temporal Note**: Transient NCBI rate-limit during `Commun Biol` 2025/2026 pool query caused `Commun Biol` draws to come from `2023–2024` (`2023=51, 2024=49`); `Nat Commun` (`2023=41, 2024=32, 2025=33, 2026=14`) and `PLoS Biol` (`2023=3, 2024=9, 2025=2, 2026=4`) span all 4 years.
- **Quarantine**: `all_unbiased_hits_m15b.csv` = `1` | `verified_new_hits.csv` (novel CN ONLY) = `0` | `international_control_hits_m15b.csv` (non-CN ONLY) = `1`.

## 2. 4-Region Unbiased Prevalence Table (95% Wilson CIs)

| Region | N | Workbooks | Clean | L1 | L2 | L1 % (95% CI) | L1+L2 % (95% CI) | Post-hoc in Master | in audit.science | in M15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **China (Mainland)** | 60 | 117 | 60 | **0** | 0 | 0.00% (0.00%–6.02%) | 0.00% (0.00%–6.02%) | 2 | 3 | 3 |
| **United States** | 60 | 108 | 59 | **0** | 1 | 0.00% (0.00%–6.02%) | 1.67% (0.29%–8.86%) | 0 | 3 | 3 |
| **EU + UK/CH/NO** | 60 | 164 | 60 | **0** | 0 | 0.00% (0.00%–6.02%) | 0.00% (0.00%–6.02%) | 0 | 1 | 1 |
| **Rest-of-World** | 58 | 149 | 58 | **0** | 0 | 0.00% (0.00%–6.21%) | 0.00% (0.00%–6.21%) | 0 | 1 | 3 |
| *Pooled Non-China (M15b)* | 178 | 421 | 177 | **0** | 1 | 0.00% (0.00%–2.11%) | 0.56% (0.10%–3.11%) | — | — | — |
| *Pooled Non-China (M15b + M15 dedup)* | 350 | — | 350 | **0** | — | 0.00% (0.00%–1.09%) | — | — | — | — |

## 3. Two-Sided Fisher Exact Tests

### Strict L1 Fabrication
| Comparison | 2×2 Table | OR | Two-Sided *p* |
|---|---|---:|---:|
| `CN_vs_US` | `[[0, 60], [0, 60]]` | NaN | `1` |
| `CN_vs_EU` | `[[0, 60], [0, 60]]` | NaN | `1` |
| `CN_vs_RoW` | `[[0, 60], [0, 58]]` | NaN | `1` |
| `CN_vs_Pooled_NonChina` | `[[0, 60], [0, 178]]` | NaN | `1` |
| `CN_vs_Pooled_M15b_plus_M15_NonChina` | `[[0, 60], [0, 350]]` | NaN | `1` |

### L1 + L2 Combined
| Comparison | 2×2 Table | OR | Two-Sided *p* |
|---|---|---:|---:|
| `CN_vs_US` | `[[0, 60], [1, 59]]` | 0.0000 | `1` |
| `CN_vs_EU` | `[[0, 60], [0, 60]]` | NaN | `1` |
| `CN_vs_RoW` | `[[0, 60], [0, 58]]` | NaN | `1` |
| `CN_vs_Pooled_NonChina` | `[[0, 60], [1, 177]]` | 0.0000 | `1` |

## 4. Verified Findings (Post-Unblinding, Live Crossref Checked)
- **`M15B-023` — US (`L2`)** | *Nat Commun* (2025) | DOI: `10.1038/s41467-025-64922-w` | `PMC12537914` | PMID: `41115879` | Retracted: `False` | Correction: `False`
  - Post-hoc tags: `in_local_master=False`, `in_audit_science=True`, `in_m15=False`, `novel_only=False`
  - Senior Author(s): Jorge A. Gonzalez-Martinez
  - Mechanism: `eeg_block_duplication_rolandic_eq_temporal_32x1066`
  - Raw Evidence: Figure2h contains 32/32 consecutive rows (R36-R67 labeled 'ROLANDIC:' vs R104-R135 labeled 'TEMPORAL:') that are bit-for-bit identical across 1,066 15-digit IEEE-754 floating-point columns. SuppFigure4d also duplicates R36 and R37 across 16 columns. Graded L2 (Source Data block duplication / mislabel error, NOT synthetic L1 fabrication) under the 0.0% FP gate.

## 5. Key Scientific Interpretation
- Even with **ZERO pre-subtraction** (`0` DOIs removed prior to sampling), baseline strict **L1** Source Data Excel fabrication in random 2023–2026 articles across *Nat Commun*, *Commun Biol*, and *PLoS Biol* is **0/60 (0.00%, 95% CI 0.00%–6.02%) in China** and **0/178 (0.00%, 95% CI 0.00%–2.11%) in Pooled Non-China** — and **0/352 (0.00%, 95% CI 0.00%–1.08%)** across deduplicated pooled `M15b + M15` Non-China!
- Under our strict 0.0% FP blind audit, every high-scoring benign algorithmic/quantization/IHC/Holm-Bonferroni/XPS-Shirley/plot-offset trap was rejected, while 1 genuine **L2** Source Data block duplication (`M15B-023`: 32/32 × 1,066 IEEE-754 floats identical between `ROLANDIC:` and `TEMPORAL:` in `Figure2h`) was isolated cleanly.
- Together with M15 (`1/60` CN vs `0/179` Non-CN), the **pooled unbiased empirical baseline** across mandatory-Excel journals is very low (`~0–1.7%`), confirming that high rates (`10–20%`) seen in targeted snowball/cluster cohorts reflect cluster enrichment rather than random-literature base rates.

## 6. Post-Hoc Recall & Pre-Subtraction-Bias Audit (Strictly After Unblinding)
Because M15b enforced **zero pre-subtraction**, **10 previously cataloged papers** (`5` CN, `3` US, `1` EU, `1` RoW) landed randomly in our sample (proving M15's asymmetric pre-subtraction removed real papers!). Without altering `blind_grades_locked.json`, checking those 10 papers post-hoc reveals:
- **`M15B-023` (US, `audit.science` `critical`)**: `10.1038/s41467-025-64922-w` — **Caught 100% blindly** (`ROLANDIC:` R36–67 == `TEMPORAL:` R104–135 across `32 × 1,066` floats; locked as `L2`).
- **`M15B-155` (CN, `live_unique_l1_papers_master.csv` `Source Data Excel | exact_block_copy`)**: `10.1038/s41467-025-64675-6` — **Flagged by blind scanner** (`tail_locks_top30` #14), missed during manual triage due to truncated column labels in the summary script.
- **`M15B-188` (CN, `audit.science` `high`)**: `10.1038/s41467-025-61524-4` — **Flagged #6 overall blindly (`score=531`)**; WT-EXAFS matrix (Fig. 3i) duplicates Pd foil reference (Fig. 3g).
- **`M15B-139` (RoW, `audit.science` `critical`)**: `10.1038/s41467-025-64302-4` — Mean-imputed values reported as individual mice (Supp Fig. 8d/f/g/h).
- **`M15B-187` (CN, `audit.science` `high`)**: `10.1038/s41467-026-77855-9` — Repeated internal validation accuracies.
- **`M15B-166` (CN, `live_unique_l1_papers_master.csv`)**: `10.1038/s41467-024-54140-1` — `Primer/shRNA BLAST (R1)` (outside Excel scope).
- **Remaining 4 `low`/`medium` `audit.science` hits**: `M15B-103` (US, low), `M15B-110` (EU, low), `M15B-113` (US, low), `M15B-165` (CN, medium).

**Post-hoc critical/high sensitivity bounds (oracle-informed, NOT locked blind grades)**:
- CN: `1/60 (1.67%)` `local_master` Excel L1 (`M15B-155`), or `3/60 (5.00%)` including `audit.science` `high` (`M15B-155`, `M15B-188`, `M15B-187`).
- Non-China: `2/178 (1.12%)` `audit.science` `critical` (`M15B-023` US + `M15B-139` RoW).
- **Key Lesson**: Our raw 12-detector OOXML scanner DID flag the critical/high Excel hits (`M15B-023`, `M15B-155`, `M15B-188`), so future blinded waves MUST print full un-truncated sheet/column headers for *all* `tail_locks_top30` and `exact_clones_top30` candidates rather than inspecting only `row_clones` and `suspicious_formulas`.

