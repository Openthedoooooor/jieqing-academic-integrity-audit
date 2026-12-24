# Modality 2 Forensic Audit Report — Rank 124: Shujuan Liu (`刘淑娟`)

- **Author**: Shujuan Liu (`刘淑娟`), Prof. / Chief Physician, Department of Obstetrics and Gynecology, Xijing Hospital, Fourth Military Medical University (Air Force Medical University), Xi'an, Shaanxi, China
- **Identifiers**: ORCID `0000-0003-0211-627X` | OpenAlex `A5100740506`
- **Modality**: Modality 2 (Primer/siRNA/sgRNA BLAST + ESM `.docx/.xlsx` Harvester + PMC JATS XML ICLAC v14 & Clinical/ML Math)
- **Live Retraction/Correction Status**: **CLEAN** (`0` Crossref `update-to`/`updated-by` notices and `0` PubMed retraction/erratum records across all 21 accepted PMCIDs, including both seeds)

## 1. Homonym Firewall & Clean Denominators

`Shujuan Liu` is a common Chinese name (`500` broad PubMed hits; `457` EuropePMC `AUTH:"Shujuan Liu"`, `77` `AUTH:"Shu-Juan Liu"`). Anchoring strictly on ORCID `0000-0003-0211-627X`, author-level affiliation (`Xijing Hospital` / `Fourth Military Medical University` / `Air Force Medical University`), and OBG/gynecologic oncology co-author/topic network:

| Metric | Count |
|---|---:|
| Targeted candidate PMIDs EFetched (PubMed XML) | 124 |
| Rejected homonyms (total) | 84 |
| — NJUPT materials/chemistry homonyms | 34 |
| — Other institutions | 39 |
| — No author affiliation | 8 |
| — XJTU / CAS / non-Xijing Oxford WIMM | 3 |
| **Strict accepted papers** | **40** |
| Accepted with PMCID | 21 |
| PMC JATS XMLs downloaded & audited | 20 |
| Cached real ESM files verified for priority seeds | 5 |

*(Note: `PMC4650140` XML download timed out; all Springer/BMC CDN ESM URLs returned HTTP 503 during this run and EuropePMC `supplementaryFiles` timed out, so non-seed external ESM `.docx/.xlsx` files were inaccessible without anti-bot bypass. Both priority seeds' real ESMs were audited directly via R1 cached copies.)*

## 2. Live Re-Verification of Both Modality 2 Priority Seeds

### Seed 1 — `10.1038/s41419-019-2221-x` (`PMC6957524`, PMID `31932581`, 2020, *Cell Death & Disease*)
- **Verdict**: **CONFIRMED `L1`** (multi-primer + siRNA defects; human `SKOV3`/`A2780` study).
- **`chREBP` qPCR primer pair** (Table S2, `41419_2019_2221_MOESM7_ESM.docx`): F = R = `GAAGCCACCCTATAGCTCCC` (identical — physically incapable of PCR amplification); live `blastn-short` = **0 mm mouse `Mlxipl`** (`-:3009..2990`), no human `MLXIPL` hit (best human `ENSG00000289688`, `mm=3`).
- **`SREBP2` qPCR primer pair** (Table S2): F `GCGTTCTGGAGACCATGGA` / R `ACAAAGTTGCTCTGAAAACAAATCA`; live `blastn-short` = **0 mm / 0 mm mouse `Srebf2`** (`+:222..240`, `-:230..206`); fails human `SREBF2` (F `mm=4`, R `mm=6` to `BTN2A2`).
- **Additional corroborating `L1` defects verified live**:
  - **`siSREBP2` siRNA duplex** (Table S2): sense `GCGCUCUCAUUUUACCAAATT` matches human `SREBF2` (`mm=2`), while listed antisense `GGAUGAUGCCAAAGGUCAAATT` is **not** its reverse complement and matches human **`TTC39A`** (`mm=2`, plus strand, 21/22).
  - **`FASN` qPCR primer pair** (Table S2): R `GCCCTCCCGTACACTCACTC` is **0 mm mouse `Fasn`** (`-:7581..7562`), fails human `FASN` (best human `LTBP3`, `mm=7`); F `CTTGGGTGCCGATTACAACC` has no human `FASN` hit (`LINC01270`, `mm=6`).
- **Cross-species `L2` notes**: `SREBP1c` (`0 mm/0 mm` mouse `Srebf1`; `F=3 mm/R=1 mm` human `SREBF1`) and `ACC1` (`F=1 mm/R=3 mm` mouse `Acaca`).

### Seed 2 — `10.1038/s41419-024-07311-3` (`PMC11668853`, PMID `39719444`, 2024, *Cell Death & Disease*)
- **Verdict**: **CONFIRMED `L1`** (after clearing 2 prior Wave 6 parser bugs, a genuine verbatim `L1` wrong-gene siRNA is confirmed!).
- **`siTRIB3-2` (Table S2, `41419_2024_7311_MOESM1_ESM.pdf.bioc.json`)**: `CAGAAGAATGGTACAAATCCAAG` — live `blastn-short` = **23/23 exact match (0 mm) to human `VIM` (Vimentin)**, zero match to human `TRIB3` or mouse `Trib3`. Also written in DNA (`T`) instead of RNA (`U`) unlike `siCtrl` and `siTRIB3-1`. *(Prior Wave 6 parser bug had mislabeled this row as `siCtrl` / `SEQ000180`; verbatim Table S2 confirms it is `siTRIB3-2`.)*
- **`M-TRIB3` reverse primer (Table S3, `L2` corroborating)**: `GTGTTGTGGGTATCTGAAGG` has no match to mouse `Trib3` (best mouse `Lpl` `mm=5`; best human `ENSG00000286872` `mm=1`), while F `CTTTTGGAACGAGAGCAAGG` is `0 mm` mouse `Trib3` (`+:393..412`). The `M-TRIB3` row is duplicated verbatim in Table S3.
- **Cleared prior Wave 6 parser false positives (`0%` FP)**:
  - `SEQ000179` (`CGAGTGAGAGATGAGCCTG`) is verbatim `siTRIB3-1` (`0 mm` mouse `Trib3`, `+:276..294`), NOT `siCtrl`.
  - `SEQ000201` (`CAAGAACAGCAACGAGTACCG`, labeled `GAA`) is verbatim `M-CEBP` forward primer (`0 mm` mouse `Cebpa` and human `CEBPA`).

## 3. Additional XML-Extracted Oligos (`9` oligos across 3 papers)

All 9 oligos extracted from the remaining 18 PMC JATS XMLs (`PMC10775184`: `TFAM` F/R, `TOMM20` F/R; `PMC13383691`: `SLC25A46` shRNA #1/#2; `PMC7821038`: `CPT2` siRNA #1/#2 + standard scramble control) are **0 mm exact matches to their claimed human targets** (or expected non-targeting scramble). **0 net-new L1 findings.**

## 4. ICLAC v14 & `statcheck`

- **ICLAC v14** (`608` entries, hyphen-normalized, excluding `<ref-list>`, `20` XMLs): **4 raw hits, all 4 lexical false positives (`0` L2/L1)** — `ND-1` (`ICLAC-00244`) matched mitochondrial gene `MT-ND1`/`ND1` (`PMC11743791`, `PMC13383691`), and `SH-2`/`SH-3` (`ICLAC-00086`/`00087`) matched protein domains `SH2`/`SH3` (`PMC3925644`).
- **`statcheck`**: `0` parseable standard APA test statistics (`t/F/r/chi2(df)=val, p=...`) across the 20 XMLs; `0` inconsistencies.
