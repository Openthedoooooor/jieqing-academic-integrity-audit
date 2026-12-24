# Full-Career Legal OA Image Forensics Audit — Ying Zhu (朱颖)

**ORCID:** `0000-0002-3813-7577`  
**Affiliation:** Department of Epidemiology and Biostatistics, School of Public Health, Wuhan University (formerly Huazhong University of Science and Technology / Tongji Medical College)  
**Email Anchor:** `zhuying@whu.edu.cn`  
**Audit Scope:** 2014–2026 (Full-career legal Open Access image forensics)  
**Final Verdict:** **0 confirmed image duplications or manipulations** across all 38 legally harvested OA papers (1,048 indexed panels/sub-panels) and 18 visually inspected 300-DPI Inferno diffmap plates (`1.512 MB` total).

---

## 1. Strict Author Disambiguation & Homonym Purge

Ying Zhu is a high-collision name even *within Wuhan University* (most notably between the School of Public Health epidemiologist `zhuying@whu.edu.cn` and a separate researcher in the College of Life Sciences / State Key Laboratory of Virology), and OpenAlex author record `A5084126232` merges multiple unrelated institutions.

| Metric | Count |
|---|---:|
| Total unique candidate records evaluated (OpenAlex + EPMC) | 488 |
| **Verified research articles** (2014–2026) | **101** |
| Verified notice-only items (2 Author Corrections + 1 Retraction Note) | 3 |
| **Excluded homonyms / unrelated records** | **384** |
| — WHU Virology / Life Sciences Ying Zhu | 127 |
| — No WHU/HUST Public Health or core Epi/Biostat collaborator anchor | 108 |
| — Insufficient identity anchor | 104 |
| — Unrelated OpenAlex-merged homonyms (other institutions) | 41 |
| — Unrelated biochemistry/INSIG match | 4 |

> **Note on verified notices:** Three notice-only items were excluded from image scanning as non-primary articles: `10.1038/s43018-026-01317-w` (Retraction Note), `10.1038/s41590-026-02602-7` (Author Correction), and `10.1038/s41467-025-58613-9` (Author Correction).

---

## 2. Legal Open Access Asset Harvest

Strictly legal Open Access sources only (unsigned AWS S3 `pmc-oa-opendata` + direct HTTP-200 OA PDFs verified by `%PDF` header). **Zero** paywall/403 bypasses performed.

| Source / Outcome | Papers |
|---|---:|
| Candidate OA / PMCID papers | 45 |
| **Papers with harvested raster assets** | **38** (166 raw full-res assets) |
| — AWS S3 `pmc-oa-opendata` native full-res figures | 35 |
| — AWS S3 `pmc-oa-opendata` PDF fallback (`PMC4163669`) | 1 |
| — Direct HTTP-200 OA PDF (`can-22-1854`, `can-21-4367`) | 2 |
| Cleanly skipped (no bypass): HTTP-403 | 2 |
| Cleanly skipped: S3 not found / XML only | 2 |
| Cleanly skipped: S3 PDF without raster images | 2 |
| Cleanly skipped: No legal OA PDF URL | 1 |

---

## 3. Forensic Scanning Summary

- **Atomic sub-panel extraction:** `1,048` indexed panels (`165` full figures + `883` extracted atomic sub-panels; `441` bio-like candidates; `10` table images tagged).
- **Self-overlap suppression:** `IoA >= 0.35` within the same figure suppressed.
- **Exhaustive intra-paper matching:** `23,637` pairs screened across `orig`, `hflip`, `rot90/180/270`, RootSIFT + RANSAC affine-partial warp NCC (`120` raw hits; `109` deduplicated).
- **Cross-paper BoVW / FLANN top-K (`K = 2,000`):** `256`-word TF-IDF visual codebook, `2,000` shortlisted cross-paper pairs (`3` raw hits; `3` deduplicated).
- **Artifact rejection:** RANSAC-warped local NCC (`warp_ncc`) eliminated spurious font/glyph SIFT collisions (`75` zero-NCC cross-paper hits dropped prior to plate review).

---

## 4. Visual Inspection of 300-DPI Inferno Diffmap Plates (18/18 Reviewed)

All 18 rendered plates ([plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/images/plates/), `1.512 MB` total) were visually inspected:

| Cand | Cat | Pair | `mode` | `gncc` | `wncc` | Inliers | Verdict |
|---|---|---|---|---:|---:|---:|---|
| 01 | cross | `PMC7778991/gkaa805fig2` vs `PMC6324030/gky954fig2` | `affine_warp` | 0.522 | 0.911 | 80 | `CLEAN_TEMPLATE_OR_METHOD_REUSE` |
| 02 | cross | `PMC7778991/gkaa805fig1` vs `PMC6324030/gky954fig1` | `affine_warp` | 0.038 | 0.651 | 90 | `CLEAN_TEMPLATE_OR_METHOD_REUSE` |
| 03 | cross | `PMC12804750/Fig7` vs `PMC12751435/Fig1` | `affine_warp` | 0.168 | 0.840 | 17 | `CLEAN_TEMPLATE_OR_METHOD_REUSE` |
| 04 | intra_xfig | `PMC12344015/Fig1` vs `Fig7` | `affine_warp` | -1.000 | 0.983 | 74 | `CLEAN_SAME_PAPER_SCHEMATIC` |
| 05 | intra_xfig | `PMC10520073/Fig1` vs `Fig7` | `affine_warp` | 0.199 | 0.948 | 100 | `CLEAN_SAME_PAPER_SCHEMATIC` |
| 06 | intra_xfig | `PMC12513746/f0003` vs `f0004` | `affine_warp` | -1.000 | 0.944 | 171 | `CLEAN_BASEMAP_TEMPLATE` |
| 07 | intra_xfig_tbl | `PMC4469430/t003` vs `t004` | `orig` | 0.967 | 0.956 | 230 | `CLEAN_TABLE_LAYOUT_MATCH` |
| 08 | intra_samefig | `PMC12513746/f0004` (A vs B) | `affine_warp` | 0.901 | 0.955 | 271 | `CLEAN_BASEMAP_TEMPLATE` |
| 09 | intra_samefig | `PMC13205582/g001` (si-ST7L vs OE-ST7L WB) | `orig` | 0.918 | 0.896 | 43 | `CLEAN_DISTINCT_EXPERIMENTAL_PANELS` |
| 10 | intra_samefig | `PMC10876254/g004` (EMSA A vs B) | `affine_warp` | 0.720 | 0.912 | 65 | `CLEAN_DISTINCT_EXPERIMENTAL_PANELS` |
| 11 | intra_samefig | `PMC5085221/g001` (HCT116 vs LoVo) | `orig` | 0.907 | 0.892 | 60 | `CLEAN_SIMILAR_PLOT_LAYOUT` |
| 12 | intra_samefig | `PMC9433068/g003` (EMSA A vs B) | `affine_warp` | -1.000 | 0.899 | 48 | `CLEAN_DISTINCT_EXPERIMENTAL_PANELS` |
| 13 | intra_samefig | `PMC6324025/gky821fig2` (loss vs gain) | `affine_warp` | 0.344 | 0.893 | 50 | `CLEAN_SIMILAR_PLOT_LAYOUT` |
| 14 | intra_samefig | `PMC7011162/g002` (bar plots A vs B) | `affine_warp` | 0.663 | 0.918 | 37 | `CLEAN_SIMILAR_PLOT_LAYOUT` |
| 15 | intra_samefig | `PMC13087138/Fig2` (3D bar plots) | `affine_warp` | 0.864 | 0.879 | 68 | `CLEAN_SIMILAR_PLOT_LAYOUT` |
| 16 | intra_samefig | `PMC11470718/Fig1` (L vs R labels) | `affine_warp` | 0.068 | 0.839 | 129 | `CLEAN_TEXT_OR_LABEL_MATCH` |
| 17 | intra_samefig | `can-21-4367/p10_x96` (PANC-1 vs BxPC-3 WB) | `affine_warp` | 0.883 | 0.892 | 33 | `CLEAN_DISTINCT_EXPERIMENTAL_PANELS` |
| 18 | intra_samefig | `PMC11251628/g004` (China VL maps) | `affine_warp` | 0.370 | 0.821 | 94 | `CLEAN_BASEMAP_TEMPLATE` |

---

## 5. Deliverables

- [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/images/image_verdicts.json)
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/images/summary.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/images/report.md)
- [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/ying_zhu/images/plates/) (`18` 300-DPI Inferno diffmap plates, `1.512 MB` total)
