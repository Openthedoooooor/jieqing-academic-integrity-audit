# Cluster C190 Forensic Audit Report

**4 Remaining Major 985 Comprehensive University Campuses — Ring-3 Open-Excel Benchmark (2022–2026)**

- **Compute Server**: R1 (`Lu-1`, 48 CPUs, 250G RAM, `max_workers=6`, zero heavy compute run locally)
- **Zero-Overlap Shield**: `49,439` excluded DOIs, `22,535` excluded PMIDs, `27,793` excluded PMCIDs (merged from `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, `C131`, `C167`, `C177`, and all `C100–C189` local + R1 manifests)
- **Overlap Assertions**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (**PASS**)
- **Audit Battery**: 12-detector OOXML/BIFF8 Excel suite (`<f>`, `D1` exact clones, `D2` constant-offset/heterogeneous-shift tail locks, `D3` constant-ratio/seeded affine, `D4` any-position midpoints, `D5` keyboard walks, `D5b` `(+1 mod 10)` fractional drag-fill, `D6` patient/row clones, `D7` live formula offsets, `D11` double-upload diffs, `D12` fractional tail nulls) + closed-form XML stats + 626 body-only ICLAC Register v14 Table-1 patterns + dedicated full-corpus non-axis y-clone sweep (`n=157` workbooks)
- **Strict 0.0% FP Gate**: Raw OOXML cell values, headers, `<f>` formula counts, internal negative controls, live Crossref/PubMed retraction checks, and PDF visual confirmation on every elevated L1 candidate.

## Executive Summary

Across **76 distinct primary-last-PI open-Excel papers** (157 workbooks, 1,363 sheets, 7,963,018 numeric cells, 1,691 live formulas, 59 full-text XMLs), **1 new, live, unretracted, visually confirmed L1 data-fabrication paper** was discovered in **Tianjin University (`R3_TJU_Campus`)**, yielding an overall Ring-3 campus L1 rate of **1.32% (1/76)**.

- **Body-only ICLAC v14 Table-1 hits**: **0** across 59 XMLs
- **Closed-form XML table/statistical inconsistencies**: **0** across 59 XMLs
- **Note on `R3_NKU_LifeSci` sample size**: After exhaustive 2022–2026 Europe PMC + Nature/Springer/PLOS/eLife/BMC/JCI searches strictly excluding the College of Chemistry and all C167/C177 seeds, **16/20** distinct primary-last PIs met the open-Excel inclusion gate.

## Per-Hub Benchmark Statistics

| Hub | School / Exclusion Scope | Papers (Target) | Workbooks | Sheets | Numeric Cells | XMLs | Raw Flagged | ICLAC v14 | XML Hits | Verified L1 | L1 Rate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `R3_NKU_LifeSci` | Nankai University (Life Sciences / Medicine, non-Chem) | 16/20 | 29 | 161 | 337,055 | 11 | 12 | 0 | 0 | **0** | **0.00%** |
| `R3_TJU_Campus` | Tianjin University (Campus Schools, non-C131) | 20/20 | 44 | 405 | 3,160,547 | 12 | 16 | 0 | 0 | **1** | **5.00%** |
| `R3_SCU_Campus` | Sichuan University (Campus Schools ONLY, non-WestChinaHosp/Stomatology) | 20/20 | 40 | 412 | 2,535,881 | 18 | 18 | 0 | 0 | **0** | **0.00%** |
| `R3_SDU_Campus` | Shandong University (Campus Schools ONLY, non-QiluHosp) | 20/20 | 44 | 385 | 1,929,535 | 18 | 18 | 0 | 0 | **0** | **0.00%** |
| **TOTAL** | **C190 4-Campus Benchmark** | **76/80** | **157** | **1,363** | **7,963,018** | **59** | **64** | **0** | **0** | **1** | **1.32%** |

## Verified New L1 Hit (1 Paper)

### 1. `PMC13187258` — *Nature Communications* (2026) 17:4502 — **L1 (Constant-Offset & Affine Multi-Cycle Stability Clone)**

- **Title**: *Decoupling charge-discharge electrolysis for hydrogen evolution and organic oxidation reactions.*
- **DOI**: https://doi.org/10.1038/s41467-026-71016-8 | **PMID**: `41896244` | **PMCID**: `PMC13187258`
- **Published**: `2026-03-27` | **Live Status**: Live / Unretracted (Crossref updated-by=[], PubMed Journal Article)
- **Primary-Last PI**: **Bin Zhang (Zhang B)** (`bzhang@tju.edu.cn`), Department of Chemistry, School of Science, Tianjin University, Tianjin, China
- **Source Data File**: `0_41467_2026_71016_moesm3_esm.xlsx (MOESM3, 50 sheets, raw OOXML <f>=0)`
- **`docProps/core.xml`**: `Yi Huang (modified 2026-03-10T03:58:03Z)`
- **Affected Sheet**: **`Fig. 2h (Stability test of Pd PNAs.)`**
- **Detector**: `D2_constant_offset_tail_lock + D3_affine_clone (y-axis)`
- **Published PDF Visual Verification**: Confirmed on **p. 4 (`Fig. 2h`)** of *Nature Communications* (2026) 17:4502 — *"Chronopotentiometry curves of Pd PNAs at 200 mA cm⁻²"* (five 2-hour cycles annotated *"Refresh electrolyte"* at `t = 2, 4, 6, 8 h`).

#### Exact Mathematical Proof (`n = 36,010` rows per 2-hour cycle, `<f> = 0`)

| Cycle Pair | Pearson `r` | Exact Constant Shift (`ΔE`) | Matching Rows | Unique Differences |
| :--- | :---: | :---: | :---: | :---: |
| **Cycle 1 (`0–2 h`, Col B) vs Cycle 5 (`8–10 h`, Col J)** | **`1.00000000`** | **`−0.031000 V`** | **`36,010 / 36,010` (100.0000%)** | **`1`** |
| **Cycle 2 (`2–4 h`, Col D) vs Cycle 3 (`4–6 h`, Col F)** | **`1.00000000`** | Affine rescaling | Full series | `1,125` |
| **Cycle 3 (`4–6 h`, Col F) vs Cycle 4 (`6–8 h`, Col H)** | **`0.99937797`** | **`+0.050000 V`** | **`35,941 / 36,010` (99.81%)** | `70` |
| **Cycle 1 (`0–2 h`, Col B) vs Cycle 3 (`4–6 h`, Col F)** | **`0.99691737`** | **`−0.028900 V`** | **`33,919 / 36,010` (94.19%)** | `386` |
| **Cycle 1 (`0–2 h`, Col B) vs Cycle 4 (`6–8 h`, Col H)** | **`0.99827957`** | **`+0.021100 V`** | **`33,919 / 36,010` (94.19%)** | `351` |

> **Step-for-step stochastic noise check**: Between `Col B (0–2 h)` and `Col J (8–10 h)`, **36,009 / 36,009 (100.0000%)** consecutive first-differences `E[i+1] − E[i]` (including 0.0001 V potentiostat noise fluctuations) are **bit-for-bit identical**. Independent 2-hour electrochemical chronopotentiometry runs cannot reproduce 36,009 consecutive stochastic noise steps identically.

## Notable Cleared Candidates (0.0% FP Gate)

| Paper ID | Hub | DOI | Detector | Verdict | Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PMC10853179` | `R3_NKU_LifeSci` | `10.1038/s42003-024-05848-9` | `D7_live_formula_offset` | `CLEARED_BENIGN` | Fig. 2c row 2 explicitly states initial oat coleoptile length = 10 mm; =B35-10 computes elongation length. |
| `PMC13816905` | `R3_SCU_Campus` | `10.1038/s41597-026-08039-9` | `D7_live_formula_offset` | `CLEARED_BENIGN` | Table S1 computes Contig count = Gap count + 1 (=C3+1), mathematical identity. |
| `PMC13719989` | `R3_SDU_Campus` | `10.1038/s41467-026-78209-1` | `D6_patient_row_clone` | `CLEARED_BENIGN` | Supplementary Fig. 5 & Fig. 3 copy raw rows directly into an explicitly labeled 't-test' summary table directly below. |
| `PMC13526799` | `R3_SCU_Campus` | `10.1038/s41467-026-76167-2` | `D11_double_upload_diff` | `CLEARED_BENIGN` | Grain size integer histograms across positions 1/2/3/I naturally share integer bin counts. |
| `PMC11607447` | `R3_NKU_LifeSci` | `10.1038/s41467-024-53906-x` | `D6_patient_row_clone` | `CLEARED_BENIGN` | UV-Vis absorption baseline tail at 703-712 nm quantized to 0.001 AU. |
| `PMC12214788` | `R3_TJU_Campus` | `10.1038/s41467-025-60950-8` | `D6_patient_row_clone` | `CLEARED_BENIGN` | Reaction-coordinate step-function diagram (horizontal plateau endpoints share identical y values). |
| `PMC13187258` | `R3_TJU_Campus` | `10.1038/s41467-026-71016-8` | `D2_constant_offset_tail_lock (Supp Fig 17)` | `NOTE_NOT_ELEVATED` | Supplementary Fig. 17 compares 'w/ iR' vs 'no iR' LSV curves with constant -0.24515 mA cm-2 baseline offset; excluded from L1 evidence to maintain strict 0.0% FP gate. |
