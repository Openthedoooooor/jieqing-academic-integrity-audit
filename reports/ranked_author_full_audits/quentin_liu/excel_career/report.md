# Full-Career Integrity Audit: Quentin Liu (刘强)

**ORCID:** `0000-0002-0999-9805` | **OpenAlex:** `A5083967743`, `A5014586946`, `A5035389975`  
**Affiliations:** Sun Yat-sen University Cancer Center (SYSUCC, State Key Laboratory of Oncology in South China) & Dalian Medical University (Institute of Cancer Stem Cell); earlier training/employment at Nanjing University, University of Illinois at Urbana-Champaign, University of Illinois at Chicago, Mount Sinai Medical Center, and Harvard Medical School (verified via public ORCID record).  
**Ranking Reference:** `overall_rank=24`, `batch_number=4` in `author_ranking_batches_of_5.csv` (assigned as Rank #23 / Batch 5).

---

## 1. Executive Summary

| Metric | Count |
| --- | ---: |
| Raw merged candidates (OpenAlex + PubMed) | 925 |
| Homonyms purged (`Qiang Liu` / `Q. Liu` unrelated labs) | 679 |
| **Disambiguated true career corpus (2006–2026)** | **246** |
| First / Last / Corresponding author papers | 1 / 117 / 125 |
| Crossref DOI notice checks completed | 241 (202 HTTP OK) |
| Official notice records (PubMed + Crossref union) | 33 |
| **Official Retractions (distinct papers)** | **1** |
| **Official Expressions of Concern (distinct papers)** | **1** |
| Official Corrections / Errata / Corrigenda (distinct papers) | 16 |
| OA candidate papers probed for Excel Source Data | 166 |
| **Legal OA papers with Excel workbooks harvested** | **28** (113 `.xlsx` files, 100% downloaded) |
| Seed L1 Excel papers re-verified verbatim in raw XML | **3 / 4** (1 not reproduced by clone/AP/mash scan alone) |
| **NEW non-seed L1 Excel papers discovered** | **1** (`10.1038/s41467-023-39693-x`) |
| **Clean non-seed Excel controls (no verified L1)** | **23 / 24** |

---

## 2. Disambiguation Protocol (0% False Positives)

Because Quentin Liu publishes under both **`Quentin Liu`** and **`Qiang Liu`**, raw queries pooled **925** unique records across OpenAlex (`A5083967743`, `A5014586946`, `A5035389975`, ORCID) and PubMed (`0000-0002-0999-9805[auid]`, `"Liu Quentin"[au]`, `liuq9@mail.sysu.edu.cn[ad]`, `Institute of Cancer Stem Cell[ad]`, `SYSUCC[ad]`, `Dalian Medical University[ad]`).

- **Anchor Graph:** 237 strong anchor papers yielded 281 core co-authors (appearing ≥3 times), led by `Min Yan (53)`, `Zijie Long (48)`, `Jie Xu (39)`, `Bin He (34)`, `Fei Peng (29)`, `Zifeng Wang (28)`, `Feimeng Zheng (27)`, `Xiangbo Wan (27)`, `Eric W.-F. Lam (23)`, `Dekang Lv (23)`, `Bai Cui (21)`, `Bicheng Wang (21)`, `Zhijie Hou (19)`, and `Keith W. Kelley (15)`.
- **Purging:** **679** homonym/non-matching records (including other `Q. Liu` forenames such as `Qinghua`, `Qian`, `Qiong`, `Qun`, and unrelated clinical/hospital `Qiang Liu` groups lacking anchor co-authors or `liuq9@mail.sysu.edu.cn`) were purged into `homonyms_purged.csv`.
- **Keep Breakdown (246 papers, 4/4 seed DOIs retained):** `orcid_match` (220), `oa_target_id_match` (10), `strong_aff_icsc_match` (8), `seed_l1` (4), `quentin_forename_match` (3), `mod_aff_coauthor_match` (1).

---

## 3. Official Notice Census (PubMed + Crossref)

- **1 Official Retraction (distinct paper):**
  - `10.18632/oncotarget.11298` (PMID `27542262`, 2016, *Oncotarget*, pos `11/12`, non-corresponding): *"Elevated eukaryotic elongation factor 2 expression is involved in proliferation..."* → **Retraction:** `10.18632/oncotarget.28803` (PMID `42447076`, 2026).
- **1 Official Expression of Concern (distinct paper):**
  - `10.1371/journal.pone.0073942` (PMID `24040121`, 2013, *PLoS ONE*, pos `2/12`, co-corresponding): *"Concomitant targeting of multiple key transcription factors effectively disrupts..."* → **EOC:** `10.1371/journal.pone.0174194` (PMID `28291824`).
- **Notable Official Corrections (among 16 distinct corrected papers; full list in `official_notices.csv`):**
  - `10.1038/s43587-025-00956-5` (**Seed L1 #4**, *Nature Aging* 2025) → Author Correction `10.1038/s43587-025-00994-z` (PMID `41028500`).
  - `10.1038/s41467-023-39693-x` (**NEW non-seed L1**, *Nature Communications* 2023) → Author Correction `10.1038/s41467-025-67562-2` (PMID `41398170`).
  - `10.1038/ncomms10180` (*Nature Communications* 2016) → Author Correction `10.1038/s41467-026-69300-8` (PMID `41720773`, 2026).
  - `10.1038/s41392-023-01487-4` (*Signal Transduct Target Ther* 2023) → Correction `10.1038/s41392-025-02389-3` (PMID `40897726`).
  - `10.1038/s41419-021-04190-w` (*Cell Death Dis* 2021) → Correction `10.1038/s41419-025-07968-4` (PMID `41068079`).
  - `10.1038/cddis.2016.438` (*Cell Death Dis* 2017) → Correction `10.1038/s41419-024-06793-5` (PMID `39191738`).
  - `10.1038/onc.2017.368` (*Oncogene* 2018) → Erratum `10.1038/onc.2017.407` (PMID `29251717`).

---

## 4. Legal OA Source Data Excel OOXML Audit (113 Workbooks / 28 Papers)

### A. Seed L1 Re-Verification (Verbatim Raw `xl/worksheets/*.xml`)

1. **`10.1038/s43587-025-00956-5`** (*Nature Aging* 2025, co-corr `12/14`, Author Correction `10.1038/s43587-025-00994-z`) — **CONFIRMED L1 VERBATIM (2 independent sites, zero formulas):**
   - `43587_2025_956_MOESM18_ESM.xlsx` → `Extended fig 7e` (`xl/worksheets/sheet3.xml`): **27/27** non-formula 9dp floats verbatim cloned between **`gh2ax` (`B4:J6`)** and **`Cle-PARP1` (`B10:J12`)** across 9 conditions × 3 replicates (e.g., `B4=B10=0.99604351199999996`, `C4=C10=0.76163471100000002`, `J6=J12=6.2216054789999999`).
   - `43587_2025_956_MOESM16_ESM.xlsx` → `Extended fig 6f` (`xl/worksheets/sheet3.xml`): **8/8** non-formula 6–7dp floats verbatim cloned between **`Cle-PARP9` (`I4:J7`)** and **`NAMPT` (`L4:M7`)** in both `PBS` and `AIM` conditions.
   - *0%-FP note:* `Extended fig 10e!E9` (`0.12345679`) verified as exact fraction `10/81` alongside `7/52`, `3/34`, `7/51` — dismissed as non-fabricated.

2. **`10.1038/s41594-023-01165-7`** (*Nature Structural & Molecular Biology* 2024, last & corr `28/28`) — **CONFIRMED L1 VERBATIM (2 independent sites, zero formulas):**
   - `41594_2023_1165_MOESM12_ESM.xlsx` → `Source Data Fig. 7` (`xl/worksheets/sheet1.xml`): cell **`#8` (`BE4:BF12`)** and cell **`#9` (`BG4:BH12`)** are bit-for-bit identical in both raw and normalized fluorescence intensity (`945.95 / 1`, `984.91 / 1.0411861092`, `953.08 / 1.0075373963`, `930.54 / 0.9837094984`, ...).
   - `41594_2023_1165_MOESM17_ESM.xlsx` → `Source Data ED Fig. 4` (`xl/worksheets/sheet1.xml`): **`Nocodazole #1` (`L4:L12`)** and **`S-trityl-l-cysteine #1` (`U4:U12`)** are bit-for-bit identical 9dp ER-element length vectors across two distinct drug treatments (`2.146404607`, `2.625758790`, `1.196230476`, `5.582880002`, `9.627285196`, ...).

3. **`10.1038/s41467-025-64066-x`** (*Nature Communications* 2025, last & corr `18/18`) — **CONFIRMED L1 VERBATIM (zero formulas):**
   - `41467_2025_64066_MOESM6_ESM.xlsx` → `Figure S6` (`xl/worksheets/sheet9.xml`): **7/9** non-formula 6–7dp floats verbatim cloned between **`T47D` Day 3 `siRNA` (`M11:O11`, `R11:U11`)** and **`HCC1806` Day 3 `shRNA` (`D14:F14`, `I14:L14`)** — distinct breast cancer cell lines AND distinct knockdown modalities.
   - Constant-ratio scaling check between `MCF7 Day 3` (`D8:L8`) and `T47D Day 3` (`D11:L11`) yields ratios `1.1337–1.1405` across all 9 wells.

4. **`10.1038/s41392-025-02159-1`** (*Signal Transduction and Targeted Therapy* 2025, co-corr `30/31`) — **NOT REPRODUCED BY CLONE/AP/MASH SCAN ALONE:**
   - All 164 sheets of `41392_2025_2159_MOESM2_ESM.xlsx` were scanned. Cross-sheet overlaps (`Fig. 2d`/`2e`, `Fig. S4j`/`S5o`) represent legitimately shared baseline `Ctrl`/`Stress` metagenomic cohort rows, so no false-positive claim is made. Within-sheet row overlaps (`≥3` distinct `≥4dp` floats) = `0`.

### B. New Non-Seed L1 Finding (1 / 24 Non-Seed Papers)

- **`10.1038/s41467-023-39693-x`** (*Nature Communications* 2023, PMID `37402721`, co-corr `20/22`, Author Correction `10.1038/s41467-025-67562-2`) — **NEW CONFIRMED L1 VERBATIM:**
  - `41467_2023_39693_MOESM3_ESM.xlsx` → `FIG 8E` (`xl/worksheets/sheet25.xml`, `Right / Eye`):
    - **`WT / Veh` (`C12:F12`)**: `1.342546 | 1.076079 | 0.710545 | 1.317274`
    - **`heterozygote / PMX-53` (`H13:K13`)**: `1.342546 | 1.076079 | 0.710545 | 1.317274` (4 consecutive 6dp non-formula floats verbatim duplicated across distinct genotypes AND distinct treatments).
    - Plus a 5th identical 6dp float: `J12` (`WT / PMX-53`) = `1.356934` == `F13` (`heterozygote / Veh`) = `1.356934`.

### C. Clean Non-Seed Controls (23 / 24)

The remaining **23 of 24** non-seed legal OA Excel papers showed **no verified L1 Excel anomalies** after manual raw-XML review. Representative dismissed false positives:
- `10.1038/s41392-022-00905-3` (`MOESM17_ESM.xlsx`): `Relative FPKM = AuroA-FPKM-Log - IgG-FPKM-Log` with `IgG-FPKM = 0` (legitimately identical columns).
- `10.1038/s41392-023-01487-4` (`Table S1b TF in GEO cancers`): near-identical MSigDB GSEA motif sets (`E2F4DP2_01`, `E2F1DP1_01`, `E2F1DP2_01`) evaluated on the same GEO cohorts.
- Large omics/CRISPR/TCGA screening workbooks (`s41418-025-01657-7`, `s41392-026-02916-w`, `s41419-024-06577-x`) showed only expected background numeric collisions.

---

## 5. Deliverables

- `career_ledger.csv` — 246 disambiguated career papers
- `official_notices.csv` — 33 official notice records (Retraction / EOC / Correction / Erratum)
- `excel_verdicts.json` — machine-readable verbatim XML evidence and verdicts
- `summary.json` — structured metrics summary
- `report.md` — this report
