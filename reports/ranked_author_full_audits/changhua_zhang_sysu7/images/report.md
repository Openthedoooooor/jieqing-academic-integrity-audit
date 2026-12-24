# Modality 3 Image Forensics Report — Changhua Zhang (`张常华`, SYSU 7th Hospital)

- **Rank**: 149 (`overall_rank`: 151)
- **Canonical Identity**: Changhua Zhang (`张常华`), Center for Digestive Disease / Department of Gastrointestinal Surgery, The Seventh Affiliated Hospital of Sun Yat-sen University (Shenzhen; formerly First Affiliated Hospital of SYSU, Guangzhou)
- **Identifiers**: ORCID `0000-0003-4358-4096` | OpenAlex `A5032361140`
- **Seeds Audited (Shared with R143 Axel Behrens)**:
  - `10.1038/s41586-024-07620-9` (`PMC11254748`, *Nature* 2024) — **Downloaded & CLEAN**
  - `10.1038/s41586-025-09574-y` (`PMC12675285`, *Nature* 2025) — **Downloaded & CLEAN**
- **Overall Modality 3 Verdict**: **CLEAN (0 confirmed new image-duplication/manipulation findings after mandatory high-resolution visual inspection; 0% false positives; 0 confirmed evidence plates retained).**

## 1. Corpus Construction & Two-Pass Homonym Firewall

- **Total unique PubMed candidates**: 348 (OpenAlex `A5032361140` contributed 0 additional works)
- **Pass 1 purged homonyms**: 116 (`non_sysu_homonym`: 60, `non_gi_oncology_topic`: 27, `insufficient_disambiguation`: 28, `author_not_changhua_zhang`: 1)
- **Pass 2 purged non-GI `initial_match` homonyms**: 13 (primarily *Changlin Zhang*, Dept. of Gynecology, SYSU 7th Hospital, plus 1 SYSU Cancer Center homonym: `PMC7288919`, `PMC7545719`, `PMC8530444`, `PMC8639082`, `PMC10725371`, `PMC10725447`, `PMC11201297`, `PMC11422014`, `PMC11735494`, `PMC11825698`, `PMC12066324`, `PMC13488145`, `PMC13753597`)
- **Total purged homonyms**: **129**
- **Accepted corpus (post-pass 2)**: 219 (7 notices + 212 research papers)
- **Accepted research PMCIDs**: 132
- **Legal OA figure packages downloaded via AWS S3 `pmc-oa-opendata`**: **107 clean papers, 802 native figure images** (legacy NCBI `oa.fcgi` returned 404, so direct S3 bucket listing `PMCxxxxxxx.1/` was used)

### Authorship Roles Across 107 Audited Clean Papers
| Role | Count |
| --- | ---: |
| `corresponding_middle` | 41 |
| `corresponding_last` | 38 |
| `middle` | 25 |
| `co_first` | 1 |
| `last` | 1 |
| `last_unconfirmed_corr` | 1 |

## 2. Two-Stage CV Forensics Pipeline (Executed on R2)

- Executed with `OMP_NUM_THREADS=4`, `OPENBLAS_NUM_THREADS=4`, `MKL_NUM_THREADS=4` in **148.0 s**.
- **Pre-pass-2 raw CV index**: 119 papers, 893 images, 684 full figures, 3,486 segmented panels → 3,399 D4 dHash hits (`dist <= 5`) → 74 dHash+NCC (`NCC >= 0.88`) → 65 within-paper ORB+RANSAC (`inliers >= 18`) → 135 unique flagged pairs → 44 evidence plates generated (25 top + 19 targeted cross-paper/watch-list/high-inlier plates).
- **Post-pass-2 clean flagged pairs**: 120 (`within_figure`: 59, `within_paper`: 58, `cross_paper`: 3).

## 3. Mandatory High-Resolution Visual Inspection (`0%` FP)

All top candidate plates, **all 5 cross-paper hits** (3 clean + 2 pass-2 excluded), **all seed/errata watch-list hits** (`PMC11254748`, `PMC11634757`, `PMC8419238`), and high-inlier within-paper hits were inspected locally using `read_file` at high resolution.

- **Result for Changhua Zhang's own 107-paper / 802-image OA corpus**: **0 confirmed image-duplication or manipulation findings**. All flagged pairs in Changhua Zhang's corpus were benign/false positives: graphical abstract vs Scheme 1 (`PMC13330665`), distinct fluorescence channels of the same cells (`PMC10921793`, `PMC11634757`), distinct CT/pathology template layouts (`PMC10464618`), stacked/mutation barplots with different values (`PMC10558323`, `PMC8517448`, `PMC11739105`, `PMC7950221`), violin plot outlines (`PMC12436397` vs `PMC11634757`, `PMC11634757` vs `PMC9372353`), standard CIBERSORT 22-immune-cell legend (`PMC7950221` vs `PMC7176877`), schematic labels/icons (`PMC13282747`, `PMC8593664`, `PMC8960195`), fixed- vs random-effects forest plots (`PMC8797789`), chromosome tracks (`PMC9201037`), and random ORB text-label matches in *Nature* 2024 seed `PMC11254748` (`NCC=0.2034` / `0.0017`).

### Critical Second-Pass Homonym Exclusion (`0%` FP Saved)
- **`PMC8530444`** (`10.1002/ctm2.528`, *Clin Transl Med* 2021): Our CV pipeline detected a genuine copy-paste duplication in **Figure S6** (Section C bottom-right scatter plot `PDCD1LG2 vs cg21919599`, `R = -0.37, p = 0.00015`, duplicated verbatim from Section B bottom-right, `NCC=0.9974, MAD=1.27`). XML verification confirmed the author is **Changlin Zhang (`张常林`, Dept. of Gynecology, SYSU 7th Hospital)** — NOT Changhua Zhang (`张常华`, Center for Digestive Disease / GI Surgery, SYSU 7th Hospital). **Excluded under strict 0% FP policy; 0 plates retained.**

## 4. Public-Record PubMed Notices Context (Not New CV Findings)

Two pre-existing retracted publications and 13 linked errata/correction records were identified in PubMed metadata:
- `PMID 29991048` (`10.1159/000491617`, *Cell Physiol Biochem* 2018; `middle` author) — retracted 2025 (`PMID 41496598`).
- `PMID 34412665` / `PMC8375208` (`10.1186/s13046-021-02052-z`, *J Exp Clin Cancer Res* 2021; `corresponding_last`) — retracted 2022 (`PMID 35168643`).

## 5. Hygiene & Cleanup

- Verified **0** remote home-path leaks and **0** email addresses in all synced deliverables.
- Deleted bulky raw downloaded images, XMLs, and unconfirmed temporary plates on R2.
