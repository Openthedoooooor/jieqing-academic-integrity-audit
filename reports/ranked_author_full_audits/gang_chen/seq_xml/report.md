# Modality 2 Forensic Audit Report — Rank 90: Gang Chen (陈刚)

- **Institution Anchor**: School & Hospital of Stomatology, Wuhan University
- **ORCID**: `0000-0003-3332-3511` | **OpenAlex**: `A5100389324`
- **Modality**: Primer/siRNA/sgRNA BLAST (`blastn-short`, Human & Mouse RefSeq, `-num_threads 4`) + ESM (`.xlsx/.docx`) + PMC JATS XML ICLAC v14 (exact + hyphen-normalized) & Clinical/ML Math (`statcheck`, fraction-percentage, ratio/95% CI)
- **Overall Result**: **`0` Hard-Core L1** | **`1` ICLAC v14 Table-1 L2 Paper (`2` cell-line entries, harmonized as reagent authentication notice, NOT fabrication)**

## 1. Strict Homonym Purge & Clean Denominators

| Metric | Count |
| --- | ---: |
| Unique EuropePMC/PubMed candidates screened | 181 |
| Purged homonyms / unanchored records | 61 |
| — No matching `Gang Chen` author | 38 |
| — Other-institution homonym (MIT, Guangxi Medical Univ, etc.) | 13 |
| — Unanchored affiliation | 8 |
| — Unanchored / homonym guardrail | 2 |
| **Verified Gang Chen (WHU Stomatology) works** | **120** |
| — MIT / Guangxi / Soochow / Jiaxing homonyms leaked | **0** |
| Verified works with PMCID | 47 |
| JATS XMLs successfully audited | 45 |
| Unavailable / embargoed PMCIDs | 2 |
| Errata / corrections in XML | 0 |
| ESM files discovered / scanned | 15 / 4 (`3 .xlsx`, `1 .docx`) |
| Papers with oligo sequences extracted | 10 |
| Paper-unique oligos (global unique blasted) | 104 (100) |
| Author roles (XML) | Last/Corresp: 18; Co-Corresp: 11; Middle: 12; First: 2; Unknown: 2 |

### Separation: Shared with R76 Jinfang Zhang (`张金方`) vs Independent

| Cohort Partition | Verified Works | With PMCID | JATS XML Audited | Hard-Core L1 | ICLAC L2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Shared with R76 Jinfang Zhang | 3 | 2 | 2 | 0 | 0 |
| Independent of R76 Jinfang Zhang | 117 | 45 | 43 | 0 | 1 (`PMC3522696`, 2 entries) |
| **Total** | **120** | **47** | **45** | **0** | **1** |

Shared papers with R76 Jinfang Zhang:
- `PMC12084640` (`10.1038/s41467-025-59621-5`, 2025, *Nature Communications*) — audited, **clean**
- `PMC8971425` (`10.1038/s41467-022-29401-6`, 2022, *Nature Communications*) — audited, **clean**
- `10.1038/s41590-024-02047-w` (2025, *Nature Immunology*) — non-PMC XML, outside XML denominator

## 2. BLAST Verification & False-Positive Adjudication

- **RefSeq Databases**: Human (`254,065` transcripts) & Mouse (`142,361` transcripts); rat RefSeq not pre-built on R1.
- **Automated BLAST Classification (104 paper-unique oligos)**:
  - `EXACT_HM_MATCH`: 81
  - `NEAR_1MM_HM_MATCH`: 6
  - `MISMATCH_ONLY_2_3MM`: 8
  - `NO_HIT_HM_REFSEQ`: 5
  - `CRISPR_GUIDE_GENOMIC_NO_REFSEQ_HIT`: 3
  - `CLONING_OR_VECTOR_NO_HM_HIT`: 1
  - Same-row `F == R` duplication hits: **0**
- **Manual Adjudication of All 12 Raw Review Candidates + 6 Exact-Match Label-Gene Candidates**:
  - **`PMC11729547` (2025, 6 miRNA primers)**: Standard poly(A)-tailed forward primers (`has-miR-1303`, `1909-3p`, `320e`, `3189-3p`, `5003-5p`, `6835-5p`); **6/6 match intended human `MIR` genes at 100.0%** after trimming 3' poly(A) anchor nucleotides (`AA`–`AAAA`).
  - **`PMC11729547` (2025, `prePCBP2#2`)**: Intronic pre-mRNA primer (absent from mature RefSeq mRNA).
  - **`PMC11079016` (2024, `mouse Hrs guide` & `HLA-C F/R`)**: `Hrs` oligo is a CRISPR guide RNA; `HLA-C F/R` (`CCATGAGGTATTTGTGGACCG` / `TCTCGGACTCTCGTCGTCG`) is a widely published validated human `HLA-C` primer pair targeting a polymorphic MHC haplotype.
  - **`PMC4071312` (2014, `VE-cadherin F` & `N-cadherin R`)**: Both are widely published standard primer pairs for human `CDH5` (`VE-cadherin`) and `CDH2` (`N-cadherin`).
  - **`PMC6095740` (2018, `human HRS/HGS shRNA #2`)**: Matches `HGS` at 100% over `18/20` nt (validated construct gifted from Alissa Weaver lab, Vanderbilt University).
  - **6 Exact-Match Label-Gene Candidates (`PMC4071312`)**: Official gene synonyms (`Tie2`=`TEK`, `TGF-β`=`TGFB1`, `VE-cadherin`=`CDH5`, `N-cadherin`=`Cdh2`).
- **Confirmed BLAST L1 Hits**: **`0`**

## 3. ICLAC v14 Misidentified Cell-Line Scan (Harmonized Strictly as `L2`)

- Scanned all **45** JATS XMLs against all **560 Table-1** (`682` exact patterns) and **48 Table-2** (`62` exact patterns) entries, followed by a **hyphen-normalized** ICLAC v14 sweep (critical because the register stores `ACC2`/`ACCM` without hyphens).
- **1 Confirmed L2 Paper (2 Table-1 entries; Reagent Authentication Notice, NOT fabrication)**:
  - **`PMC3522696`** (`10.1371/journal.pone.0051549`, 2012, *PLoS ONE*) — *Epithelial Mesenchymal Transition Is Required for Acquisition of Anoikis Resistance and Metastatic Potential in Adenoid Cystic Carcinoma*
  - **Gang Chen role**: Middle author (`4/10`), independent of R76 Jinfang Zhang (last author: Yi-Fang Zhao, WHU Stomatology).
  - **`ACC-2` / `ACC2`** (`ICLAC-00357`, `CVCL_6872`): claimed human salivary ACC, **contaminated by HeLa (`CVCL_0030`)**.
  - **`ACC-M` / `ACCM`** (`ICLAC-00359`, `CVCL_6874`): claimed human salivary ACC, **contaminated by HeLa (`CVCL_0030`)**.
  - *Note*: Both lines were documented as HeLa-contaminated prior to publication (Phuchareon et al., 2009, PMID `19557180`; Zhao et al., 2011, PMID `21868764`).

## 4. Clinical/ML Math & `statcheck`

- `statcheck` (`t`, `F`, `r`): **0** hits
- Fraction-vs-percentage mismatches: **0** hits
- Ratio (`OR`/`HR`/`RR`) outside or asymmetric log-CI: **0** hits
