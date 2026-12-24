# Modality 3 Report: Legal OA Image Forensics — Yun Zhang (张运, Rank 74)

**Institution**: Qilu Hospital of Shandong University (山东大学齐鲁医院) / Key Laboratory of Cardiovascular Remodeling and Function Research  
**ORCID**: `0000-0003-4432-6144` (verified; 3 public works synced)  
**OpenAlex Alert**: `A5100356854` is **heavily polluted with homonyms** (787 works across Qingdao Univ, Jiangsu Univ, Tongji, Oslo, MD Anderson, Fox Chase, UBC, etc.) and was **NOT** used unfiltered.  
**Audit Standard**: 2-Stage CV (`8-dihedral HP-NCC` + `RootSIFT/RANSAC Affine2D`) + Sub-panel Segmentation + Native-DPI Evidence Plates + Mandatory `read_file` Visual Verification Gate (`MediaResolution="high"`).

---

## 1. Exact Clean Denominators

| Stage | Count | Notes |
|---|---:|---|
| Raw unique PubMed candidate PMIDs | 648 | Strict `Zhang Yun` + Qilu / CV Remodeling Lab / SDU Cardiology + ORCID seed |
| Homonyms purged | **161** | Non-Qilu=`148`, Qilu non-cardio=`4`, Qilu unclear dept=`8`, non-exact forename=`1` |
| Notice articles segregated | **16** | Published Erratum / Corrigendum / Correction notices |
| **Verified primary articles** | **471** | Roles: first=`2`, second_last=`140`, last=`165`, middle=`164` |
| `shared_with_yuguo_chen` (career / PMCID) | **48 / 15** | Cross-tagged by coauthor name + Yuguo Chen ledger |
| Existing Retractions / `ErratumIn` / `EOC` | **3 / 28 / 0** | All 3 retracted papers are non-PMCID subscription papers |
| Verified primary articles with PMCID | **184** | Span **2007–2026** (first=`1`, second_last=`58`, last=`57`, middle=`68`) |
| **Legal OA figure packages downloaded (AWS `pmc-oa-opendata` S3)** | **135 / 184** | 49 unavailable in legal OA S3/PDF; **13/17** `ErratumIn` PMCIDs; **11/15** `shared_with_yuguo_chen` |
| Native-DPI figures extracted | **893** | Publisher-native JPG/PNG/TIF |
| Atomic sub-panels segmented & screened | **4,573** | `histology_color=415`, `fluorescence=373`, `echo_dark=71`, `western_blot=728`, `chart_or_other=2,986` |
| Pairs screened | `123,677` intra-panel + `3,157` intra-whole-fig + `978` cross-paper HP-NCC≥0.65 | 1,587 bio panels in cross-paper matrix |
| **Evidence plates visually inspected via `read_file`** | **28 / 28** | 18 intra-paper + 10 cross-paper at `MediaResolution="high"` |
| **Confirmed new unretracted `L1` image hit** | **1 / 135** | **`PMC2274987`** (*J Clin Biochem Nutr* 2007, `second_last`, `shared_yc=False`) |
| Low-severity undisclosed shared control (`L3`, non-`L1`) | **1 / 135** | **`PMC4177720`** (*Nanoscale Res Lett* 2014, `middle`, `shared_yc=False`) |
| Benign false positives (after visual gate) | **25 / 28** | 15 intra-paper + 10 cross-paper |

---

## 2. Visually Confirmed Findings

### `L1` — Confirmed Unretracted Intra-Paper Image Duplication (Distinct Antibodies)
- **`INTRA #01` — `PMC2274987`** (`PMID 18392099`, `DOI 10.3164/jcbn.2007008`, *Journal of Clinical Biochemistry and Nutrition* **2007**, **second_last author**, `shared_with_yuguo_chen=False`):
  - **Title**: *"Involvement of Endoplasmic Reticulum Stress in Myocardial Apoptosis of Streptozocin-Induced Diabetic Rats"*
  - **Authors**: Zhenhua Li, Tao Zhang, Hongyan Dai, Guanghui Liu, Haibin Wang, Yingying Sun, **Yun Zhang**, Zhiming Ge.
  - **Duplicated Pair**: **`Fig. 2G`** (`normal heart: Grp78 IHC`) vs **`Fig. 2J`** (`normal heart: Caspase12 IHC`).
  - **Quantitative Verification**: Identical `370×494` pixel resolution, **`1,042` RANSAC inliers**, `scale=1.000`, interior Pearson **`r = 0.9894`**, interior MAE = **`3.91 / 255`**, median = **`3.00 / 255`**, `75.27%` of pixels within ±5 gray levels (pure JPEG re-compression). The 4× amplified Inferno difference map is **solid black** across the entire micrograph except for the `"G"` vs `"J"` corner label.
  - **Live Status**: **UNRETRACTED, no erratum/correction** on PubMed (`CommentsCorrections=[]`) or Crossref (`updated-by=None`).
  - **Cross-Reference to Existing Retraction**: A nearly identically titled paper by the group in *The Journal of Endocrinology* (**`PMID 18310452`**, 2008, `10.1677/JOE-07-0230`) was **retracted in 2010** (`RetractionIn PMID 20841365`, `10.1677/JOE-07-0230r`). The 2007 *J Clin Biochem Nutr* paper (`PMC2274987`) remains unretracted.
  - **Plate**: [plate_intra_01_PMC2274987.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yun_zhang/images/plates/plate_intra_01_PMC2274987.jpg)

### `L3` — Undisclosed Shared Control Column (Segregated from `L1`)
- **`INTRA #14` & `#11` — `PMC4177720`** (`DOI 10.1186/1556-276X-9-461`, *Nanoscale Research Letters* **2014**, **middle author**, `shared_with_yuguo_chen=False`):
  - **Observation**: Untreated `Normal` control column appears visually shared between **Fig. 5 vs Fig. 6** (`MNPs@Gly` vs `MNPs@Lys` on BMSCs; top-left box Pearson `r=0.9210`) and **Fig. 7 vs Fig. 8** (`MNPs@Gly` vs `MNPs@Lys` on macrophages; top-left box Pearson `r=0.9229`), without explicit disclosure in captions.
  - **Fairness Assessment**: Segregated as **low-severity undisclosed shared control (`L3`)**, not `L1` fabrication.
  - **Plates**: [plate_intra_14_PMC4177720.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yun_zhang/images/plates/plate_intra_14_PMC4177720.jpg), [plate_intra_11_PMC4177720.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/yun_zhang/images/plates/plate_intra_11_PMC4177720.jpg)

---

## 3. Benign False Positives (25 / 28 Inspected Plates)
- **Cross-paper (`CROSS #01`–`#10`, 10/10 benign)**: Generic bar charts (`BUN` vs `ac-FoxO1`, green/blue bars), distinct IF plaques matching on dark-background grid/border contrast (`inl=0`), and distinct VSMC grids.
- **Intra-paper (15/18 benign)**:
  - `INTRA #02` (`PMC12214942`): 6-mo vs 3-mo scatter/dot plots.
  - `INTRA #03, #10, #12, #13, #16, #17` (`PMC3653917`, `shared_yc=True`): Distinct Ang-(1-7) clinical scatter plots.
  - `INTRA #04` (`PMC7642202`): Distinct Hypoxia vs Reoxygenation Western blots sharing labels.
  - `INTRA #05, #08` (`PMC3891766`, `has_erratum=True`): Distinct bar charts (`Cav-2` vs `Cav-3`) and distinct Smad blots (`siRNA-cav` vs `CSD`).
  - `INTRA #06` (`PMC3899365`): Distinct `CD36` vs `LOX-1` bar charts.
  - `INTRA #07` (`PMC3798687`): Distinct strain echocardiography panels (`A` vs `B`).
  - `INTRA #09` (`PMC7214158`, `shared_yc=True`): Distinct coronary CT panels.
  - `INTRA #15` (`PMC11480360`): Distinct `E0771` vs `B16F10` echo panels.
  - `INTRA #18` (`PMC4395198`): Distinct `PPARα` vs `LXRα` bar charts.

---

## 4. Existing Retractions (Non-PMCID, Segregated)
1. **`PMID 27620491`** (2016) — WITHDRAWN: *Protective role of activin receptor-like kinase 7 gene silencing*
2. **`PMID 21327539`** (2011) — Retracted: *Ginsenoside-Rg1 enhances angiogenesis and ameliorates ventricular remodeling*
3. **`PMID 18310452`** (2008, `10.1677/JOE-07-0230`) — Retracted in 2010 (`PMID 20841365`, `10.1677/JOE-07-0230r`): *Endoplasmic reticulum stress is involved in myocardial apoptosis of streptozocin-induced diabetic rats* (nearly identical title to unretracted `PMC2274987`).

---

## 5. Scope Caveats
- 49 of 184 verified PMCID papers did not expose loose native figures in official AWS `pmc-oa-opendata` S3.
- 287 of 471 career articles lack PMCIDs (subscription-only journals).
- Findings apply strictly to the **135 legally accessible OA S3 figure packages** (893 native-DPI figures, 4,573 sub-panels).
