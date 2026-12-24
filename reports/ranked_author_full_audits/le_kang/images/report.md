# Full-Career Legal OA Image Forensics Audit — R39 Le Kang (康乐)

- **Target**: Le Kang (康乐), Institute of Zoology, Chinese Academy of Sciences (IOZ CAS) / Hebei University (Baoding) / Beijing Institutes of Life Science
- **Identifiers**: ORCID `0000-0003-4262-2329` | OpenAlex `A5049091907`
- **Span**: 1995–2026 | **Audit Date**: 2026-12-24
- **Headline Result**: **0 confirmed L1** and **0 confirmed L2** image integrity violations across all **32 visually inspected** top-ranked candidate plates (**118 legal OA papers**, **2,768 atomic panels**).

## 1. Identity-Pinned Corpus & Legal OA Coverage

| Metric | Count | Notes |
| --- | ---: | --- |
| ORCID DOIs | 270 | `0000-0003-4262-2329` |
| OpenAlex works | 198 | `A5049091907` (cursor page 2 returned HTTP 401; covered by ORCID + EuropePMC) |
| EuropePMC raw hits | 1,553 | `AUTH:"Le Kang" OR AUTH:"Kang L"` |
| **Purged homonyms** | **1,460** | Strictly excluded non-IOZ homonyms (e.g., Cologne University, Hebei Univ. of Engineering) |
| **Retained corpus** | **314** | 268 ORCID-verified, 33 OpenAlex, 10 EuropePMC strict affil, 3 seeds |
| OA candidate targets | 167 | Papers with PMCID, OA flag, direct OA PDF URL, or Nature/eLife DOI |
| **Legal OA harvested** | **118** | **37.6%** of total corpus (**70.7%** of OA candidates) |
| — AWS S3 `pmc-oa-opendata` native figs | 62 | **469** lossless native figure files |
| — Direct publisher HTTP-200 OA PDFs | 51 | No paywall/403 bypass |
| — eLife direct OA PDFs | 3 | HTTP 200 |
| — S3 OA PDFs | 2 | HTTP 200 |
| Paywalled / HTTP 403 / non-OA | 176 | 147 non-OA + 29 HTTP 401/403/451 |
| OA download failed / timeout | 20 | Within HTTP ≤ 15 s timeout cap |

## 2. Extraction & Bounded Matching Summary

- **Atomic panels extracted**: **2,768** across **108 papers** (**2,744** with SIFT descriptors).
- **Intra-paper exhaustive matching** (`IoA < 0.35`, skipping overlapping sub-crops): **46,797** pairs checked → **4,814** raw hits.
- **Cross-paper bounded matching** (BoVW K=128 TF-IDF + pHash Hamming ≤ 10 shortlist, capped at `K = 2,000`): **2,000** verified pairs → **122** raw hits.
- **Auto-tagging breakdown**: `likely_plot_template` = 3,481; `cross_figure` = 3,117; `same_figure` = 1,697; `reflected_or_flipped` = 850; `same_figure_roi_inset` = 669; `cross_paper` = 122; `same_figure_channel_split` = 13.
- **Compact plates rendered & visually inspected**: **32 / 32** (2.46 MB total JPEG size; zero original PDFs synced locally).

## 3. Visual Adjudication Findings (0% False-Positive Discipline)

Every one of the 32 rendered side-by-side + Inferno diffmap plates was visually inspected via `read_file` prior to adjudication:

- **Confirmed L1 (serious misconduct / fabrication / cross-condition reuse)**: **0**
- **Confirmed L2 (author-attributable inadvertent duplication without correction)**: **0**
- **Notable Non-Author Publisher/PMC Packaging Artifacts Verified by MD5 & XML**:
  1. **`PMC12084303` (`10.1038/s44318-025-00428-x`, *The EMBO Journal* 2025)** — Plates #06, #07, #12: EuropePMC JATS XML and S3 MD5 verification confirm 3 Expanded View figure slots carry byte-identical JPEGs to main figures (`Fig2/EV1 == Fig3/Fig2`, MD5 `018551b10c58`; `Fig4/EV2 == Fig7/Fig4`, MD5 `166fed9d3c03`; `Fig6/EV3 == Fig10/Fig6`, MD5 `06d7abb640c7`). This is a publisher/PMC XML-graphic asset packaging duplication, **not** author misconduct.
  2. **`PMC13521185` (`10.1002/advs.77421`, *Advanced Science*)** — Plates #04, #05, #08–#11, #26, #27: All 6 Early View assets (`ADVS-9999-e77421-g001..g006.webp`) are byte-for-byte MD5 duplicates of the issue-paginated assets (`ADVS-13-e77421-g001..g006.webp`).
  3. **`10.1007/s13238-021-00822-1` vs `10.1007/s13238-021-00854-7`** — Plates #14, #16: Crossref `updated-by` confirms `10.1007/s13238-021-00854-7` is the official published **Correction** notice reprinting corrected figures.
  4. **`10.1126/science.ade6155` vs `10.21203/rs.3.rs-1799688/v1`** — Plates #01, #02: Exact match between the published *Science* paper and its Research Square **preprint**.
- **Remaining 18 plates**: Clean false positives (2 × Taylor & Francis print B&W vs online color copies in `PMC8786324`; 1 × *Scientific Reports* header logo; 2 × same-brain fluorescence channel splits in `elife.22526`; 3 × paired pathway cartoons; 4 × blot+bar templates with distinct bands/bar heights; 2 × 2D-gel/IF 3×3 grid templates with distinct fields; 4 × bar/stacked-bar/axis-label degenerate homographies).

Full per-plate verdicts are saved in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/le_kang/images/image_verdicts.json) and aggregate metrics in [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/le_kang/images/summary.json).
