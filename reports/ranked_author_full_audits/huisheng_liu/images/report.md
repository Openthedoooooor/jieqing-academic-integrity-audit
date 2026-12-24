# Full-Career Legal OA Image Forensics Audit — Huisheng Liu (刘会生, R44)

- **Batch / Rank:** Batch 9 #4 — R44
- **Target Identity:** Huisheng Liu (刘会生), Guangzhou National Laboratory / Bioland Laboratory / formerly Institute of Biophysics, CAS (Beijing)
- **Pinned Identifiers:** ORCID `0000-0001-5371-7943` | OpenAlex `A5101467551`
- **Year Span:** 2005–2026
- **Overall Image Forensics Verdict:** **CLEAN — 0 confirmed L1 / 0 confirmed L2 image duplication hits** across all 32 visually inspected top candidate plates (`2.44 MB` total).

---

## 1. Identity Disambiguation & Legal OA Coverage

| Metric | Value | Notes |
|---|---:|---|
| Raw candidate records merged | 152+ | ORCID + EuropePMC + PubMed backfill (OpenAlex works API returned HTTP 429; note OpenAlex author profile mixes in Xinjiang Hospital homonyms) |
| **Verified primary articles** | **46** | Strictly pinned by ORCID, Guangzhou/Bioland/IBP CAS affiliation, topic, or known coauthors |
| **Purged homonyms** | **92** | Includes 90 unrelated name matches from EuropePMC + 2 manually purged UW-Madison nanomedicine papers (`PMC6881527`, `PMC6310174`) |
| Retractions / errata / notices | 0 | No retraction flags or erratum notices found in indexed corpus |
| Articles with PMCID | 29 | **29/29 (100%)** harvested legally via AWS S3 `pmc-oa-opendata` |
| **Total OA harvested** | **30 / 46** | `26` papers via AWS S3 native figures + `4` papers via legal OA PDFs (`3` direct publisher HTTP-200 + `1` S3 PDF) |
| Paywalled / HTTP 403 / unavailable | 16 / 46 | `15` paywalled or HTTP 403 + `1` unavailable/error (no paywalls bypassed) |

---

## 2. Panel Extraction & Bounded Matching Summary

All downloads, raster extraction, sub-panel splitting, SIFT/pHash/BoVW matching, and Inferno diffmap plate rendering ran on the remote compute node with `OMP_NUM_THREADS=1` (max 3 threads, HTTP timeout ≤ 15 s).

- **Papers with extracted panels:** `30 / 30` harvested OA papers
- **Total atomic panels extracted:** `1,595` (`likely_plot_or_schematic=466`, `fluorescence_like=127`, `blot_or_gel_like=814`)
- **Intra-paper exhaustive matching (`IoA < 0.35`):** `62,076` pairs checked → `5,647` SIFT-verified hits
- **Cross-paper BoVW (`K=128`) + pHash shortlist (capped `K <= 2,000`):** `819` pairs checked → `43` SIFT-verified hits
- **Auto-tagging breakdown:**
  - `likely_plot_or_schematic`: `1,934`
  - `possible_timelapse_or_channel`: `666`
  - `same_fig_roi_inset`: `277`
  - `same_fig_channel_split`: `30`
- **Candidate plates rendered & inspected via `read_file`:** `32` side-by-side + Inferno diffmap JPEG plates (`2,497.5 KB` / `2.44 MB`, each `< 150 KB`)

---

## 3. Visual Verification Results (All 32 Plates Inspected)

| Verdict Category | Count | Summary |
|---|---:|---|
| **Confirmed L1** | **0** | None |
| **Confirmed L2** | **0** | None |
| Benign same-state reference reuse | 1 | **Plate #28** (`10.1101/2024.04.01.587639`, Extended Data Fig 3a vs 3d) |
| Benign review graphical abstract | 1 | **Plate #13** (`PMC9238112`, *J Nanobiotechnol* 2022, schematic repeated p2→p3) |
| Rejected false positives (`REJECT_FP`) | 30 | Plot/bar/line/histogram templates, cropped axis/text labels, Western blot label-only matches, and unrelated grid/IF layouts |

### Notable Visual Verifications (0% False-Positive Discipline)

1. **Plate #28 — `10.1101/2024.04.01.587639` (bioRxiv preprint, Extended Data Fig 3a vs 3d; `227/229` inliers, `scale=0.783`, `rot=0.0°`)**
   - Full-page visual inspection of page 65 confirmed that **Extended Data Fig 3a ("Day 16 mesenchymal cranial neural crest cells (hCNCCs)")** and the top panel of **Extended Data Fig 3d ("late hCNCCs" → `+RA` → "PA-like hCNCCs")** intentionally reuse the same brightfield micrograph to depict the **same starting hCNCC cell population** prior to retinoic acid differentiation.
   - Classified as **`BENIGN_REUSE_SAME_STATE`** (schematic continuity of the same biological stage; not mislabeled experimental replicates or misconduct).
2. **Plate #13 — `PMC9238112` (*Journal of Nanobiotechnology* 2022 review; `288/303` inliers)**
   - Identical non-experimental schematic illustration appearing on pages 2 and 3 of the review article. Classified as **`BENIGN_GRAPHICAL_ABSTRACT`**.
3. **Plates #14 & #22 — `PMC11780528` (*Theranostics* 2025, `p8_x32` vs `p10_x40`)**
   - SIFT matched solely on the repeated text label **"Ubi4-GFP"**; direct visual comparison shows completely distinct Western blot bands (thin sharp bands in `p8_x32` vs tall broad bands in `p10_x40`). Classified as **`REJECT_FP`**.
4. **Cross-paper Plates #01–#12**
   - All 12 cross-paper candidates were verified false positives driven by grid borders, text labels, flow histogram axes, or bar/box plot templates across unrelated experiments (`PMC11039711`, `PMC9240020`, `PMC13718019`, `PMC13315959`, `PMC11217373`, `PMC12402336`, `PMC13349068`, `PMC13493954`, `10.1101/2024.04.01.587639`, `PMC11991699`).

Full per-plate adjudications are recorded in [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/huisheng_liu/images/image_verdicts.json).

---

## 4. Scope Limitations

- `16 / 46` verified articles (`15` paywalled/HTTP 403 + `1` unavailable) were not legally accessible in full text/figure form and remain outside the audited image denominator.
- OpenAlex's live works endpoint returned HTTP 429 during collection; career coverage relies on ORCID + EuropePMC + targeted PubMed backfill with strict manual homonym verification.
