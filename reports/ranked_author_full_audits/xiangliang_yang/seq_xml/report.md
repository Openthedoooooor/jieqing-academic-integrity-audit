# Modality 2 Audit Report: Xiangliang Yang (杨祥良) — Rank 77

- **Affiliation**: College of Life Science and Technology, Huazhong University of Science and Technology (HUST), Wuhan, China
- **Identifiers**: ORCID `0000-0003-0683-8763` | OpenAlex `A5029849389`
- **Scope**: Disambiguated OA PMC JATS XML corpus + ESM `.docx/.xlsx/.zip` oligo tables + local `blastn-short` vs. human/mouse RefSeq + ICLAC v14 Table-1 scan (`L2`) + closed-form clinical/ML math & `statcheck`.

---

## 1. Corpus & Denominators

| Metric | Count | Notes |
|---|---:|---|
| OpenAlex author `works_count` | 590 | Works listing stopped at page 1 (shared HTTP 429); covered via ORCID/EuropePMC/PubMed |
| ORCID works | 471 | Direct ORCID v3.0 API |
| EuropePMC (ORCID) | 315 | `AUTHORID:"0000-0003-0683-8763"` |
| EuropePMC (name + HUST) | 385 | Name + HUST / Nanomedicine affiliation |
| EuropePMC (name exact) | 433 | Filtered for homonyms |
| PubMed (HUST) | 398 | Affiliation-anchored |
| Raw merged candidates | 628 | Deduplicated by DOI > PMCID > PMID > title |
| **Verified career works** | **584** | 1996–2026 (`44` homonyms/unverified excluded) |
| Verified with PMCID | 113 | `112` non-erratum PMC papers requested |
| **JATS XML fetched & audited** | **104** | `103` NCBI efetch + `1` EuropePMC fallback (`8` unavailable) |
| Author roles (104 XMLs) | 104 | `28` corresponding_last, `26` co_corresponding, `11` last_non_corr, `39` middle, `0` first |
| ESM table/doc files downloaded | 15 | Across `12` papers (`9` `.xlsx`, `5` `.docx`, `1` `.zip` containing 10 `.xlsx` files); `171` total ESM refs, `41` targeted |

---

## 2. Oligo / Primer / siRNA / sgRNA BLAST Audit (`L1`)

- **Harvested**: `134` oligo entries from `20 / 104` JATS XML papers (`96` unique oligos blasted locally with `blastn-short -num_threads 4` against human `254,065` and mouse `142,361` RefSeq transcript entries).
- **ESM check**: All `15` downloaded ESM files (including all `10` inner `.xlsx` workbooks in `PMC12264139/41467_2025_61675_MOESM4_ESM.zip`) contained **`0`** nucleotide sequences ≥17 nt (all are Source Data tables / Western blot docs).
- **Raw BLAST flags adjudicated**: `38` `GENE_MISMATCH_CANDIDATE`, `7` `NEAR_OFFTARGET_OR_ISOFORM_REVIEW`, `23` `NO_TRANSCRIPT_HIT`, `30` `UNMAPPED_NO_GENE_LABEL`.
  - **Ruled out (0% FP)**:
    - Valid mouse `Gapdh` / `Ldha` primers whose initial top hit sorted alphabetically to pseudogenes (`GM16470`, `GM8825`, `GM47854`, `GM5452`) — relaxed `blastn-short` verified `100%` (0 mm, 100% cov) to canonical `Gapdh` and `Ldha`.
    - Label-regex extraction noise (`PBS`, `ATP6V1G2`, `POLYMERASE`, `PRISM`, `FAM71F2`, `IGG2B`, `AGA`, `GCA`) where actual labeled genes matched RefSeq at 0 mm (`Tnf`, `Car9`, `Slc16a3`, `Slc4a7`, `Slc9a1`, `Actb`, `Hif1a`, `Slc2a1`, `Ldha`, `RhoV`, `BCL2`, `Bcl2`, `Il1b`).
    - Non-mRNA / overhang oligos: universal bacterial 16S rRNA primers (`1492R`, `V3-V4`), non-targeting `siNC`, DNA molecular beacon aptamer, ChIP genomic promoter primer (`DDB2`), CRISPR sgRNAs with `CACC`/`AAAC` cloning overhangs, synthetic `CD45` DNA probe, and concatenated F+R primer strings (`PMC7102912`).

### Confirmed `L1` Finding (`1 / 20` oligo papers; `95.0%` clean)

- **`XY-SEQ-L1-001`** — **`PMC6276087`** (*Theranostics*, 2018; DOI `10.7150/thno.27631`; PMID `30555552`)
  - **Title**: *A biomimetic gold nanocages-based nanoplatform for efficient tumor ablation and reduced inflammation*
  - **Author role**: `co_corresponding (8/9)`
  - **Claimed**: *"sense 5'-CCTGAGACTCAAGCAGAAATTGG-3' and anti-sense 5'-AGAAGGAAGGTCGGCTTCAGT-3' for **IL-6**"* (mouse RAW264.7 RT-qPCR)
  - **Verified target (`blastn-short`)**: **`mouse:Il6ra`** (interleukin 6 receptor alpha, `ENSMUST00000029559`, **108 bp amplicon** at `1275..1382`):
    - Forward (`23 nt`): bases `1–20` align **100.0% (0 mm, 0 gap)** to `Il6ra` `+` strand (`1275–1294`).
    - Reverse (`21 nt`): bases `1–21` align **100.0% (0 mm, 0 gap)** to `Il6ra` `−` strand (`1382–1362`).
    - **Zero hits to mouse or human `IL6`** (`Il6` chr 5 vs `Il6ra` chr 3 — receptor/ligand swap).
  - **Control**: Companion primers for `Il1b` and `Gapdh` in the same Methods paragraph match their claimed mouse mRNAs at 0 mm.

---

## 3. ICLAC v14 Table-1 Misidentified Cell Line Scan (`L2`)

- **Register**: `608` entries loaded (`606` Table-1 patterns compiled from `no_authentic_stock`).
- **Raw alerts**: `36` (`2` false positives ruled out: `PMC11626940` `T1` MRI relaxivity; `PMC7738904` `SH2` domain; `17` duplicate hyphen/space variants collapsed).
- **Confirmed `L2`**: **`14 / 104` unique papers (`13.5%`; `90/104 = 86.5%` clean)** with **`17` unique `(PMCID, canonical_cell_line)` pairs**:
  - `L-02` / `HL-7702` (`ICLAC-00575`, contaminant **HeLa**): **9 papers**
  - `BEL-7402` (`ICLAC-00549`, contaminant **HeLa / HCT 8**): **5 papers**
  - `ECV-304` (`ICLAC-00117`, contaminant **T-24**): **3 papers**
- **By author role**: `4` corresponding_last, `1` co_corresponding, `5` last_non_corr, `4` middle.

| PMCID | Year | Journal | DOI | Role | Confirmed ICLAC v14 Table-1 Line(s) |
|---|---:|---|---|---|---|
| PMC9265408 | 2022 | *Cells* | `10.3390/cells11132116` | co_corresponding (10/11) | `BEL-7402` (`ICLAC-00549`), `L-02/HL-7702` (`ICLAC-00575`) |
| PMC9419506 | 2021 | *Nanoscale Advances* | `10.1039/d1na00155h` | corresponding_last (4/4) | `L-02` (`ICLAC-00575`) |
| PMC7610212 | 2020 | *Asian J. Pharm. Sci.* | `10.1016/j.ajps.2019.10.003` | middle (8/9) | `BEL-7402` (`ICLAC-00549`) |
| PMC7309465 | 2020 | *Cancer Biol. Med.* | `10.20892/j.issn.2095-3941.2019.0335` | last_non_corr (11/11) | `L-02/HL-7702` (`ICLAC-00575`) |
| PMC7001653 | 2020 | *Advanced Science* | `10.1002/advs.201901293` | corresponding_last (15/15) | `BEL-7402` (`ICLAC-00549`) |
| PMC6988105 | 2019 | *Oncogene* | `10.1038/s41388-019-0925-0` | middle (9/10) | `BEL-7402` (`ICLAC-00549`) |
| PMC6707218 | 2019 | *Nature Communications* | `10.1038/s41467-019-11718-4` | corresponding_last (11/11) | `BEL-7402` (`ICLAC-00549`) |
| PMC4848283 | 2016 | *Nanoscale Res. Lett.* | `10.1186/s11671-016-1421-x` | middle (7/8) | `ECV-304` (`ICLAC-00117`), `L-02/HL-7702` (`ICLAC-00575`) |
| PMC4577262 | 2015 | *Int. J. Nanomedicine* | `10.2147/ijn.s83582` | last_non_corr (9/9) | `ECV-304` (`ICLAC-00117`), `L-02/HL-7702` (`ICLAC-00575`) |
| PMC4376264 | 2015 | *Int. J. Nanomedicine* | `10.2147/ijn.s75174` | last_non_corr (6/6) | `ECV-304` (`ICLAC-00117`) |
| PMC4284012 | 2014 | *Int. J. Nanomedicine* | `10.2147/ijn.s73322` | last_non_corr (7/7) | `L-02` (`ICLAC-00575`) |
| PMC4228372 | 2014 | *Nanoscale Res. Lett.* | `10.1186/1556-276x-9-595` | middle (8/9) | `L-02/HL-7702` (`ICLAC-00575`) |
| PMC3877337 | 2013 | *PLoS ONE* | `10.1371/journal.pone.0085003` | last_non_corr (8/8) | `L-02/HL-7702` (`ICLAC-00575`) |
| PMC6268481 | 2012 | *Molecules* | `10.3390/molecules170911113` | corresponding_last (8/8) | `L-02/HL-7702` (`ICLAC-00575`) |

---

## 4. Closed-Form Clinical/ML Math & `statcheck`

- **Papers scanned**: `104 / 104` (SciPy enabled)
- **`statcheck` errors**: **`0`** (`0` gross decision errors)
- **Clinical/ML math issues**: **`0`** (`0` high severity)
- **Clean rate**: **`104/104 (100.0%)`**

---

## 5. Caveats & Notes

- All local outputs contain **zero server home-directory paths** and **no unredacted email addresses**.
- Temporary downloaded XML/ESM/scratch files on R1 were removed after adjudication.
- No local rat RefSeq database was available on R1; no unresolved rat-specific primer mismatch remained after manual adjudication against human/mouse RefSeq.
