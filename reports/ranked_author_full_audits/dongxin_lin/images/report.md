# Full-Career Legal OA Image Forensics Audit — Dongxin Lin (林东昕)

- **Target Author:** Dongxin Lin (林东昕)
- **ORCID:** `0000-0002-8723-8868`
- **OpenAlex ID:** `A5100674237`
- **Affiliations:** Sun Yat-sen University Cancer Center (SYSUCC) / Cancer Hospital, Chinese Academy of Medical Sciences & Peking Union Medical College (CHCAMS/CAMS)
- **Career Span Covered:** 1992–2026
- **Access Policy:** Strictly legal open access only (AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA publisher PDFs; zero bypass of 401/403/paywalls).
- **Headline Verdict:** **0 confirmed unretracted L1 image duplications** and **0 L2 findings** across **79 scanned OA papers** (**2,130 panels**, **57,342** exhaustive intra-paper pairs, **2,000** BoVW TF-IDF cross-paper pairs). All **26 rendered 300-DPI Inferno diffmap plates (`1.46 MB` total)** were visually inspected and confirmed benign.

---

## 1. Strict Entity Disambiguation

- **OpenAlex works fetched:** `200` (from `A5100674237` profile)
- **Europe PMC raw candidates:** `360` (`203` ORCID + `131` SYSUCC/CHCAMS affiliation + `26` core co-author queries)
- **Verified research articles:** `296` (`0` duplicate PMCIDs, `0` duplicate DOIs asserted)
- **Author role distribution:** `9` first, `86` last, `50` second-last, `151` middle/other
- **Excluded homonyms / ambiguous records:** `74` (including unrelated OpenAlex aliases/homonyms)
- **Notices / Letters separated:** `4` (see Section 4)

## 2. Legal OA Asset Harvest & Panel Segmentation

- **OA candidates evaluated:** `125` (`101` PMC PMCIDs + `24` non-PMC OA direct PDF URLs)
- **Papers harvested with images:** `79` (`70` `ok_s3_figs`, `2` `ok_s3_pdf`, `7` `ok_oa_pdf`)
- **Non-accessible / skipped legally:** `14` HTTP 403, `4` HTTP 202, `5` `s3_not_found`, `2` `s3_xml_only`, `7` PDFs with no extractable raster images, `14` non-PDF HTTP-200 links
- **Total raw assets harvested:** `670`
- **Atomic panels indexed:** `2,130` (`1,532` white-gutter subpanels + `598` full panels; `1,451` bio-like panels)

## 3. Forensic Matching Pipeline

- **Method:** RootSIFT (`2,118` panels with ≥ 8 keypoints) + BoVW TF-IDF inverted index (`k = 512`, top-`K = 2,000` cross-paper pairs) + RANSAC partial-affine (`orig` + `hflip`, rotation-invariant) + interior NCC / High-Pass NCC / Gradient NCC + `IoA >= 0.35` self-overlap suppression.
- **Exhaustive intra-paper pairs screened:** `57,342` → `1,077` raw hits (`652` bio × bio)
- **Cross-paper BoVW top-K pairs shortlisted:** `2,000` → `2` raw hits (`1` bio × bio)
- **Exact MD5 duplicates:** `0`
- **High-confidence intra-paper bio × bio check (`NCC >= 0.90, HP-NCC >= 0.75, inliers >= 35`, non-table):** Every single hit was rendered and visually inspected.

## 4. Visual Inspection Verdicts (26 / 26 Plates Inspected)

All `26` compact 300-DPI Inferno diffmap plates (`1.46 MB` total in `plates/`) were visually inspected:

| Category | Count | Examples / Notes |
|---|---:|---|
| Bar-chart / table / flowchart layout templates | 8 | `plate_01`, `plate_02`, `plate_04`, `plate_05`, `plate_10`, `plate_11`, `plate_12`, `plate_14` |
| Visually distinct microscopy / blot / tumor panels | 7 | `plate_03` (`PMC13396344` Fig 3d vs 3e), `plate_06` (`PMC8405816` Fig 3), `plate_07` (`PMC13396344` Fig 6), `plate_08` (`PMC12280033` Fig 5b), `plate_16` (`PMC12922745` Fig 4 vs 5), `plate_21` (`PMC4336941` Fig 3 vs 4), `plate_26` (`PMC12280033` Fig 2) — all bright on Inferno diffmap |
| Source Data uncropped blot scanner-tray templates | 4 | `plate_17`, `plate_18`, `plate_19`, `plate_22` (`PMC13601520`, *Nat Commun* 2026 PDF pp. 21–22): metal flatbed scanner corner brackets drive global NCC; strips have distinct band patterns/positions |
| Reciprocal Co-IP / serial sections (FP-8) | 2 | `plate_09` (`PMC12963642` Fig 4C Anti-SMAD3 vs Anti-CD11c IP); `plate_20` (`PMC11228400` H&E/MTS vs αSMA/CD31 serial sections) |
| Sub-panel vs full figure / heatmap split / legend / glyph | 5 | `plate_13`, `plate_15`, `plate_23`, `plate_24`, `plate_25` |
| **Confirmed unretracted L1 duplications** | **0** | None detected in scanned OA cohort |

### Prior Notices & Retractions (FP-9 Check)

- **Existing Correction / Erratum (`1`):** `PMID 40887484` (`PMC12399740`, `10.1038/s41392-025-02403-8`, *Signal Transduct Target Ther* 2025) — Correction to `PMID 40691441` (`PMC12280033`, `10.1038/s41392-025-02309-5`, *"Aberrant Notch-signaling promotes tumor angiogenesis in esophageal squamous-cell carcinoma"*). All inspected figures of `PMC12280033` (`plate_08`, `plate_26`) were visually distinct/clean.
- **Letters flagged by PubMed `pubType` (`3`):** `PMID 36336968` (`PMC9926952`, *Cancer Commun* 2023), `PMID 35934711` (`PMC9357702`, *Signal Transduct Target Ther* 2022), `PMID 29379198` (*Nat Genet* 2018).
- **Retractions:** `0` flagged in the disambiguated cohort.

## 5. Limitations

- Legal OA coverage yielded raster images for `79 / 296` verified career papers (`26.7%`); paywalled, HTTP-403 (`14`), and pre-PMC legacy articles (`1992–2010`) could not be legally harvested for image scanning.
- Cross-paper comparison used BoVW TF-IDF top-`K = 2,000` shortlisting; exhaustively pairing all `2,118` panels across papers was intentionally bounded per compute policy.
- This negative image-forensics result (`0/79` unretracted L1 image duplications) does **not** override or clear findings from independent modalities (e.g., Source Data Excel or primer/shRNA sequence audits).
