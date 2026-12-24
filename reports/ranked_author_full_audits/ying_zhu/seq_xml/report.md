# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Ying Zhu (朱颖)

- **Target Author**: Ying Zhu (朱颖), Department of Epidemiology and Biostatistics, School of Public Health, Wuhan University (formerly HUST Tongji Medical College)
- **ORCID**: `0000-0002-3813-7577`
- **Audit Scope**: Full-career strict disambiguation (2014–2026) → legal OA PMC JATS XML + publisher MOESM supplementary oligo tables → local fast RefSeq RNA (`hm_refseq_rna`) + `hg38` `chr12` verification → ICLAC v14 Table-1 body scan → rounding-interval-exact closed-form `OR/HR/RR` vs 95% CI table math audit → live PubMed notice check (FP-9).

## 1. Executive Summary

| Modality | Denominator / Checked | Verified `L1` | Verified `L2` | Status |
|---|---:|---:|---:|---|
| **Disambiguated Career Bibliography** | 363 PubMed candidates → **107 accepted** (256 homonyms purged) | — | — | Strict 0%-FP disambiguation |
| **Legal OA PMC JATS XMLs** | 45 verified PMCIDs (**42 full-body XMLs audited**, 3 non-OA/no-body) | — | — | 8 recursive-XPath PMCID errors corrected to `NONE` |
| **Oligo / Primer / siRNA / sgRNA BLAST** | **118 unique sequences** (7 inline XML + 139 raw ESM mentions from **60/77** legal Springer/Nature/BMC MOESM files) | **0** | **0** | **100% CLEAN / FP-7 acquitted** |
| **ICLAC v14 Table-1 Body Scan** | 42 full-body XMLs × 553 guarded patterns (560 Table-1 records) | — | **0** | **42/42 CLEAN** |
| **Closed-Form `OR/HR/RR` vs 95% CI Math** | 40 XML table-bearing papers, **758 cells checked**, 55 raw alerts (52 FP acquitted) | **0** | **3** | **3 verified table errors (`L2`)** |
| **Live PubMed Notices (FP-9)** | 107 accepted papers | — | — | **1 retracted** (middle author), **2 Author Corrections** (middle author) |

## 2. Strict Disambiguation & Homonym Purge

OpenAlex author profile `A5084126232` merges multiple unrelated homonyms across China and the US. We therefore discarded unverified OpenAlex aggregation and enforced strict PubMed/ORCID/EuropePMC disambiguation requiring **exact `ORCID 0000-0002-3813-7577`**, **exact email (`zhuying@whu.edu.cn`)**, or **`ForeName == "Ying"` + WHU/HUST School of Public Health / Department of Epidemiology and Biostatistics** (plus 1 collaborator-verified no-affiliation cancer-genetics paper, `PMID 26905585`).

- **Accepted**: **107 papers** (2014–2026) — Author roles: `first = 3`, `co_first = 2`, `last = 3`, `middle = 99`.
- **Purged homonyms**: **256 papers**, including:
  - Distinct WHU **State Key Laboratory of Virology / College of Life Sciences** virology investigator
  - HUST **Tongji Hospital** (Ophthalmology / Medical Ultrasound)
  - HUST **Union Hospital** (Obstetrics & Gynecology / Endocrinology)
  - **Zhongnan Hospital**, **Renmin Hospital** Critical Care Medicine, and unrelated institutions/departments

## 3. Oligo BLAST & Benign Exclusion (`0` L1 / `0` L2)

Using local `blastn -task blastn-short` against the Human+Mouse RefSeq RNA DB (`hm_refseq_rna`, with `max_target_seqs=500` tie-resolution on dense paralog sets) and targeted `hg38` `chr12` verification (no bulk `nt` runs):

- **7/7 inline XML body oligos (`PMC7011162`, `PMC7545368`, `PMC9433068`)**: 100% exact human RefSeq RNA matches (`MIR181A2`, `ABTB2` F/R, `RFWD3` F/R, `GAPDH` F/R).
- **Key MOESM verifications**:
  - `PMC9983269` `POLA2-F` (`GGCTCCCACCTTGTCTTTGT`): **13 exact human `POLA2` hits** at `max_target_seqs=500` (initial `max_target_seqs=30` had filled with mouse/predicted transcripts).
  - `PMC9983269` `GAPDH-F` (`CCTCCCGCTTCGCTCTCT`): exact `+` strand hit on `hg38` **`chr12:6,534,506`** (11 bp upstream of canonical `GAPDH` TSS `chr12:6,534,517`) — legitimate core-promoter/5'-UTR primer (`FP-7` acquitted).
  - `PMC10520073` `GAPDH-R` (`ACAGTCCATGCCATCACTGCC`): **5 exact human `GAPDH` hits**.
  - `PMC13087138` `siBHLHE40` / `siSLC6A20` / `SLC6A20` qPCR (14 unique oligos): 14/14 exact human RefSeq RNA hits; `siControl` duplex (2 oligos) acquitted as universal scrambled negative control.
- **Benign `FP-7` exclusions**: 33 GWAS SNP/indel allele strings (e.g., `PMC10689443`, `PMC11470718`, `PMC12344015`, `PMC12804750`, `PMC13087138`), 38 genomic enhancer ChIP/CRISPRi sgRNA/dsDNA/EMSA probes (`PMC10520073`, `PMC9983269`, `PMC13087138`), and 2 universal `siControl` oligos.

## 4. Verified `L2` Closed-Form `OR/HR/RR` vs 95% CI Table Errors (3 Papers)

All 55 automated alerts across 758 checked cells were manually audited against verbatim XML table headers, rows, and rounding intervals. Two groups were acquitted as false positives: `PMC5893781` (3 linear-scale β/mean-difference cells where `(lo+hi)/2` equals the estimate exactly) and `PMC9983269` (49 negative β/CI cells with Unicode minus sign `−`).

**3 unretracted `L2` table-reporting errors remained confirmed:**

1. **`YZ-MATH-L2-01` — `PMID 26079375` / `PMC4469418` (*PLoS One* 2015, `10.1371/journal.pone.0128201`, Ying Zhu = `last` author)**
   - Table `pone.0128201.t002`, `R8C7` (`Recessive model`, `Adjusted OR (95%CI)`): **`1.174 (1.259, 2.335), P=0.001`**
   - **Defect**: `OR = 1.174` is strictly below its own lower 95% CI bound `1.259`. Since `sqrt(1.259 × 2.335) = 1.7146`, this is consistent with a digit-transposition typo (`1.714 → 1.174`). Crude OR on the same row is `1.721 (1.269, 2.335), P<0.001`.
2. **`YZ-MATH-L2-02` — `PMID 25220285` / `PMC4163669` (*Sci Rep* 2014, `10.1038/srep06371`, Ying Zhu = `middle` author)**
   - Table `t2`, `R7C7` (`Recessive`, `OR (95% CI)` adjusted): **`1.04 (0.59–1.46), P=0.839`**
   - **Defect**: Fails rounding-exact log-scale symmetry (`sqrt(0.59 × 1.46) = 0.9281`, ratio `1.12`). The preceding row (`A/G`, `R5C7`) reports **`1.04 (0.73–1.46), P=0.839`** (`sqrt(0.73 × 1.46) = 1.0324`), indicating a likely lower-bound typo (`0.73 → 0.59`).
3. **`YZ-MATH-L2-03` — `PMID 38872215` / `PMC11170922` (*Genome Med* 2024, `10.1186/s13073-024-01355-y`, Ying Zhu = `middle` author)**
   - Table `Tab2`, `R27C2` (`Advanced neoplasm vs NAA and normal`, `OR (95% CI), P`): **`1.78 (0.99–1.55), P = 3.88 × 10⁻¹³`**
   - **Defect**: Double mathematical impossibility — `OR = 1.78` lies strictly above its own upper 95% CI bound `1.55`, AND the 95% CI `(0.99–1.55)` crosses the null `1.0` despite `P = 3.88 × 10⁻¹³`. Consistent with a transcription or copy-paste error.

## 5. Live PubMed Notices (`FP-9`)

- **Retracted (1 paper, `middle` author)**: `PMID 40854986` (`10.1038/s43018-025-01031-z`, *Nat Cancer* 2025, *"Characterization of cis-regulatory elements and functional variants in colorectal cancer using epigenomics and CRISPRi screenings."*) — `RetractionIn`: `PMID 43155190` (*Nat Cancer*, 2026 Dec 8, `10.1038/s43018-026-01317-w`).
- **Author Corrections / Errata (2 papers, `middle` author)**:
  - `PMID 30206226` / `PMC6134090` (*Nat Commun* 2018, `10.1038/s41467-018-06136-x`) — `ErratumIn`: `PMID 40216770` (`10.1038/s41467-025-58613-9`).
  - `PMID 39223350` (*Nat Immunol* 2024, `10.1038/s41590-024-01945-3`) — `ErratumIn`: `PMID 42409950` (`10.1038/s41590-026-02602-7`).
