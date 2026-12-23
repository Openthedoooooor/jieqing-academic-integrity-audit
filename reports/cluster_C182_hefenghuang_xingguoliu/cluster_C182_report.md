# Cluster C182 Report — C171 Flagship Ring-1 & Ring-2/3 Escalation

**Scope:** Non-seed 2018–2026 Ring-1 escalation for **Academician Hefeng Huang (黄荷凤, ZJU Women's Hospital / Fudan Obs&Gyn Hospital / IPMCH SJTU)** and **Xingguo Liu (刘兴国, CAS GIBH / Bioland Lab)**, plus Ring-2/3 sister-PI baselines across **Women's Hospital ZJU / Obs&Gyn Hospital Fudan** (`2022–2026`) and **CAS GIBH Guangzhou** (`2021–2026`).  
**Compute:** Remote server R1 (`Lu-1`, 48 CPUs, `max_workers=6`). Zero heavy CPU/RAM on Windows.

## 1. Zero-Overlap Shield Verification
- Master exclusion pool: **43,613 DOIs**, **37,264 PMIDs**, **22,961 PMCIDs** (merging `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, all `cluster_C100–C181`, and `C171` manifest + both seeds).
- Excluded seeds:
  - `PMID 35585240` (`10.1038/s41586-022-04756-4`, *Nature* 2022, Hefeng Huang)
  - `PMID 32839595` (`10.1038/s42255-020-0267-9`, *Nature Metabolism* 2020, Xingguo Liu)
- Asserted overlap: **`doi_overlap = 0`**, **`pmid_overlap = 0`**, **`pmcid_overlap = 0`**.

## 2. Clean Denominators & Results by Arm

| Arm | OA/Nature Candidates | Excel Papers Scanned | Workbooks Scanned | Distinct Last PIs | XMLs Scanned | Raw Excel Flags | Verified **L1** | Verified **L2** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_HefengHuang` | 189 | 10 | 39 | 3 | 180 | 4 | **0** | 0 |
| `R1_XingguoLiu` | 43 | 6 | 21 | 2 | 32 | 0 | **0** | 0 |
| `R3_ZJU_Fudan_ObGyn_Hosps` | 64 | 20 | 76 | 21 | 7 | 11 | **0** | 0 |
| `R3_CAS_GIBH` | 42 | 29 | 136 | 29 | 9 | 15 | **1** | 0 |
| **TOTAL** | **338** | **65** | **272** | **55** | **228** | **30** | **1** | **0** |

*0.0% FP Gate:* All 29 other raw Excel flags were manually verified in raw OOXML (headers, formulas, values, and precision) and cleared as benign (e.g., genomic coordinate ratios, qPCR `ΔΔCt` subtraction, GSEA `p.adjust`/`qvalues`, ROC grid steps, TCGA clinical metadata, and balanced `P@100=R@100` retrieval metrics). No ICLAC v14, `k/N` percentage mismatch, or `statcheck` hits occurred across the 228 PMC JATS XMLs. No repeated `'Bin'` workbook metadata appeared in any Ring-1 or Ring-3 workbook (`PMID 41708805` substring match was `'bingjie lu'`).

## 3. Verified New Unretracted L1 Hit (`n = 1`, `0.0%` FP)

### L1 #1 — `PMID 39256555` | `PMC11387744` | `10.1038/s42003-024-06820-3` (*Communications Biology*, 2024)
- **Arm:** `R3_CAS_GIBH` (independent sister PI; **Xingguo Liu is NOT an author** — zero guilt by association!)
- **Title:** *Calcium modulates the tethering of BCOR-PRC1.1 enzymatic core to KDM2B via liquid-liquid phase separation.*
- **Corresponding / Last Authors:** **Jinxin Xu** (`xu_jinxin@gibh.ac.cn`, Key Laboratory of Regenerative Biology & State Key Laboratory of Respiratory Disease, **CAS Guangzhou Institutes of Biomedicine and Health [GIBH]**) and **Jinsong Liu** (`liu_jinsong@gibh.ac.cn`, GIBH/CAS & USTC).
- **Live Status:** **UNRETRACTED, NO ERRATUM, NO CORRECTION** (PubMed `CommentsCorrections: []`, Crossref `update-to: None`, `relation: {}`, published `2024-09-10`).
- **Evidence (`42003_2024_6820_MOESM7_ESM.xlsx`, sheet `'Fig5G'`, FRAP fluorescence recovery curves `ROI.01 / ROI.02 / ROI.03`):**
  1. **Live OOXML fabrication formulas leaked in rows 9–10:**
     - `F9` (`ROI.02`, t=31.090 s): **`=C9+0.08`** → `0.088553609`
     - `F10` (`ROI.02`, t=36.966 s): **`=C10+0.08`** → `0.153121473`
     - `I9` (`ROI.03`, t=31.090 s): **`=C9-0.09`** → **`-0.081446391`** (*physically impossible negative fluorescence*)
     - `I10` (`ROI.03`, t=36.966 s): **`=C10-0.09`** → **`-0.016878527`** (*physically impossible negative fluorescence*)
  2. **ALL `30/30` post-bleach timepoints (rows 9–38, `t = 31.090 s` to `201.486 s`)** show exact constant offsets (`ROI.02 − ROI.01 = +0.080000000` and `ROI.03 − ROI.01 = −0.090000000`) preserving **all 9 decimal places** (`p < 1e-300`); rows 11–38 were pasted as values (`<f>=None`).
  3. **Pre-bleach rows 4–7 (`ROI.02`)** are shifted by `−0.010` from `ROI.01` (`F−C = -0.010002, -0.009998, -0.009997, -0.010005`).
  4. **Time axes (`Axis [s]`)** are bit-identical across all 3 ROIs (`35/35`).
  5. **Internal negative controls:** Sibling sheets `Fig1F`, `Fig4B`, `Fig4D`, and `Fig6H` in the same workbook contain **0 formulas and 0 constant shifts**.

## 4. Fair Attribution & Minor Non-L1 Notes
- **Ring-1 Hefeng Huang (10 non-seed Excels / 180 XMLs):** **0 L1 / 0 L2** in open-access Source Data evaluated here. Note for transparency: `PMID 42888303` (2026 *Nature Metabolism*, `Fig.2b`) was cleared as a benign qPCR `ΔΔCt` formula (`K = I − AVERAGE(I2:I6)`), though 4 raw Ct replicates are text-marked `(excluded)` inside cells.
- **Ring-1 Xingguo Liu (6 non-seed Excels / 32 XMLs):** **0 L1 / 0 L2** in open-access Source Data evaluated here.
- **Ring-3 ZJU/Fudan ObGyn Hospitals (20 Excel papers / 21 distinct PIs):** **0 L1 / 0 L2** — completely clean sister-PI baseline.
- **Ring-3 CAS GIBH (29 Excel papers / 29 distinct PIs):** **1/29 (3.45%)** unretracted L1 (**`PMID 39256555`**, Jinxin Xu & Jinsong Liu, sharing the same CAS Key Laboratory of Regenerative Biology affiliation as Xingguo Liu, though completely independent authorship).
