# Cluster C178 — 4 Unaudited Chinese Mega-Hospital Flagships Ring-3 Benchmark

- **Window**: `2022–2026` | **Compute**: R2 (`max_workers=6`) | **Generated**: `2026-12-20T14:41:36Z`
- **Zero-Overlap Shield**: Excluded `62,091` DOIs / `66,786` PMIDs / `26,303` PMCIDs (`live_unique_l1_papers_master.csv` + `findings_all_dedup.csv` + `C100–C177` local & R2 manifests). Programmatic assertion passed: **`doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0`**.
- **Total Audited Denominator**: **`77` distinct primary-last PI Open-Excel papers** (`350` Excel workbooks scanned, `69` PMC full-text XMLs scanned) — target was `80` (`20/hub`); `SHGH` (`20/20`) and `CQMU1` (`20/20`) hit full quota, while `NJGLH` (`18/20`) and `GDPH` (`19/20`) exhausted all distinct-PI open-Excel hits in the 2022–2026 PubMed OA pools.
- **Headline Result (0.0% FP Gate)**: **`L1 = 0 / 77 (0.00%)`**, **`L2 = 0 / 77 (0.00%)`** (`0` verified Excel fabrications, `0` closed-form clinical XML hits, `0` verified ICLAC v14 cell-line misidentifications).
- **Live PubMed Status (77/77 checked)**: **`0` retractions**, **`0` expressions of concern**, **`2` prior published errata** (`ErratumIn`: `NJGLH PMID=35177587`, `GDPH PMID=36242008`).

## Per-Hub Summary

| Hub | Hospital | Open-Excel Papers | Target | Distinct PIs | Excel Files | PMC XMLs | Raw Flags Triaged | Verified L1 | Verified L2 | Prior Errata |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `NJGLH` | Nanjing Drum Tower Hospital | **18** | 20 | 18 | 189 | 16 | 98 | **0** | **0** | 1 |
| `GDPH` | Guangdong Provincial People's Hospital | **19** | 20 | 19 | 61 | 17 | 108 | **0** | **0** | 1 |
| `SHGH` | Shanghai General Hospital | **20** | 20 | 20 | 58 | 17 | 154 | **0** | **0** | 0 |
| `CQMU1` | First Affiliated Hospital of Chongqing Medical University | **20** | 20 | 20 | 42 | 19 | 54 | **0** | **0** | 0 |

## Raw Forensic Signal Triage (12-Detector Battery + 0.0% FP Gate)

| Detector | Raw Flags | After 0.0% FP Gate | Primary Benign Explanation |
|---|---:|---:|---|
| `any_position_midpoint` | 156 | 0 | `parity_leak=true` count = **0**; rounding/normalization noise |
| `fractional_tail_null_scored` | 111 | 0 | High-dim MR GWAS stats, WGCNA module correlations, symmetric distance matrices |
| `exact_block_clone` | 101 | 0 | Prism ANOVA exports, symmetric matrices, companion sub-tables, LC-MS/MS proteomics |
| `keyboard_walk` | 22 | 0 | Monotone/sorted numeric tables (`n > 2,000`) |
| `seeded_stream_affine` | 15 | 0 | Microscopy `Distance [μm]`, 2-fold dilutions, `time(s)`, MACS2 peaks, VEP coordinates |
| `constant_ratio_zero_f` | 9 | 0 | GO enrichment (`Bg/7279`), BAPC CI curves, SV percentage (`SV/16 * 100%`) |
| `double_upload` (cross-file) | 14 pairs (5 papers) | 0 | Companion tables / subset summaries (e.g., WGCNA PRM subset, Fig. 7 vs Fig. S14) |
| `xml_closed_form` | 0 | 0 | Clean |
| `ICLAC v14 Table-1` (body-only) | 1 (`222` in `PMID=37005436`) | 0 | Verified FP: `MS-222` tricaine anesthetic & m/z `222.1110` mass spec fragment |

## Notable Live PubMed `ErratumIn` Records (Prior Context, Not New Hits)

- `NJGLH` | `PMID=35177587` | `10.1038/s41392-021-00867-y` (*Signal Transduct Target Ther*, 2022) — `ErratumIn`
- `GDPH` | `PMID=36242008` | `10.1186/s13578-022-00863-x` (*Cell Biosci*, 2022) — `ErratumIn`

## Verified Deep-Check Notes

- ICLAC v14 Table-1 body hit PMID=37005436 ('222', contam=PA1): verified FP — matches MS-222 tricaine anesthetic and LC-MS/MS fragment m/z 222.1110.
- seeded_stream_affine GDPH PMID=41028837 (Nat Cell Biol 2025, Wei Zhao): verified benign — microscopy Distance [um] line-scan axes (Fig. 4d) and 2-fold serial dilution concentrations (ED Fig. 5b).
- seeded_stream_affine SHGH PMID=36310238 (Commun Biol 2022, Ruilan Wang): verified benign — calcium-imaging time(s) axes.
- seeded_stream_affine GDPH PMID=39168969 (Cell Death Dis 2024, Juli Liu): verified benign — MACS2 ChIP/ATAC-seq peak coordinates (start/end/abs_summit).
- seeded_stream_affine SHGH PMID=40715137 (Nat Commun 2025, Da Lin): verified benign — VEP genomic variant coordinates (Start/Stop).
- constant_ratio_zero_f CQMU1 PMID=41298370 (Nat Commun 2025, Guo-Jun Chen): verified benign — GO enrichment table (Bgratio = Bg/7279, ExpectedCount = 1271*Bgratio).
- constant_ratio_zero_f NJGLH PMID=39805883 (Sci Rep 2025, Ran Mo): verified benign — BAPC global pyoderma incidence prediction intervals tracking GBD rates.
- constant_ratio_zero_f SHGH PMID=40715137 (Nat Commun 2025, Da Lin): verified benign — SV percentage = SV number / 16 * 100% (6.25% per SV).
- any_position_midpoint (156 raw flags): 0 with parity_leak=true; all verified background rounding/normalization noise.
- fractional_tail_null_scored (111 raw flags) & exact_block_clone (101 raw flags) & double_upload (14 pairs): verified benign MR GWAS summary stats, WGCNA correlation modules, symmetric Euclidean distance matrices, Prism ANOVA exports, LC-MS/MS peptides, and companion tables.
