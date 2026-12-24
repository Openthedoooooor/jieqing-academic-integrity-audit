# Modality 2 Audit Report — Rank 92: Zi-Jiang Chen (`陈子江`)

- **Affiliation**: Center for Reproductive Medicine, Shandong University / Shanghai Jiao Tong University (Renji Hospital)
- **ORCID**: `0000-0001-6637-6631` (OpenAlex reference: `A5108064842`)
- **Seeds Verified**: `10.1038/s41467-026-70932-z`, `10.1038/s43587-025-00927-w` (**2/2 found**)
- **Audit Date**: 2026-12-24
- **Overall Verdict**: **CLEAN** (`0` confirmed `L1` hits, `0` confirmed `L2` hits across all screened modalities)

---

## 1. Disambiguated Corpus & Clean Denominators

Anchored strictly on ORCID Public API (`0000-0001-6637-6631`, 428 work groups / 370 DOIs), EuropePMC, and PubMed E-utilities with reproductive medicine / PCOS / IVF / embryo / Shandong University / Renji Hospital verification:

- **Verified Papers**: **694** (1998–2027)
- **Purged Homonyms**: **25**
- **Existing Notices in Corpus**: **7** (all Corrections/Corrigenda; **0 retractions**)
- **Full-Corpus Authorship Roles**: `corresponding_last: 349`, `co_corresponding: 231`, `middle: 84`, `first: 23`, `orcid_only: 7`
- **OA PMC XMLs Targeted**: 268 PMCIDs → **247 fetched & scanned** (`233` NCBI E-utilities, `14` EuropePMC, `21` unavailable; `3` errata included inside scanned XMLs)
- **XML-Verified Authorship Roles**: `middle: 146`, `corresponding_last: 61`, `co_corresponding: 33`, `unknown: 7`
- **Legal OA ESM Supplementary Files Downloaded & Scanned**: **105 files** (`98` `.xlsx`, `7` `.docx`) across **21 papers** (out of 267 ESM refs found)

---

## 2. Oligonucleotide / Primer / siRNA / sgRNA BLAST Audit

- **Papers with Oligos**: **48 / 247** scanned XMLs (including 105 ESM `.xlsx`/`.docx` files)
- **Oligos Extracted**: **712** paper-unique entries (**671** global unique sequences blasted via `blastn -task blastn-short -num_threads 4` against local human & mouse transcript DBs)
- **Oligo Types**: `rt_qpcr_primer: 498`, `crispr_guide: 79`, `sirna_shrna: 57`, `control_synthetic: 44`, `genotyping_genomic: 23`, `cloning_or_vector: 9`, `bacterial_or_plasmid: 2`
- **Same-Row `F==R` Duplicates**: **0 / 712**
- **BLAST Status Breakdown**:
  - `EXACT_HM_MATCH`: 340
  - `NEAR_1MM_HM_MATCH`: 167
  - `MISMATCH_ONLY_2_3MM`: 92
  - `NO_HIT_HM_REFSEQ`: 67
  - `CONTROL_OR_SYNTHETIC_NO_HM_HIT`: 24
  - `CLONING_OR_VECTOR_NO_HM_HIT`: 8
  - `GENOTYPING_GENOMIC_NO_REFSEQ_HIT`: 8
  - `CRISPR_GUIDE_GENOMIC_NO_REFSEQ_HIT`: 6
- **Label-Gene Mismatch Candidates (`19` raw → `0` confirmed)**: All 19 are standard gene aliases (`CASPASE1=CASP1`, `α-catenin=Ctnna1`, `β-catenin=Ctnnb1`, `E-cadherin=Cdh1`, `SNAIL1/2/3=Snai1/2/3`, `Cyclin D2=Ccnd2`, `P21cip1=Cdkn1a`, `RKIP=PEBP1`, `p53=Trp53`, `Caspase3/9/12=Casp3/9/12`, `Bcl-2=Bcl2`, `Chop=Ddit3`, `U6-RT=RNU6`).
- **Deep Verification of `140` `2–3mm` / `No-Hit` Candidates (`0` confirmed `L1`/`L2`)**:
  - `PMC8812195` (`10.1186/s13287-022-02724-3`, 2022, `co_corresponding`): Human/mouse `GAPDH` DNA tracking primers designed to distinguish transplanted human UC-MSCs from mouse ovarian tissue. Human pair matches retained-intron `GAPDH` (`ENST00000466525.1`) at `0` mismatches; mouse pair has no transcript RefSeq hit and is classified as genomic/intronic pending external genomic DB check (not elevated as a false positive).
  - `PMC6197718` (`10.1016/j.ebiom.2018.09.046`, 2018, `co_corresponding`): `KLF4` pair is a ChIP promoter primer spanning `-879 bp` to `-865 bp`; remaining non-matching primers are explicitly labeled **rat** RT-qPCR primers.
  - `PMC9992379` (`10.1038/s41467-023-36820-6`, 2023, `co_corresponding`): `LDLRAP1` sequence is a CRISPR sgRNA; `MYBPC3` primers are long-range genomic PCR amplicon primers.
  - `PMC7040211` (`10.1262/jrd.2019-085`, 2020, `middle`): XML table-row concatenation of `Sod2` reverse primer and `Cat` forward primer.
  - All remaining candidates belong to non-RefSeq-mRNA categories: POI genomic variant mutagenesis/Sanger primers (`PMC9941050`), mouse epididymis ChIP/upstream primers (`PMC4127520`), stem-loop miRNA RT & 3'UTR mutagenesis primers (`PMC5833760`), CRISPR-HDR/cloning/sgRNA oligos (`PMC7007436`), GWAS SNP genotyping primers (`PMC4433204`, `PMC3118173`, `PMC3747203`), bacterial 16S `338F` primer (`PMC10329655`), promoter ChIP primers (`PMC6356049`, `PMC9161677`), `TT`-overhang siRNAs matching their exact stated targets at `2` mismatches, RNA-seq linkers/adapters/molecular beacons (`PMC11219934`, `PMC13187295` [seed 1], `PMC11336944`, `PMC9871953`, `PMC12019598`, `PMC12903998`), and mouse genotyping (`PMC5839696`).
- **Clean Denominator**: **48/48 oligo papers (247/247 scanned XMLs) CLEAN**.

---

## 3. ICLAC v14 Misidentified Cell Line Audit

- **Register Loaded**: Table 1 (`682` regex patterns / `560` entries), Table 2 (`62` regex patterns / `48` entries)
- **Table 1 Raw Hits (`7` → `0` confirmed `L2`)**:
  - 5× `HEK 293T` (`PMC11336944`, `PMC5833760`, `PMC6582318`, `PMC9871953`, `PMC9887001`) — authentic cell line, not misidentified `HEK` (`ICLAC-00063`).
  - 1× `10 μM DAPT` (`PMC6015458`) — γ-secretase inhibitor chemical, not `DAPT` (`ICLAC-00040`).
  - 1× `T-1 (5 min), T-2 (5 min), T-3 (10 min)` (`PMC8514238`) — embryo thawing solution step, not `T-1` (`ICLAC-00095`).
- **Table 2 Raw Hits (`3` → `0` confirmed `L3`)**:
  - `MACS, no. 130-094-183` (`PMC11563689`), `Grey et al.` (`PMC7314539`), `29,207 genes` (`PMC8812195`).
- **Clean Denominator**: **247/247 XMLs CLEAN**.

---

## 4. Clinical / Epidemiology Math & `statcheck` Audit

- **Stat Tests Checked (`t`, `F`, `chi2`, `z`, `r`)**: 1 test parsed → **0 alerts**
- **Fraction-Percentage Checks (`n/N (%)`)**: 85 checked → 1 raw alert (`PMC10025457`, `10.3389/fendo.2023.1117706`, 2023: `"0140/190 (21.05%)"` is an XML table-cell concatenation of p-value `<0.01` and `40/190 (21.05%)`, exact match `21.05%`) → **0 confirmed**
- **Ratio / 95% CI Consistency Checks (`OR/aOR/HR/aHR/RR/aRR`)**: 26 checked → **0 alerts**
- **Clean Denominator**: **247/247 XMLs CLEAN**.

---

## 5. Hygiene Verification

- Local synced directory contains only compact deliverables (`summary.json`, `seq_xml_verdicts.json`, `report.md`).
- Verified `0` server-home path leaks and `0` raw email addresses across all synced files.
- Bulky temporary XML/ESM/FASTA/BLAST artifacts on R1 cleaned up.
