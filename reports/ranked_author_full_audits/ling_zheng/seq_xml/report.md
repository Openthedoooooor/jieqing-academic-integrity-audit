# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit
## Target: Ling Zheng (郑凌, Wuhan University)

- **ORCID**: `0000-0002-6545-4180`
- **OpenAlex ID checked**: `A5100626162` *(flagged for severe multi-author conflation — see Disambiguation)*
- **Institution**: College of Life Sciences / State Key Laboratory of Metabolism and Regulation in Complex Organisms, Wuhan University
- **Audit Standard**: 0% False Positives; strict homonym purge; legal OA PMC JATS XML only (zero PDFs stored); fast local RefSeq RNA + transcript + `hg38` BLASTN-short

---

## 1. Executive Summary

| Audit Dimension | Result |
|---|---|
| Strict Disambiguated Corpus (Accepted / Purged) | **94 accepted** / **115 homonyms purged** |
| Legal OA PMC JATS XMLs with full `<body>` | **31** (`8` with XML tables) |
| Unique XML-Extracted Oligos Audited | **54** across **7** papers (**0 L1 / 0 L2**) |
| Seed DOI BLAST Re-verification (`10.1038/s41419-026-08944-2`) | **1 paper, 2 confirmed L1 sequence defects** (4 prior automated flags acquitted) |
| ICLAC v14 Table-1 Body Scan (560 records, 525 guarded patterns) | **0 hits** (`DEMOTE_TO_L2 = 0`) |
| Closed-Form `OR/HR/RR` 95% CI Math Audit | **0 hits** in verified WHU corpus *(28 raw flags belonged to purged Anhui homonym)* |
| Live FP-9 Notices (Retractions / EOC / Errata) | **0 retractions**, **0 EOCs**, **2 corrected/erratum papers** (1 separate correction entry) |

---

## 2. Strict Disambiguation & OpenAlex Conflation Purge

A critical finding of this audit is that OpenAlex author profile **`A5100626162` is severely conflated** across multiple unrelated researchers named *Ling Zheng*. Relying on OpenAlex ID alone would have introduced massive false positives into both the oligo and statistical-table audits:

- **Second Affiliated Hospital of Anhui Medical University** (Respiratory & Critical Care Medicine; COPD/CAP/COVID-19 cohorts — source of *all 28* raw closed-form `OR/HR/RR` CI-asymmetry candidates) -> **PURGED**
- **Fujian Agriculture and Forestry University** (plant-derived miRNAs in *Plutella xylostella*, `PMC6843310` — source of 15 unresolved plant miRNA strings) -> **PURGED**
- **University of Tsukuba, Japan** (`PMC8486197`) -> **PURGED**
- **Sichuan Provincial People's Hospital** (`PMC7782353`) -> **PURGED**

**Strict WHU Acceptance Breakdown (`94` papers):**
- `WHU_AFF_OR_EMAIL_EXACT`: 70
- `PAPER_WHU_AFF_BLANK_AU_AFF`: 10
- `ORCID_EXACT`: 8
- `PRE_WHU_CWRU_KERN_LAB` (documented pre-WHU fellowship): 6

**Author Roles:** `first=5`, `middle=60`, `last=29`

All 4 seed DOIs from the master ranking table (`10.1002/advs.202416401`, `10.1038/s41419-026-08944-2`, `10.1038/s41467-023-39713-w`, `10.1038/s41467-023-40036-z`) are confirmed genuine WHU Ling Zheng last-author/corresponding-author papers with full OA PMC JATS XMLs downloaded and scanned.

---

## 3. Confirmed L1 Sequence Findings (Re-verified Independently)

### Paper: `10.1038/s41419-026-08944-2` (`PMC13473583`, PMID `42270589`, *Cell Death & Disease*, 2026)
*Deficiency of G9a boosts muscle regeneration through IL13/Musclin-mediated crosstalk between macrophage and myoblast* (Co-corresponding author: Ling Zheng, WHU)

Re-verification of the supplementary Table S1 qPCR primers against combined human+mouse RefSeq RNA via `blastn-short` confirms **2 genuine L1 sequence defects**:

1. **`M IL12` — Wrong-Target Gene Swap (`L1_CONFIRMED_WRONG_TARGET_GENE_BOTH_FR`)**
   - Reported Forward: `GGTTCTTCGAGAGCCACATC` (20 nt)
   - Reported Reverse: `TCTTCAGCCGTGCAACAA` (18 nt)
   - Independent BLASTN-short result: **100.0% identity, 0 mismatches, 0 gaps** (F: `20/20 plus`; R: `18/18 minus`) to **`Mus musculus` `Cxcl12`** (`NM_001012477.2`, `NM_013655.4`, `NM_021704.3`), **NOT `Il12`**.

2. **`M Cxcl8` — Identical F==R & Human/Mouse Species Mismatch (`L1_CONFIRMED_IDENTICAL_FR_AND_SPECIES_MISMATCH`)**
   - Reported Forward: `CTCCAAACCTTTCCACCCCA` (20 nt)
   - Reported Reverse: `CTCCAAACCTTTCCACCCCA` (20 nt) — **verbatim identical sequence**
   - Independent BLASTN-short result: **100.0% identity, 0 mismatches, 0 gaps** (`20/20 plus`) to **`Homo sapiens` `CXCL8`** (`NM_001354840.3`, `NM_000584.4`), **NOT mouse** (*Mus musculus* lacks a `CXCL8` ortholog).

### Acquitted Seed Candidates (4 Prior M20 Regex Truncation Artifacts)
All 4 other automated flags in `PMC13473583` are **acquitted as exact on-target mouse primers** (M20's gene-name normalizer had truncated trailing digits):
- `M IL13` (`GGCAGCATGGTATGGAGTGT` / `CTTGCGGTTACAGAGGCCAT`) → `Mus musculus Il13` (`NM_008355.3`, 0/0 mm)
- `M Gdf3` (`GATGAGTGTGGGTGTGGGTAG` / `CACCAAGGGGTCCATAGTCAT`) → `Mus musculus Gdf3` (`NM_008108.5`, 0/0 mm)
- `M IL15` (`CAGGTCCTCCTGCAAGTCTC` / `TTTCCTGACCTCTCTGAGCTG`) → `Mus musculus Il15` (`NM_008357.3`, 0/0 mm)
- `M IL10` (`GCTATGCTGCCTGCTCTTACT` / `CCTGCTGATCCTCATGCCA`) → `Mus musculus Il10` (`NM_010548.2`, 0/0 mm)

---

## 4. Full-Career XML Oligo Audit (`54` unique oligos across `7` papers)

- `CLEAN_REFSEQ_RNA_EXACT`: **47** *(includes `PMC8812190` `Socs3` F primer `GCCTTTCAGTGCAGAGTAGTG`, independently confirmed at 0 mm on `NM_007707.3` pos 67 paired with R `AAGAGCAGGCGAGTGTAGAG` at pos 197, 150 bp amplicon)*
- `FP7_ACQUITTED_TRANSGENIC_OR_VECTOR_CONTROL`: **6**
- `FP7_ACQUITTED_CLONING_OVERHANG_EXACT_ON_TARGET`: **1** *(`PMC9253056` `PHGDH` gRNA `ACCGAAAGCAGAACCTTAGCAAAG`: standard 4-nt BbsI `ACCG` overhang + 20/20 exact `Homo sapiens PHGDH` `NM_006623.4`)*
- **L1 / L2 defects among XML-body oligos: 0**

---

## 5. ICLAC v14, Closed-Form Math & Live FP-9 Notice Check

- **ICLAC v14 Table-1 body scan**: 560 `no_authentic_stock` records (525 guarded patterns) scanned across all **31** verified WHU OA XMLs → **0 hits**.
- **Closed-form `OR/HR/RR` 95% CI table math audit**: **0 hits** in verified WHU corpus (all 28 raw automated flags occurred in 6 purged Anhui Medical University homonym papers).
- **Live FP-9 notices**: **0 retractions**, **0 expressions of concern**, **2 erratum/correction papers**:
  - `10.2337/db06-0789` (PMID `17259377`, *Diabetes*, 2007) — `ErratumIn: Diabetes. 2007 May;56(5):1486`
  - `10.1038/s41467-017-02413-3` (PMID `29321472`, `PMC5762923`, *Nat Commun*, 2018) — `ErratumIn: 10.1038/s41467-018-03177-0` (PMID `29422621`, `PMC5805736`)
