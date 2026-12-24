# Modality 3: Legal OA Image Forensics — Rank 78: Baoxue Ge (戈宝学)

- **Affiliation**: School of Medicine / Shanghai Pulmonary Hospital, Tongji University (earlier SIBS CAS)
- **Identifiers**: ORCID `0000-0002-4086-8299` | OpenAlex `A5067986549`
- **Verdict**: **`30/30 (100.0%) CLEAN`** — **0 L1 / 0 L2 confirmed image duplications or manipulations** (0 intra-paper, 0 cross-paper) across 29/29 visually inspected high-resolution evidence plates plus 1 native-resolution full-figure Western-blot verification (`PMC12623739`).

## 1. Corpus Disambiguation & Exact Denominators

| Stage | Count | Notes |
|---|---:|---|
| Disambiguated works (2006–2026) | **86** | 86/86 with PMID & DOI; strict multi-char `ForeName` + affiliation verification |
| Author roles (all 86) | 52 / 13 / 21 | `last/corresponding` / `co-last/middle` / `middle` |
| Legal OA articles with PMCID | **42** | 22 `last/corresponding`, 7 `co-last/middle`, 13 `middle` |
| Downloaded from NCBI PMC OA S3 | **31** | 30 native-figure packages + 1 PDF-only (0 extractable images); 11 unavailable on S3 |
| **Papers with extractable panels (Audited Denominator)** | **30** | **264 native figures → 1,122 atomic sub-panels** |
| Panels with valid RootSIFT features | **1,105** | Interior-cropped (8% border margin excluded) |
| Intra-paper pairs screened | **29,143** | Exhaustive within-paper RootSIFT + RANSAC + Bio-HP-NCC |
| Cross-paper Stage-1 shortlisted pairs | **685** | Global FLANN KDTree retrieval (`votes >= 4`) → **0** survived RANSAC/Bio-HP-NCC |
| Raw Stage-2 CV candidates | **153** | 153 intra-paper, 0 cross-paper (majority were Taylor & Francis `_OC`/`_PB` duplicate-resolution copies of identical figures) |
| Deduplicated evidence plates rendered | **29** | Stored in `plates/`; **29/29 visually inspected via `read_file` (`MediaResolution="high"`)** |
| **Confirmed L1 / L2 image hits** | **0 / 0** | **`30/30 = 100.0% CLEAN`** |

## 2. Notable Visual-Gate Adjudications (Zero-FP Verification)

1. **`PMC12623739` (*Nat Commun* 2025, PMID `41249793`, `last/corresponding`) — `plate_13` (`Fig 2D` vs `Fig 6E`)**:
   - Stage-1/2 flagged `hp_ncc=0.5307`, `raw_ncc=0.7147`, `27/43` inliers between two 6-lane blots (`p-RIPK1`, `RIPK1`, `Casp-8 p43`, `Casp-8`, `Riok2`, `GAPDH`).
   - **Native-resolution full-figure & caption check** (`plates/verify_PMC12623739_Fig2D_vs_Fig6E.jpg`, `plates/verify_PMC12623739_41467_2025_65012_Fig2_HTML.jpg`, `plates/verify_PMC12623739_41467_2025_65012_Fig6_HTML.jpg`): **BENIGN (100% distinct blots)**. `Fig 2D` tests `si-Ctrl`/`si-Riok2` with `LPS/5z-7` (shows horizontal membrane line under `p-RIPK1` and faint residual `Riok2` knockdown bands in lanes 4–6); `Fig 6E` tests `WT`/`Riok2-/-` with *Y. pseudotuberculosis* (no crack line, complete `Riok2` knockout absence in lanes 4–6, distinct band shapes across every row).
2. **`PMC10104892` (*J Clin Invest* 2023, PMID `37066876`, `middle`) — `plate_10` & `plate_29`**:
   - Template/label matches (`H37Rv infection`, `0/6/12/24` vs `0/1/3/10`, `HERC2`/`TRIM21`/`Actin`). Visual inspection confirms distinct band morphologies across `HERC2`/`TRIM21`/`Actin` strips — **BENIGN**.
3. **`PMC13265298` (*Front Pharmacol* 2026, PMID `42305438`, `co-last/middle`) — `plate_14`, `plate_15`, `plate_19`**:
   - `plate_14`/`plate_15`: repeated gene-name label columns (`PTPRA_HUMAN`…`PTPRG_HUMAN`). `plate_19`: green single-channel vs merged DAPI+green+red of the exact same 3 cells — **BENIGN**.
4. **`PMC3749966` (*PLoS Pathog* 2013, PMID `23990780`, `last/corresponding`) — `plate_01`–`06`, `08`–`09`, `11`–`12`, `16`–`17`, `21`–`25`**:
   - Repeated survival-curve y-axis text (`"Percent survival"`), angled gene labels, P-value table borders, and distinct *C. elegans* `mir-84p::gfp` worms matching on text/scale-bar — **BENIGN**.
5. **`PMC6542180` (`plate_07`), `PMC10978938` (`plate_18`), `PMC8490369` (`plate_20`, `plate_27`), `PMC5861037` (`plate_26`, `plate_28`)**:
   - Repeated H&E scoring rubric table or adjacent bar charts sharing axis/legend styling with clearly different bar heights and P-values — **BENIGN**.

## 3. Live Errata / Retractions Check (Non-OA Corpus Context)

Zero retractions were found. Five papers (all **non-OA / no PMCID**, outside the S3 image-audited 30) carry existing PubMed `ErratumIn` notices:
- **PMID `41073667`** (*Nat Microbiol* 2025, `10.1038/s41564-025-02140-2`) — `ErratumIn`: PMID `41326739` (*Nat Microbiol* 2026, `10.1038/s41564-025-02232-z`, Author Correction).
- **PMID `32726637`** (*Cell Rep* 2020, `10.1016/j.celrep.2020.107974`) — `ErratumIn`: PMID `32814055`.
- **PMID `16978838`** (*Cell Signal* 2007), **PMID `16311020`** (*Cell Signal* 2006), **PMID `16014325`** (*Cell Signal* 2006) — legacy `ErratumIn` notices.

## 4. Hygiene & Storage Verification

- Temporary raw figures, extracted panels, and XMLs on R2 were removed after plate generation.
- All local JSON/MD outputs use relative `plates/...` paths with **zero absolute server paths** and **zero raw email addresses**.
