# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

**Target Author:** Dongxin Lin (林东昕)  
**ORCID:** `0000-0002-8723-8868`  
**OpenAlex Author ID:** `A5100674237`  
**Institutions:** Sun Yat-sen University Cancer Center (SYSUCC) / Cancer Hospital, Chinese Academy of Medical Sciences (CHCAMS)  
**Audit Scope:** Legal OA PMC JATS XML full texts + Springer/Nature supplementary oligo tables (`.xlsx`/`.docx`) + local indexed `hg38` RefSeq RNA `BLAST+ 2.17.0+` (`blastn-short`) + targeted online NCBI QBLAST (`refseq_rna`, human) + ICLAC v14 Table-1 body scan + closed-form `OR/HR/RR` vs 95% CI table math audit + live PubMed/Crossref notice check.

> [!NOTE]
> **Calibrated Forensic Framing:** Findings below represent reproducible sequence, cell-line, and reporting anomalies verified against raw legal OA artifacts under strict 0%-FP benign-exclusion rules. Authorship roles (`last`/`middle`/`first`) are reported transparently alongside clean denominators.

---

## 1. Executive Summary

| Metric | Value | Notes |
|---|---|---|
| PubMed candidate PMIDs | 268 | ORCID (`28`) + name/aff (`268`) + seed DOIs (`4`) |
| OpenAlex works merged | 200 | Author ID `A5100674237` (111 OpenAlex-only added; 122 PubMed homonyms purged) |
| **Total accepted papers** | **257** | Strict ORCID/OpenAlex ID + forename & SYSUCC/CHCAMS affiliation match |
| Papers with PMCID | 115 | 99 legal OA PMC JATS XMLs downloaded and audited |
| Springer/Nature ESM files downloaded | **71 / 71** | 100% download success (0 failures) |
| Unique oligo sequences audited | **525** | 35 XML occurrences + 659 supplementary `.xlsx`/`.docx` occurrences |
| `exact_hg38_refseq_rna` | 317 | 100% identity & 100% coverage on `hg38_refGeneWithVerMrna.fa` |
| **Verified `L1` sequence hits** | **2** | **1 re-verified seed `L1` + 1 NEW verified `L1`** (see Section 2) |
| **Verified `L2` ICLAC v14 Table-1 (`DEMOTE_TO_L2`)** | **2** | `PMC4385186` (`EC9706`) & `PMC7392023` (`BEL-7402`, `BEL-7404`, `SMMC-7721`); 2 FPs acquitted |
| **Verified `L2` closed-form math error** | **1** | `PMC4963301` Table 1 minor OR/CI asymmetry; 3 FPs acquitted |
| Live Retractions (`FP-9`) | 0 | 3 published Correction notices flagged (`PMC13545770`, `PMC12399740`, `PMC11992044`) |

---

## 2. Verified `L1` Sequence Findings (2 Papers)

### 2.1 Re-verified Seed `L1` — `PMC13601520` (*Nature Communications*, 2026)
- **DOI:** `10.1038/s41467-026-76940-3` | **PMID:** `42778550` | **Dongxin Lin role:** `middle`
- **Title:** *Mutant TP53 hijacks RNA-splicing factor RBM28 to suppress double-stranded RNA triggered antitumor immunity.*
- **Artifact:** `41467_2026_76940_MOESM5_ESM.xlsx` (**Supplementary Data 3**)
- **Evidence (verbatim Excel rows):**
  - `R89`: `qRT-PCR primer, CDKN1A, F1` → `AGGTCTGAGGAGCAGCTTCA` (20 nt)
  - `R90`: `qRT-PCR primer, CDKN1A, R1` → `CAAATACCCTCAGGGGAACAGG` (22 nt)
  - `R95`: `qRT-PCR primer, CTNNB1, F1` → `AGGTCTGAGGAGCAGCTTCA` (20 nt)
  - `R96`: `qRT-PCR primer, CTNNB1, R1` → `CAAATACCCTCAGGGGAACAGG` (22 nt)
- **BLAST Verification (Local `hg38` RefSeq + Live NCBI QBLAST `refseq_rna` human):**
  - `F1` (`AGGTCTGAGGAGCAGCTTCA`): **20/20 nt (100%, 0 mm)** to `CTNNB1` (`NM_001330729.2`, `NM_001904.4`, `NM_001098209.2`, `NM_001098210.2`), QBLAST `E = 0.017`. Zero hit to `CDKN1A`.
  - `R1` (`CAAATACCCTCAGGGGAACAGG`): **22/22 nt (100%, 0 mm)** to `CTNNB1` (`NM_001330729.2`, `NM_001904.4`, `NM_001098209.2`, `NM_001098210.2`), QBLAST `E = 0.001`. Zero hit to `CDKN1A`.
- **Conclusion:** Exact copy-paste duplication of the entire `CTNNB1` (β-catenin) qRT-PCR primer pair into the `CDKN1A` (p21) rows.
- **Benign exclusion checked:** `CGCTTCCGCGGCCCGTTCAA` appears in `R7`/`R10`/`R13` of the same sheet, all explicitly labeled `sg*-Ctrl` non-targeting control sgRNAs (excluded).

### 2.2 NEW Verified `L1` — `PMC8405816` (*Signal Transduction and Targeted Therapy*, 2021)
- **DOI:** `10.1038/s41392-021-00735-9` | **PMID:** `34462423` | **Dongxin Lin role:** `middle`
- **Title:** *VAV2 is required for DNA repair and implicated in cancer radiotherapy resistance.*
- **Artifact:** `41392_2021_735_MOESM9_ESM.xlsx` (**Supplementary Table 8: "Small interfering RNA sequences used in this study"**, `Sheet1`, Rows `R15–R17`)
- **Evidence (verbatim Excel rows — ALL 3/3 `TOR1B` siRNAs):**
  - `R15`: `TOR1B | #1: GCAAUAAUGUAGACUGAUA` (19 nt DNA: `GCAATAATGTAGACTGATA`)
  - `R16`: `(TOR1B) | #2: UGACAACCCUCGAAGAUAU` (19 nt DNA: `TGACAACCCTCGAAGATAT`)
  - `R17`: `(TOR1B) | #3: GGACUAAAGUAUUCCACAA` (19 nt DNA: `GGACTAAAGTATTCCACAA`)
- **BLAST Verification (Local `hg38` RefSeq + Live NCBI QBLAST `refseq_rna` human):**
  - `#1` (`GCAATAATGTAGACTGATA`): **19/19 nt (100%, 0 mm)** to **`GPR137B`** (`NM_003272.4`, plus strand); QBLAST `E = 0.061`, 100% identity. Zero hit to `TOR1B`.
  - `#2` (`TGACAACCCTCGAAGATAT`): **19/19 nt (100%, 0 mm)** to **`GPR137B`** (`NM_003272.4`, plus strand). Zero hit to `TOR1B`.
  - `#3` (`GGACTAAAGTATTCCACAA`): **19/19 nt (100%, 0 mm)** to **`GPR137B`** (`NM_003272.4`, plus strand). Zero hit to `TOR1B`.
- **Conclusion:** **All three (3/3)** siRNAs published as targeting `TOR1B` (`chr9q34.11`) actually match **`GPR137B`** (`chr1q42.3`), an unrelated G protein-coupled receptor gene on a different chromosome.

---

## 3. ICLAC v14 Table-1 Audit (`DEMOTE_TO_L2`)

- **Reference:** 560 ICLAC v14 Table-1 entries scanned case-insensitively across all **99** legal OA PMC JATS XML bodies (`<body/>` only, excluding `<ref-list/>`).
- **Verified `DEMOTE_TO_L2` (2 Papers):**
  1. **`PMC4385186`** (`10.1016/j.ajhg.2015.02.017`, *Am J Hum Genet* 2015, role: `middle`): Uses **`EC9706`** (`ICLAC-00633`, contaminated with HeLa; claimed ESCC).
  2. **`PMC7392023`** (`10.7150/thno.46241`, *Theranostics* 2020, role: `last`): Uses **`BEL-7402`** (`ICLAC-00549`, HeLa / HCT 8), **`BEL-7404`** (`ICLAC-00550`, HeLa), and **`SMMC-7721`** (`ICLAC-00554`, HeLa).
- **Acquitted FPs (2 Papers):**
  - `PMC13148297` (`10.1126/sciadv.aec9179`): `MGC-803` cited from literature (ref. 41), not used by authors.
  - `PMC8421382` (`10.1038/s41467-021-25539-x`): `CCL3` refers to the chemokine gene signature, not chordoma cell line `ICLAC-00381`.

---

## 4. Closed-Form `OR/HR/RR` vs 95% CI Audit

- **Scanned:** 38 XMLs with tables, **334** `OR/HR/RR (95% CI)` cells checked.
- **Verified `L2` Table Error (1 Paper):**
  - **`PMC4963301`** (`10.1136/gutjnl-2015-310612`, *Gut* 2017, role: `middle`): Table 1, Combined row reports `OR = 1.20 (95% CI: 1.15 to 1.28)` (`P = 5.95E-11`, `I² = 0.00`). Expected log-symmetric geometric mean is `1.2133` (log asymmetry ratio `1.516`, beyond 2-decimal rounding tolerance). Minor reporting/typographical discrepancy; no indication of fabrication.
- **Acquitted FPs (3 Papers):**
  - `PMC11230324` (`AUC (95% CI)` bootstrap CI), `PMC5536238` (linear-scale heritability `h2r250` / genetic correlation `P`), and `PMC7392023` (column-shift parse artifact on sensitivity `%`; true `OR = 4.25 (2.55, 7.08)` has exact geometric mean `4.249`).

---

## 5. Live Notice Check (`FP-9`) & Benign Exclusion Log

- **Records checked:** 116 (PubMed `PublicationType` + Crossref `update-to`/`updated-by`).
- **Retractions:** **0**
- **Published Correction notices (3):**
  1. `10.1186/s12943-026-02780-w` (`PMC13545770`, *Molecular Cancer*, 2026) — Correction
  2. `10.1038/s41392-025-02403-8` (`PMC12399740`, *Signal Transduct Target Ther*, 2025) — Correction
  3. `10.1038/s41467-025-58613-9` (`PMC11992044`, *Nat Commun*, 2025) — Author Correction
- **Notable Benign Oligo Label Exclusions (0% FP):** `GDPDH-F/R` → `GAPDH` (label typo); `086C-F/R-biotin` → `NSUN2` (EMSA SNP probe); `Trp63_primer_F` → `TP63` (mouse/human ortholog); `DOPEY1` → `DOP1A`, `SDCCAG3` → `ENTR1`, `C9orf114` → `SPOUT1` (official HGNC renames); `PMC5595870` (68 paired biopsy validation amplicons); `PMC9357702` (16 duplicate allele-specific EMSA probes).
- **Known Related Source Data Excel Seeds (noted separately, outside sequence/XML count):** `10.1038/s41588-022-01173-1` (PMID `36071173`, non-OA), `10.1038/s41467-021-23904-4` (`PMC8219694`), `10.1038/s41467-019-09712-x` (`PMC6478927`).
