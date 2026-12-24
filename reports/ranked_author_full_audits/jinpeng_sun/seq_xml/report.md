# Full-Career Legal OA Seq/XML Forensics Audit — Jin-Peng Sun (孙金鹏)

- **Rank / Batch**: Rank #15 (Batch 3)
- **ORCID**: `0000-0003-3572-1580` | **OpenAlex ID**: `A5100663030`
- **Institution**: Shandong University / Peking University (GPCR biology & structural pharmacology)
- **Scope**: 100% legal open-access PMC/EuropePMC JATS XML full texts + supplementary oligo tables (`.xlsx`/`.docx`/`.csv`/`.tsv`) + fast local RefSeq RNA (`hg38`, `mm39`, `rat` + `chrM`) and genomic (`hg38`, `mm39`) BLAST + targeted online NCBI QBLAST for unresolved apparent mismatches + full ICLAC v14 Table-1 body scan + closed-form `OR/HR/RR` table math audit + live PubMed/Crossref notice check.

---

## 1. Executive Summary

| Modality | Denominator | Confirmed `L1` | Harmonized `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| **Primer / siRNA / shRNA / sgRNA BLAST + ESM** | 18 oligo-bearing papers (135 entries / 130 unique) | **1** (`PMC12206920`, *STTT* 2025) | 0 | **17/18 (94.4%)** |
| **ICLAC v14 Table-1 (Body-only + Hyphenless)** | 71 OA XML papers | 0 | **1** (`PMC7701510`, *JCMM* 2020) | **70/71 (98.6%)** |
| **Closed-Form `OR/HR/RR` Table Math** | 71 OA XML papers | 0 | 0 | **71/71 (100.0%)** |
| **Live Retraction / EOC Notices** | 74 DOIs / 74 PMIDs (71 OA + 3 non-OA seeds) | 0 retractions | 0 EOCs | 4 papers with Erratum/Correction |
| **Overall OA XML Cohort** | **71 OA XML papers** | **1** | **1** | **69/71 (97.2%)** |

> **Prior Seed Context**: All `4/4` prior Source Data Excel seed DOIs (`10.1038/s41467-024-54305-y`, `10.1038/s41586-025-08792-8`, `10.1038/s41589-022-01084-6`, `10.1038/s41589-023-01456-6`) were verified inside the corpus. Only `1/4` (`10.1038/s41467-024-54305-y`, `PMC11589576`) had legal OA JATS XML and it had **0** seq/xml/ICLAC/math anomalies.

---

## 2. Disambiguation & OA XML Harvest

- **Confirmed unique career papers**: **208** (`2002–2026`); **16** homonyms/unrelated works purged.
- **Disambiguation basis**: `forename_plus_sdu_pku_gpcr` (`112`), `orcid_exact` (`51`), `openalex_orcid_or_id` (`28`), `openalex_only_orcid` (`13`), `seed_doi_verified` (`4`).
- **Role distribution (all 208)**: `middle` `71`, `corresponding` `69`, `last/corresponding` `56`, `last` `8`, `first` `4`.
- **OA JATS XML harvest**: `92` unique PMCIDs → **`71/92` (77.2%)** valid full-body JATS XMLs (`2011–2026`, `0` parse errors).
  - Role distribution (71 OA XMLs): `middle` `27`, `corresponding` `24`, `last/corresponding` `20`.
- **Supplementary oligo tables**: `147` candidate links discovered → `61` fetched → **`54` supplementary oligos extracted** (plus `82` from XML tables/inline text → `135` deduplicated entries / `130` unique sequences across `18` papers).

---

## 3. Confirmed Findings (Zero-FP Raw-Artifact Verified)

### 3.1 `L1` — Wrong-Target Cross-Row Copy-Paste Reverse Primer (`PMC12206920`)
- **Paper**: *The mechanosensitive adhesion G protein-coupled receptor 133 (GPR133/ADGRD1) enhances bone formation.* (*Signal Transduction and Targeted Therapy*, 2025)
- **Identifiers**: DOI `10.1038/s41392-025-02291-y` | PMID `40583059` | PMCID `PMC12206920`
- **Role**: **`corresponding`** | **Live Status**: **UNRETRACTED** (no erratum/correction)
- **Source Artifact**: `41392_2025_2291_MOESM1_ESM.docx` (supplementary primer table)
- **Verbatim Table Rows**:
  ```text
  Wnt3a | GAACCGTCACAACAATGAGG | GCATTCCTTGATGCCTGTCT
  Wnt5a | CCAACTGGCAGGACTTTCTC | GCATTCCTTGATGCCTGTCT
  ```
- **Local RefSeq RNA BLAST Verification**:
  - `Wnt3a-F` (`GAACCGTCACAACAATGAGG`): **20/20 (0 mm)** match to *Mus musculus* `Wnt3a` (`NM_009522.3`, pos `655–674`, `+` strand).
  - `Wnt3a-R` (**published**: `GCATTCCTTGATGCCTGTCT`): **No hit to `Wnt3a` (`NM_009522.3`)**; **20/20 (0 mm)** exact match to *Mus musculus* **`Wnt5a`** (`NM_009524.4`, pos `948–929`, `−` strand; `NM_001256224.2`, pos `325–306`, `−` strand).
  - `Wnt5a-F` (`CCAACTGGCAGGACTTTCTC`): **20/20 (0 mm)** match to *Mus musculus* `Wnt5a` (`NM_009524.4`, pos `846–865`, `+` strand).
  - `Wnt5a-R` (`GCATTCCTTGATGCCTGTCT`): **20/20 (0 mm)** match to *Mus musculus* `Wnt5a` (`NM_009524.4`, pos `948–929`, `−` strand; expected `103 bp` amplicon).
- **Assessment**: The published `Wnt3a` reverse primer is a verbatim duplicate of the adjacent `Wnt5a` reverse primer. Because `Wnt3a` (mouse chr11) and `Wnt5a` (mouse chr14) are on different chromosomes, the published `Wnt3a` qPCR pair is biologically non-functional. This is an irrefutable supplementary-table reporting anomaly (consistent with copy-paste error or documentation flaw; bench intent cannot be inferred without raw notebooks and melt curves).
- **Minor `L3` Notes in Same Supplementary DOCX** (NOT inflated to `L1`):
  - `Csk` (`CCAGTGGGAGCTATGGAAGA` / `AAGTGGTTCATGGCCAGTTC`): both match *Mus musculus* `Ctsk` (cathepsin K, `NM_007802.4`) **20/20 (0 mm)** — clear 1-letter label typo (`Csk` vs `Ctsk`).
  - `Dkk1-F` (`GCCTCCGATCATCAGACGGT`): bases `1–17` match *Mus musculus* `Dkk1` (`NM_010051.3`, pos `701–717`, `+` strand) at **100% identity** (`17/20`), with a trailing 3-nt mismatch (`GGT`); `Dkk1-R` (`GCAGGTGTGGAGCCTAGAAG`) matches `NM_010051.3` **20/20 (0 mm)**.

### 3.2 `L2` — Undisclosed ICLAC v14 Table-1 Misidentified Cell Line (`PMC7701510`, `DEMOTE_TO_L2`)
- **Paper**: *Identification of HN252 as a potent inhibitor of protein phosphatase PPM1B.* (*Journal of Cellular and Molecular Medicine*, 2020)
- **Identifiers**: DOI `10.1111/jcmm.15975` | PMID `33048454` | PMCID `PMC7701510`
- **Role**: **`middle`** | **Live Status**: **UNRETRACTED** (no erratum/correction)
- **Finding**: Hyphenless mention of **`HL7702`** (`HL-7702 / L-02`, HeLa-contaminated, ICLAC v14 Table-1) in Section 2.2 (*Cell culture*): `"HL7702, COS7, PC-3 and HCT116 cells were purchased from the Cell Bank of the Shanghai Institute..."` with **no disclosure** of contamination/misidentification. Strictly harmonized as **`L2` (`DEMOTE_TO_L2`)**.

---

## 4. Benign Exclusions & False-Positive Acquittals (0% FP Gate)

- **BLAST Mismatch Candidates (`32` flagged → `31` benign excluded + `1` minor `L3` note)**:
  - `15` site-directed mutagenesis primers targeting human `AGTR1` (`PMC8342441`, *Nat Commun* 2021: `G1.49L`, `N3.35A`, `K5.42A`, `Y5.58A`, `W5.62A`, `N7.49A`, `Y7.53I/A`, `F7.55W`).
  - `4` `Adgrg2` cloning primers with 5' XhoI/EcoRI restriction-site overhangs (`PMC7948503`, `PMC5839696`).
  - `5` commercial scrambled negative-control siRNAs / `shLuc` (`PMC8885854`, `PMC7701510`, `PMC5839696`; confirmed via NCBI QBLAST).
  - `4` `Cre` transgene / engineered KO allele genotyping primers (`PMC12206920`, `PMC8242186`, `PMC6584724`, `PMC5839696`).
  - `3` display-library / FLAG-tag / SELEX aptamer oligos (`PMC13405261`, `PMC6675908`, `PMC3988186`).
  - `1` minor 3'-end 3-nt mismatch (`Dkk1-F`, `PMC12206920`, kept as `L3` note).
  - **`0` verbatim `F == R` duplicates** and **`0` NC hijacks**.
- **ICLAC v14 Raw Hits (`7` flagged → `6` acquitted regex FPs + `1` true `L2`)**:
  - All `6` false positives (`PMC13715693`, `PMC13345904`, `PMC12248284`, `PMC12287439`, `PMC8298471`, `PMC4569848`) matched `ICLAC-00063` (`HEK`) inside legitimate **`HEK 293` / `HEK 293T`** cell names.
- **Closed-Form `OR/HR/RR` Table Math**: `0` flags across `71/71` OA XML papers.

---

## 5. Live Notice Check (PubMed + Crossref, `74` DOIs / `74` PMIDs)

- **Retractions**: `0`
- **Expressions of Concern (EOCs)**: `0`
- **Original papers with Erratum/Correction (`4`)**:
  1. `10.1002/advs.202310120` (`PMC11187927`, *Adv Sci* 2024) — erratum `10.1002/advs.202416290`
  2. `10.1039/d1sc02653d` (`PMC8261736`, *Chem Sci* 2021) — erratum `10.1039/d1sc90143e` (`PMC8293806`)
  3. `10.7554/elife.33432` (`PMC5839696`, *eLife* 2018) — erratum `10.7554/eLife.110882` (`PMC12875608`, Feb 2026)
  4. `10.1111/jnc.12463` (`PMC3947313`, *J Neurochem* 2014) — erratum `10.1111/jnc.13211`
- **Preprint update link (`1`, non-erratum)**: `10.1038/s41586-026-10539-y` (`PMC13345904`, *Nature* 2026) → `UpdateOf` bioRxiv `10.1101/2025.04.05.647240`.
