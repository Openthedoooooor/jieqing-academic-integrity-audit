# Modality 2 Audit Report — Rank 134: Xinhua Zhang (`张新华`)

- **Institution**: Department of Urology, Zhongnan Hospital of Wuhan University
- **ORCID**: `0000-0003-0267-428X` | **OpenAlex**: `A5100380936` *(conflated; strict EFetch XML firewall enforced)*
- **Scope**: Primer/siRNA/sgRNA BLAST (`blastn-short`), ESM `.docx/.xlsx` harvesting, PMC JATS XML ICLAC v14 (`608` entries, `602` compiled regex terms), Clinical/ML Math & `statcheck`, and live Crossref notice verification.

## 1. Clean Denominators & Homonym Firewall

| Metric | Count |
|---|---:|
| PubMed/EuropePMC candidates inspected (EFetch XML) | 153 |
| **Verified career papers (WHU Zhongnan Urology + Disanto/prior era)** | **75** |
| Rejected homonyms / initial collisions | 78 (50 initial collisions, 28 unmatched homonyms) |
| Verified papers with PMCID | 46 |
| PMC JATS XMLs downloaded & audited on R1 | 45 |
| Seed ESM DOCX audited (`PMC8786955`) | 1 (30 oligos, Tables 7 & 8) |
| Corpus oligos extracted / unique blasted | 276 / 219 |
| ICLAC v14 raw hits / confirmed L2 | 9 / **0** (all 9 verified FP) |
| `statcheck` inconsistencies / CI math anomalies | **0** / **0** |

## 2. Live Re-Verification of BLAST Seed `10.1038/s41419-022-04522-4` (`PMC8786955`)

- **Title**: *Glucose-regulated protein 78 modulates cell growth, epithelial–mesenchymal transition, and oxidative stress in the hyperplastic prostate* (*Cell Death & Disease*, 2022)
- **Live Crossref notice status**: **CLEAN** (`update-to: None`, `updated-by: None`)
- **Result**: **CONFIRMED & EXPANDED (`3` L1 primer errors in `41419_2022_4522_MOESM1_ESM.docx`, Table 8 `'Gene (Human)'`)**

| ID | Claimed Gene | Sequence (5'→3') | Live BLAST / Ensembl Result | Verdict |
|---|---|---|---|---|
| `R134-S1-A` | `GRP78` (Human) | F: `ACTTGGGGACCACCTATTCCT`<br>R: `ATCGCCAATCAGACGCTCC` | **Mouse `Hspa5` 100% (21/21 & 19/19)** + **Rat `Hspa5` (`ENSRNOT00000025067`) 100% (+ / -)**; **no exact human `HSPA5` hit** | **L1** Species Mismatch (re-verified) |
| `R134-S1-B` | `Twist` (Human) | F: `GCCTAGAGTTGCCGACTTATG`<br>R: `TGCGTTTCCTGTTAAGGTAGC` | **Human `POLR1F` (alias `TWISTNB`, "TWIST neighbor") 100% (21/21 mm=0, + / -)**; not `TWIST1`/`TWIST2` | **L1** Wrong Gene (**NET-NEW**) |
| `R134-S1-C` | `SOD2` (Human) | F: `TGTGGCCGATGTGT` (14 nt)<br>R: `GCGTTTCCTGTCTTTGTACTTTC` | **Human `SOD1` (Cu/Zn-SOD) 100% (23/23 mm=0, -; F 14/14 +)**; truncated F primer; not `SOD2` (Mn-SOD) | **L1** Wrong Gene (**NET-NEW**) |
| *Cleared* | `vimentin` (`VIM`) | F: `GACGCCATCAACACCGAGTT`<br>R: `CTTTGTCGTTGGTTAGCTGGT` | Human `VIM` / `VIM-AS1` 100% (20/20 & 21/21 mm=0) | **VALID** (wave5 FP cleared) |

> **Fair attribution**: These errors establish objective sequence–annotation mismatches in Table 8 (`Gene (Human)`), consistent with copy-paste/documentation errors or gene-symbol confusion (`TWISTNB` vs `TWIST1`, `SOD1` vs `SOD2`, rodent `Hspa5` vs human `HSPA5`). They do not by themselves prove intentional fabrication.

## 3. Net-New L1 Finding: `10.3389/fendo.2019.00472` (`PMC6640086`)

- **Title**: *Identification of Seven Aberrantly Methylated and Expressed Genes in Adrenocortical Carcinoma* (*Frontiers in Endocrinology*, 2019)
- **Live Crossref notice status**: **CLEAN** (`update-to: None`, `updated-by: None`)
- **Finding (`R134-N1-A`, L1 Species Mismatch)**: In Table 1 (`Primer sequence used for qPCR.`), **both** primers for **`KCNQ1`** in this human ACC study are **100% mouse `Kcnq1`** (`ENSMUST00000185383` / `ENSMUST00000009689`):
  - **Forward**: `GTCCATGCAACAAGGTGGTC` (20/20 mm=0 mouse `Kcnq1` `+`; **no** human `KCNQ1` cDNA or genomic hit; **no** canonical rat `Kcnq1` hit)
  - **Reverse**: `GTTGTTCGTAGGTGGGCAGG` (20/20 mm=0 mouse `Kcnq1` `-`; **no** human `KCNQ1` hit)

## 4. Cleared Candidates, ICLAC v14 & Statistical Checks

- **Image seed `10.3389/fonc.2021.630706` (`PMC8103545`)**: Live Crossref **CLEAN**; no Modality 2 (primer/ICLAC/statcheck) hits.
- **ICLAC v14 (`608` entries)**: `9` raw hits across `45` XMLs — **all `9` cleared as L3 false positives** (`McCoy's 5A` medium, `mean grey value` / `grey literature`, `HEK 293 T`, `FL` = full-length, `ACCs` = adrenocortical carcinomas, `Rb protein`). **`0` L2 hits.**
- **Primer candidates cleared (`0%` FP)**: `PMC6277665` (`TOP2A` F genomic exact, `CEP55` F `ENST00000897343` exact), `PMC6351785` (explicitly labeled rat section), `PMC11607605`/`PMC7754015`/`PMC11051519` (rat/isoform rows), `PMC9820459` (all human valid), `PMC9135540`/`PMC7244086` (inline shRNA/siRNA + scramble).
- **Clinical/ML Math & `statcheck`**: `0` inconsistencies detected.
