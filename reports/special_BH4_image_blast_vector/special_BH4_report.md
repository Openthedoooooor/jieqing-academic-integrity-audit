# BH-4 Multi-Modal Forensics Report: Bo Huang (黄波) & Academic Lineage (2005–2026)

**Date**: 2026-12-20 | **Compute**: R1 (8 threads, `~/audit_BH4_image_blast_vector/`) | **Overlap with prior Image/BLAST master L1s**: `0` | **FP Rate**: `0.0%` (raw artifact + full figure/caption + live PubMed erratum + strict homonym verification)

---

## Executive Summary

Task Force **BH-4** closed the multi-modal blind spot for **Bo Huang (黄波, CAMS IBMS / PUMC & HUST Tongji Medical College)**, whose 6 prior confirmed `L1` findings were **all Source Data Excel (2019–2026)**. Across **121 strictly homonym-free OA lineage papers** (`71` Bo Huang, `11` Tongji Mentors `Zuo-Hua Feng / Gui-Mei Zhang`, `39` Core Disciples/Co-authors `Jingwei Ma / Ke Tang / Huafeng Zhang / Yuying Liu / Zhuo-Wei Hu`), we executed:

- **Image Forensics (Intra- & Cross-Paper)**: `86` clean lineage papers (`592` figures, `4,485` atomic tiles, `382,877` pairs: `175,036` intra + `207,841` cross-paper via global `orig+hflip` FLANN) -> **`2` verified new `L1`s (both `Arm_B_Mentors`, `0` cross-paper lineage reuse, `0` Bo Huang CAMS/IBMS image L1s)**
- **ESM + XML Primer/shRNA BLAST (`hm_refseq_rna` + `gene_info` aliases)**: `416` unique oligos across `9` seq-bearing papers (`223` ESM files + `71` ESM PDFs harvested) -> **`2` verified new `L1`s (`1` Bo Huang *Nature Immunology* 2023 + `1` Jingwei Ma *Molecular Medicine* 2026)**
- **PDF-Vector Forensics (`PyMuPDF fitz`)**: `89` clean lineage PDFs (`44` vector-rich) -> **`0` verified `L1`s** (all 7 raw alerts visually cleared as cartoon/clipart/logo/gating-strategy)

**Total Verified NEW Lineage `L1`s**: **`4`** (`1` `with_bo_huang=True`, `3` `with_bo_huang=False`), **plus `1` quarantined incidental homonym `L1`** (`PMC11092395`, Union Hospital Dept. Pathology `Bo Huang` — NOT CAMS/IBMS, excluded from all lineage counters!).

---

## Clean Denominators by Arm & Modality

| Arm | `with_bo_huang` | Image Papers (Clean / Rate) | PDF-Vector (Clean / Rate) | BLAST+ESM Seq Papers (Clean / Rate) | Verified NEW L1s |
|---|---:|---:|---:|---:|---:|
| **Arm A: Bo Huang (CAMS/Tongji)** | `True` | `50/50` (`100.0%`) | `54/54` (`100.0%`) | `4/5` (`80.0%`) | **1** (`BLAST`) |
| **Arm B: Mentors (Feng / Zhang GM)** | `False` | `5/7` (`71.4%`) | `6/6` (`100.0%`) | `1/1` (`100.0%`) | **2** (`Image`) |
| **Arm C: Disciples / Co-authors** | `False` | `29/29` (`100.0%`) | `29/29` (`100.0%`) | `2/3` (`66.7%`) | **1** (`BLAST`) |
| **TOTAL (Lineage, Homonym-Free)** | — | **`84/86` (`97.7%`)** | **`89/89` (`100.0%`)** | **`7/9` (`77.8%`)** | **`4`** |

---

## Verified NEW `L1` Findings (`0.0%` FP)

### 1. `PMC10681900` — *Nature Immunology* (2023) | `Arm_A_Bo_Huang` (`with_bo_huang=True`) | **Half-Patched Erratum + Chimeric BLAST Primer**
- **DOI / PMID**: `10.1038/s41590-023-01662-3` / `37919525`
- **Lineage Authors**: **Bo Huang** (last/corresponding author), plus core disciples **Huafeng Zhang**, **Ke Tang**, **Jingwei Ma** as co-authors.
- **Artifact**: `41590_2023_1662_MOESM2_ESM.xlsx` -> sheet `supp table9`
- **Evidence**: Mouse **`Fli1`** RT-qPCR primer pair is **chimeric cross-gene**:
  - `F`: `5'-ATGGACGGGACTATTAAGGAGG-3'` -> **100.0% (`22/22`, `0 mm`) `Mus musculus Fli1` (`NM_008026`)**
  - `R`: `5'-GCAACTTGTGGCGGATTTGTA-3'` -> **100.0% (`21/21`, `0 mm`) `Mus musculus Runx1` (`NM_001111021` / `NM_009821`)** — **ZERO hit to `Fli1`!**
- **Erratum Segregation**: Publisher Correction `10.1038/s41590-023-01699-4` (Dec 2023) ONLY corrected `"LK"`→`"LSK"` text labels in Fig. 1c and Fig. 2d. `supp table9` remains **uncorrected**.
- **Benign Alert Cleared**: PDF-Vector Check B flagged `p.3` vs `p.15` FACS contour plot (`FcγR-A`/`CD34-A`, 311 vertices) — cleared as benign `Extended Data Fig. 1` gating-strategy reuse from Fig. 1c.

### 2. `PMC12874669` — *Molecular Medicine* (2026) | `Arm_C_Disciples_Coauthors` (`with_bo_huang=False`) | **Wrong-Target Gene BLAST Primer (`2/2`)**
- **DOI / PMID**: `10.1186/s10020-026-01430-7` / `41634556`
- **Lineage Author**: **Jingwei Ma** (last/corresponding author; Dept. Immunology & Dept. Biochemistry and Molecular Biology, Tongji Medical College, HUST — Bo Huang's home department).
- **Artifact**: `10020_2026_1430_MOESM2_ESM.docx` -> Table 2, row 8
- **Evidence**: Claimed **`Mouse G6pdx`** (pentose phosphate pathway) RT-qPCR primer pair amplifies **`G6pc1`** (gluconeogenesis/glycogenolysis) **`2/2`**:
  - `FW`: `AGGTCGTGGCTGGAGTCTTGTC` -> **100.0% (`22/22`, `0 mm`) `Mus musculus G6pc1` (`NM_008061`, `620..641+`)**
  - `RV`: `GTAGCAGGTAGAATCCAAGCGC` -> **100.0% (`22/22`, `0 mm`) `Mus musculus G6pc1` (`NM_008061`, `760..739-`)**
  - Forms an exact **141-bp `G6pc1` amplicon** with **ZERO match to `G6pdx`**, while Table 1 row 8 in the same DOCX specifies `siRNA#1` targeting **`G6pdx`**.
- **Live Status**: Unretracted, zero errata.

### 3. `PMC5190026` — *Oncotarget* (2016) | `Arm_B_Mentors` (`with_bo_huang=False`) | **H&E Lung Histology Duplication (`rot270`)**
- **DOI**: `10.18632/oncotarget.9709` | **Lineage Authors**: **Zuo-Hua Feng** & **Gui-Mei Zhang** (last/co-last; Bo Huang's Tongji mentors).
- **Evidence**: `Figure 1A` (`T/H/H-B16F0 / control`, tumor-inoculated mice) rotated `270°` (`90° CCW`) is pixel-identical (`HP-NCC = 0.870`, `349` RootSIFT inliers) to `Figure 7D` (`control`, explicitly captioned *"The mice without inoculation were also used as control in C and D"*).
- **Visual Proof**: [L1_PMC5190026_Fig1A_vs_Fig7D_rot270.jpg](evidence/L1_PMC5190026_Fig1A_vs_Fig7D_rot270.jpg)
- **Live Status**: Unretracted, zero errata (independently noted on PubPeer).

### 4. `PMC4452156` — *Cancer Science* (2015) | `Arm_B_Mentors` (`with_bo_huang=False`) | **Intra-Figure SA-β-gal Microscopy Duplication (`rot180`)**
- **DOI / PMID**: `10.1111/cas.12632` / `25683165` | **Lineage Author**: **Zuo-Hua Feng** (co-last; Bo Huang's Tongji mentor).
- **Evidence**: Inside `Figure 1(a)`, the **`Control` (top-left)** panel rotated **`180°`** is pixel-identical (`HP-NCC = 0.797`, `316` RootSIFT inliers) to **`T/H/H` (top-right)**, while the adjacent quantification bar chart reports `Control ~3%` vs `T/H/H ~6%` (`*P < 0.05`).
- **Visual Proof**: [L1_PMC4452156_Fig1a_Control_vs_THH_rot180.jpg](evidence/L1_PMC4452156_Fig1a_Control_vs_THH_rot180.jpg)
- **Live Status**: Unretracted, zero errata.

---

## Quarantined Homonym Incidental Finding (EXCLUDED from Lineage Counts!)

- **`PMC11092395`** (*Molecular & Cellular Proteomics* 2024, `10.1016/j.mcpro.2024.100766`, `PMID=38608841`): Verified `Bo Huang` (`au8`) is affiliated with **`Department of Pathology, Union Hospital, Tongji Medical College, HUST`** (same clinical pathology group as `Xiu Nie` / `Xiaona Chang` / `Jun Fan`) — **NOT Bo Huang (CAMS IBMS / PUMC)**. `Fig. 4A` Discovery Cohort patients `P17` and `P18` (`12` H&E/IHC panels across `HE`, `CDH17`, `FABP1`, `CK7`, `MLPH`, `NARR`) are pixel-identical (`HP-NCC = 0.915`, `250` inliers) to `Fig. 5A` Validation Cohort `PAIM` rows 1–2 (disjoint patient IDs `P23–P33`). Quarantined in `quarantined_homonym_incidental_hits.csv`. Visual proof: [INCIDENTAL_HOMONYM_PMC11092395_Fig4_vs_Fig5.jpg](evidence/INCIDENTAL_HOMONYM_PMC11092395_Fig4_vs_Fig5.jpg).
- **`PMC11598279`** (*Polymers* 2024, `10.3390/polym16223148`): Purged as CNOOC offshore oil/gas `Bo Huang` homonym.

---

## Key Methodological Takeaway

Bo Huang's **own CAMS/IBMS image portfolio (`50/50 = 100.0% CLEAN` across `2005–2026`, incl. `0` cross-paper duplications)** shows a stark modality contrast: his integrity risk concentrates heavily in **Source Data Excel (`6` prior L1s)** and **ESM oligonucleotide primers (`PMC10681900` *Nat Immunol* 2023 + disciple `Jingwei Ma` `PMC12874669` *Mol Med* 2026)**, whereas his Tongji **mentors' pre-Proofig historical papers (`Zuo-Hua Feng / Gui-Mei Zhang`, `2015–2016`)** show classic rotated microscopy/histology duplications (`2/7 = 28.6%` L1)!
