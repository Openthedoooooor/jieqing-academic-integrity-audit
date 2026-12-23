# Cluster C210 — *Nature* Main-Journal & IF 20–60 Sub-Journals (2025–2026) Chinese Source Data Deep Sweep

> **Strictly Zero-Pre-Subtraction, Zero-M26-Overlap Flagship Expansion (`N = 128` Mainland China papers, `720` Excel workbooks, `3,614` worksheets, `seed = 20261221`)**
> - **Sampling Frame**: PubMed `2025:2026[dp]` pure Mainland China corresponding/senior authors with downloadable `nature.com` Source Data Excel workbooks; explicitly excluded all `200` M26 DOIs/PMIDs (`0` overlap with M26).
> - **Key Finding**: **`1/128 (0.78%, 95% CI 0.14–4.30%)`** verified **L1** (**`1/90 = 1.11%`** across IF 20–60 sub-journals; **`0/38 = 0.00%`** in main *Nature*) and **`3/128 (2.34%, 95% CI 0.80–6.66%)`** **L1+L2** — **0/3 overlap with `live_unique_l1_papers_master.csv` or `audit.science`**.
> - **Pooled *Nature* Portfolio CN (`M26 + C210`)**: **`4/228 (1.75%)`** verified **L1** (**`6/228 = 2.63%`** `L1+L2`) vs **`0/100 (0.00%)`** US/EU (M26 control; Fisher `p = 0.3177`) and **`7/80 (8.75%)`** *Nat Commun* 2025–2026 CN (Fisher `p = 0.0083`).

## 1. Per-Journal Clean Denominators (`per_hub_stats.csv`)

| Journal | Tier | Audited (`n`) | Workbooks | L1 | L2 | L1+L2 | L1 % (95% Wilson CI) | M26 Overlap | Master Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *Nature* | Main_Journal | 38 | 184 | 0 | 1 | 1 | 0.00% (0.00–9.18%) | 0 | 2 |
| *Nat Med* | IF_20_60_SubJournal | 8 | 29 | 0 | 0 | 0 | 0.00% (0.00–32.44%) | 0 | 0 |
| *Nat Biotechnol* | IF_20_60_SubJournal | 8 | 49 | 1 | 0 | 1 | 12.50% (2.24–47.09%) | 0 | 1 |
| *Nat Genet* | IF_20_60_SubJournal | 8 | 36 | 0 | 1 | 1 | 0.00% (0.00–32.44%) | 0 | 0 |
| *Nat Chem Biol* | IF_20_60_SubJournal | 8 | 60 | 0 | 0 | 0 | 0.00% (0.00–32.44%) | 0 | 2 |
| *Nat Struct Mol Biol* | IF_20_60_SubJournal | 8 | 27 | 0 | 0 | 0 | 0.00% (0.00–32.44%) | 0 | 0 |
| *Nat Biomed Eng* | IF_20_60_SubJournal | 8 | 40 | 0 | 0 | 0 | 0.00% (0.00–32.44%) | 0 | 0 |
| *Nat Metab* | IF_20_60_SubJournal | 7 | 52 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 0 |
| *Nat Immunol* | IF_20_60_SubJournal | 7 | 50 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 2 |
| *Nat Cell Biol* | IF_20_60_SubJournal | 7 | 47 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 0 |
| *Nat Cancer* | IF_20_60_SubJournal | 7 | 38 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 3 |
| *Nat Microbiol* | IF_20_60_SubJournal | 7 | 37 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 1 |
| *Nat Neurosci* | IF_20_60_SubJournal | 7 | 71 | 0 | 0 | 0 | 0.00% (0.00–35.43%) | 0 | 0 |
| **TOTAL (C210 Pooled)** | **All 13** | **128** | **720** | **1** | **2** | **3** | **0.78% (0.14–4.29%)** | **0** | **11** |

## 2. Verified Flagship Hits (`verified_new_hits.csv`)

| ID | Grade | Journal | Year | DOI | Senior Author (Institution) | Mechanism | Retraction | Master | `audit.science` |
|---|---|---|---|---:|---|---|---|---|---|
| `C210-048` | **L1** | *Nat Biotechnol* | 2026 | `10.1038/s41587-026-03054-y` | Xiaolong Liang (State Key Laboratory of Vascular Homeostasis and Remodeling, Depa) | `multi_figure_keyboard_walk_decimal_synthesis` | `CORRIGENDUM_OR_CORRECTION` | NO | NO |
| `C210-007` | **L2** | *Nature* | 2026 | `10.1038/s41586-026-10883-z` | Liliang Ouyang (Department of Mechanical Engineering, Tsinghua University, Beijin) | `single_row_15val_exact_clone_extended_data` | `CHECK_FAILED` | NO | NO |
| `C210-058` | **L2** | *Nat Genet* | 2025 | `10.1038/s41588-024-02033-w` | Haibao Tang (Center for Genomics, Fujian Provincial Key Laboratory of Haixia A) | `duplicate_sequencing_qc_row_different_sample_id` | `CHECK_FAILED` | NO | NO |

### Detailed Forensic Evidence
- **`C210-048` / `10.1038/s41587-026-03054-y` (*Nat Biotechnol* 2026, `L1`)**: 00_41587_2026_3054_MOESM3_ESM.xlsx (<f>=0 across all flagged sheets; core.xml creator='Microsoft Office User', lastModifiedBy='Meenakshi S.K', created='2026-01-28T18:06:00Z', modified='2026-06-30T10:48:45Z'): Extreme systematic keyboard-walk decimal synthesis (.12/.23/.34/.45/.56/.67/.78/.89, null=8%; |d1-d2|<=1, null=28%) across SIX distinct experimental figures in the same workbook: (1) 'Figure 5h' (tumor volume curves): 195/343 (56.9%) ascending 2dp endings, p_asc=1.82e-119; 243/343 (70.8%) adjacent, p_adj=1.11e-60 (e.g. Day 2-20: 123.45, 112.34, 154.56, 167.78, 56.78, 45.67, 57.68, 74.56, 113.45, 111.23, 234.56, 445.67, 456.34, 732.45, 633.45, 832.34, 743.45, 784.34, 632.34); (2) 'Figure 5b-d': 110/387 (28.4%) asc, p_asc=2.46e-32; 187/387 (48.3%) adj, p_adj=2.12e-17; (3) 'Figure 4b-c': 63/164 (38.4%) asc, p_asc=3.52e-27; 95/164 (57.9%) adj, p_adj=1.11e-15 (123.45, 128.56, 113.56, 101.23, 112.45, 132.12, 133.23, 104.23); (4) 'Figure 3h': 58/164 (35.4%) asc, p_asc=5.02e-23; 97/164 (59.1%) adj, p_adj=8.32e-17 (56.78, 67.89, 87.67, 87.56, 306.45); (5) 'Figure 4o': 47/119 (39.5%) asc, p_asc=2.79e-21; 76/119 (63.9%) adj, p_adj=4.41e-16 (162.34, 150.45, 127.56, 156.23, 137.56, 164.34, 192.34, 183.23); (6) 'Figure 6c': 35/63 (55.6%) adj, p_adj=4.04e-06 (86.23, 129.34, 183.45, 410.23, 512.45, 612.45, 601.23); also 'Figure 3i' (p_asc=5.90e-05) and 'Figure 3j' (p_asc=1.06e-04, p_adj=1.03e-05).
- **`C210-007` / `10.1038/s41586-026-10883-z` (*Nature* 2026, `L2`)**: 01_41586_2026_10883_MOESM14_ESM.xlsx (sheet 'exfig1a-f', <f>=0; core.xml creator='admin', lastModifiedBy='bohan dou', modified='2026-06-16T02:33:34Z'): Exact duplication of 15/15 numeric values across 5 replicate blocks between row 90 (position x=-5) and row 99 (position x=+4): [2.04, 3.23, 2.47, 2.12, 3.57, 2.07, 1.13, 1.51, 2.08, 2.16, 2.24, 1.62, 1.12, 1.49, ...]. Conservatively graded L2 (single duplicated row in one Extended Data sheet; cannot exclude accidental copy-paste error without raw source files).
- **`C210-058` / `10.1038/s41588-024-02033-w` (*Nat Genet* 2025, `L2`)**: 01_41588_2024_2033_MOESM4_ESM.xlsx (sheet 'Sheet1', Supplementary Data 2, <f>=0; core.xml creator='王勇军', lastModifiedBy='Yiying Qi', modified='2024-08-14T07:31:06Z'): 1 of 191 sample pairs shares 11/11 identical raw & filtered sequencing QC metrics down to 4 decimal places: row 5 (Sample '331') === row 195 (Sample '539'): Repeat=0.0054, Before=(448.88 Mb, 67.33 Gb, Q20=0.9686, Q30=0.9003, GC=0.4365), After=(448.88 Mb, 67.02 Gb, Q20=0.9687, Q30=0.9004, GC=0.4362). Conservatively graded L2 pending BioProject/SRA FASTQ MD5 verification (possible accidental sample-ID mislabeling).

## 3. Zero-False-Positive Rejections (0.0% FP Gate)
- `C210-082` (*Nat Biomed Eng* 2026): `Fig. 5e` vs `Fig. 5f` (`ratio=1.71 / 2.09`, `cv<2e-7`) = benign count-to-percentage normalization (`count / 57`, `count / 2.09`).
- `C210-100` (*Nat Immunol* 2026): `sheet 'd'` (`slope=1.0, intercept=-0.1`) = benign x-axis voltage/temperature sweep (`-60.7, -59.7...` vs `-60.8, -59.8...`).
- `C210-045` (*Nat Med* 2026): `Fig. 4B` (`SE_mat / SE_pat = 0.73009359`, `cv=1e-15`) = benign OLS algebraic identity from identical design matrix `X`.
- `C210-004` (*Nature* 2026): `COL1a1 586-618 (2 vs 3 Oxidations)` = benign MALDI peptide `+16 Da` oxidation mass shift.
- `C210-010` (*Nature* 2025): Live formula `=K3-0.08` = explicit `Δ'17O` inter-laboratory calibration correction note.
- `C210-019` (*Nature* 2025): `imagej_contradictions` = benign ImageJ pixel-scale calibration (`IntDen = Area × Mean`).
- `C210-124` (*Nat Neurosci* 2025): Live formula `=C4-0.116`, `=B28-636` = benign assay blank subtraction (`0`).
- `C210-111` (*Nat Cancer* 2025): Live formula `=A16+2` = benign histogram bin axis (`1, 3, 5`).
- `C210-062` (*Nat Genet* 2025): Duplicate Ensembl IDs (`CACNA1C`/`CACNA1C-IT2`) + BH/Storey `p.adjust`/`qvalue`.
- `C210-016` (*Nature* 2026): GO enrichment identical gene ratios + `RichFactor`/`FoldEnrichment`.
- `C210-070` (*Nat Chem Biol* 2026): mIPSC cumulative distribution (ECDF) plateau near `1.0`.
- `C210-057` (*Nat Genet* 2025): 50-kb sliding genomic windows (`End = Start + 49,999`).
