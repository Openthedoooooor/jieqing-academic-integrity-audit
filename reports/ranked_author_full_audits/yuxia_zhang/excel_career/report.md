# Rank 67: Yuxia Zhang (张玉霞) — Modality 1 Audit Report

**Primary Institution:** Guangzhou Women and Children's Medical Center, Guangzhou Medical University  
**ORCID:** `0000-0003-2715-0925`  
**OpenAlex ID (audited for homonym contamination):** `A5101439500`  
**Modality:** Career Disambiguation + Official Notices + Legal OA Source Data Excel OOXML Forensics  
**Overall Verdict:** **CLEAN (0 verified integrity hits)**

## 1. Career Disambiguation & Homonym Guardrail

ORCID `0000-0003-2715-0925` confirms the following trajectory:
- **Guangzhou Women and Children's Medical Center / Guangzhou Institute of Paediatrics** — Lab head (2016–present)
- **Walter and Eliza Hall Institute of Medical Research (WEHI)** — Research Fellow (2009–2016)
- **University of Cambridge, Department of Pathology** — Research Associate (2007–2009)
- **Chinese Academy of Sciences, Institute of Microbiology** — PhD (2002–2007)

> **OpenAlex Contamination Warning:** OpenAlex `A5101439500` (`works_count=350`) merges homonyms—its `observed_orcids` includes an unrelated ORCID (`0009-0004-4618-4690`) and name variant `Yuxian Zhang`. All disambiguation below is strictly anchored on **ORCID Public API + EuropePMC + PubMed E-utilities + Crossref**.

| Metric | Count |
|---|---:|
| Raw EuropePMC `AUTH:"Yuxia Zhang"` hits | 577 |
| Raw EuropePMC Fudan / Zhongshan Hospital / nursing homonyms | 130 |
| Raw PubMed `"Zhang Yuxia"[Full Author Name]` hits | 499 |
| Raw PubMed Fudan / Zhongshan Hospital / nursing homonyms | 117 |
| Unique deduplicated anchored candidates | 71 |
| **Purged homonyms / unanchored preprints** | **7** |
| Total kept records (incl. 2 notice papers) | 64 |
| **Clean peer-reviewed papers** | **62** |
| — Directly confirmed by ORCID `0000-0003-2715-0925` | 27 |
| — Last / corresponding author role | 12 |
| — First author role | 9 |
| — Middle author role | 40 |
| — Unknown role (pre-2014 single-aff metadata) | 1 |
| OA records with PMCID | 35 |

### Purged Candidates (`n = 7`)
- `10.1007/s00134-026-08626-9` (*Intensive Care Medicine*, 2026) — Zhongshan Hospital of Fudan University (homonym)
- `10.1136/bmjopen-2024-085753` (*BMJ Open*, 2025) — Occupational noise exposure, Guangzhou Twelfth People's Hospital (homonym)
- `10.1016/j.aap.2023.107266` (*Accident Analysis & Prevention*, 2023) — Road injuries, Jinan University (homonym)
- 4 unanchored 2020 bioRxiv/medRxiv preprints (`10.1101/2020.07.23.217703`, `10.1101/2020.03.23.004580`, `10.1101/2020.02.27.20027557`, `10.1101/2020.02.05.20020545`) lacking author-level affiliation or ORCID.

### Seed DOIs Verification
| Seed DOI | Year | Role | Source Data `.xlsx` | Verdict |
|---|---:|---|---:|---|
| `10.1038/s41467-024-50878-w` | 2024 | middle | 13 (inside `MOESM4_ESM.zip`) | CLEAN |
| `10.1038/s41467-025-68104-6` | 2026 | middle | 2 (`MOESM` files) | BENIGN_FALSE_POSITIVE_CLEARED |
| `10.1038/s44161-023-00314-x` | 2023 | last | 2 (`MOESM3`, `MOESM4`) | CLEAN |

## 2. Official Notices Audit (Full Career)

- **Retractions:** **0**
- **Expressions of Concern:** **0**
- **Author Corrections / Errata:** **3** unique papers

| Target DOI | Year | Role | Notice | Source |
|---|---:|---|---|---|
| `10.1038/s41590-024-01846-5` | 2024 | middle | `10.1038/s41590-024-01969-9` / PMID `39251802` | PubMed + Crossref |
| `10.1016/j.jaci.2020.09.003` | 2021 | middle | PMID `34238503` | PubMed |
| `10.1016/j.jaut.2015.12.006` | 2016 | first | `10.1016/j.jaut.2016.04.002` | Crossref |

## 3. Legal OA Source Data Excel OOXML Forensics

| Metric | Count |
|---|---:|
| Clean peer-reviewed papers checked | 62 |
| Nature / Springer / BMC articles checked | 22 |
| EuropePMC PMCID supplementary archives checked | 34 |
| **Valid `.xlsx` workbooks inspected** | **43** |
| Unique DOIs with `.xlsx` Source Data | 9 |
| Total worksheets inspected | 162 |
| Total `<f>` formulas inspected | 72 |
| Total `xl/comments*.xml` / threaded comments | 0 |
| Total hidden sheets | 0 |
| Unique legacy binary `.xls` noted (not OOXML) | 1 (`41598_2026_36052_MOESM1_ESM.xls`) |
| **Verified Excel integrity hits (0% FP)** | **0** |

### Disposition of Raw Automated Flags (0% FP)
1. **`10.1038/s41467-025-68104-6` (`41467_2025_68104_MOESM6_ESM.xlsx`, sheet `Figure 2h`)**:
   - 4 `cell_constant_arithmetic` flags (`G4=F4-0.24225`, `H4=336.02*G4*G4-261.3*G4+13.016`, `G17=F17-0.1046`, `H17=38.907*G17*G17+108.97*G17+3.5047`) → standard blank subtraction and quadratic standard curve equations for ELISA quantification.
   - 10 `exact_duplicate_numeric_columns` flags → `Figure 1a` vs `Supplementary Table 1` (same underlying cohort clinical dataset).
2. **`10.1038/s41590-020-0762-x` (`MOESM5`, `MOESM6`, `MOESM7`, `MOESM9`, `MOESM10`)**:
   - 5 workbook-level `exact_duplicate_numeric_columns` flags → identical single-cell proportion matrices reused across paired complementary sub-panels of the same figure (e.g., `Fig.2c` vs `Fig.2d`, `Fig.7d` vs `Fig.7e`).

## 4. Last / Corresponding Peer-Reviewed Papers (`n = 12`)

| Year | Journal | DOI | Title |
|---:|---|---|---|
| 2026 | Blood | `10.1182/blood.2025032193` | Retinoic acid-driven expansion of CD16hiCD177+ neutrophils mediates steroid-resistant GI-GVHD. |
| 2026 | EMBO molecular medicine | `10.1038/s44321-026-00494-6` | RADX protects against intestinal inflammation by restraining IFI16-mediated innate immunity. |
| 2026 | Scientific reports | `10.1038/s41598-026-36052-w` | ACE2 expression by colonic epithelial cells is associated with viral infection, immunity, and energy metabolis |
| 2026 | Immunity | `10.1016/j.immuni.2025.11.001` | A dysregulated hepcidin-iron axis impairs antiviral immunity and induces lethal liver pathology in neonates. |
| 2025 | BMC genomic data | `10.1186/s12863-025-01306-5` | Correlation of METTL4 genetic variants and severe pneumonia pediatric patients in Southern China. |
| 2024 | Mucosal immunology | `10.1016/j.mucimm.2024.07.005` | PD1<sup>+</sup>CD4<sup>+</sup> T cells promote receptor editing and suppress autoreactivity of CD19<sup>+</sup |
| 2023 | Nature Cardiovascular Research | `10.1038/s44161-023-00314-x` | MCM8-mediated mitophagy protects vascular health in response to nitric oxide signaling in a mouse model of Kaw |
| 2023 | Signal transduction and targeted therapy | `10.1038/s41392-023-01631-0` | P21-activated kinase 1 (PAK1)-mediated cytoskeleton rearrangement promotes SARS-CoV-2 entry and ACE2 autophagi |
| 2020 | Xi bao yu fen zi mian yi xue za zhi = Chinese journal of cellular and molecular immunology | `N/A` | [DDX10 promotes AIM2-inflammasome activation by maintaining AIM2 protein stability]. |
| 2020 | Cell | `10.1016/j.cell.2020.10.048` | Liver Immune Profiling Reveals Pathogenesis and Therapeutics for Biliary Atresia. |
| 2020 | Journal of clinical immunology | `10.1007/s10875-020-00771-0` | Compound Heterozygous Mutations of IL12RB1 in a Patient with Selective Defects in Th17 Differentiation. |
| 2019 | Cell | `10.1016/j.cell.2019.10.027` | Mucosal Profiling of Pediatric-Onset Colitis and IBD Reveals Common Pathogenics and Therapeutic Pathways. |
