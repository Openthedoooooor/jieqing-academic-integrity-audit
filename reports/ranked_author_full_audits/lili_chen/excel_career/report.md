# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Lili Chen (陈莉莉)

- **ORCID**: `0000-0002-9965-8990`
- **OpenAlex Author ID**: `A5100349900`
- **Institution Trajectory (Verified Identical Researcher via ORCID)**:
  1. Peking University School of Stomatology (early orthodontic training, ~2008–2010)
  2. Department of Stomatology, Union Hospital, Tongji Medical College, Huazhong University of Science and Technology (Wuhan, ~2010–2024/2025)
  3. Hospital of Stomatology, Guanghua School of Stomatology, Sun Yat-sen University (Guangzhou, 2025–2026)

---

## 1. Full-Career Disambiguation Summary

Because "Lili Chen" is a very common name, strict disambiguation combined **OpenAlex** (`A5100349900` + ORCID `0000-0002-9965-8990`, both descending & ascending pages), **ORCID Public API** (94 groups / 93 DOIs), and **PubMed E-utilities** (240 XML records).

| Metric | Count |
|---|---:|
| Raw unique candidates | 287 |
| Purged homonyms (other institutions + post-audit QC `10.62347/dbnd9679` Tengzhou oncology) | 66 |
| Separated official notice records (errata / retractions) | 10 |
| **True primary career corpus** | **211** |
| — Verified directly via exact ORCID (`0000-0002-9965-8990`) or seed L1 | 209 (99.1%) |
| — Verified via Wuhan Union Hospital Stomatology affiliation (no ORCID) | 2 (0.9%) |

**Authorship role breakdown (`n = 211`)**: `corresponding_last`: **81**, `corresponding`: **30**, `first`: **19**, `last_non_corr`: **17**, `middle`: **64**.

---

## 2. Official Notice Census (PubMed + Crossref, 100% Coverage)

Across the 211 primary papers, **15 papers (7.1%)** carry official notices (**36 raw PubMed/Crossref notice records**):

- **1 Retracted Paper**:
  - `10.1155/2013/578479` (*BioMed Res Int*, 2013) — Erratum `10.1155/2016/7692306` (2016), followed by **Retraction** `10.1155/2020/4587608` (2020-09-28).
- **14 Papers with Errata / Corrections** (notably **10 papers corrected/errata'd in 2024–2026**, including **3 *Cell Proliferation* papers** and seed L1 `10.1111/cpr.13474`!):
  - `10.1016/j.dtrs.2025.100002` (*Dental Research*, 2026) — Erratum `10.1016/j.dtrs.2026.100062`
  - `10.1021/acsnano.4c09971` (*ACS Nano*, 2024) — Erratum `10.1021/acsnano.5c05619` (May 2025)
  - `10.1111/cpr.13474` (*Cell Proliferation*, 2023; **seed L1**) — Erratum/Correction `10.1111/cpr.70084` (Aug 2025)
  - `10.1021/acsami.2c17424` (*ACS Appl Mater Interfaces*, 2023) — Erratum `10.1021/acsami.4c22808` (Feb 2025)
  - `10.1111/cpr.12727` (*Cell Proliferation*, 2020) — Erratum/Correction `10.1111/cpr.70111` (Sep 2025)
  - `10.1111/cpr.12470` (*Cell Proliferation*, 2018) — **2 Errata/Corrections**: `10.1111/cpr.13750` (Dec 2024) & `10.1111/cpr.70163` (Mar 2026)
  - `10.1016/j.stemcr.2017.11.017` (*Stem Cell Reports*, 2018) — Erratum `10.1016/j.stemcr.2025.102541` (Jul 2025)
  - `10.1016/j.biomaterials.2018.04.042` (*Biomaterials*, 2018) — Erratum `10.1016/j.biomaterials.2024.122752` (Jan 2025)
  - `10.1158/0008-5472.can-16-1322` (*Cancer Research*, 2017) — Erratum `10.1158/0008-5472.CAN-25-3899` (Oct 2025)
  - `10.1038/s41598-017-12919-x` (*Scientific Reports*, 2017) — **2 Errata**: `10.1038/s41598-018-24991-y` (May 2018) & `10.1038/s41598-021-82225-0` (Feb 2021)
  - `10.1089/ten.tea.2016.0086` (*Tissue Eng Part A*, 2016) — Erratum (Jul 2019)
  - `10.1038/srep32993` (*Scientific Reports*, 2016) — **2 Errata**: `10.1038/s41598-020-63068-7` (Apr 2020) & `10.1038/s41598-026-36531-0` (Jan 2026)
  - `10.1039/c4tb01819b` (*J Mater Chem B*, 2015) — Erratum `10.1039/c9tb90027f` (Mar 2019)
  - `10.1016/j.ajodo.2008.03.021` (*Am J Orthod Dentofacial Orthop*, 2010) — Erratum `10.1016/j.ajodo.2018.11.002` (Apr 2019)

---

## 3. Legal OA Source Data Excel OOXML Audit (134 Targets Probed; 4 Papers / 22 Workbooks Scanned)

**Unretracted Excel Anomaly Prevalence: `3/4 (75.0%)`** — **2 seed Excel L1 papers re-verified verbatim** + **1 brand-new *Nature Cell Biology* (2026) L1 discovery** + **1 clean control**.

### 3.1 NEW CONFIRMED L1 — `10.1038/s41556-026-01896-x` (*Nature Cell Biology*, 2026)
- **Workbook**: `41556_2026_1896_MOESM8_ESM.xlsx` (**0 formulas**, raw `xl/worksheets/*.xml`)
- **Finding**: Manual leading-digit perturbation / trailing-decimal-digit cloning between **two distinct cell lines**: `Fig 2` (`Fig 2l`, **MA-10 cells**, `J4:L6`) vs `Fig 5` (**RAW264.7 cells**, `E15:G17`). **7/9 cells** preserve identical 6–7 trailing decimal digits:

| Group | `Fig 2` (MA-10) | `Fig 5` (RAW264.7) | Exact Difference (`Fig 5 - Fig 2`) |
|---|---|---|---|
| control rep 1 | `J4 = 1.99079271` | `E15 = 2.58079271` | **`+0.590000000`** |
| control rep 2 | `J5 = 2.171100778` | `E16 = 2.311100778` | **`+0.140000000`** |
| control rep 3 | `J6 = 2.595633303` | `E17 = 3.0533326` | `+0.457699297` |
| FCCP rep 1 | `K4 = 1.013349565` | `F15 = 1.033349565` | **`+0.020000000`** |
| FCCP rep 2 | `K5 = 0.986650435` | `F16 = 0.986650435` | **`0.000000000`** |
| FCCP rep 3 | `K6 = 0.9996527` | `F17 = 0.9996527` | **`0.000000000`** |
| Oligomycin rep 1 | `L4 = 3.131325562` | `G15 = 3.831325562` | **`+0.700000000`** |
| Oligomycin rep 2 | `L5 = 3.099889567` | `G16 = 3.099889567` | **`0.000000000`** |
| Oligomycin rep 3 | `L6 = 3.59896551` | `G17 = 4.6354913` | `+1.036525790` |

- **Benign exclusions (0% FP control)**: `MOESM6::Supplementary Table 1` constant ratio `qvalue / p.adjust = 0.740849` reflects standard Storey $\pi_0$ scaling in `clusterProfiler` GSEA output; identical GO rows reflect identical gene sets.

### 3.2 RE-VERIFIED SEED L1 — `10.1038/s42255-024-01057-0` (*Nature Metabolism*, 2024)
- **Title**: *Time of exercise differentially impacts bone growth in mice*
- **Workbooks**: 17 scanned (`MOESM11` vs `MOESM18`, 0 formulas)
- **Re-verified verbatim**: `Figure 5c` (`B9:U9`) vs `Extended Data Figure 6c` (`B7:U7`) — **20/20 mice** preserve all 5 exact decimal tail digits with exact integer offsets:
  - `+10, +3, +10, +10, +4 | +10, 0, +10, +10, 0 | +7, 0, +4, +4, +2 | +10, +4, +10, +10, +7`
- **Additional row hit**: `Figure 5c` row 19 vs `Extended Data Figure 6c` row 17 shares **9/20** exact 6-decimal tails with clean 0.1-step shifts (`-0.30`, `-0.70`, `-0.10`, and `0.00`).

### 3.3 RE-VERIFIED SEED L1 — `10.1038/s41467-023-39744-3` (*Nature Communications*, 2023)
- **Title**: *In situ activation of flexible magnetoelectric membrane enhances bone defect repair*
- **Workbook**: `41467_2023_39744_MOESM4_ESM.xlsx` (**0 formulas**)
- **Re-verified verbatim**: **143/144** BV/TV (%) values across 7 sheets (`Fig. 4e`: `24/24`, `Fig. 5c`: `12/12`, `Fig. 5d`: `12/12`, `Fig. S11c`: `24/24`, `Fig. S11d`: `24/24`, `Fig. S14b`: `23/24`, `Fig. S15b`: `24/24`) fall to machine precision on the discrete lattice `k × (800/1099)%` (`0.7279344858962693%` step).

### 3.4 CLEAN CONTROL — `10.1038/s42003-025-07937-9` (*Communications Biology*, 2025)
- **Workbook**: `42003_2025_7937_MOESM3_ESM.xlsx` (1 workbook)
- **Verdict**: **CLEAN_CONTROL (`1/4`)** — `0` exact duplicate column runs, `0` exact duplicate row runs, `0` cross-sheet high-precision duplicate cells; all repeating decimal patterns are exact small-denominator integer ratios (`/7`, `/37`, `/63`, `/89`, `/148`) or `log2` integer shifts (`±1.0`, `±2.0`).

---

## 4. Non-Excel Seed L1 Notes
- `10.1002/advs.77447` (*Advanced Science*, 2026) — non-Excel seed L1; 0 OA `.xlsx` workbooks available.
- `10.1111/cpr.13474` (*Cell Proliferation*, 2023) — non-Excel seed L1; 0 OA `.xlsx` workbooks available; **Erratum/Correction published Aug 2025 (`10.1111/cpr.70084`)**.
