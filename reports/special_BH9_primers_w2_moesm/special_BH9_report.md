# BH-9 Forensic Audit Report: Bo Huang Wave-1 Primers, Wave-2 *Cancer Cell* 2017/2016, & 10 Springer-Nature MOESM PDFs

**Compute:** R1 (`hm_refseq_rna` + `Homo_sapiens.gene_info.gz` / `Mus_musculus.gene_info.gz`) · **Total oligos BLASTed:** `576` (`377` Wave-1 + `40` Wave-2 + `159` *Nat Immunol* 2019 MOESM1) · **MOESM PDFs audited:** `10` (incl. May 2021 *Nat Mater* Author Correction ESM `41563_2021_1032_MOESM1_ESM.pdf`)

## Executive Verdict

- **4 Verified L1 Complete Forward+Reverse Primer Gene-Swap Pairs** (all verified at 100.0% identity on opposite strands forming valid RT-qPCR amplicons in NCBI RefSeq RNA, with exact PDF row-text verification and 0.0% FP):
  1. **`BH9-P1` (`scitranslmed.adr4458_sm.pdf`, p.42, Table S5 — *Sci Transl Med* 2025, `10.1126/scitranslmed.adr4458`, Bo Huang senior):** `Mouse Ifng` (`GCCTTTGCCATCCAAGAGATGC` / `ACACTGTCTGCTGGTGGAGTTC`) → **`Mus musculus Ifnb1` (`NM_010510.2`, 22/22 + 22/22, 124 bp amplicon)**. Type-I interferon β1 mislabeled as type-II interferon γ.
  2. **`BH9-P2` (`scitranslmed.adr4458_sm.pdf`, p.42, Table S5 — *Sci Transl Med* 2025, `10.1126/scitranslmed.adr4458`, Bo Huang senior):** `Mouse Tgfb` (`GTGCCTGTAACATGGAAGAGT` / `ACACCCGTCACTTGGATAATG`) → **`Mus musculus Tgfbr2` (`NM_009371.3` / `NM_029575.3`, 21/21 + 21/21, 103 bp amplicon)**. Receptor II mislabeled as ligand TGF-β.
  3. **`BH9-P3` (`mmc1_2.pdf`, p.17, Table S2 — *Immunity* 2019, Vol. 51, Bo Huang 2nd-last / Zhuo-wei Hu last):** `Human TGFB1` (`ACGCCGCCTACTACTGTGAGGG` / `AGGACGGAGATGGCATTGAGCTGCG`) → **`Homo sapiens BMP7` (`NM_001719.3`, 19/19 [of 22 nt] + 20/20 [of 25 nt], 160 bp amplicon)**. Distinct TGF-β superfamily ligand (BMP7 antagonizes TGF-β1).
  4. **`BH9-P4` (`mmc1_5.pdf`, p.12 / `mmc2_1.pdf`, p.27 — *Cancer Cell* 2016, `10.1016/j.ccell.2016.06.021`, Bo Huang senior):** `Cxcl1` (`CAAGGCTGGTCCATGCTCC` / `TGCTATCACTTCCTTTCTGTTGC`) → **`Mus musculus Cxcl15` (`NM_011339.2`, 19/19 + 23/23, 183 bp amplicon)**. Mouse `Cxcl15` (Lungkine) mislabeled as `Cxcl1` (KC).
- **1 Verified L2/L3 Nomenclature Error:**
  5. **`BH9-P5` (`scitranslmed.adr4458_sm.pdf`, p.42, Table S5):** `Mouse Il8` (`GGAAGTGATAGCAGTCCCAAA` / `TCCTCAGGTAGGAACCTGTTAG`) → **`Mus musculus Cxcl15` (`NM_011339.2`, 21/21 + 22/22, 108 bp amplicon)**. Mice lack an *IL8/CXCL8* ortholog; `Cxcl15` is Lungkine.

## Clean Audits & Zero-FP Exclusions

| Arm | Artifact | Status | Key Note |
|---|---|---|---|
| **Arm B** | `mmc2_2.xlsx` (*Cancer Cell* 2017 Table S1, `n=127` AML) | **CLEAN** | 0 formulas; Mac Excel; age last-digit `p=0.101`, blast% `p=0.355`; no clones. |
| **Arm B** | *Cancer Cell* 2017 `mmc1_4.pdf` / `mmc3_1.pdf` | **CLEAN** | 16 oligos verified; HEK 293T / NB4 / CHO non-ICLAC. |
| **Arm B** | *Cancer Cell* 2016 Table S1/S2 (`mmc1_5.pdf`) | **CLEAN** | All Table S1 p-values match Fisher's exact test to 3 decimals (minor footnote wording: 'Chi-squared test'); Table S2 Cox HR/CI/p consistent; LLC / B16/F10 / HEK 293T non-ICLAC. |
| **Arm C** | `41551_2020_583_MOESM1..4_ESM.pdf` (*Nat Biomed Eng* 2020) | **CLEAN** | 0 dups, 0 oligos, no `.xlsx` ESM on `nature.com`. |
| **Arm C** | `41590_2019_542_MOESM1_ESM.pdf` (*Nat Immunol* 2019) | **CLEAN** | 159 oligos BLASTed (p19-20 full `Sros1`; all p21-23 primers/siRNAs match labeled genes); 40 imgs, 0 dups. |
| **Arm C** | `41590_2019_542_MOESM2..4_ESM.pdf` (*Nat Immunol* 2019) | **CLEAN** | Visual inspection of `MOESM3` cleared `dhash` `d=1..4` as 6 distinct flow plots; group means exact (`9.61%`, `8.03%`). `MOESM4` p1 shows 12 distinct H&E fields. |
| **Arm C** | `41563_2012_BFnmat3361_MOESM13_ESM.pdf` + `41563_2021_1032_MOESM1_ESM.pdf` | **CLEAN** | 20 & 12 embedded images, 0 dups, 0 oligos. |

### Notable False-Positive Exclusions (0.0% FP Control)
- **`science.adi3332_sm.pdf` p.34 (`siPgm1-1/-2` → `Pgm2`):** Excluded — mouse `Pgm2` (`NM_025700.4`) is the official MGI/NCBI ortholog of human `PGM1` (classic nomenclature trap).
- **`mmc1.pdf` p.14 (`ARNT-siRNA1`, `E2F1-siRNA2`):** Excluded — RNA `U` bases were stripped by regex, yielding false truncated 18-nt queries.
- **`scitranslmed.abq6024_sm.pdf` p.6:** Excluded — explicitly labeled ChIP-qPCR genomic promoter primers.

## Fair Attribution Note
All 4 L1 primer swaps are objective, sequence-level documentation errors directly reproducible against NCBI RefSeq RNA. They demonstrate recurring qPCR primer-table mislabeling across collaborations (2 in Bo Huang senior-author *Sci Transl Med* 2025, 1 in Bo Huang senior-author *Cancer Cell* 2016, 1 in *Immunity* 2019 with Bo Huang 2nd-last / Zhuo-wei Hu last). Primer swaps alone prove erroneous oligonucleotide reporting / possible wrong-assay measurement and do not by themselves establish intentional fabrication.
