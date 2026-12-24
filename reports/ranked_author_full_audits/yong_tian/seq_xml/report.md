# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Yong Tian (田勇)

- **ORCID:** `0000-0002-8790-1148` | **OpenAlex:** `A5006758650`
- **Institution:** Institute of Biophysics, Chinese Academy of Sciences (IBP CAS)
- **Homonym Hygiene:** Strict disambiguation applied — **127** homonymous records purged out of `179` OpenAlex + `53` Europe PMC raw records (OpenAlex `A5006758650` was heavily conflated with Zhejiang Academy of Agricultural Sciences, Jilin University, Shihezi University, St. Jude, and other unrelated institutions).
- **Corpus Coverage:** **54** confirmed high-confidence IBP CAS papers (`37` with PMCID; **37/37** legal OA PMC JATS XML full texts downloaded and scanned; `6` direct Springer/Nature MOESM `.docx`/`.xlsx` supplementary files downloaded and inspected).
- **Oligo & BLAST Scope:** `12` papers with extracted oligos in JATS XML (`138` occurrences; `137` unique sequences BLASTed on local fast Human+Mouse RefSeq RNA DB; `20` unique `(paper, gene, F, R)` primer pairs audited; `1` ChIP pair skipped; `0` `F==R` identical).

## Executive Findings

**`0` Confirmed `L1_SEQ_BLAST` Papers | `0` Confirmed ICLAC v14 `DEMOTE_TO_L2` Papers | `0` Confirmed Closed-Form Table Math Errors | `0` Retractions/Corrections.**

1. **Seed DOI Re-verification (`3/4` OA JATS XML scanned; `1` subscription-only):**
   - `10.1038/s41467-018-03008-2` (`PMC5871780`, 2018, middle) — **SEQ/ICLAC/MATH CLEAN** (JATS XML + `MOESM1.docx` scanned; `0` oligo rows; `0` notices).
   - `10.1038/s41467-021-26718-6` (`PMC8563902`, 2021, middle) — **SEQ/ICLAC/MATH CLEAN** (sole extracted oligo is Illumina TruSeq adapter `AGATCGGAAGAGCGTCGTG`; `0` notices).
   - `10.1038/s41467-022-32322-z` (`PMC9372085`, 2022, middle) — **SEQ/ICLAC/MATH CLEAN** (JATS XML scanned; `0` mismatches; `0` notices).
   - `10.1038/s41556-018-0194-0` (*Nature Cell Biology*, 2018, middle) — **Not in PMC OA XML** (no retraction/correction on Europe PMC; 2 editorial comment entries only).

2. **ICLAC v14 Table-1 Body Scan (`529` guarded patterns): `0` `DEMOTE_TO_L2` papers** (`1` false positive acquitted):
   - `PMC8934645` (`10.1093/nar/gkac099`, 2022): matched `McCoy` (`ICLAC-00079`) inside *"U2OS cells were cultured in McCoy’s 5A (modified) medium (Gibco)"* — culture medium, not the McCoy cell line (**ACQUITTED**).

3. **Targeted NCBI QBLAST & 0% False-Positive Benign Exclusions:**
   - **`PMC5550436` (`10.1038/s41467-017-00235-x`, 2017) `Sall3` F/R:** Local Human+Mouse RefSeq RNA flagged `F=CCTGATTCTTCCTGGTGGAGT` as a 1-mismatch hit to `mouse:CRMP1` (`NM_007765.4`). Targeted online NCBI QBLAST (`refseq_rna`, RID `JT3F1YTS014`) returned **100.0% identity (21/21 nt, 0 mm)** to *Mus pahari* `Sall3` mRNA (`XM_021214807.2` / `XM_021214806.2`), confirming legitimate `Sall3` targeting (**ACQUITTED**).
   - **`PMC4235637` (`10.1084/jem.20141123`, 2014):** All `10` raw flags were benign leading `m` mouse prefixes (`MTTLL1/4/5/6/9/11/13` -> `mouse:TTLL*`), canonical aliases (`MCCP1` -> `AGTPBP1`, `MCCP6` -> `AGBL4`), or conserved universal beta-actin (`MB-ACTIN` -> `human:ACTB`, 0/0 mm) (**ACQUITTED**).
   - **`PMC12372891` (`10.1126/sciadv.adt9645`, 2025):** Regex label `DETECTION` came from *"deleted locus detection"* (genomic KO genotyping primers, **ACQUITTED**).
   - **`PMC5345126` (`10.1016/j.mrfmmm.2016.05.004`, 2016):** Regex label `FOLLOWS` came from *"The Slc26a5 PCR primers were as follows:"*; both primers match `mouse:SLC26A5` (`NM_001289787.1`, 0/0 mm, **ACQUITTED**).
   - **`PMC11344788` (`10.1038/s41467-024-51614-0`, 2024):** C/G-depleted bisulfite-converted methylation PCR primers (**ACQUITTED**).
   - **`PMC10011383` (`10.1038/s41421-022-00514-y`, 2023):** Missing parser label; both oligos hit `mouse:EP300` (`NM_177821.7`, 100%, 0 mm, **ACQUITTED**).

4. **Supplementary MOESM `.docx`/`.xlsx` Inspection:** `6` legal direct Springer/Nature files inspected (`PMC5871780_MOESM1.docx`, `PMC8515748_MOESM1.docx`, `PMC10011383_MOESM2.xlsx` had `0` oligo rows; `PMC12660989_MOESM3/4/5.xlsx` contain engineered IscB/Cas9 spacer designs and GUIDE-seq off-target profiling tables, with no RT-qPCR primer mismatches).

5. **Closed-Form Table Math Audit:** `15` tables scanned (`0` OR/HR/RR CI or `n (%)` anomalies).

6. **Live Publication Notices:** `0` retractions across all `54` confirmed papers (OpenAlex) and `0` retractions/corrections across all `9` seed/candidate DOIs (Europe PMC). Crossref returned HTTP 429 during the run, so live notice verification used Europe PMC + OpenAlex.
