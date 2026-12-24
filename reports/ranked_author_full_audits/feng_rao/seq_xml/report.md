# Rank 101: Feng Rao (`饶枫`) — Modality 2 Audit Report

- **Primary Affiliation**: School of Life Sciences, Southern University of Science and Technology (SUSTech); formerly Johns Hopkins University (Solomon Snyder lab); PhD Nanyang Technological University (Singapore)
- **ORCID**: `0000-0002-6038-6406`
- **Seed DOIs**: `10.1038/s41467-021-22941-3` (`PMC8080631`), `10.1038/s41589-025-02005-z`
- **Modality**: Primer/siRNA/sgRNA BLAST (`blastn-short`, human & mouse RefSeq DBs) + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 (608 entries) & Clinical/ML Math (`statcheck`, fraction-pct, OR/HR/RR CI)

## 1. Disambiguation & Exact Clean Denominators

- Raw merged records (EuropePMC + PubMed E-utilities + OpenAlex + seeds): **69**
- Purged metadata homonyms (incl. Shenzhen Univ phase-change memory `Feng Rao` & unrelated `F. Rao`): **23**
- Purged authoritative XML homonyms (`PMC7607272`, `PMC10782668`, `PMC12176689`): **3**
- Existing journal notice records segregated (not double-counted): **2** (`PMC7500535`, `PMC11164983`)
- **Verified primary non-notice papers**: **41**
- Era split: `{'Pre_JHU_SG_NTU': 12, 'JHU_Duke_US': 9, 'US_China_collab': 2, 'SUSTech_China': 18}`
- Authorship role split: `{'first_author': 10, 'middle_coauthor': 17, 'last_or_senior_author': 14}`
- Non-notice XMLs scanned: **26** (**11** full-body + **15** abstract-only)
- ESM `.xlsx` files harvested: **3**
- Oligo sequences extracted & BLASTed: **56** across **4** papers
- Live Crossref notice checks: **41** non-notice DOIs

## 2. Headline Findings (0% FP Verification Gate)

| Check | Clean Rate | Verified Hits |
|---|---|---|
| Oligo BLAST (`blastn-short` human/mouse RefSeq) | 4/4 (100.0% CLEAN) (56/56 (100.0% CLEAN)) | **0 `L1`** |
| ICLAC v14 (608 entries, hyphen-normalized) | 25/26 (96.2% CLEAN) (full-body: 10/11 (90.9% CLEAN)) | **1 `L2`** (`PMC11096176`, `OCM-1`) |
| Clinical/ML Math & `statcheck` | 26/26 (100.0% CLEAN) | **0 `L1`/`L2`** |
| Live Crossref Retraction / Notice Check | 41/41 unretracted | **0 retractions; 3 existing errata/corrections** |

## 3. Verified `L2` Finding (ICLAC v14 Table 1)

- **`PMC11096176` (`10.1038/s41467-024-48173-9`, *Nat Commun* 2024)** — *SUSTech_China*, `last_or_senior_author` (`pos 13/14`, co-corresponding with Tianjin Medical University Cancer Institute and Hospital)
  - **Cell line**: `OCM-1` (**`ICLAC-00502`**, Table 1: `no_authentic_stock`, `CVCL_6934`)
  - **Reported identity**: *"human uveal melanoma cell lines OCM-1, MUB-2B ... obtained from Cell Resource Center, Peking Union Medical College (PCRC)"* — actively cultured in DMEM + 10% FBS and assayed for USP15/TBX3 expression (Supplementary Fig. 4b).
  - **Actual identity**: **`M14`** (`CVCL_1395`, human cutaneous melanoma, not primary uveal melanoma). Not disclosed in the article XML.
  - **Contextual caveat**: Both `OCM-1` and `M14` harbor `BRAF V600E`, so this does not automatically invalidate BRAF/MAPK mechanistic findings; it is strictly harmonized as **`L2`** (secondary reagent integrity defect, tissue-of-origin misstatement).
  - **Live Crossref status**: **UNRETRACTED**. Has an existing Author Correction (`10.1038/s41467-024-49330-w`, 2024-06-10, `PMC11164983`) which does **not** address `OCM-1`.

## 4. Oligo BLAST Audit Breakdown (All CLEAN)

| PMCID | DOI | Year | Era | Role | Oligos | Breakdown | Verdict |
|---|---|---|---|---|---:|---|---|
| `PMC11096176` | `10.1038/s41467-024-48173-9` | 2024 | SUSTech_China | last_or_senior_author | 38 | 2 shRNA (shUSP15#1/2) + 34 RT-qPCR (incl. 1 benign cap-duplicate mNIS/mNis pair) + 2 cloning primers (KpnI/NheI USP15-F/R) | **CLEAN** |
| `PMC4108196` | `10.1126/scisignal.2004114` | 2013 | JHU_Duke_US | middle_coauthor | 7 | 7 ChIP-qPCR promoter primers (human/mouse p21, PUMA, Bax promoters; genomic DNA) | **CLEAN (ChIP promoter context)** |
| `PMC8080631` | `10.1038/s41467-021-22941-3` | 2021 | SUSTech_China | last_or_senior_author | 4 | 4 ChIP-qPCR primers (Sytl3, Exoc6; genomic DNA) | **CLEAN (ChIP context)** |
| `PMC13562552` | `10.1038/s41467-026-76209-9` | 2026 | SUSTech_China | middle_coauthor | 7 | 7 mouse genotyping primers (C/ebpβ-flox, Rosa26-LSL-LAP1, Albumin-CreERT2) | **CLEAN (genotyping context)** |

## 5. False-Positive Clears & Existing Journal Notices

- **ICLAC v14 FPs cleared**: `PMC12808801` (`ACN` = acetonitrile LC-MS buffer); `PMC12949005` (`YAP` = YAP/TAZ gene symbol).
- **Existing Crossref Notices (0 retractions, 3 corrections/errata)**:
  - `10.1016/j.molcel.2014.02.020` (Mol Cell 2014, JHU_Duke_US, `first_author`): `[{'kind': 'updated-by', 'type': 'erratum', 'label': 'Erratum', 'doi': '10.1016/j.molcel.2020.07.021', 'updated': [[2020, 8, 20]]}]`
  - `10.1073/pnas.1424642112` (Proc Natl Acad Sci U S A 2015, JHU_Duke_US, `first_author`): `[{'kind': 'updated-by', 'type': 'correction', 'label': 'Correction', 'doi': '10.1073/pnas.2019638117', 'updated': [[2020, 10, 26]]}]`
  - `10.1038/s41467-024-48173-9` (Nat Commun 2024, SUSTech_China, `last_or_senior_author`): `[{'kind': 'updated-by', 'type': 'correction', 'label': 'Correction', 'doi': '10.1038/s41467-024-49330-w', 'updated': [[2024, 6, 10]]}]`

## 6. Methodological Limitations

- Springer Nature returned intermittent HTTP 502/503 responses on R1 during ESM probing, limiting automated MOESM retrieval for some Nature-family papers (including seed `10.1038/s41589-025-02005-z` and `PMC8080631` `MOESM4_ESM.zip`).
- 15 of 26 downloaded PMC XMLs were abstract-only/metadata records rather than full-body OA JATS XMLs; all clean rates above use exact scanned denominators.
