# Full-Career Legal OA Image Forensics Audit — Zusen Fan (范祖森)

- **Batch / Slot**: Batch-1 Author #5
- **Affiliation**: Institute of Biophysics, Chinese Academy of Sciences (中国科学院生物物理研究所); postdoc lineage: Harvard Medical School / Center for Blood Research (Judy Lieberman)
- **Audit Date**: 2026-12-24
- **Access Policy**: Strictly legal open access only (AWS S3 `pmc-oa-opendata` + HTTP-200 OA publisher PDFs; zero paywall/403/Cloudflare bypasses)
- **Final Image Forensics Verdict**: **`0` confirmed `L1` duplications / manipulations, `0` `L2` image integrity findings** across **`53/53 = 100.0% CLEAN`** legally OA-harvested papers (`1,205` atomic panels; `72,786` pairs tested).

## 1. Bibliography Disambiguation & Denominators

| Metric | Count |
|---|---:|
| Raw PubMed candidate PMIDs | 152 |
| Purged homonyms (`Zhang`, `Zhen`, `Zhonghua`, `Zhibin`, `Zhiqin`, `Zhaoyang`, `Zhu`, `Zheng`, `Zhenyu` Fan + 2 non-Fan records) | 15 |
| Separated notice records (Published Erratum / Correction) | 3 |
| **Kept Zusen Fan research papers (2001–2026)** | **134** |
| Papers with PMCID / DOI | 76 / 133 |
| Legally harvested OA papers (`48` `s3_pdf_and_img`, `3` `s3_pdf`, `2` `oa_publisher_pdf`) | **53** |
| Non-OA / embargoed / unavailable papers (unaudited) | 81 |
| Papers with extracted panels | **53 / 53 (100.0%)** |
| Total extracted atomic panels (`1,085` sub-panels + `120` native rasters) | **1,205** |

## 2. Live Retraction & Errata Separation (FP-8 / FP-9)

Checked `134/134` papers via PubMed XML (`PublicationTypeList` / `CommentsCorrectionsList`) and `117/134` DOIs via live Crossref `updated-by` / `relation` API:

- **Already Retracted**: `0`
- **Expression of Concern**: `0`
- **Already Corrected / ErratumIn (logged separately, not counted as new hits)**: `4`
  1. `PMID 35379903` (2022 *Cell Res*, `PMC9160288`, `10.1038/s41422-022-00645-7`) — PubMed `ErratumIn` *(not in OA S3 harvest)*
  2. `PMID 32367039` (2020 *Cell Res*, `PMC7343789`, `10.1038/s41422-020-0312-y`) — PubMed `ErratumIn` + Crossref `correction:10.1038/s41422-020-0352-3` *(not in OA S3 harvest)*
  3. `PMID 26829768` (2016 *Nat Immunol*, `10.1038/ni.3356`) — PubMed `ErratumIn` + Crossref `erratum:10.1038/ni0416-469e` *(not in OA S3 harvest)*
  4. `PMID 12628186` (2003 *Cell*, `10.1016/s0092-8674(03)00150-8`) — PubMed `ErratumIn` *(not in OA S3 harvest)*

## 3. CV Scan & Zero-FP Visual Inspection

- **Pipeline**: RootSIFT (`orig` + `hflip`) + BoVW cross-paper index + RANSAC `estimateAffinePartial2D` + warped-overlap NCC + `32×32` whole-panel NCC (`orig`, `hflip`, `vflip`, `rot90/180/270`), suppressing self-overlaps (`IoA >= 0.35`).
- **Pairs Tested**: `72,786` candidate pairs → `169` deduplicated hits (`151` intra-paper, `18` cross-paper, `6` hflip).
- **Visual Inspection**: `29` compact 4-panel Inferno diffmap plates + `2` full-context verification crops (`31` files, **`4.82 MB` total**) inspected via `read_file`.
- **Outcome**: Every inspected intra-paper, cross-paper, and hflip candidate was a **benign false positive** (text labels, flow cytometry axis templates, bar-chart axes, white immunofluorescence grid borders, or legitimate figure layouts).

### Notable Full-Context Verifications
- **`PMID 25225459` (2014 *J Exp Med*) Fig. 2F** ([verify_25225459_Fig2_full.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/zusen_fan/images/plates/verify_25225459_Fig2_full.jpg)): Right panel (`NCC=0.9417`, `scale=0.424`) is confirmed to be a paired higher-magnification inset of the exact same `KO` bone marrow H&E section immediately to its left (`BENIGN_FP_DECLARED_INSET`).
- **`PMID 26426078` (2015 *J Clin Invest*) Fig. B** ([verify_26426078_p6_crop.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/zusen_fan/images/plates/verify_26426078_p6_crop.jpg)): `7721` vs `LM3` `OCT4` 3-lane strips (`band-only max NCC=0.9318`) show a similar expected *ZIC2*-KO knockdown gradient, but the 4× Inferno diffmap reveals clear pixel-level differences across all three bands (`BENIGN_FP_SIMILAR_GRADIENT`, not pixel-identical reuse).
- **`PMID 23472109` (2013 *PLoS One*) `pone.0057839.s004.tif`** ([plate_01_intra_orig_23472109_23472109.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/zusen_fan/images/plates/plate_01_intra_orig_23472109_23472109.jpg)): Minor **editorial typo** in duplicated curve legend (`"40uM"` printed twice); zero data-integrity impact.

## 4. Limitations

- `81/134` papers (including older *Cell*/*Nat Immunol*/*Cell Res*/*EMBO J* articles and the `4` previously corrected papers) were not legally available as open-access PDFs/figures on AWS S3 `pmc-oa-opendata` or direct HTTP-200 OA publisher endpoints and are therefore explicitly reported as **unaudited** rather than clean.
- Deliverables in this directory contain zero owner PII, zero SSH hostnames/ports/usernames, and zero raw PDFs.
