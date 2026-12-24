# Modality 2 Audit Report — Rank 52: Xuliang Deng (邓旭亮)

- **ORCID:** `0000-0003-1838-6274`
- **OpenAlex ID:** `A5083899273`
- **Primary Affiliation:** School & Hospital of Stomatology, Peking University
- **Audit Scope:** Oligonucleotide BLAST (JATS XML + ESM `.docx/.xlsx` vs local human/mouse transcripts & NCBI `refseq_rna` QBLAST incl. rat), ICLAC v14 Table-1 (`L2`), and closed-form clinical/ML math & `statcheck` (`scipy 1.16.3`).

## 1. Corpus & Denominators

| Metric | Count |
|---|---:|
| Verified career works (disambiguated via ORCID + EuropePMC + PubMed) | **211** |
| Year range | `2005-2026` |
| Verified works with PMCID | **92** |
| Full-text JATS XML fetched & scanned | **84** |
| XML unavailable (embargo/publisher/timeout) | 8 |
| ESM files discovered / downloaded & scanned | 40 / **11** |
| Papers with extracted oligos (XML + `.xlsx` + `.docx`) | **21** |
| Total oligo instances audited (`xml_table`: 168, `xml_text`: 61, `esm_xlsx`: 84, `esm_docx`: 44) | **357** |
| Unique XML/XLSX oligo sequences | 311 |
| ICLAC v14 Table-1 records / compiled patterns | 560 / 677 |
| ICLAC v14 raw candidates / **confirmed `L2` papers** | 14 / **0** |
| Closed-form math (`scipy=True`): `statcheck` / ratio CIs / table % issues | 0 (n=0) / 0 (n=6) / 0 (n=0) |

## 2. Known Seed Papers

| DOI | PMCID | XML Audited | Modality 2 Verdict |
|---|---|---|---|
| `10.1038/s41392-026-02912-0` | `PMC13429629` | True | **CLEAN** |
| `10.1038/s41467-023-39744-3` (shared w/ R22 Lili Chen) | `PMC10333320` | True | **CLEAN** (`Gapdh` R 21/21 rat `NM_017008`; `Sp7` R 22/22 rat `Sp7`) |
| `10.1038/s41467-024-54576-5` | `PMC11585591` | True | **CLEAN** |

## 3. Confirmed Findings

### 3.1 Confirmed `L1` — Wrong-Gene Primer Sequence (`PMC8132063`)
- **Paper:** *Advanced Science* (2021), DOI `10.1002/advs.202004000` — *"The Dynamic Counterbalance of RAC1-YAP/OB-Cadherin Coordinates Tissue Spreading with Stem Cell Fate Patterning"*
- **Author Role:** **Corresponding Last Author** (9/9, co-corresponding with Yan Wei 8/9).
- **Location:** Table 1 (header mislabeled `"Reward sequence (5'-3')"`).
- **Declared Gene:** `BMP2`
  - Forward (`AACAATGGCATGATTAGTGG`, 20 nt): `20/20` exact match to `NM_001200` (*Homo sapiens* `BMP2`) on the **minus** strand (`E = 0.0384`).
  - Reverse (`CAGACGGGAGTTTCTCCTCGGACGT`, 25 nt): **`21/25`** (**exact `21/21` contiguous prefix, `q=1-21`, plus strand, `E = 0.0110`**) matches **`COL1A1`** (`NM_000088` human / `NM_007742` mouse), with an extra 4-nt 3' tail `ACGT`. Zero significant hits to `BMP2` in human, mouse, or rat RefSeq RNA.
- **Verdict:** **Confirmed `L1` wrong-gene primer** (cannot amplify `BMP2` as published).

### 3.2 Table-Label Row-Shift Error — Non-Fabricated (`PMC7255019`)
- **Paper:** *Theranostics* (2020), DOI `10.7150/thno.44113` — *"Depletion of the diabetic gut microbiota resistance enhances stem cells therapy in type 1 diabetes mellitus"*
- **Author Role:** Middle Author (5/11, non-corresponding; co-corresponding: E Xiao, Yi Zhang).
- **Evidence:** In Table 1, the label `m-TRPM4` is shifted 1 row up onto `m-C1GalT1`'s Reverse primer (`CAACATAGTGAAAAGAAACTGCGATA`, `25/26` minus-strand mouse `C1galt1` `NM_052993`, `E = 0.00090`). The true `m-TRPM4` Forward (`ACCGAGTGGAACAGTGATGAG`, `21/21` plus `Trpm4`) and Reverse (`CCAAGAGCGGGTAACGAGAC`, `20/20` minus `NM_175130` mouse `Trpm4`) sit directly below with blank gene cells. `m-Mucin2` also lists `"Reverse"` twice.
- **Verdict:** Non-fabricated formatting/row-label shift (excluded from `L1` count).

### 3.3 Unverified `GAPDH` Primer Discrepancy (`PMC8655180`)
- **Paper:** *Advanced Science* (2021), DOI `10.1002/advs.202101562` — *"Cell Membrane Vesicles with Enriched CXCR4 Display Enhances Their Targeted Delivery as Drug Carriers to Inflammatory Sites"*
- **Author Role:** **Corresponding Last Author** (13/13, co-corresponding with Bin Xia 12/13).
- **Evidence:** `GAPDH` F (`CCTCGTCCCGTAGACAATG`, 19 nt) hits mouse `Gapdh` (`NM_001289726`) at `17/19` (`q=1-17` plus, `E = 1.63`, likely 2-nt 3' typo/truncation). `GAPDH` R (`TGAGGTCGAAGGGGTCGT`, 18 nt) has **0** significant matches to human/mouse/rat `GAPDH` (best HMR hit `16/18` rat `Speg`, `E = 5.69`).
- **Verdict:** Conservative classification as unverified sequence discrepancy (possible transcription typo; excluded from `L1` wrong-species count, warrants corrigendum).

## 4. Notable Ruled-Out Candidates (Zero False Positives)
- `PMC10333320` (`10.1038/s41467-023-39744-3`): `Gapdh` R (`21/21` rat `NM_017008`) & `Sp7` R (`22/22` rat `Sp7`).
- `PMC4466496` (`10.1155/2015/507154`): `OCN` R (`21/21` rat `Bglap` `NM_013414`) & `BMP-2` F (`20/21` mouse/rat `Bmp2`, benign 1-nt mismatch).
- `PMC12442636`: Rat primers (`Gapdh` `19/19`, `Bmp2` `17/17`, `Runx2` `18/18`).
- `PMC8132063`: `YAP` F (`21/21` rat `Yap1`).
- `PMC11003965` & `PMC11107107`: shRNA 21-nt stems match `EFNB2` (`21/21`) and `HTRA3` (`21/21`).
- `PMC13351030` (`41368_2026_451_MOESM1_ESM.docx`): `44/44` exact human/mouse matches.
- **ICLAC v14 Table-1:** All `14/14` raw hits ruled out (`11× YAP` Hippo-pathway protein, `1× CMP` common myeloid progenitors, `1× HEK` authentic HEK 293T, `1× HCE` in References title).
