# Modality 1 Forensic Audit: Lige Leng (冷历歌) — Rank 61

- **Author**: Lige Leng (冷历歌), School of Medicine / Institute of Neuroscience, Xiamen University
- **ORCID**: `0000-0002-4288-4743` (0 public works listed on ORCID profile; embedded in publisher metadata)
- **OpenAlex**: `A5041284688` (35 raw works count; API listing blocked/throttled during window)
- **Known Seeds**: `10.1038/s41593-026-02317-w`, `10.1038/s42255-022-00643-4`, `10.1371/journal.pbio.3002033` (all 3 shared with R11 Jie Zhang / 张杰)

## 1. Career Disambiguation Denominators

| Metric | Count |
|---|---|
| Total merged candidates (ORCID + EuropePMC + PubMed + Crossref) | 33 |
| Excluded homonyms (`Lei Leng` Harbin; `Lin Leng` Yale; `Lumin Leng` Zhejiang) | 6 |
| Verified career records (incl. 1 official correction notice doc) | 27 |
| **Verified primary/review articles (clean denominator)** | **26** |
| — Early-career Beijing Neurosurgical Inst / PLA Navy Gen Hosp (2011–2016) | 4 |
| — Xiamen University (2018–2026) | 22 |
| **Shared with Jie Zhang (张杰)** | **20** |
| **Independent of Jie Zhang** | **6** |
| Role: `last_or_corresponding` | 7 |
| Role: `first_cofirst_or_middle` | 19 |

## 2. Official Notices Audit (Crossref + PubMed)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **3** (all 3 shared with Jie Zhang; `10.1007/s10067-022-06488-2` excluded as Lin Leng, Yale University)
  1. `10.1016/j.biopsych.2019.11.013` (2020, *Biological Psychiatry*, pos `15/27`) → Erratum `10.1016/j.biopsych.2024.03.010` (PMID `38573298`, 2024-05-15)
  2. `10.1038/s42255-022-00643-4` (2022, *Nature Metabolism*, pos `1/23`, **SEED**) → Author Correction `10.1038/s42255-022-00682-x` (PMID `36241712`, 2022-10-14)
  3. `10.1080/15548627.2026.2615978` (2026, *Autophagy*, pos `11/11`) → Correction `10.1080/15548627.2026.2622231` (PMID `41579344`, 2026-01-24)

## 3. Legal OA Source Data Excel OOXML Forensics

- **Audited legally accessible workbooks**: **39 `.xlsx` files** across **3 papers** (all 3 shared with Jie Zhang)
  - `10.1038/s42255-022-00643-4` (*Nature Metabolism* 2022, first author `1/23`): **19 `.xlsx`** — **3 FLAGGED**
  - `10.1038/s41593-026-02317-w` (*Nature Neuroscience* 2026, last author `10/10`): **14 `.xlsx`** — **0 flagged (CLEAN)**
  - `10.1038/s43587-025-01026-6` (*Nature Aging* 2026, middle author `17/24`): **6 `.xlsx`** — **0 flagged** (1 low-priority note on `MOESM9` shared columns)
- **Not downloadable without bypass (documented transparently)**: **27 PMC-hosted `.xlsx` links** across 4 papers (`10.1371/journal.pbio.3002033` 17 links, `10.1002/advs.202305659` 2 links, `10.1002/advs.202307953` 7 links, `10.1002/advs.202409105` 1 link) returned PMC HTML interstitials / PLOS 403.
- **Aggregate OOXML metrics**: 26,005 formulas inspected (252 `#DIV/0!` cached values in *Nat Aging* `MOESM7`, adjudicated benign), **0 comments**, **0 hidden sheets**.

### Verified High-Severity Findings (All in Shared-with-Jie-Zhang First-Author Paper `10.1038/s42255-022-00643-4`, *Nature Metabolism* 2022)

1. **`42255_2022_643_MOESM15_ESM.xlsx` — Sheets `5n` & `5o` (creator/lastModifiedBy: `86135`)** — **HIGH SEVERITY**
   - **Condition-label-swapped exact duplication**:
     - `5n:Control` (`B4:E11`) == `5o:Control` (`B4:E11`): **8/8 genes (32/32 values)** exact match.
     - `5n:Aβ` (`F4:I11`) == `5o:Aβ` (`J4:M11`): **8/8 genes (32/32 values)** exact match.
     - `5n:Control+Lonidamine` (`J5:M11`) == `5o:Control+3_BP` (`F5:I11`): **7/8 genes (28/32 values)** exact match (**different drug**: Lonidamine vs 3-BP).
     - `5n:Control+3-BP` (`R5:U11`) == `5o:Aβ+3_BP` (`N5:Q11`): **7/8 genes (28/32 values)** exact match (**different condition**: Control+3-BP vs Aβ+3-BP).
   - **Extreme home-row keystroke-mash digit enrichment** (`{234,345,456}`, exact binomial null `p0 = 0.003`):
     - Sheet `5n` total: **40 / 744** 3-grams (exp 2.23, **`p = 4.75e-36`**).
     - Sheet `5o` total: **27 / 518** 3-grams (exp 1.55, **`p = 1.64e-24`**).
     - Per-gene (`5n`): `PPARβ` **13/94 (`p = 3.83e-18`)**, `PPARγ` **14/83 (`p = 1.04e-20`)**, `FAS` **9/75 (`p = 2.07e-12`)**, `LPL` **3/68 (`p = 1.17e-03`)**; internal control contrast: `HSL` 0/109, `ATGL` 0/105, `PPARα` 0/102, `AP2` 1/108.
     - Control means in `5n`/`5o` manually balanced to exact `1.000000` (e.g., `PPARγ`: `0.9456, 1.1234, 1.2453, 0.6857` → sum `4.000000`; `FAS`: `0.90342, 1.2242, 0.902324, 0.970056` → sum `4.000000`).

2. **`42255_2022_643_MOESM29_ESM.xlsx` — Sheet `E8b` (creator/lastModifiedBy: `86135`)** — **HIGH SEVERITY**
   - Home-row keystroke-mash enrichment (`{234,345,456}`, `p0 = 0.003`): **7 / 82** 3-grams (exp 0.25, **`p = 6.83e-09`**). Examples in `LPL` 3-BP row: `1.0456`, `1.09456`, `1.34564`, `1.45646`, `1.4567`, `1.56456`, `1.67897`.

3. **`42255_2022_643_MOESM8_ESM.xlsx` — Sheet `1c` (creator/lastModifiedBy: `86135`)** — **MODERATE–HIGH SEVERITY**
   - Home-row keystroke-mash enrichment (`{234,345,456}`, `p0 = 0.003`): **5 / 176** 3-grams (exp 0.53, **`p = 2.11e-04`**), plus pervasive `{4,5,6}` keyboard-cluster digits across nearly all `HK1`/`HK2`/`HK3` replicates (e.g., `HK1 AD`: `1.15464, 1.065465, 1.164564, 1.054654`; Hippocampus `HK2 AD`: `1.76546, 1.8465, 1.9564, 2.5464`) and Control group means balanced to exact `1.000000`.

### Benign Adjudications (0% FP Enforced)
- *Nature Neuroscience* 2026 (`10.1038/s41593-026-02317-w`, **14 `.xlsx`**): **0 confirmed hits** (`MOESM5` FC/FC-FINAL & zero columns; `MOESM17` repeated `GPNMB` donor vector across ED Fig. 1a–d).
- *Nature Aging* 2026 (`10.1038/s43587-025-01026-6`, **6 `.xlsx`**): **0 confirmed hits** (`MOESM4` zeros; `MOESM6` filtered proteomics tables; `MOESM7` 252 benign `#DIV/0!` division-by-zero formula caches; `MOESM9` Fig. 1 adjacent sub-panel shared columns noted as low-priority check only).
