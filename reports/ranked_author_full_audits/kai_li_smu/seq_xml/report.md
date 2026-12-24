# Modality 2 Audit Report — Rank 113: Kai Li (李凯, Third Affiliated Hospital of Southern Medical University)

- **ORCID**: `0000-0003-3763-574X`
- **OpenAlex ID**: `A5114021252`
- **Institution Anchor**: Department of Orthopedics / Academy of Orthopedics, Third Affiliated Hospital of Southern Medical University (SMU)
- **Seed DOIs**: `10.1038/s41467-023-41858-7` (Nat Commun 2023, `last+corr 12/12`), `10.1038/s41467-026-68399-z` (Nat Commun 2026, `last+corr 16/16`)
- **Audit Scope**: Primer/siRNA/sgRNA `blastn-short` + OA ESM `.docx/.xlsx/.zip` + PMC JATS XML ICLAC v14 + `statcheck` & clinical/ML math

## 1. Extreme Homonym Firewall & Corpus Denominators

Because **Kai Li (`李凯`)** is an extreme collision name, every candidate record was strictly anchored on ORCID `0000-0003-3763-574X` and/or verified affiliation to **Third Affiliated Hospital of Southern Medical University / Academy of Orthopedics** (with co-author verification where needed).

| Metric | Count |
|---|---:|
| Total unique candidates screened (OpenAlex / ORCID / EuropePMC / strict PubMed) | 55 |
| **Accepted strictly anchored SMU Orthopedics records** | **46** (43 non-notice + 3 correction notices) |
| **Purged homonyms rejected** | **9** (7 SUSTech Biomedical Engineering, 1 Second Hospital Orthopaedic Center, 1 First Affiliated Hospital Pharmacy) |
| Non-notice accepted papers with PMCID | 23 |
| Full-text JATS XMLs fetched & scanned | **20** (3 unavailable) |
| OA ESM files legally fetched via NCBI AWS S3 `pmc-oa-opendata` | **35 readable files across 20 PMCIDs** (fallback after Springer CDN HTTP 502/503) |
| Sequence-bearing papers with extracted oligos | **6** (**4/6 = 66.7% CLEAN**, **2/6 with verified `L1` primer-pair errors**) |
| Unique oligo rows extracted / unique sequences BLASTed | 76 rows / 72 unique seqs |
| ICLAC v14 register loaded (Table 1 / Table 2) | **608** (560 / 48) |
| ICLAC v14 verified hits | **0 / 20 XMLs CLEAN** |
| `statcheck` / `fraction_pct` / `effect_CI` / same-row `F==R` alerts | **0** |

*Note on existing publisher notices (excluded from new unretracted hits)*:
- **Retracted (`middle 2/12`)**: `10.1039/d0ra02661a` (`PMC9053942`, *RSC Adv* 2020; Retraction `10.1039/d3ra90004e`).
- **Corrected (`middle 8/15`)**: `10.1038/s41413-022-00204-1` (`PMC8901653`, *Bone Res* 2022; Correction `10.1038/s41413-023-00276-7`).
- **Double-Corrected (`middle 11/14`)**: `10.1038/s43587-022-00285-x` (*Nat Aging* 2022; Corrections `10.1038/s43587-023-00458-2` and `10.1038/s43587-026-01199-8`; full-text XML not in PMC OA).

*Note on BLAST DB coverage*: Local RefSeq DBs cover **human (254,065 tx)** and **mouse (142,361 tx)** transcripts; rat/rabbit transcripts are not locally indexed.

## 2. Verified `L1` Sequence Integrity Findings (Live Crossref Confirmed Unretracted)

### 2.1 `KL-SMU-M2-001` — 🔴 Priority Investigation (Senior / Co-Corresponding Last Author `16/16`)
- **Paper**: *Targeting Fascin1 maintains chondrocytes phenotype and attenuates osteoarthritis development.* (*Bone Res* 2024; `PMC11374990`, PMID `39231936`, DOI `10.1038/s41413-024-00357-1`)
- **Role & Status**: Kai Li is **last & co-corresponding author (`16/16`, ORCID `0000-0003-3763-574X`)**; live Crossref `updated-by: []` (**UNRETRACTED**).
- **Exact Artifact**: `41413_2024_357_MOESM1_ESM.docx` → **Supplementary Table S5** (*"List of RT-PCR primers"*), **Row 8 (`m-Sox9`)**.
- **Verified Defect**: Row 8 (`m-Sox9`) is an **exact copy-paste duplicate** of Row 7 (`m-DCN`):
  - Forward: `5'-TCTTGGGCTGGACCATTTGAA-3'` → **mouse `Dcn` (`21/21 nt, 0 mismatches`)**, zero hit to `Sox9`.
  - Reverse: `5'-CATCGGTAGGGGCACATAGA-3'` → **mouse `Dcn` (`20/20 nt, 0 mismatches`)**, zero hit to `Sox9`.
- **Calibrated Interpretation**: Reproducible primer-table reporting/copy-paste defect affecting a senior/corresponding paper. Independent verification of original qRT-PCR primer orders is warranted to confirm whether the underlying assay used authentic `Sox9` primers.

### 2.2 `KL-SMU-M2-002` — 🟠 Priority Investigation (Middle Co-Author `3/8`)
- **Paper**: *3D-printed HA15-loaded beta-Tricalcium Phosphate/Poly (Lactic-co-glycolic acid) Bone Tissue Scaffold Promotes Bone Regeneration in Rabbit Radial Defects.* (*Int J Bioprint* 2021; `PMC7875052`, PMID `33585714`, DOI `10.18063/ijb.v7i1.317`)
- **Role & Status**: Kai Li is a **middle co-author (`3/8`)**; live Crossref `updated-by: []` (**UNRETRACTED**).
- **Exact Artifact**: Main-text JATS XML **Table 1** (*"Primer sequences of osteogenic genes"*), **Row 16 (`GAPDH`)**.
- **Verified Defect**: Entire `GAPDH` primer pair matches **human `ACTB` (beta-actin)** with zero hit to `GAPDH`:
  - Forward: `5'-CATGTACGTTGCTATCCAGGC-3'` → **human `ACTB` (`21/21 nt, 0 mismatches`)**, zero hit to `GAPDH`.
  - Reverse: `5'-CTCCTTAATGTCACGCACGAT-3'` → **human `ACTB` (`21/21 nt, 0 mismatches`)**, zero hit to `GAPDH`.
- **Calibrated Interpretation**: Clear housekeeping-gene mislabel (`GAPDH` → `ACTB`) in Table 1. Because Kai Li is a middle co-author (`3/8`) on this biomaterials/rabbit study, attribution should remain strictly proportionate.

## 3. Verified `L2` Ethical / Governance Hygiene Note

- **`KL-SMU-GOV-001` (`PMC11374990`, *Bone Res* 2024, `10.1038/s41413-024-00357-1`, `last+corr 16/16`)**: Supplementary Table S4 (*"Information of osteoarthritis (OA) patients"*) in the public file `41413_2024_357_MOESM1_ESM.docx` publishes **unredacted identifiable clinical records for 18 patients** (full pinyin names, hospital/case IDs, ages, sex, dates, and bed numbers). In strict accordance with ethical hygiene rules, **zero patient names, IDs, or bed numbers are reproduced in this report or accompanying JSON files**. Recommended for publisher de-identification review.

## 4. Seed Papers & Cleared False Positives

- **Seed 1 (`PMC10550997`, `10.1038/s41467-023-41858-7`, *Nat Commun* 2023, `last+corr 12/12`)**: **CLEAN** across Modality 2 (`XML + MOESM4_ESM.xlsx`).
- **Seed 2 (`PMC12909930`, `10.1038/s41467-026-68399-z`, *Nat Commun* 2026, `last+corr 16/16`)**: **CLEAN** across Modality 2 (`XML + MOESM4_ESM.xlsx`).
- **Cleared automated candidates (8 benign FPs)**: `PMC7875052` `OCN` (`Bglap2/Bglap3` synonym), `PMC11374990` `h-Sox9` (prefix), `PMC13631119` `MMP13-F/R` (suffix), `PMC7875052` `si-HSPA5` (prose label misparse), `PMC8901653` `si-Scn1a` & `si-C/EBPalpha` (3' TT overhang exact mouse matches), `PMC6544986` `si-Sirt1` & `shTSC1` (exact mouse/human matches).

## 5. Hygiene Verification

- **Raw server home-directory paths in synced deliverables**: `0`
- **Raw email addresses in synced deliverables**: `0`
- **Raw patient PII in synced deliverables**: `0`
