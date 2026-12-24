# Modality 2 Audit Report — Rank 100: Feifan Guo (郭非凡)

- **ORCID**: `0000-0001-6628-7647` | **OpenAlex**: `A5084253854`
- **Seeds Verified**: `10.1038/s41467-026-71581-y` (`PMC13243562`, *Nat Commun* 2026) and `10.1038/s42003-022-03609-0` (`PMC9249868`, *Commun Biol* 2022)
- **Audit Date**: `2026-12-24`
- **Modalities**: Primer/siRNA/sgRNA BLAST (`blastn-short` vs human & mouse RefSeq transcripts) + ESM `.docx/.doc/.xlsx/.xls/.pdf` extraction + ICLAC v14 (608 entries) + `statcheck` / percentage-fraction / OR-HR-RR CI checks.

---

## 1. Executive Summary & Clean Denominators

- **Feifan Guo `corresponding_last` papers are 100.0% CLEAN across Modality 2**:
  - **BLAST (oligo-bearing `corresponding_last` papers)**: **`16/16` CLEAN** (0 wrong-gene swaps, 0 same-row `F==R` duplicates, 0 cross-species errors), including both seed papers (`PMC13243562`, `PMC9249868`).
- **Overall oligo-bearing papers**: **`19/20` (95.0%) CLEAN**.
  - **1 verified `L1` paper (3 independent wrong-gene primer pairs)** identified strictly in a **middle co-author** paper (`PMC5965899`, *PLoS Biology* 2018, Feifan Guo 13th/21, corresponding author Hao Ying).
- **ICLAC v14 (`L2`)**: **`33/33` (100.0%) CLEAN** (2 raw matches `C13` and `C16` in `PMC10570141` verified as benign scRNA-seq microglia cluster labels `C0–C16`).
- **`statcheck` / Clinical-ML Math**: **0 errors** across all 33 verified JATS XMLs (no `t(df)=` / `F(df1,df2)=` / `r(df)=` / `chi2(df)=` / `n/N (X%)` / `OR/HR/RR CI` violations; basic metabolism articles predominantly report graphical/summary *P* thresholds).

---

## 2. Corpus Disambiguation, Era & Authorship Role Split

- **Homonym Purge**: Purged **9** `Feng Guo` Penn State engineering / surface-acoustic-wave / microfluidics homonyms (`PMC3992948`, `PMC3998754`, `PMC3998760`, `PMC4188268`, `PMC4291613`, `PMC4961479`, `PMC5689460`, `PMC6191180`, `PMC6365144`) and unrelated `F. Guo` papers.
- **Verified JATS XML Corpus**: **`33`** papers (`8` additional `SINH_SIBS_CAS` PMCIDs lacked OA JATS XML; early `Penn_State_US` Douglas R. Cavener lab papers are pre-PMC-mandate/paywalled with `0` OA XMLs).
  - **By Era**: `Fudan_Univ` = **14**, `SINH_SIBS_CAS` = **19**, `Penn_State_US` = **0** (no OA XML).
  - **By Role**: `corresponding_last` = **22**, `co_corresponding` = **0**, `first` = **0**, `middle` = **11**.
  - **By Category**: `research_article` = **28**, `review` = **3**, `consensus` = **1**, `erratum_correction` = **1** (plus unlinked `PMC5697940`, *Diabetes* 2017 Erratum: Deletion of ATF4 in AgRP Neurons).
- **Oligo Extraction Yield**: **`424` oligo occurrences (`370` unique sequences)** across **`20/33` papers** — **`113` from JATS XML**, **`311` (73.3%) from legal OA ESM files** (`.docx/.doc/.xlsx/.xls/.pdf`, including Springer/Nature CDN).

| Era / Role | Total OA XML Papers | Oligo-Bearing Papers | BLAST CLEAN | L1 Hits |
|---|---:|---:|---:|---:|
| `Fudan_Univ` (all) | 14 | 9 | 9/9 | 0 |
| `SINH_SIBS_CAS` (all) | 19 | 11 | 10/11 | 1 (`middle`) |
| `corresponding_last` | 22 | 16 | **16/16** | **0** |
| `middle` | 11 | 4 | 3/4 | 1 |

---

## 3. Verified `L1` Finding (Fair Attribution: Middle Co-Author)

### `PMC5965899` — *PLoS Biology* 2018 (`10.1371/journal.pbio.2004225`, PMID `29750781`)
- **Title**: *Metabolic benefits of inhibition of p38α in white adipose tissue in obesity*
- **Era**: `SINH_SIBS_CAS` | **Feifan Guo Role**: **`middle` (13th of 21 authors)** | **Corresponding Author**: Hao Ying
- **Live Status (2026-12-24)**: Unretracted; **no erratum/correction** recorded on PubMed or Crossref.
- **Artifact**: `pbio.2004225.s008.docx` (S1 Table, `tbl0`) — **3 independent RT-qPCR primer pairs** match completely different mouse genes at **0 mismatches (100% coverage)** and produce valid short amplicons, with zero BLAST hits to their declared genes:

| Table Rows | Declared Label | Forward / Reverse Sequence (5'-3') | Verified Mouse Target (0 mm, Exact) | Representative Transcript & Amplicon |
|---|---|---|---|---|
| `r26–r27` | `TFAM F / R` | `GCTGACGACTTCGACGACG` / `TCGGTCAACAGGAGGTTGTCT` | **`Sirt1`** (NOT `Tfam`) | `ENSMUST00000020257` (`387–487`, **101 bp**, 3 shared tx) |
| `r76–r77` | `MHC I F / R` | `CTGCCTCTGCACCCCATAATG` / `TTGCTGAGATGACAGAACGCT` | **`Sox6`** (NOT `Myh7`) | `ENSMUST00000072804` (`290–400`, **111 bp**, 11 shared tx) |
| `r84–r85` | `TNNI1 F / R` | `CTGCAGGTTGTGCTAGATGGGATGG` / `GCCTGGGGTCTTTGGTAAGTAGGC` | **`Scd1`** (NOT `Tnni1`) | `ENSMUST00000041331` (`1953–2144`, **192 bp**, 1 shared tx) |

- **Benign Controls Ruled Out**:
  - `MHC IIa R` and `MHC IIX R` share `CCCGAAAACGGCCATCT` — verified as a legitimate **0-mm conserved reverse primer** across mouse `Myh1`, `Myh2`, and `Myh4` (NOT flagged).
  - `SCD1 F/R` also appears separately at `r28–r29` (`TTCTTGCGATACACTCTGGTGC` / `CGGGATTGAATGTTCTTGTCGT`), a distinct valid `Scd1` pair.
- **Forensic Language Note**: These are reproducible primer-table sequence-to-gene mismatches in a published supplementary `.docx` table (investigation tier: Priority Investigation / Reagent Table Error; **middle co-author** paper, not attributed to Feifan Guo's corresponding-author lab).

---

## 4. Hygiene Check

- No remote server filesystem paths included in deliverables.
- No raw email addresses included in deliverables.
- All BLAST, XML parsing, ESM extraction, and ICLAC scans executed strictly on R1.
