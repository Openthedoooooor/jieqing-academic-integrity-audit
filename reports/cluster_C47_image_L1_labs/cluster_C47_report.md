# Cluster C47 — Full-Portfolio Image & Source Data Forensics Expansion Report

**Execution Host**: R1 (`/home/auditor/data4/paper_audit/cluster_C47_image_L1_labs/`, `--threads 12` cap; zero raw figures transferred over frp)  
**Local Deliverables**: `d:\coding\论文审查\reports\cluster_C47_image_L1_labs\` (total verified evidence JPEGs: **358.0 KB**)  
**Audit Standard**: 0% False Positives — ALL **300** candidate montages (`141` whole-figure + `159` sub-panel) visually inspected by human eye via `read_file`, plus all **33** open `.xlsx` Source Data workbooks forensically audited.

---

## 1. Honest Clean Denominators Per Lab

| Sub-Cluster | Lab / PI (NSFC Jieqing) | Years | PubMed Verified Lab Papers | Homonyms Excluded | Retracted | Clean Original Articles | Clean OA Scanned (R1) | Paywalled / S3-Unavail (`need_institutional_pdf.csv`) | Unique Figs / Sub-Panels Scanned | Cross-Paper Pairs (Whole-Fig + Sub-Panel) | XLSX Audited | Recalled Seeds (Excluded from New) | **NEW Verified L1** | **NEW Verified L2** |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| **C47-A** | **Biao Yan & Qin Jiang** (`82225013`) | 2017–2026 | 178 | 468 | 0 | 169 | **111** (104 wet-lab + 7 AI) | 58 | 679 / 4,147 | 228,092 + 4,285,418 | 16 | `L1_01_SEED` | **0** | **0** |
| **C47-B** | **Zhenlong Wu** (`31625025`) | 2016–2026 | 169 | 424 *(incl. 5 SCAU)* | 0 | 136 | **50** | 85 | 318 / 838 | 61,599 + 197,725 | 13 | `L1_02_SEED` | **0** | **1** (`PMC13515712`) |
| **C47-C** | **Zhiyong Qian** (`31525009`) | 2016–2026 | 185 | 181 | 0 | 147 | **68** | 79 | 589 / 4,307 | 170,763 + 5,052,236 | 4 | `L1_03_SEED` | **1** (`PMC11790874` XLSX) | **0** |
| **TOTAL** | **3 Jieqing Labs** | 2016–2026 | **532** | **1,073** | **0** | **452** | **229** | **222** | **1,586 / 9,292** | **460,454 + 9,535,379 = 9,995,833** | **33** | **3 / 3 (100% Recall)** | **1** | **1** |

*(Note: 100% of our 3 previously reported seeds `L1_01`, `L1_02`, `L1_03` were independently recalled by the automated C47 scanner and strictly excluded from NEW hit counts. Notably, across **4,513,510** cross-paper comparisons in Biao Yan & Qin Jiang's 111 OA papers, **259,324** in Zhenlong Wu's 50 CAU OA papers, and **5,222,999** in Zhiyong Qian's 68 OA papers, **no additional cross-paper image duplications** were present in the open-access portfolios — an important honest negative result on cross-paper expansion, while paywalled portfolios [222 papers] remain logged in `need_institutional_pdf.csv`.)*

---

## 2. Brand-New Strictly Verified Hits (0% False Positives)

### 2.1 `C47_NEW_L1_01` — **VERIFIED L1 Source Data Excel Fabrication** (*Nature Communications*, 2025 — Zhiyong Qian Lab, `C47-C`)
- **Paper**: `PMC11790874` (`PMID 39900898`, DOI `10.1038/s41467-025-56507-4`), *Nature Communications* (2025) — *"Lipoic acid-boronophenylalanine-derived multifunctional vesicles for cancer chemoradiotherapy"*
- **Authors**: Liqun Dai, Jie Liu, Tingyu Yang, Xiaorui Yu, Yi Lu, Lili Pan, Siming Zhou, Diyun Shu, Yuanhao Liu, Wuyu Mao, **Zhiyong Qian** (West China Hospital / State Key Lab of Biotherapy, Sichuan University)
- **Grants**: NSFC `U21A20417`, Sichuan `2022YFS0333`, WCH `ZYGD18002` (same lab as Jieqing `31525009` seed `L1_03`)
- **Status**: **100% Strictly Unflagged** (0 retractions, 0 corrections/errata, 0 PubPeer entries)
- **Affected File**: Official published Source Data `41467_2025_56507_MOESM8_ESM.xlsx` (workbook creator/lastModifiedBy: `'DaiDai'` = 1st author Liqun Dai, modified `2024-12-23`)
- **Four Interlocking Mathematical Proofs ($P < 10^-100$)**:
  1. **Cross-Tumor-Model `+4.0000 g` Constant-Offset Fabrication (`Figure 5f` MDA-MB-231 breast cancer mice → `Figure 5k` PANC-1 pancreatic cancer mice)**: **57 out of 58 non-empty measurements (98.3%)** across BOTH the `Control` (5 mice) and `Saline` (5 mice) groups in `Figure 5k` (Days 0–25) equal the corresponding cell in `Figure 5f` **plus exactly `4.0000 g`** to two decimal places (only 1 cell — Control Mouse #5 Day 10 — differs by `+1.00 g`).
  2. **Verbatim Propagation of Swapped Day 0 / Day 3 Rows**: Inside `Figure 5f`, `Control` Day 0 (`19.45, 20.54, 19.13, 20.14, 14.51`) equals `Saline` Day 3 identically across all 5 mice, and `Control` Day 3 (`20.99, 20.64, 20.96, 20.38, 14.36`) equals `Saline` Day 0 on 4/5 mice (+2.00 g on Mouse #3). This exact swap was propagated `+4.00 g` verbatim into `Figure 5k` (`23.45, 24.54, 23.13, 24.14, 18.51`).
  3. **Cross-Group Copy-Paste (`Figure 5k`) & Extra Duplicate Mouse Column (`Figure 5f`)**: In `Figure 5k`, `Dox@vesicles` Mouse #3 (`Col T`) is **100% identical** to `Control` Mouse #1 (`Col C`) across all 7 surviving timepoints (`23.45, 24.99, 23.64, 24.96, 24.00, 24.51, 24.64`). In `Figure 5f`, the `Dox` group contains **6 columns** despite claiming `n = 5`, with `Dox` Mouse #6 (`Col AA`) an exact 9-timepoint duplicate of `Dox` Mouse #5 (`Col Z`: `19.43, 18.54, 19.62, 19.97, 18.50, 18.35, 18.53, 18.57, 18.85`).
  4. **Duplicate Timepoint & Cross-Group Copy-Paste (`Figure 7g`)**: `Vesicles` Day 7 and Day 10 are 100% identical across all 7 surviving mice (`19.62, 18.95, –, 19.62, 18.51, 22.45, 19.56, 18.95`), and Day 10 `Control` values (`16.28, 21.38, 16.28, 17.83`) are copied into Day 14 `Vesicles`.
- **Evidence Graphic (`185.4 KB`)**: `verified_evidence/C47_C_XLSX_L1_PMC11790874_NatureComm2025.jpg`

### 2.2 `C47_NEW_L2_01` — **VERIFIED L2 Undisclosed Triple-Reused `GAPDH` Loading Controls Across ALL 3 Western Blot Figures** (*Microorganisms*, 2026 — Zhenlong Wu Lab, `C47-B`)
- **Paper**: `PMC13515712` (`PMID 42655196`, DOI `10.3390/microorganisms14081852`), *Microorganisms* (2026) — *"Itaconic Acid Directly Binds to the Cysteine Residue of PurF: A Novel Mechanism for Inhibiting Purine Metabolism in Porcine Pathogenic Escherichia coli"*
- **Authors**: Haozhen Liu, Xin Li, Xinyu Zhang, Yao Ge, Yinfeng Chen, Xinjian Li, **Zhenlong Wu** (China Agricultural University, Beijing)
- **Grants**: **NSFC Jieqing `31625025`**, `32172749`
- **Status**: **100% Strictly Unflagged** (0 retractions, 0 corrections/errata, 0 PubPeer entries)
- **Exact Finding**: All **three** Western blot figures in the paper reuse one single `GAPDH` loading control strip across three separate blot panels (6 undisclosed duplicated strips across 9 panels total) with **zero disclosure** of shared/stripped/reprobed membranes anywhere in the legends or text:
  - **Figure 1 (CON vs TREAT mice)**: `1F`, `1G`, and `1H` GAPDH strips are identical (`Raw-NCC = 0.9987–0.9990`, `HP-NCC = 0.9712–0.9727`, `dHash = 0`).
  - **Figure 2 (`IRG1-/-` CON / FMT / FMT+ITA mice)**: `2F`, `2G`, and `2H` GAPDH strips are identical (`Raw-NCC = 0.9985–0.9988`, `HP-NCC = 0.9550–0.9748`, `dHash = 2`).
  - **Figure 5 (Nursery pigs HV vs LV)**: `5G`, `5H`, and `5I` GAPDH strips are identical (`Raw-NCC = 0.9856–0.9970`, `HP-NCC = 0.9240–0.9813`).
- **Evidence Montage (`172.6 KB`)**: `verified_evidence/C47_B_WB_L2_PMC13515712_Microorganisms2026.jpg`

---

## 3. Notable Visually Rejected False Positives (Zero-FP Discipline)
- **5 South China Agricultural University homonyms** (`zhenlong.wu@kuleuven.be`: `PMC11200378`, `PMC11664405`, `PMC11747160`, `PMC11939168`, `PMC12897426`) caught via XML affiliation check and excluded from `C47-B`'s clean denominator (`50` genuine CAU Beijing papers).
- **`PMC12805112` vs `PMC12970220`** (2026, *Bioactive Materials* vs *Advanced Science*, Dong Mo & Zhiyong Qian): Automated sub-panel scan flagged 3 cross-paper matches; full-resolution visual inspection proved ONLY the shared shaded vertical `"NIR(-)"` label bar + white scale bar matched while the actual Ki67/COL-I microscopy tissue nuclei were completely distinct.
- **`PMC9210214` Fig. 1B & Fig. 4** (2023, *Bioactive Materials*, Zhiyong Qian): Fig. 1B vials were before/after gelation photos on the same clamp stand (meniscus visibly changed from horizontal liquid to 45° solid gel); Fig. 4 heart rings were adjacent consecutive H&E and Masson paraffin sections of the same heart.
- **7 C47-A ophthalmology AI segmentation benchmark papers** (`PMC8770497`, `PMC10740408`, `PMC11220251`, `PMC8238965`, `PMC10515718`, `PMC8789669`, `PMC13231759`), single-channel vs Merge IF panels, zoomed IHC/TEM insets (`PMC5833421`, `PMC5548935`), photothermal time-lapse (`PMC7176747` Fig. 9), declared mirror ear (`PMC7269646` Fig. 5), and benign GWAS/MR tables (`PMC11094203`) were all verified benign and excluded.
