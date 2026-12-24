# Rank 135 — Yan Jin (USTC) — Modality 2 Audit Report

**Author**: Yan Jin (University of Science and Technology of China / USTC)  
**ORCID**: `0000-0002-9250-2766` | **OpenAlex**: `A5101888973`  
**Modality**: Primer/siRNA/sgRNA BLAST (`blastn-short`, 4 threads on R1) + AWS S3 ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 (608 entries) & Clinical/ML Math (`statcheck`)

## 1. Clean Corpus Denominators & Homonym Firewall
- **Merged candidates (tightly anchored EuropePMC + PubMed EFetch XML)**: `53` (OpenAlex author profile reports `54` works; works pagination returned HTTP 429 from shared IP).
- **Homonym Firewall**: **`48` retained**, **`5` rejected** (`REJECT_unverified_non_USTC_homonym` — J Org Chem, Wuhan Univ Integrated Circuits, Shandong Provincial Hospital, Yunnan Liver Cancer, Anhui Univ Chinese Medicine). Zero FMMU Stomatology contamination.
- **Live Crossref/PubMed Notice Status (48 retained)**: **`46` CLEAN**, **`2` ERRATUM/CORRECTION** (`10.1126/science.ady6455` 2026 *Science* Erratum; `10.1038/s41593-019-0468-2` 2019 *Nat Neurosci* Correction), **`0` Retractions**, **`0` Expressions of Concern**.
- **OA PMC Coverage**: `25` PMCIDs -> **`20` JATS XMLs scanned** + **`7` AWS S3 ESM `.xlsx` files scanned** (`PMC10781988`, `PMC11876615`, `PMC13123803`).
- **Oligos Extracted & BLASTed**: `96` unique `(PMCID, seq)` oligos -> **`88` unique sequences** BLASTed against both local `human_transcripts` and `mouse_transcripts`.
- **ICLAC v14 Screened**: `608` entries (`560` Table-1 `no_authentic_stock`, `48` Table-2 `authentic_stock_known`), hyphen-normalized, excluding `<ref-list>/<back>`.
- **Statcheck / ML Math**: `21` tests parsed -> **`0` inconsistent, `0` gross, `0` impossible ML/clinical bounds**.

## 2. Live Re-Verification of BLAST Seed (`10.3389/fncel.2022.898346` / `PMC9337222`)
- **Verdict**: **CONFIRMED L1 (`PRIORITY_INVESTIGATION`, Notice: `CLEAN`)**
- **Paper**: *Microglial Engulfment of Spines in the Ventral Zona Incerta Regulates Anxiety-Like Behaviors in a Mouse Model of Acute Pain* (*Frontiers in Cellular Neuroscience*, 2022; PMID `35910255`).
- **Claimed target**: Mouse `IL6` (`Il6`)
  - Forward primer: `5′-GCCAACATTTTATTTCCGGGA-3′` (21 nt) → **21/21 nt (0 mm)** match to **mouse *Agtr2* (`ENSMUST00000089188`, 775–795, `+`)**.
  - Reverse primer: `5′-CCACTGAGCATATTTCTCGGG-3′` (21 nt) → **21/21 nt (0 mm)** match to **mouse *Agtr2* (`ENSMUST00000089188`, 868–848, `−`)**.
  - Predicted amplicon: **94 bp on mouse *Agtr2*** (angiotensin II receptor, type 2). Zero match to mouse *Il6* (≤3 mm).
- **Same-sentence controls**: `TNFα` (`Tnf`, 148 bp, 0/0 mm) and `IL-1β` (`Il1b`, 75 bp, 0/0 mm) are both valid.

## 3. Excel Seed (`10.1038/s41467-024-44704-6` / `PMC10781988`) & Other Papers
- **`PMC10781988` (*Nature Communications*, 2024; Notice: `CLEAN`)**: All 17 qPCR primer pairs from AWS S3 ESM `.xlsx` (`MOESM4`–`MOESM6`) match intended mouse targets at **0/0 mm** — **including `Il-6` (`TAGTCCTTCCTACCCCAATTTCC`, 76 bp, 0/0 mm)**. Three unpaired `Gad2` oligos are genotyping primers (segregated, 0% FP). *(Paper remains an Excel L1 seed from Modality 1.)*
- **`PMC11876615` (*EMBO J*, 2025)**: All siRNAs (`CDKN1B`, `TRIM21`, `SLC38A2`, `SPAAR`/`LINC00961`) and qPCR primers match intended human targets at 0/0 mm. Cloning/mutagenesis oligos cleanly segregated.
- **`PMC9734469` (*J Neuroimmune Pharmacol*, 2022)**: `IL-1β`, `TNF-α`, `NOX2` (`Cybb`) valid (0/0 mm); `BDNF` reverse matches `Bdnf` (0/0 mm).
- **`PMC8219131` (*PLoS Biology*, 2021)**: `Cbln1` and `lncRNA-PM` (`Gm2694`) Stellaris FISH probes valid (0/0 mm). **1 raw ICLAC hit (`HEK`, `ICLAC-00063`) rejected as `0%` FP** — full text explicitly states `"The HEK 293T (ATCC, USA)"`.

## 4. Final Modality 2 Counts
- **Re-verified L1 BLAST Seed**: **1** (`10.3389/fncel.2022.898346`)
- **Net-new L1 Sequence Findings**: **0**
- **Net-new L2 ICLAC Findings**: **0** (`1` raw substring FP rejected)
- **Statcheck / ML Math Errors**: **0**
- **False-Positive Rate**: **0%**
