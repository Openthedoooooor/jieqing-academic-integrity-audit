# Batch 9 #3 — R43 H. Eric Xu: Legal OA Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Audit

- **Canonical Name**: H. Eric Xu (Huaqiang Eric Xu / Huaqiang Xu)
- **ORCID**: `0000-0002-6829-8144`
- **OpenAlex ID**: `A5052217844`
- **Primary Affiliations**: Shanghai Institute of Materia Medica (SIMM), CAS; Nanjing University of Chinese Medicine (NJUCM); Van Andel Research Institute (historical)
- **Overall Verdict**: **0 confirmed BLAST L1 | 1 confirmed ICLAC v14 Table-1 L2 (middle co-author, 2011) | 0 closed-form math/statcheck errors**

## 1. Corpus & Legal OA XML Denominator
- **Total unique career works (ORCID + EuropePMC, deduplicated)**: `424`
- **Unique PMCIDs resolved & retrieved via NCBI E-utilities**: `283` (`unavailable = 0`)
- **JATS XMLs scanned**: `283` (`181` full-body `<body`/`<sec>` XMLs + `102` metadata-only XMLs)
- **Structured OA supplementary files indexed**: `49` across `44` XMLs

## 2. Oligo / Primer / siRNA / shRNA / sgRNA BLAST Forensics
- **Total oligos extracted**: `78` across `10` papers
- **Local BLAST databases**: `hm_refseq_rna` (human + mouse RefSeq RNA, `blastn -task blastn-short`) and `hg38` genomic DNA
- **Confirmed BLAST L1 (unrelated gene mismatch / `F==R` / cross-gene duplicate)**: **`0`**
- **Automated stage-1 status breakdown**:
  - `MATCH_DECLARED_GENE`: `35`
  - `STRONG_HIT_UNLABELED_OR_CONTEXT`: `23` (all manually verified on-target)
  - `GDNA_INTRON_PROMOTER_LIKELY`: `13` (includes viral RdRp RNA duplexes, bisulfite PCR, ChIP-qPCR, and minor-typo on-target mouse primers)
  - `CANDIDATE_CONTROL_TARGETS_REAL_GENE`: `6` (all 6 verified as genuine on-target siRNAs mislabeled by context regex — 0% FP)
  - `CONTROL_NEAR_HIT`: `1` (universal GenePharma scrambled negative control siRNA `TTCTCCGAACGTGTCACGT` — 0% FP)

### Domain Guardrail Exclusions (Structural Biology, 0% FP)
- **Viral RdRp RNA template/primer duplexes** (4 oligos): `PMC10716264` (2), `PMC8076879` (2) — non-mammalian structural RNA substrates.
- **Bisulfite-converted DNA PCR primers** (2 oligos): `PMC7540737` — C-to-T conversion precludes RefSeq match.
- **ChIP-qPCR genomic promoter primers** (2 oligos): `PMC6030054` (mouse *Shp* ChIP primers `CAGTGAGAACCCTGGTCTT` / `CTGGCCAAACAACCTTGAC`).
- **Benign same-gene duplicate** (1 pair): `PMC3216966` shares target core `GAAGAGTTTGTTGCCACCA` between `pIgR shRNA3` and `human pIgR siRNA`.

### Minor On-Target Typographical / Mismatch Notes (Non-L1)
- **`PMC6030054`** (`10.1038/s41467-018-04687-7`, 2018, *Nat Commun*):
  - Mouse *Cyp8b1* F (`GAATCTAACCAGGCCATGCT`) vs `NM_010012.3` pos 450 (`GAACTCAACCAGGCCATGCT`): 3-bp 5' transposition (`TCT` vs `CTC`); Mouse *Cyp8b1* R (`AGGAGCTGGCACCTAGACT`) vs pos 510 (`AGTCTGGGTGCCAGCTCCT`): 1-bp mismatch. Together they frame a **79-bp on-target amplicon** inside mouse *Cyp8b1*.
  - Mouse *Bsep*/*Abcb11* F (`CAATGTTCAGTTCCTCCGTTCA`): exact `22/22` match to `NM_021022.3`; R (`TTTGGTGTTGTCCCCGTGCTTG`): `20/22` (`2 mm`).

## 3. ICLAC v14 Table-1 Cell Line Audit
- **XMLs screened**: `283` against `529` ICLAC v14 Table-1 patterns
- **Confirmed L2 papers**: **`1`**
  - **`PMC3216966`** (`10.1093/jnci/djr360`, 2011, *JNCI*, *"The role of polymeric immunoglobulin receptor in inflammation-induced tumor metastasis of human hepatocellular carcinoma"*):
    - **`SMMC-7721`** (`ICLAC-00554`, HeLa-contaminated): `38` active mentions (primary human HCC experimental model).
    - **`BEL-7404`** (`ICLAC-00550`, HeLa-contaminated): `1` active mention (EMT assay, data not shown).
    - **Secondary context note**: `LO2` (L-02, HeLa derivative): `1` mention (EMT assay, data not shown).
    - **Fair Attribution**: H. Eric Xu is **co-author #17 of 20 (non-corresponding)**; corresponding authors are Jing Ai, Teng Feng, Jia Fan, Jian Ding, and Meiyu Geng. Publication year `2011` predates widespread 2017-2019 *JNCI*/ICLAC enforcement.
- **Automated ICLAC hits verified as FALSE POSITIVE & excluded (`3` papers)**:
  - `PMC4239038` (`10.1371/journal.pone.0113300`, 2014): `McCoy` = **McCoy's 5A growth medium**.
  - `PMC7540737` (`10.1038/s41586-020-2747-1`, 2020): `McCoy` = **McCoy's 5A growth medium**.
  - `PMC8885419` (`10.1038/s41589-021-00918-z`, 2022): `CCL3` = **chemokine ligand CCL3 protein (MIP-1alpha)**.

## 4. Closed-Form Statcheck & Clinical Table Math Audit
- **XMLs scanned**: `283` (`scipy` enabled)
- **Confirmed statcheck or clinical OR/HR/RR/CI errors**: **`0`**
