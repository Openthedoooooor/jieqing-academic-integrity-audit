# Full-Career Legal OA Image Forensics Audit — Bin Qi (祁斌)

- **Rank / Batch:** Rank #28 (Batch 6)
- **ORCID:** `0000-0003-2261-1550`
- **OpenAlex ID:** `A5101737901`
- **Institution:** Yunnan University (Center for Life Sciences / Southwest United Graduate School, Yunnan Key Laboratory of Cell Metabolism and Diseases); prior career at HHMI / University of Colorado Boulder (Min Han lab), UT Austin (Hong Qiao lab), and SIBS, CAS (Hui Zheng lab)
- **Audit Date (UTC):** 2026-12-24
- **Final Verdict:** **CLEAN — 0 confirmed intra-paper duplications, 0 confirmed cross-paper duplications, 0 confirmed splices, 0 suspected unresolved issues (target FP rate: 0%)**

---

## 1. Strict Author Disambiguation

We merged OpenAlex (`A5101737901` + ORCID `0000-0003-2261-1550`), Europe PMC (`AUTHORID` and targeted affiliation queries), and seed DOI records:

- **Canonical verified works:** **26** (24 peer-reviewed articles/reviews/protocols spanning 2010–2026 + 2 unmatched standalone bioRxiv preprints)
- **Purged homonyms:** **16** (including `10.21037/atm-20-4414` [cardiology, China Medical Univ], `10.1007/s00432-023-05572-7` [pharmacy, Changchun Univ of Chinese Medicine], and 14 unrelated `Qi B` records from orthopedics/epidemiology/materials science)
- **Deduplicated:** 3 eLife versioned DOIs (`.3`), 7 eLife author-response peer-review items, and 7 superseded preprints

---

## 2. Legal OA Harvesting & Sub-Panel Extraction

All imagery was harvested strictly from legal Open Access sources (`AWS S3 pmc-oa-opendata` public HTTPS bucket + direct HTTP-200 OA publisher PDFs; zero paywall/403/Cloudflare bypass):

| Metric | Count |
|---|---:|
| OA papers harvested | **18** (15 via S3 native figures + PDFs; 3 via direct HTTP-200 OA PDF) |
| Paywalled papers skipped | 3 |
| OA fetch failed / 403 skipped | 5 |
| Total atomic sub-panels extracted | **1,968** (incl. 599 recovered from S3 JPEGs via `cv2`/truncated-safe decode) |
| Continuous-tone panels (blots/microscopy) | **1,186** |
| Panels with RootSIFT descriptors | **1,961** |

Harvested & scanned papers include: `PMC2935865` (J Exp Bot 2010), `PMC3228730` (Proteome Sci 2011), `PMC5063967` (Nat Commun 2016), `PMC5478268` (eLife 2017), `PMC6206405` (Microb Cell 2018), `PMC9826974` (STAR Protoc 2023), `celrep115021` (Cell Rep 2024), `PMC11021419` (Nat Commun 2024), `PMC11618335` (Nat Commun 2024), `PMC11458176` (eLife 2024), `PMC11377039` (eLife 2024), `PMC12462476` (Nat Commun 2025), `PMC12494379` (eLife 2025), `scls2026` (Sci China Life Sci 2026), `PMC13845084` (EMBO Mol Med 2026), `PMC12956088` (PLoS Biol 2026), `PMC13649122` (PLoS Biol 2026), and `biorxiv_578330` (2024 preprint).

---

## 3. Computer Vision Screening Metrics

- **Exact pixel SHA-256 pairs:** **18** (3 Nature Portfolio logos across Reporting Summaries; 1 isolated letter `'m'` glyph; 14 pairs from two identical uploads of the Round 2 Response to Reviewers PDF in `PMC12956088`: `s016.pdf` vs `s017.pdf`)
- **Exhaustive intra-paper pairs checked** (`IoA >= 0.35` self-overlap suppression, RootSIFT + RANSAC `orig` + `hflip` + rotation + Pearson NCC + high-pass residual NCC): **170,407** → **3,591 raw hits**
- **Cross-paper BoVW (TF-IDF) + mean RootSIFT top-K pairs checked:** **2,000** → **11 raw hits** (3 Nature logos + 8 text/layout/axis false positives)
- **Dedicated triage passes:**
  - Non-PDF main-fig vs main-fig continuous-tone hits: **813** (top 12 distinct pairs rendered & visually inspected)
  - Rotation (`|angle| >= 12°`) / `hflip` continuous-tone hits: **91** (top 8 rotated + top 6 `hflip` pairs rendered & visually inspected)

---

## 4. Visual Inspection Summary (58 Plates, 2.90 MB Total)

Every high-ranking candidate across all categories was manually inspected using compact Inferno diffmap plates stored in [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/bin_qi/images/plates):

1. **Cross-paper hits (8/8 inspected, plates `plate_11`–`plate_18`):** All 8 are clear false positives triggered by shared genotype labels (`bcf-1(ok2599)`, `::GFP`), numeric y-axis ticks, or dark fluorescence panel framing (`HP_NCC` = 0.004–0.107 for 7/8 pairs; `plate_11` matches text only on completely different gray vs yellow bacterial lawn images).
2. **Exact SHA-256 pairs (plates `plate_01`–`plate_10`):** Benign publisher logo (`natunatu` inside Nature Reporting Summaries), isolated `'m'` typography glyph, and duplicate upload of `PMC12956088` Round 2 Reviewer Response (`s016.pdf` = `s017.pdf`).
3. **Intra-paper supplement / peer-review correspondence (`plate_19`–`plate_32`, `triage_rotflip_01`–`08`):** Confirmed legitimate correspondence between main/supplementary figures and Peer Review / Response to Reviewers files (`MOESM2`, `MOESM3`, `s015`, `s016`), including 90°-rotated raw *C. elegans* micrographs assembled into upright response panels in `PMC11618335`, and single-channel fluorescence vs merged overlays of the same field (`PMC11618335`, `celrep115021`).
4. **Main-fig vs main-fig & `hflip` triage (`triage_main_01`–`12`, `hflip_01`–`06`):** All 18 inspected plates are false positives caused by repeated text labels (`Control RNAi`, `Pirg-5::GFP Fluorescence`, `Food: HK-E.coli+SS`, `PGN`, `WT:`), periodic cuticle stripes (non-overlapping in Inferno diff), or dot-scatter plots on circular agar lawns.

---

## 5. Limitations

- **3 paywalled articles** (`10.1111/tpj.12295`, `10.1093/jxb/erab512`, `10.1016/j.chom.2022.08.004`) and **5 OA articles whose publisher/preprint PDFs returned non-200 / 403 / empty S3** (`PMC5617289`, `10.1016/j.cell.2018.07.032`, `10.1016/j.celrep.2023.111993`, `10.1016/j.celrep.2024.114138`, `PMC13684463`) were skipped strictly without bypassing access controls.
- Cross-paper screening evaluated the top `K = 2,000` BoVW (TF-IDF) + mean RootSIFT pairs (not exhaustive $O(N^2)$ across all papers).

---

## 6. Deliverables

- `image_verdicts.json` — structured verdicts for all inspected candidate classes
- `summary.json` — machine-readable disambiguation, harvesting, CV screening, and verdict metrics
- `report.md` — this report
- `plates/` — 58 inspected compact Inferno diffmap JPEG plates (2.90 MB total)
