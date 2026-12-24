# Modality 2 Audit Report — Rank 126: Wei Jiang (蒋卫)

- **ORCID**: `0000-0002-6463-7356`
- **OpenAlex**: `A5100698474` *(heavily conflated across 150 works; strictly excluded via homonym firewall)*
- **Verified Career Eras**:
  1. Peking University, College of Life Sciences / Dept. of Cell Biology & Genetics (`2001–2010`, B.S. & Ph.D.)
  2. HHMI – University of North Carolina at Chapel Hill, Lineberger Comprehensive Cancer Center (`2011–2012`, Postdoc)
  3. HHMI – Harvard Medical School / Boston Children's Hospital (`2012–2015`, Research Fellow)
  4. Wuhan University, Medical Research Institute, School of Medicine (`2015–present`, Professor)
  5. Nanchang University, Institute of Biomedical Innovation (`2025/2026–present`, PI / Professor)
- **Seed Papers**:
  - `10.1038/s41467-022-32295-z` (`PMC9357003`, 2022, *Nature Communications*, `last_or_corr`) — **CLEAN (`0` L1, `0` L2, Crossref `updated_by: None`)**
  - `10.1038/s41467-024-54151-y` (`PMC11557932`, 2024, *Nature Communications*, `last_or_corr`) — **CLEAN (`0` L1, `0` L2, Crossref `updated_by: None`)**

---

## Executive Verdict

- **Confirmed Hard-Core `L1`**: **0** (`0` BLAST oligo fabrication/mismatch errors, `0` `statcheck`/math errors, `0` retractions)
- **Confirmed Undisclosed `L2`**: **2** — **both are middle-author bladder cancer collaborations** using ICLAC Table-1 cell line **`EJ` (`ICLAC-00080` → contaminated by `T-24`)**:
  - `PMC5078845` (`10.1038/srep35783`, 2016, *Scientific Reports*, `middle`) — used `EJ` alongside `T24` with no contamination disclosure.
  - `PMC5560147` (`10.7150/jca.19967`, 2017, *Journal of Cancer*, `middle`) — purchased `EJ` (`Procell Cat. #CL-0274`) with no contamination disclosure.
- **Fair Attribution Credit**:
  - **`0` L1 / `0` L2** across all **25** `first` or `last_or_corr` OA PMC papers led by Wei Jiang's own stem-cell / endoderm / epigenetics group.
  - In a third middle-author bladder cancer paper (`PMC5632854`, `10.1155/2017/3781904`, 2017, *BioMed Research International*), the authors **explicitly disclosed `EJ` T-24 contamination inline** citing ICLAC; credited as compliant rather than scored as an undisclosed `L2`.

---

## Clean Denominators & Coverage

| Metric | Count |
| --- | ---: |
| Candidate PMIDs screened (strict ORCID + targeted era queries) | 404 |
| Homonyms rejected by firewall | 334 |
| Verified career papers (`2005–2027`) | 70 |
| Verified retracted papers | 0 |
| Era split (all 70): WHU / BCH-Harvard / NCU / PKU / ORCID-other | 53 / 4 / 4 / 3 / 6 |
| Role split (all 70): `first` / `last_or_corr` / `middle` | 6 / 32 / 32 |
| OA PMC JATS XMLs audited (`2009–2027`, 0 failed) | 42 |
| Role split (42 PMC): `first` / `last_or_corr` / `middle` | 3 / 22 / 17 |
| Papers with ESM files downloaded (AWS S3 `pmc-oa-opendata`) | 18 |
| ESM files downloaded / skipped (`PMC7721200` NIHMS absent from S3) | 44 / 3 |
| Inner `.docx` / `.xlsx` files parsed | 8 / 30 |
| Papers with extracted nucleic-acid oligos | 14 |
| Unique `(pmcid, seq)` oligos BLASTed (`human_transcripts` & `mouse_transcripts`) | 396 |
| BLAST raw: Exact / 1mm / 2–3mm / No-hit | 340 / 8 / 15 / 33 |
| BLAST review candidates adjudicated benign | 48 / 48 |
| ICLAC v14 entries / T1 patterns / T2 patterns | 608 / 705 / 62 |
| ICLAC raw papers: T1 / T2 | 15 / 2 |
| Math checks run (`ml_metric`) / raw findings | 29 / 0 |

---

## Detailed Adjudication Notes

### 1. Confirmed Undisclosed Table-1 ICLAC v14 `L2` Hits (2, both `middle` author)
1. **`PMC5078845` (`10.1038/srep35783`, 2016, *Scientific Reports*, `middle`, Crossref `updated_by: None`)**: Primary experimental use of `EJ` (`ICLAC-00080` → `T-24`, 25 mentions) alongside `T24` itself (`5637, EJ and T24`) with zero disclosure of cross-contamination or STR profiling.
2. **`PMC5560147` (`10.7150/jca.19967`, 2017, *Journal of Cancer*, `middle`, Crossref `updated_by: None`)**: Primary experimental use of `EJ` (`Procell Cat. #CL-0274`, 24 mentions) alongside `T24` and `UM-UC-3` with zero disclosure of `T-24` contamination.

### 2. Credited Disclosure & Table-2 Informational Note
- **`PMC5632854` (`10.1155/2017/3781904`, 2017, *BioMed Research International*, `middle`)**: Explicitly discloses inline: *"EJ (contaminated by T24 as per 'http://iclac.org/databases/cross-contaminations/')"* (15 mentions). Not scored as undisclosed `L2`.
- **`PMC9377153` (`10.1002/ctm2.1008`, 2022, *Clinical and Translational Medicine*, `middle`)**: Uses Table-2 line `RT4` (`ICLAC-00106`, authentic stock known; supplied by Cell Bank, CAS). Informational `L3` only.

### 3. BLAST Review Candidates (`48/48` Adjudicated Benign)
All `48` `MISMATCH_ONLY_2_3MM` / `NO_HIT_HM_REFSEQ` oligos were verified benign after inspecting full XML/ESM context:
- **`PMC6185914` (18)**: `CIRBP`/`PTGIS` cloning primers w/ restriction overhangs, `siCIRBP` (19/19 + `TT`), NC scramble, and Supplementary Table S3 **`PTGIS` promoter primers** (Primers 1–7).
- **`PMC10124006` (9)**: `shC` control, `HIDEN-g1/g2` sgRNAs, `HIDEN 1326` & `IMP1 314` **genomic genotyping primers**, `5'/3'-RACE GSP1/GSP2` w/ 15-nt In-Fusion tags, and `HIDEN-1045` EcoRI/SpeI cloning primers.
- **`PMC7486217` (6)**: `shControl` + Table S5 `GATA6-P1/P2/P3` & unbound control ChIP/promoter primers.
- **`PMC6385263` (6)**: `miR-15b`/`miR-322` WT & seed-mutant mimics + `si-mFAM3B-2`.
- **`PMC5632854` (4)**: NC scramble pair + `SIRT1 si-2` (19/19 + `TT`).
- **`PMC8455897` (3)**: `KDM6A-EXON10` & `KDM6B-EXON4/6` CRISPR genotyping primers.
- **`PMC8802056` (1)**: Negative-control scramble siRNA.
- **`PMC11557932` (1)**: CRISPR knock-in genomic sgRNA.

### 4. Published Errata / Corrigenda (Non-Retraction)
- `10.1016/j.canlet.2017.11.015` (`middle`): Corrigendum `10.1016/j.canlet.2021.11.013`
- `10.1016/j.stemcr.2021.06.001` (`PMC8282469`, `last_or_corr`): Erratum `10.1016/j.stemcr.2021.07.019`
- `10.1186/s13619-022-00125-8` (`PMC9339430`, `last_or_corr`): Correction `10.1186/s13619-022-00134-7` (`PMC9395553`)

*Privacy & hygiene verified: `0` server filesystem paths and `0` raw email addresses in all deliverables.*
