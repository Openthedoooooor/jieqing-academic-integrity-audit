# Full-Career Legal OA Image Forensics Audit — Jun Cui (崔隽)

- **Target Author**: Jun Cui (崔隽)
- **ORCID**: `0000-0002-8000-3708`
- **OpenAlex ID**: `A5022770208`
- **Primary Affiliation**: Sun Yat-sen University (School of Life Sciences / State Key Laboratory of Biocontrol / MOE Key Laboratory of Gene Engineering); formerly Houston Methodist / Baylor College of Medicine
- **Career Span**: 2006–2026
- **Audit Scope**: Strictly legal Open Access (`pmc-oa-opendata` AWS S3 native figures + direct HTTP-200 OA PDFs; zero 403/paywall bypass)

## Executive Summary

- **0 / 48 (0.00%) new unretracted image duplications** found in the legally accessible OA corpus after visual inspection of **23 / 23** compact 300-DPI Inferno diffmap plates (`1.76 MB` total).
- All **6 / 6 cross-paper bio-like hits** and **17 / 17 top intra-paper hits** were visually verified as **BENIGN** (distinct IF/microscopy panels sharing grid borders, distinct Western blots sharing MW/label templates, expected DAPI single-channel split, or side-by-side plots).
- **Prior Publisher Notices (FP-9, Already Disclosed)**:
  - **1 Expression of Concern (2026)**: *Journal of Clinical Investigation* (`10.1172/jci213314`), regarding *Palmitoylation acts as a checkpoint for MAVS aggregation to promote antiviral innate immune responses* (original 2020 article `PMC7108921` / `10.1172/jci133264` was not legally accessible via HTTP-200 OA).
  - **7 Author Corrections / Addenda / Errata** (2017–2024): *Nature Immunology* (`10.1038/s41590-024-01969-9`), *EMBO Reports* (`10.1038/s44319-024-00096-8`), *Nature Communications* (`10.1038/s41467-022-33408-4`), *Oncogenesis* (`10.1038/s41389-021-00375-2`), *iScience* (`10.1016/j.isci.2022.104748`), *J Exp Clin Cancer Res* (`10.1186/s13046-022-02364-8`), and *Cell Discovery* (`10.1038/celldisc.2017.14`).
  - Note: *Neuroscience Letters* (`10.1016/j.neulet.2020.135217`, Jiangmen Central Hospital echocardiography) was excluded as a homonym; *Oncology Letters* (`10.3892/ol.2022.13205`, bladder cancer reference gene corrigendum) was flagged as off-topic/ambiguous rather than attributed to innate immunity.

## Pipeline & Coverage Metrics

| Stage | Metric | Value |
|---|---|---:|
| Disambiguation | OpenAlex raw works | 228 |
| Disambiguation | PubMed raw PMIDs | 368 |
| Disambiguation | Verified research articles (2006–2026) | 146 |
| Disambiguation | Excluded homonyms & meta entries | 299 |
| Disambiguation | Duplicate DOIs / PMCIDs | 0 / 0 |
| Legal OA Harvest | Articles with PMCID | 100 |
| Legal OA Harvest | Papers with harvested images | 49 |
| Legal OA Harvest | Source breakdown | 43 direct HTTP-200 OA PDFs, 6 AWS S3 native fig sets |
| Legal OA Harvest | Total raw assets harvested | 458 |
| Forensic Scan | Papers scanned with indexed panels | 48 |
| Forensic Scan | Total panels indexed (`sub` / `full`) | 2,937 (2,852 / 85) |
| Forensic Scan | Bio-like panels | 856 |
| Forensic Scan | Intra-paper pairs screened (exhaustive) | 133,387 |
| Forensic Scan | Intra-paper dedup hits (bio-like) | 207 (41) |
| Forensic Scan | Cross-paper pairs shortlisted (BoVW TF-IDF) | 2,000 |
| Forensic Scan | Cross-paper dedup hits (bio-like) | 6 (6) |
| Visual Review | Rendered Inferno plates (`< 4.5 MB` cap) | 23 (`1.76 MB`) |
| Visual Review | Confirmed L1 / L2 anomalies | 0 / 0 |

## Method Summary

- Sub-panel segmentation via recursive gutter projection (retaining unsplit full panels).
- RootSIFT descriptors (`orig` + `hflip`, rotation-invariant) with exhaustive intra-paper matching and BoVW TF-IDF top-`2,000` cross-paper shortlisting.
- `IoA >= 0.35` self-overlap suppression, RANSAC partial-affine verification, and interior NCC / HP-NCC / Grad-NCC scoring.
- Compact JPEG Inferno diffmap plates (`1.76 MB` total) visually inspected individually at high resolution.

## Deliverables

- [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jun_cui/images/image_verdicts.json)
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jun_cui/images/summary.json)
- [plates_manifest.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jun_cui/images/plates_manifest.json)
- [scan_summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jun_cui/images/scan_summary.json)
- [top_hits.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jun_cui/images/top_hits.json)
- Inspected plates directory: `plates/` (23 files, `1.76 MB` total; zero PDFs, zero raw images).
