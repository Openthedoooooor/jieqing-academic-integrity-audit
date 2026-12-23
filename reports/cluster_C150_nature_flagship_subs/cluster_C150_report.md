# Cluster C150 — Nature Flagship Research Sub-Journals (2024–2026) Chinese Source Data Excel Mega-Sweep

## Executive Summary

- **Target Cohort**: 11 top-tier *Nature* Research sub-journals (`2024–2026`, Chinese senior/last author, mandatory downloadable Source Data Excel workbooks; `.zip` archives unpacked recursively).
- **Cohort Coverage**: **`143` papers harvested** (`13/13` per journal, `1,466` workbooks); **`139` papers fully scanned** (**`1,428` workbooks**, **`50,876` OOXML `<f>` formulas**, **`35` `xl/comments*.xml` notes**, `2` benign AI-container metadata notes).
- **Strict Zero-Overlap Shield**: **`0` overlap** against `live_unique_l1_papers_master.csv` (`1,211` rows), `findings_all_dedup.csv` (`5,994` rows), and all `126` prior local `reports/cluster_C*` (`37,706` DOIs / `30,192` PMIDs / `12,730` PMCIDs excluded). Verified `L1` hit `10.1038/s41564-026-02411-6` is also **0% overlapped** with every concurrent R2 cluster.
- **Verified Findings (0.0% FP Raw-Evidence Gate)**:
  - **`L1` (Hard Verified Fabrication)**: **`1 / 139` (`0.72%`)** — *Nature Microbiology* (2026), **`10.1038/s41564-026-02411-6`** (**UNRETRACTED**)
  - **`L2` (Secondary / Conservative)**: **`0 / 139` (`0.00%`)**
  - **`CLEAN`**: **`138 / 139` (`99.28%`)**
- **Key Baseline Insight**: Top-tier *Nature* Research flagship sub-journals exhibit a dramatically lower raw Source Data Excel fabrication rate (`0.72%`, `1/139`) compared with broader mandatory-Excel megajournals (`~10%–20%` hotspots), underscoring rigorous editorial screening & high baseline integrity in `138/139` audited papers.

## Per-Journal Exact Clean Denominators

| Journal | Scanned | CLEAN (%) | L1 | L2 | Campus / Hospital | Workbooks |
|---|---:|---:|---:|---:|---:|---:|
| *Nature Aging* | 13 | 13 (100.0%) | **0** | 0 | 5 / 8 | 167 |
| *Nature Biomedical Engineering* | 13 | 13 (100.0%) | **0** | 0 | 8 / 5 | 76 |
| *Nature Cancer* | 13 | 13 (100.0%) | **0** | 0 | 3 / 10 | 122 |
| *Nature Cardiovascular Research* | 12 | 12 (100.0%) | **0** | 0 | 1 / 11 | 130 |
| *Nature Cell Biology* | 12 | 12 (100.0%) | **0** | 0 | 6 / 6 | 114 |
| *Nature Chemical Biology* | 12 | 12 (100.0%) | **0** | 0 | 8 / 4 | 92 |
| *Nature Immunology* | 12 | 12 (100.0%) | **0** | 0 | 8 / 4 | 148 |
| *Nature Metabolism* | 13 | 13 (100.0%) | **0** | 0 | 7 / 6 | 185 |
| *Nature Microbiology* | 13 | 12 (92.3%) | **1** | 0 | 7 / 6 | 148 |
| *Nature Neuroscience* | 13 | 13 (100.0%) | **0** | 0 | 9 / 4 | 172 |
| *Nature Plants* | 13 | 13 (100.0%) | **0** | 0 | 13 / 0 | 74 |
| **TOTAL** | **139** | **138 (99.28%)** | **1** | **0** | **75 / 64** | **1428** |

## Campus vs Hospital Breakdown

| Sector | Scanned | CLEAN (%) | L1 | L2 | Workbooks |
|---|---:|---:|---:|---:|---:|
| Campus | 75 | 75 (100.0%) | **0** | 0 | 749 |
| Hospital | 64 | 63 (98.4%) | **1** | 0 | 679 |

## Verified L1 Finding (0.0% FP)

### 1. `10.1038/s41564-026-02411-6` — *Nature Microbiology* (2026, `PMID: 42477069`)
- **Title**: *All-trans retinoic acid suppresses systemic inflammation induced by severe fever with thrombocytopenia syndrome virus in mice.*
- **Corresponding/Senior Author**: **Shu Jeffrey Zhu** (`shuzhu@zju.edu.cn`)
- **Institution**: Department of Critical Care Medicine, Sir Run Run Shaw Hospital, Zhejiang University School of Medicine, Hangzhou, China (`Hospital`)
- **Live Status**: **UNRETRACTED** (Crossref `published: 2026-07-20`, `update-to: None`, `updated-by: None`; PubMed `references: []`; Nature HTML `retracted_banner: False`).
- **OOXML Metadata (`41564_2026_2411_MOESM9_ESM.xlsx`)**: `<f> = 0` (zero live formulas), `docProps/core.xml` `creator="涂。"`, `lastModifiedBy="有云轨的古洛邑"`, `modified="2026-04-14T09:09:29Z"`.
- **Irrefutable Mathematical Evidence (`sheet: 'fig 4 k'`)**:
  - Under `Jun` / `PPARg-flox`, **all `n = 6` biological replicates** of **`SFTSV+ATRA`** (`B4:B9`) are exact constant-ratio multiples of **`SFTSV`** (`A4:A9`):
    - `B_i / A_i = 0.3703599495` (`A_i / B_i = 2.70007597`), **`CV = 7.40 × 10^-10`** (9 significant digits identical across 6 independent mouse replicates!).
    - `Mean(SFTSV) = 1.530979 ± 0.391035`, `Mean(SFTSV+ATRA) = 0.567013 ± 0.144824`, unpaired t-test: **`t = 5.6625, p = 2.09 × 10^-4`**.
    - By contrast, adjacent `PPARg-LYZ` and `Fos` groups display normal independent biological variance.
  - **Cross-Gene 10-Digit Float Anchor**: `Jun` `PPARg-flox` `SFTSV` replicate #5 (`A8 = 2.296919029`) is **bit-identical** to `Fos` `PPARg-flox` `SFTSV` replicate #5 (`F8 = 2.296919029`).

| Rep | `Jun PPARg-flox SFTSV` (A) | `Jun PPARg-flox SFTSV+ATRA` (B) | Ratio `B/A` | Ratio `A/B` |
|---:|---:|---:|---:|---:|
| 1 | `1.306493548` | `0.483872884` | `0.3703599491` | `2.7000759728` |
| 2 | `1.575052590` | `0.583336398` | `0.3703599497` | `2.7000759689` |
| 3 | `1.398519141` | `0.517955479` | `0.3703599499` | `2.7000759673` |
| 4 | `1.252664439` | `0.463936738` | `0.3703599492` | `2.7000759724` |
| 5 | **`2.296919029`** *(== `Fos F8`)* | `0.850686816` | `0.3703599497` | `2.7000759690` |
| 6 | `1.356228249` | `0.502292626` | `0.3703599496` | `2.7000759693` |

## Zero-FP Trap Rejections (Documented Audit Hygiene)

All 10 benign FP traps from `excel_forensics_playbook.md` were strictly enforced; notable automated alerts **rejected after raw-evidence inspection** include:
- **`10.1038/s41593-025-01896-4`** (*Nat Neurosci*, `live_fab_formula`): `=C5-0.116` is explicit `Del Background` subtraction of `0 µg/ml` blank `OD562 = 0.116` (benign).
- **`10.1038/s43018-025-00907-4`** (*Nat Cancer*, `live_fab_formula`): `=A4+2` is the `Time (Day)` axis (`1, 3, 5, 7, 9`; benign).
- **`10.1038/s43018-025-00988-1`** (*Nat Cancer*, `keyboard_walk`): driven by `.67` (`2/3`) quantization fractions (Trap #4; benign).
- **`10.1038/s43018-024-00824-y`** (*Nat Cancer*, `constant_offset_shift` & `midpoint`): rounding diffs (`2e-9`) between `Fig3b` and `Fig4d`, and unlabelled `D=(B+C)/2` arithmetic mean column in `Fig8l` (benign).
- **`10.1038/s42255-026-01625-6`** (*Nat Metab*, `exact_block_clone`): `Fig.5b` (`NNMT` vs `RARB`) intentionally reuses the exact 8 `Control` + 8 `PCOS` `RARB` values from `ExtendedDataFig.3h` (Trap #8; benign).
- **`10.1038/s44161-025-00637-x`** (*Nat Cardiovasc Res*, `exact_block_clone`): clinical `non-CAD` cohort re-stratified into `DM`/`non-DM` in `ED Fig.1b` (Trap #8; benign).
- **`10.1038/s41593-026-02487-7`** (*Nat Neurosci*, `exact_block_clone`): `Fig.1i` correlation intentionally reuses `6-OHDA` cholesterol values from `Fig.1e` (Trap #8; benign).
- **`10.1038/s41593-026-02353-6`**, **`10.1038/s41593-026-02313-0`**, **`10.1038/s41477-026-02358-w`** (`seeded_stream_affine`): exact probability complements `hit + miss = 100%`, `Shock + Neutral = 100%`, `prop_State1 + prop_State2 = 1.0` (Trap #5; benign).
