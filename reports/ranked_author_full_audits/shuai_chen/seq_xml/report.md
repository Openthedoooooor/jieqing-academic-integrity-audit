# Modality 2 Audit Report: Shuai Chen (陈帅) — Rank 84

- **ORCID:** `0000-0002-8511-911X`
- **OpenAlex ID:** `A5100396687`
- **Anchor Affiliation:** Model Animal Research Center, Nanjing University / Nanjing Drum Tower Hospital (earlier MRC Protein Phosphorylation Unit, University of Dundee)
- **Domain Guardrail:** Insulin signaling, skeletal muscle, GLUT4, TBC1D1/TBC1D4/AS160, AMPK. Unrelated `Shuai Chen` homonyms strictly purged.
- **Overall Verdict:** **CLEAN** — **0 `L1`** confirmed errors, **0 `L2`** ICLAC v14 misidentified cell line hits, **1 `L3`** minor clerical primer-table typo (`mt-Nd1` Forward primer in `PMC8031738`).

## 1. Corpus Disambiguation & Clean Denominators

| Metric | Count |
|---|---:|
| Raw merged candidates (ORCID + EuropePMC + PubMed) | 90 |
| Initial affiliation-verified works | 71 |
| Initial excluded homonyms/unverified | 19 |
| Initial verified works with PMCID | 45 |
| Dundee-era XMLs recovered (missing aff metadata in EPMC) | 3 (`PMC2739697`, `PMC2773716`, `PMC3361978`) |
| Homonym XMLs purged (Nanjing Univ. of Chinese Medicine Orthopaedics) | 6 (`PMC10233893`, `PMC10461557`, `PMC10469765`, `PMC10801329`, `PMC10879154`, `PMC13264203`) |
| Unavailable PMCIDs (`PMC11649929`, `PMC9314365`, plus homonym `PMC12592035`) | 3 |
| **Verified true Shuai Chen XMLs audited** | **39** (31 full-text, 8 abstract-only) |
| Year range of audited XMLs | 2007-2026 |
| Errata / Author Corrections | 1 (`PMC9550809`) |
| Author roles in audited XMLs | `corresponding_last`: 13, `co_corresponding`: 7, `middle`: 19 |

## 2. Oligo Extraction & Local BLASTN Summary (`blastn-short`, `-num_threads 4`)

- **Databases:** Human & Mouse GRCm39 Ensembl 106 transcripts (note: no local rat RefSeq DB on R1).
- **ESM `.docx/.xlsx` files scanned:** **8** (`PMC7198626`, `PMC9270398`, `PMC13748538`, and `PMC8031738` `s010`–`s014`). Note: Springer/Elsevier/JBC supplementary refs unavailable via sanctioned EuropePMC/PMC endpoints (`403`/`404` HTML redirect) were not bypassed.
- **Papers with extracted oligos:** **14**
- **Paper-unique oligos extracted:** **152** (**140** globally unique oligos BLASTed)
- **Same-row `F == R` hits:** **0**
- **Raw mammalian review candidates (`2–3 mm` / `NO_HIT`):** **21** — ALL 21 adjudicated:
  - **3** explicitly rat-targeting siRNA/shRNA (`PMC11542008`: `siAS160`, `siNEK6`; `PMC12528421`: `shAs160-2r`) — no local rat RefSeq DB.
  - **4** rat-study RT-qPCR primers (`PMC4808856`: *"in Rats with Diet-Induced Obesity"*, 40 rat vs 1 mouse mentions) — no local rat RefSeq DB.
  - **8** *Fnip1* knockout mouse **CRISPR sgRNA cloning oligos** with `5'-TAGG`/`5'-AAAC` 4-nt Golden Gate overhangs (`PMC8031738` `s012.docx`, *S3 Table*).
  - **5** mouse siRNAs with standard `3'-TT` overhangs (`PMC9270398`: `siEdc4`, `siLsm1`, `siAgo1`, `siAgo2`, `siDcp1`) — all **5/5 verified exact 19/19 on-target matches** to Mouse RefSeq after stripping the `TT` overhang.
  - **1** minor clerical primer-table typo (`L3`): see Section 3 below.
- **Raw wrong-target alerts:** **3** — ALL 3 false positives (`PMC4808856` `βactin` F exact `Actb` hit; `PMC4808856` `36B4` R rat `Rplp0` hitting mouse pseudogenes; `PMC8031738` `Ldha` R verified exact 20/20 match to `ENSMUST00000005051` `Ldha`).

## 3. Verified `L3` Minor Clerical Finding

- **`PMC8031738` (2021, *PLoS Genetics*) — `mt-Nd1` Forward Primer (`S4 Table`, `pgen.1009488.s013.docx`)**
  - **Published Forward (17 nt):** `CCCATTCGCGTTATCTT`
  - **Mouse RefSeq (`ENSMUST00000082392`, nt 654–674):** `CCCATTCGCGTTATTCTTTAT`
  - **Detail:** Single-nucleotide `T` deletion at position 15 (nt 1–14 match 100%, remaining `CTT` aligns to nt 669–671 skipping the `T` at nt 668). The paired Reverse primer `AAGTTGATCGTAACGGAAGC` is an exact **20/20 (100%)** match to `ENSMUST00000082392` (nt 855–836).
  - **Adjudication:** **`L3` (minor clerical typo in supplementary primer table; not fabrication)**.

## 4. ICLAC v14 Cell Line Scan & Clinical/ML Math / `statcheck`

- **ICLAC v14 SQLite (`569` Table-1 `no_authentic_stock`, `52` Table-2 `authentic_stock_known`):**
  - **39** verified XMLs scanned (**31** full-text bodies).
  - **Table-1 raw hits:** 1 — `PMC9256590` matched `McCoy` (`ICLAC-00079`, `CVCL_3742`) inside `"McCoy’s 5A medium"` (**culture medium false positive**).
  - **Verified `L2` Table-1 hits:** **0** | **Table-2 hits:** **0**.
- **Closed-form Math & `statcheck`:**
  - **39** verified XMLs scanned → **0 math/statcheck alerts**, **0 confirmed errors**.
