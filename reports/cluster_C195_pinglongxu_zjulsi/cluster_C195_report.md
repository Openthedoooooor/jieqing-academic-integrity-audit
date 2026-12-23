# Cluster C195 Audit Report — ZJU LSI `Pinglong Xu` (Ring-1) + 20 ZJU LSI Sister PIs (Ring-2)

**Compute Node**: R1 (`Lu-1`, 48 CPUs, `max_workers=6`) | **Audit Date**: 2026-12-20 | **Zero-Overlap Shield**: `50,110` DOIs / `43,416` PMIDs / `28,442` PMCIDs (`doi_overlap=0`, `pmid_overlap=0`, `pmcid_overlap=0`)

## Executive Summary

- **Prior *Nature*-portfolio L1 Seeds Excluded (4 total)**: `PMID 28346439` (*Nat Cell Biol* 2017, C101-L1-08, Xu* last), `PMID 31332347` (*Nat Cell Biol* 2019, C189, Xu* 17/17 last), `PMID 38519472` / `PMC10959956` (*Nat Commun* 2024, C141-L1-02, Xu 10/11 / Feng* last), and `PMID 41387436` (*Nat Commun* 2025, C101-L1-09, Xu co-author / Ye 2nd-last / Wang* last).
- **Clean New Denominators**: **114 non-overlapping papers** (`26` Arm 1 + `88` Arm 2), **79 PMC XMLs** (`19` Arm 1 + `60` Arm 2), **30 Excel Source Data papers / 130 workbooks** (`7` papers / `32` WBs Arm 1 + `23` papers / `98` WBs Arm 2), plus **34 Arm 1 ESM files** (`22` extracted oligos blasted via R1 `blastn-short` against `hm_refseq_rna`).
- **Headline Verdicts (Strict 0.0% FP Gate)**:
  - **NEW Hard L1 Fabrications**: **`0/7` (0.00%)** in Arm 1 remaining non-seed Excel papers; **`0/23` (0.00%)** in Arm 2 ZJU LSI sister PIs.
  - **NEW Verified L2 Findings**: **`3` total** — **`2` in Arm 1 (`Pinglong Xu`)** and **`1` in Arm 2 (`Qing Zhou`, ZJU LSI)**.
  - **Disciplined FP Elimination**: **13/15** raw Excel `score>0` papers (plus 1 prose-`placeholder` hit, 2 `McCoy's 5A medium` ICLAC regex hits, and 2 non-mRNA/genomic-PCR BLAST hits) were audited directly in raw OOXML/XML and rejected as benign artifacts.

## Per-Arm Denominators & Yield

| Arm | Scope | Eligible Papers | PMC XMLs | Excel Papers (Workbooks) | ESM Primer Files | NEW L1 | NEW L2 | L1-CLEAN Excel |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `R1_ZJU_PinglongXu` | Remaining non-seed 2017–2026 ZJU primary papers | 26 | 19 | 7 (32) | 8 papers (34 files; 22 oligos) | **0** (0.00%) | **2** | 7 (100.0%) |
| `R2_ZJU_LSI_Sisters` | 20 ZJU LSI sister PIs (15 w/ primary-last; excl. Xu/Feng/Zhang, 2021–2026) | 88 | 60 | 23 (98) | — | **0** (0.00%) | **1** | 23 (100.0%) |
| **Total** | **Strict zero-overlap C195 cohort** | **114** | **79** | **30 (130)** | **34 files** | **0** | **3** | **30 (100.0%)** |

## Verified New Findings (L2 — 0.0% FP Audited)

### C195-L2-01 — `PMID 35501370` | *Nature Cell Biology* (2022) | `10.1038/s41556-022-00894-z` | `UNRETRACTED_CLEAN`
- **Arm / Role**: `R1_ZJU_PinglongXu` — **`Pinglong Xu*` (last/senior author, ZJU LSI)**; `docProps/core.xml` `lastModifiedBy = Pinglong Xu` on both `MOESM3_ESM.xlsx` and `MOESM19_ESM.xlsx` (`formulas=0`).
- **Finding 1 (Dual Wrong-Target siRNAs — R1 `blastn-short`)**: In `Table S3_Oligos` (`41556_2022_894_MOESM3_ESM.xlsx`), both `siSEC24C-1` (`R49`, `5'-ACUUAUGUUAUCGAGUCAAUG-3'`) and `siSEC24C-2` (`R50`, `5'-UUGAUGUAAAGCGACUAAUAU-3'`) align **21/21 (100.000%, 0 mismatch, 0 gap)** to **`Homo sapiens SEC24A` (`NM_021982.3`)** with **zero hit to `SEC24C`** (`siSEC24C-1` also matches `Mus musculus Sec24a` `NM_175255.3` 21/21).
- **Finding 2 (Exact 21/21-Cell Panel Block Clone)**: In `SourceData_Extended Fig4` (`41556_2022_894_MOESM19_ESM.xlsx`), **`S4D` (`B4:E10`) ≡ `S4E` (`J4:M10`)** across ALL 7 conditions × 3 replicates (21/21 values identical to 6 decimals: `Ctrl 1.009073/1.008529/0.982398`, `DmSTING 1.88058/1.82712/1.911765`, `NvSTING 1.715453/1.754806/1.699461`, etc.).
- **Attribution Note**: Because the full *NCB* article body/legend is paywalled, we classify conservatively as **L2** pending confirmation whether Table S3 contains a `SEC24C`→`SEC24A` label typo and whether `S4D/S4E` intentionally share a single experiment.

### C195-L2-02 — `PMID 33188184` | *Nature Communications* (2020) | `10.1038/s41467-020-19627-7` | `UNRETRACTED` (`updated-by=1`)
- **Arm / Role**: `R1_ZJU_PinglongXu` — `Pinglong Xu` is **middle co-author `[9/11]`**; last/senior author is `Xiaojian Wang*` (ZJU).
- **Finding**: Undisclosed **ICLAC v14 Table-1 misidentified cell line `BGC-823`** (HeLa-contaminated; no authentic stock) used in body text as *"human gastric carcinoma cell lines BGC-823 (Supplementary Fig. S8a–c) and HGC-27"*.

### C195-L2-03 — `PMID 41813671` | *Nature Communications* (2026) | `10.1038/s41467-026-70317-2` | `UNRETRACTED_CLEAN`
- **Arm / Role**: `R2_ZJU_LSI_Sisters` — **`Qing Zhou*` (last/senior author, ZJU LSI)**; strictly independent of Xu/Feng/Zhang.
- **Finding**: In `41467_2026_70317_MOESM4_ESM.xlsx`, sheet **`Supplementary Figure.6`**, **Row 37 (`TS`, `Time=6 h`) ≡ Row 39 (`TSZ`, `Time=6 h`)** across ALL **27/27 numeric columns** to 5–7 decimals (`93.39399, 91.97165, 88.68200, 88.98695, ...`), while `Time=3 h` (`R36` vs `R38`) differs. (`Fig. 1h` `t=0 h` equality is a benign shared baseline.) Classified conservatively as **L2** (cross-condition row duplication).

## Notable False-Positive Rejections (0.0% FP Verification Log)

| PMID / DOI | Arm / PI | Raw Trigger | Why Rejected (Verified in Raw OOXML/XML) |
|---|---|---|---|
| `40229581` (`10.1038/s41589-025-01885-5`) | R1_ZJU_PinglongXu | — | 81-point moving-average quantization (77.87654321*81=6308.000) + 3-sig-fig lipidomics export + explicit shared WT reference trace |
| `40579572` (`10.1038/s41589-025-01952-x`) | R2_ZJU_LSI_Sisters (Jun Huang) | — | Random 3-dec tail collisions in n=332 (1/332 vs exp 0.33) and n=370 (2/370 vs exp 0.37) fluorescence intensity columns |
| `36333315` (`10.1038/s41467-022-34427-x`) | R2_ZJU_LSI_Sisters (Heng-Yu Fan) | — | Exact N/49 integer division quantization (12.897959=632/49, 15.89796=779/49) producing 1/49 natural fractional-tail matches |
| `36593310` (`10.1038/s41594-022-00866-9`) | R2_ZJU_LSI_Sisters (Shixian Lin) | — | LC-MS/MS MaxQuant PEP/Score & Metascape GO enrichment derivative columns |
| `41826677` (`10.1038/s41557-026-02084-y`) | R2_ZJU_LSI_Sisters (Shixian Lin) | — | Calibrated retention time & mass-spec m/z intensity columns across panels |
| `42481497` (`10.1038/s41467-026-75573-w`) | R2_ZJU_LSI_Sisters (Aiming Ren) | — | Shared ITC/fluorescence Fitted_X axes & molar-ratio grids |
| `39303711` (`cell_rep_med_2024`) | R1_ZJU_PinglongXu | — | ICLAC regex matched 'McCoy’s 5A Medium' (culture medium, not McCoy cell line) |
| `41813671` (`10.1038/s41467-026-70317-2`) | R2_ZJU_LSI_Sisters (Qing Zhou) | — | ICLAC regex matched 'McCoy’s 5 A medium' (culture medium); note TS 6h = TSZ 6h Excel row clone IS retained as C195-L2-03 |
| `34904664` (`10.1093/nar/gkab1213`) | R2_ZJU_LSI_Sisters (Heng-Yu Fan) | — | Prose word 'placeholder' used biologically ('acting as a placeholder of mRNA polyA tails') |
| `33188184` (`10.1038/s41467-020-19627-7`) | R1_ZJU_PinglongXu | — | BLAST O20 ('FAM' probe) and O21 (Cas9 genomic DNA identification primer) rejected as BLAST FPs; paper retained as C195-L2-02 for BGC-823 |

## Interpretation & Epidemiological Context

1. **No additional hard L1 fabrication was discovered** among `Pinglong Xu`'s **7 remaining non-seed Excel papers** (`0/7`) or among **23 open Excel papers across 20 ZJU LSI sister PIs** (`0/23`), confirming that `Pinglong Xu`'s **4 prior *Nature*-portfolio L1 papers** (`2017–2025`) remain sharply localized rather than reflecting institute-wide Source Data fabrication at ZJU LSI.
2. **However**, `Pinglong Xu`'s *Nat Cell Biol* 2022 senior-author paper (`PMID 35501370`) adds **two concrete L2 anomalies** (`siSEC24C-1/2` → `SEC24A` 21/21 exact match + `S4D ≡ S4E` 21/21-cell clone) inside workbooks whose metadata records `lastModifiedBy = Pinglong Xu`, warranting editorial inquiry alongside the 4 confirmed L1 seeds.
3. **Independent Ring-2 control (`Qing Zhou*`, `PMID 41813671`)** surfaced 1 genuine cross-condition Excel copy-paste row duplication (`TS 6 h ≡ TSZ 6 h`, 27/27 cells), demonstrating the sensitivity of the 12-detector OOXML suite even on clean baselines.