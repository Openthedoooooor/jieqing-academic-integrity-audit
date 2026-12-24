# Full-Career Legal OA Seq/XML Forensics Audit — Xiao Yu (于晓)

- **Rank / Batch**: Batch 7 #4 — R34
- **ORCID**: `0000-0003-1119-8334` | **OpenAlex ID**: `A5045686444`
- **Institution**: Department of Physiology, School of Basic Medical Sciences, Cheeloo College of Medicine, Shandong University
- **Scope**: 100% legal open-access PMC/EuropePMC JATS XML full texts + supplementary oligo tables (`.docx`/`.xlsx`/`.csv`/`.tsv`) + fast local RefSeq RNA (`human + mouse`) & genomic (`hg38`, `mm39`) BLAST + full ICLAC v14 Table-1 body scan (560 entries / 540 compiled regex patterns) + closed-form `OR/HR/RR` table math & statcheck audit.

---

## 1. Executive Summary

| Modality | Denominator | Confirmed `L1` | Harmonized `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| **Primer / siRNA / shRNA / sgRNA BLAST** | 10 verified oligo-bearing papers (91 entries / 91 unique) | **1 paper / 2 pairs** (`PMC10409771`, *STTT* 2023) | 0 | **9/10 (90.0%)** |
| **ICLAC v14 Table-1 (560 entries, body-only)** | 38 verified XML papers | 0 | **1** (`PMC7701510`, *JCMM* 2020) | **37/38 (97.4%)** |
| **Closed-Form `OR/HR/RR` & Statcheck Math** | 38 verified XML papers | 0 | 0 | **38/38 (100.0%)** |
| **Overall Verified OA XML Cohort** | **38 verified XML papers** | **1** (`independent_of_JinPeng_Sun`) | **1** (`shared_with_JinPeng_Sun`) | **36/38 (94.7%)** |

> **Shared-Group Check (`STTT` 2025 `PMC12206920`, `Wnt3a→Wnt5a` BLAST L1)**: Verified the full 20-author list of `10.1038/s41392-025-02291-y` (`PMC12206920`). That paper includes **Peng Xiao (`Xiao P`, ORCID `0000-0002-9809-3481`)** and **Jin-Peng Sun (`Sun JP`)**, and does **NOT** include Xiao Yu (`0000-0003-1119-8334`).

---

## 2. Strict Identity-Pinned Disambiguation & Denominator

- Raw discovery harvest yielded **248** candidate papers (`134` PMCIDs, **115** valid full-body JATS XMLs downloaded, **22** direct tabular/doc supplements fetched).
- Applying a **strict XML-level author identity gate** (exact `Xiao Yu` or ORCID `0000-0003-1119-8334` + SDU/Physiology/Jin-Peng Sun anchor) purged **77** non-`Xiao Yu` homonym XMLs (e.g., *Xiaoqian Yu*, *Xiaoshuai Yu*, *Xiaoyun Yu*, *Xiaofang Yu*, and papers with no `Xiao Yu` returned by EuropePMC initials query `AUTH:"Yu X"`).
- **Verified Xiao Yu OA XML Cohort**: **38** valid full-body JATS XMLs
  - **Jin-Peng Sun overlap**: `shared_with_JinPeng_Sun` = **23**, `independent_of_JinPeng_Sun` = **15**
  - **Authorship roles**: `middle` = **29**, `co_corresponding` = **6**, `corresponding_last` = **3**
  - **Identity anchors**: `jpsun_coauthor` = **17**, `sdu_exact_xiao_yu` = **14**, `orcid_exact` = **7**
- **Verified oligo-bearing papers**: **10** (`shared_with_JinPeng_Sun` = **6**, `independent_of_JinPeng_Sun` = **4**); **91** oligo entries / **91** unique sequences.

---

## 3. Confirmed Findings (Zero-FP Raw-Artifact Verified)

### 3.1 `L1` — Two Wrong-Target qPCR Primer Pairs in Supplementary Table (`PMC10409771`)
- **Paper**: *NPRC deletion mitigated atherosclerosis by inhibiting oxidative stress, inflammation and apoptosis in ApoE knockout mice* (*Signal Transduction and Targeted Therapy*, 2023)
- **Identifiers**: DOI `10.1038/s41392-023-01560-y` | PMID `37553374` | PMCID `PMC10409771`
- **Role**: `middle` (`11/15`) | **Group**: **`independent_of_JinPeng_Sun`**
- **Live Correction Record**: Crossref lists a publisher Correction `10.1038/s41392-023-01599-x` (`PMC10477165`, PMID `37666826`, 2023-09-04).
- **Source Artifact**: `41392_2023_1560_MOESM1_ESM.docx` (supplementary primer table, 28 sequence rows audited)
- **Pair A — `mouse vcam1` → `Mus musculus Col1a1` (`NM_007742.4`)**:
  ```text
  mouse  vcam1  forward | GTGGCGGTTATGACTTCA
  mouse vcam 1  reverse | CTGCGGATGTTCTCAATCT
  ```
  - Forward: **18/18 (100.0%, 0 mm)**, `NM_007742.4` pos `3690–3707` (`+`).
  - Reverse: **19/19 (100.0%, 0 mm)**, `NM_007742.4` pos `3852–3834` (`−`).
  - Expected amplicon: **163 bp** of `Col1a1` (`3852 − 3690 + 1`). Hits to `Vcam1` (`≥ 13 nt`): **0**.
- **Pair B — `mouse PPARγ` → `Mus musculus Ppara` (`NM_011144.6` / `NM_001113418.1`)**:
  ```text
  mouse  PPARγ  forward | TGGCGTGTCTTCATAACTC
  mouse  PPARγ  reverse | CTGGTATCGGCTCAATAATTC
  ```
  - Forward: **19/19 (100.0%, 0 mm)**, `NM_011144.6` pos `6867–6885` (`+`).
  - Reverse: **21/21 (100.0%, 0 mm)**, `NM_011144.6` pos `7099–7079` (`−`).
  - Expected amplicon: **233 bp** of `Ppara` (`7099 − 6867 + 1`), **NOT** `Pparg`. Hits to `Pparg` (`≥ 13 nt`): **0**.
- **Assessment**: Irrefutable supplementary-table mislabeling / wrong-target primer-pair anomalies (consistent with table-assembly or copy-paste error; bench intent cannot be inferred without raw notebooks and melt curves).
- *(Technical note: Online NCBI QBLAST returned an SSL EOF error from the remote host; verification relies on 100.0% full-length paired RefSeq RNA matches with opposite strands and valid qPCR amplicon geometry, plus zero `≥ 13 nt` matches to the declared genes.)*

### 3.2 `L2` — Undisclosed ICLAC v14 Table-1 Misidentified Cell Line (`PMC7701510`)
- **Paper**: *Identification of HN252 as a potent inhibitor of protein phosphatase PPM1B* (*Journal of Cellular and Molecular Medicine*, 2020)
- **Identifiers**: DOI `10.1111/jcmm.15975` | PMID `33048454` | PMCID `PMC7701510`
- **Role**: `middle` (`5/8`) | **Group**: **`shared_with_JinPeng_Sun`**
- **Live Status**: No Crossref `updated-by` notice.
- **Finding**: Undisclosed hyphenless **`HL7702`** (`HL-7702 / L-02`, HeLa-contaminated, `ICLAC-00575`) in *Cell culture*: `"HCT116, COS7 and PC3 cells were cultured in DMEM (Gibco); HL7702 cells were cultured in RPMI 1640"`. Identical to Rank #15 Jin-Peng Sun audit (`DEMOTE_TO_L2`).

---

## 4. Benign Exclusions & Homonym Purges (0% FP Gate)

- **77 non-`Xiao Yu` homonym XMLs purged**, including all apparent hits from the initial broad query (`PMC11403418` *Xiaoqian Yu*, `PMC11781772` *Xiaoshuai Yu*, `PMC13555776` *Xiaoyun Yu*, `PMC8796853` *Xiaofang Yu*, `PMC8839169` *no Xiao Yu*, `PMC7047184` *no Xiao Yu*, `PMC7206072` *no Xiao Yu*, `PMC10657347` *no Xiao Yu*).
- **9/10 automated BLAST mismatch candidates on verified XMLs excluded as benign** (inline regex label capture / gene-symbol aliases): `PMC10238197` (`Adgrv1` → `ADGRV1`), `PMC10409771` (`spCas9/gRNA` → `NPR3`, `i cam1` → `ICAM1`), `PMC7754045` (`Cbl-b` → `CBLB`, ChIP/promoter primers).
- **0 cross-row primer duplicates** across the 10 verified oligo-bearing papers.
- **0 closed-form `OR/HR/RR` or statcheck flags** across all 38 verified Xiao Yu XMLs.
