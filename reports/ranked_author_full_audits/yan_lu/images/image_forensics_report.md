# Modality 3 — Legal OA Image Forensics Report: Yan Lü (Rank 66)

- **Target Author**: Yan Lü (ORCID `0000-0003-3468-2241`, OpenAlex `A5002413682;A5126971140`)
- **Verified Career Affiliation Timeline**:
  1. **2013–2018**: Shanghai Institute of Endocrinology and Metabolism, Ruijin Hospital, Shanghai Jiao Tong University School of Medicine
  2. **2018–2022**: Department of Endocrinology and Metabolism, Zhongshan Hospital, Fudan University / Key Laboratory of Metabolism and Molecular Medicine (MOE)
  3. **2022–2026**: Institute of Metabolism and Regenerative Medicine / Digestive Endoscopic Center, Shanghai Sixth People's Hospital Affiliated to Shanghai Jiao Tong University School of Medicine

---

## 1. Strict Homonym Disambiguation Denominators

| Stage | Count | Notes |
| --- | ---: | --- |
| Raw EuropePMC merged unique records | **718** | ORCID works API returned 0; OpenAlex API hit HTTP 429; anchored via EuropePMC ORCID tags (14 direct) + strict SJTU/Fudan endocrine/metabolism queries |
| Stage 1 homonyms / non-core rejected | **515** | Missing SJTU/Fudan anchor (307), non-metabolism SJTU domain (133), other institutions (75) |
| Stage 2 strict homonym purge | **96** | Removed Fudan Human Phenome / Evolutionary Biology, Fudan School of Pharmacy, Ruijin Anesthesiology / Hypertension, Ninth People's ENT, Cardiology, Xiamen Univ |
| **Total homonyms purged** | **611** | Enforces 0% unrelated `Yan Lu` contamination |
| **Final strictly verified corpus** | **107** | **69** with PMCID (**62** non-review research articles with PMCID) |

---

## 2. Legal OA Acquisition & Sub-Panel Extraction (R2)

- **Source**: Official AWS `pmc-oa-opendata` S3 bucket (legal OA only; `OMP_NUM_THREADS=4`, 4 workers)
- **Downloaded cleanly**: **63 / 69** papers (`57` native figure images + `6` PDFs; `6` not in PMC OA S3: `PMC9253765`, `PMC9171407`, `PMC8516465`, `PMC6815134`, `PMC4571315`, `PMC4109546`)
- **Total figures extracted**: **428**
- **Total sub-panels segmented**: **2,987**
  - `histology_color`: **468**
  - `western_blot`: **565**
  - `fluorescence`: **104**
  - `chart_or_other`: **1,850**
  - **Total bio-image panels**: **1,137**

---

## 3. 2-Stage CV Screening & Visual `read_file` Gate

- **CV screening runtime**: `225.1 s` on R2 (global 8-dihedral HP-NCC + exhaustive intra-paper RootSIFT/RANSAC with HFlip + cross-paper RootSIFT binary LSH)
- **Raw CV candidates**: **733** intra-paper | **15** cross-paper (14 global dihedral + 1 RootSIFT LSH)
- **Evidence plates generated**: **47** (39 primary + 8 diverse non-`PMC8642450` intra-paper plates)
- **Plates visually inspected locally (`MediaResolution="high"`)**: **18** representative top/diverse plates covering all distinct cross-paper & non-`PMC8642450` hits plus top `PMC8642450` hits

### Verdict: **0 Confirmed Suspicious Image Duplications / Manipulations**

Every high-scoring bio-image candidate (histology, IF, Western blot) resolved to benign/false-positive origins under high-resolution native-DPI visual inspection:
- **White-header / dark-fluorescence edge artifacts** (`plates/CROSS_01_PMC13692983_vs_PMC10755488.jpg`, `CROSS_02`, `CROSS_04`, `CROSS_09`, `CROSS_10`, `CROSS_12`, `CROSS_13`): completely distinct fluorescence fields.
- **Benign Graphical Abstract reproduction** (`plates/INTRA_01_PMC8642450.jpg`): `ga1.jpg` matches `Fig. 1h` schematic.
- **Shared labels / chart / Venn templates** (`plates/INTRA_02_PMC8642450.jpg`, `INTRA_03`, `DIV_01`, `DIV_03`–`DIV_08`): distinct underlying data and distinct Sirius Red liver sections (`DIV_03`).

---

## 4. Notable Neutral / Contextual Findings

1. **Cross-Paper HCC Cohort-Summary Bar Chart Reuse (`CROSS_03` — Neutral / Verify Disclosure)**
   - **Plate**: `plates/CROSS_03_PMC7219269_vs_PMC7332195.jpg`
   - **Paper A**: `PMC7219269` (2020, *Oncoimmunology*, Fig. 1a, DOI `10.1080/2162402x.2020.1746573`, PMID `32426177`)
   - **Paper B**: `PMC7332195` (2020, *Journal for ImmunoTherapy of Cancer*, Fig. 6a, DOI `10.1136/jitc-2019-000501`, PMID `32611686`)
   - **CV Metrics**: RootSIFT LSH, `inliers=63`, `raw_ncc=0.769`, `scale=0.97`
   - **Assessment**: Identical clinical cohort summary bar chart (patient demographics, BCLC/TNM stage, cirrhosis, TB, ALT, ALB, AFP) across two companion 2020 HCC tumor-immunometabolism papers. Flagged neutrally for cross-citation/cohort-disclosure check rather than data fabrication.

2. **Known Prior Publisher Notice in Corpus**
   - `PMC9979082` (2023, *Acta Pharmaceutica Sinica B*, DOI `10.1016/j.apsb.2022.12.015`, PMID `36873171`): Author correction/erratum to `PMC8642450` (2021, *Acta Pharmaceutica Sinica B*, DOI `10.1016/j.apsb.2021.07.006`, PMID `34900533`). No new unaddressed image duplication was observed in `PMC8642450`.
