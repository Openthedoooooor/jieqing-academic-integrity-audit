# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

**Author:** Yufeng Zhang (张玉峰) — School and Hospital of Stomatology, Wuhan University  
**ORCID:** `0000-0001-8702-5291` | **OpenAlex:** `A5100459676`  
**Batch / Rank:** Batch 5, prompt label Rank #21 (`overall_rank=22` in `author_ranking_batches_of_5.csv`)  
**Audit Standard:** Zero-false-positive (0% FP) raw-artifact verification, legal OA PMC JATS XML only, calibrated investigation-priority framing.

---

## 1. Executive Summary

| Metric | Result |
|---|---|
| Candidate PMIDs fetched & screened | `434` (`116` forename-mismatch homonyms purged) |
| Confirmed unique career records | `340` (`1999–2026`; `125` last, `27` first, `174` middle, `14` unknown) |
| Valid legal OA PMC JATS XMLs downloaded | **`91 / 94`** (`2012–2026`, `0` parse errors; `4/4` seed DOIs with XML) |
| Internal XML homonym hygiene | `15` OpenAlex-merged non-WHU/non-stomatology homonyms excluded from oligo audit |
| Genuine WHU Stomatology oligo-containing papers | **`16`** (`197` oligo entries, **`163/163`** unique seqs resolved via NCBI RefSeq RNA QBLAST) |
| **Hard-Core `L1` Violations (Sequence/BLAST)** | **`5`** (`3` seed re-verified last author + **`2` NEW discoveries**: `1` last author, `1` first author) |
| **Conservative `L2` Findings (Sequence/BLAST)** | **`2`** (`1` last-author isozyme mismatch + `1` middle-author paralog mislabel w/ 2026 erratum) |
| **ICLAC v14 Table-1 Body Scan (`DEMOTE_TO_L2`)** | **`0`** (`91/91 = 100.0% CLEAN`; all `20/20` raw automated hits acquitted as benign FPs) |
| **Closed-Form `OR/HR/RR` Table Math Audit** | **`0`** (`91/91 = 100.0% CLEAN`; `0` automated flags) |
| **Live Notice Status (verdict papers)** | **`8/8` unretracted** (`0` retractions, `0` EoCs; `1` existing 2026 erratum on middle-author `L2` `PMC5343867`) |

> **Clean Denominators:** `86/91 (94.5%)` of OA XML papers and `11/16 (68.8%)` of genuine WHU Stomatology oligo-containing papers have zero hard-core `L1` sequence defects (`9/16 = 56.3%` free of both `L1` and `L2`).

---

## 2. Re-Verified Seed `L1` Papers (3/3 BLAST Seeds Confirmed)

All three seed BLAST papers in *International Journal of Oral Science* (last author: Yufeng Zhang) are **unretracted** with no EoC or erratum, and every defect was independently re-verified from freshly downloaded legal OA PMC JATS XMLs + NCBI RefSeq RNA QBLAST (`RID=JT3H6ADG014`):

1. **`PMC10192316`** (`10.1038/s41368-023-00225-4`, 2023, PMID `37198150`, last author) — **4/7 Table 1 primer pairs broken**
   - `Runx2` F/R (`CACCACGCTCTTCTGTCTACTGAA` / `TGCCACAAGCAGGAATGAG`): both match *Mus musculus* **`Tnf`** (`NM_001278601` / `NM_013693`, `24/24` & `19/19`, **divergent `-5 bp`**).
   - `Col1` F/R (`CCTCCTCAGCTCACCTTCTC` / `GTTGGGAGCCCAAATAGAAA`): both match ***Homo sapiens* `SP7`** (`NM_001300837`, `20/20` & `20/20`, **148 bp cross-species amplicon**).
   - `Gapdh` F/R (`GACTGATGTTGTTGACAGCCACTG` / `TAGCCACTCCTTCTGTGACTCTAAC`): no `Gapdh` match in mouse or human RefSeq RNA; **reused verbatim in `PMC10902347`**.
   - **Bonus defect in same table:** `Alp` R (`TTGGCCCTCCTCCTCCAGCC`) matches *Mus musculus* **`Gfap`** (`NM_010277`, `20/20`, 0 mm) and `Alp` F has no `Alpl` match (`16/20` `Mllt1`).

2. **`PMC10902347`** (`10.1038/s41368-023-00270-z`, 2024, PMID `38418808`, last author) — **F==R copy-paste + cross-paper invalid `Gapdh`**
   - `Igf1` F == R == `TAGCCACTCCTTCTGTGACTCTAAC`: verbatim copy-paste of `Gapdh` R from the same table; zero `Igf1` match (best hit mouse `Il6` `21/25`).
   - `Gapdh` F/R: verbatim cross-paper reuse of the invalid `Gapdh` pair from `PMC10192316`.

3. **`PMC13187029`** (`10.1038/s41368-026-00443-6`, 2026, PMID `42156740`, last author) — **Wrong gene (`Runx2` -> `Ifitm5`)**
   - `Runx2` F/R (`CACCACGAGATCACATGCTCT` / `GGATGTTGTAGCACTTGGCTT`): both match *Mus musculus* **`Ifitm5`** (`NM_053088`, `21/21` & `21/21`, **168 bp amplicon**); `Runx2` R overlaps the adjacent `Ifitm5` R (`GCCAGGATGTTGTAGCACTTGG`) by 17 nt.

*(Note: Seed #4, `PMC7479592` / `10.1038/s41467-020-18267-1`, *Nat Commun* 2020, belongs to the separate Source Data Excel track and is **CLEAN** on the oligo/XML modality: `Osx` -> mouse `Sp7`, `Col1a` -> mouse `Col1a1`.)*

---

## 3. New Full-Career Discoveries (`+2 L1`, `+2 L2`)

### Hard-Core `L1` (Priority Investigation)
4. **`PMC6136473`** (`10.1155/2018/6310560`, 2018, *Stem Cells Int*, PMID `30228822`, **last author** Yufeng Zhang, unretracted)
   - **`IL-1α`** F/R (`CTCCAGCTGGAGGAAGTTAAC` / `CTGACTCAAAGCTGGTGGTG`): both match ***Mus musculus* `Il1rn`** (IL-1 receptor antagonist, `NM_001039701`, nt `392–412` Plus & `500–481` Minus = **109 bp valid amplicon**) — wrong gene (**biological antagonist** of `IL-1α`) and wrong species vs labeled `Homo sapiens`.
   - The same table labels every row `Homo sapiens` while mixing human (`RUNX2`, `OCN`, `CD206`, `ARG1`) and mouse (`IL-10`, `IL-1α`/`Il1rn`, `TNF-α`, `IFN-γ`, `OSX`, `GAPDH`) primers.

5. **`PMC4696268`** (`10.1186/s12903-015-0154-z`, 2015, *BMC Oral Health*, PMID `26715589`, **first author** Yufeng Zhang, unretracted)
   - **`RUNX2` F** (`GTGTTCCCTACTCAGCCGTC`): matches ***Mus musculus* `Col1a1`** (`NM_007742`, nt `4010–4029` Plus, `20/20`, 0 mm).
   - **`RUNX2` R** (`GAGGCCTCGGTCCACATTAG`): no valid `Runx2` match (best hit `Hivep3` `17/20`, 0 mm). *(Other 4 pairs: `OPN`, `OCN`, `ALP`, `GAPDH` are clean mouse matches.)*

### Conservative `L2` (Secondary / Mitigated Defects)
6. **`PMC11197745`** (`10.1016/j.fmre.2021.08.003`, 2022, *Fundam Res*, PMID `38933158`, **last author** Yufeng Zhang, unretracted)
   - `hALP` F/R (`CAACGAGGTCATCTCCGTGATG` / `TACCAGTTGCGGTTCACCGTGT`): match human placental/germ-cell **`ALPP`/`ALPG`** (`NM_001632` / `NM_031313`, 129 bp) rather than bone/tissue-nonspecific `ALPL`.

7. **`PMC5343867`** (`10.3390/ijms18020331`, 2017, *Int J Mol Sci*, PMID `28165420`, **middle author** Yufeng Zhang — **existing 2026 Erratum `10.3390/ijms27209019`, PMID `42902509`**)
   - `hCOL1a1` F/R (`CCCAGCCAAGAACTGGTATAGG` / `GGCTGCCAGCATTGATAGTTTC`): match human **`COL1A2`** (`NM_000089`, 77 bp) rather than `COL1A1`.

---

## 4. ICLAC v14, Closed-Form Math & Benign Exclusions

- **ICLAC v14 Table-1 body scan:** `459` entries / `363` alias patterns across `91` OA XMLs → **`20` raw automated hits, `20/20` acquitted as benign false positives** (`ACN` = acetonitrile, `KB`/`kb`/`kB` = kilobytes/kilobases/NF-kB, `AO` = acridine orange / atlanto-occipital joint, `183`/`222` = citation numbers, amino acid positions, or gene counts). **`0` true Table-1 `L2` hits.**
- **Closed-form `OR/HR/RR` math audit:** `91/91 (100.0%)` clean (`0` flags).
- **Non-elevated oligo notes (0% FP discipline):** `PMC4323373` (genomic PCR `p01`/`p03` + `Osx` siRNA w/ `TT` overhangs + universal `NC` siRNA — clean); `PMC6433863` (rat-heavy collaboration — held pending rat RefSeq check); `PMC6597708` (40-nt synthetic oligo — benign); `PMC5184785` / `PMC5839213` (middle-author collabs sharing `mOCN R` `GGACTGAGGCTCTGTGAGGT`, held for manual review).
- **Methodological limitation:** Supplementary `.xlsx`/`.docx` files hosted off-PMC returned HTTP 403/404 via PMC/EuropePMC `/bin/` endpoints (`0/48` downloaded); this audit therefore covers all `91` full-text legal OA PMC JATS XMLs and their embedded tables.
