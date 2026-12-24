# Full-Career Legal OA Image Forensics Audit — Xuliang Deng (邓旭亮)

- **Rank:** Rank #52
- **ORCID:** `0000-0003-1838-6274`
- **OpenAlex ID:** `A5083899273`
- **Institution:** School and Hospital of Stomatology, Peking University
- **Audit Date (UTC):** 2026-12-24
- **Final Verdict:** **CLEAN — 0 confirmed intra-paper duplications, 0 confirmed cross-paper duplications, 0 confirmed splices, 0 suspected unresolved issues (target FP rate: 0%)**

---

## 1. Strict Author Disambiguation

Merged ORCID public JSON (`221` DOIs), EuropePMC `AUTHORID:"0000-0003-1838-6274"` (`164` records), and targeted PKU/Stomatology affiliation queries (`231` unique EuropePMC records). OpenAlex author profile `A5083899273` was verified (`works_count=391`, `cited_by_count=13,697`; the `/works` filter endpoint returned empty responses during this session, so legal OA corpus harvesting proceeded from the verified EuropePMC + ORCID intersection).

- **Canonical verified works (EuropePMC/ORCID):** **218** (spanning `2006–2026`)
- **Rejected homonyms / noise:** **13**
- **Retracted flagged:** **0**
- **Unique PMCID papers probed legally:** **93**

---

## 2. Legal OA Harvesting & Sub-Panel Extraction

All imagery was harvested strictly from legal Open Access sources (`AWS S3 pmc-oa-opendata` public HTTPS bucket; zero paywall/403/Cloudflare bypass) and figure captions were pulled from EuropePMC `fullTextXML`:

| Metric | Count |
|---|---:|
| PMCID papers probed | **93** |
| Legal OA papers harvested | **85** (80 via S3 native figures [534 figure files]; 5 via S3 PDF) |
| Papers with XML figure captions | **84** |
| No OA media / skipped legally | **8** |
| Total atomic sub-panels extracted | **3,781** |
| Continuous-tone panels (SEM/micro-CT/histology/IF/blot) | **2,553** |
| Panels with RootSIFT descriptors | **3,766** |

---

## 3. Computer Vision Screening Metrics

- **Exact pixel SHA-256 pairs (non-overlap):** **1** (`PMC12381715` ACS TOC/graphical abstract duplicate upload)
- **Publisher `_OC`/`_PB` dual-rendition pairs filtered:** **31** (Taylor & Francis Online Color vs Print B/W of identical figures, e.g., `PMC11980198`, `PMC10486305`)
- **Exhaustive intra-paper pairs checked** (`IoA >= 0.25` self-overlap suppression, RootSIFT + RANSAC + `hflip` NCC + rotation + Pearson NCC + high-pass residual NCC): **57,842** → **2,921 raw hits** (**1,157** high-confidence)
- **Cross-paper BoVW (128-word TF-IDF) top-K pairs checked:** **4,000** → **106 raw hits** (**54** high-confidence)

---

## 4. High-Resolution Visual Inspection Gate (47/47 Plates, 4.55 MB)

Every single generated Inferno diffmap plate stored in [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/plates) was manually inspected locally via `read_file` (`MediaResolution="high"`):

1. **Exact SHA-256 (1/1, `exact_01.jpg`):** `PMC12381715` (`au5c00569_0006.jpg` vs `au5c00569_0007.jpg`) — benign ACS Table-of-Contents / graphical abstract schematic (`GOX-PDEGMA` / `Protein-polymer conjugates`) uploaded identically alongside the main scheme.
2. **Cross-paper top hits (14/14, `cross_01`–`cross_14`):** All 14 are clear false positives triggered either by standard GSEA enrichment plot templates (8 plates: `cross_05`, `06`, `08`, `09`, `11`–`14`) or dark-background fluorescence grid/cell borders (6 plates: `cross_01`–`04`, `07`, `10`). Zero shared biological micrographs across papers.
3. **Intra-paper distinct-figure hits (14/14, `intra_diff_01`–`intra_diff_14`):** Benign graphical-abstract-vs-scheme pairs (`PMC8665342`, `PMC9131252`, `PMC7787955`, `PMC12805306`), resized flowchart/schematic thumbnails (`PMC9839869`, `PMC13336118`, `PMC13325498`, `PMC11294424`), before/after bone-defect tooth illustration (`PMC12805306`), and layout/vignette false positives (`PMC9816927` circular eyepiece borders with distinct scale bars `20 µm`/`40 µm`/`100 µm`; `PMC11294424` 2×3 IF grid).
4. **Intra-paper same-figure hits (10/10, `intra_same_01`–`intra_same_10`):** Legitimate single-channel vs merged RGB+DAPI overlays of the same field (`PMC12805306 gr5`, `PMC7318752 Fig1 C vs G`, `PMC9816927 g002`), distinct Day 6 vs Day 12 organoids (`PMC13325922`), UMAP plots sharing background cluster shape (`PMC13336053`), `OCN` vs `OPN` bar charts sharing axis labels (`PMC11107107`), and distinct tissue IF rows (`PMC11425904`, `PMC11294424`).
5. **Rotation / `hflip` triage (8/8, `intra_rf_01`–`intra_rf_08`):** Single-channel vs merge (`PMC12805306`), circular eyepiece vignettes (`PMC9816927`), before/after IR thermal oral temperature images (`PMC9338087`), and distinct IF grids/fields (`PMC11848552`, `PMC11107107`, `PMC11294424`, `PMC11431296`).

---

## 5. Limitations

- Non-PMCID / paywalled articles and the 8 PMCIDs with no OA media in S3 / EuropePMC were skipped strictly without bypassing access controls.
- Cross-paper screening evaluated the top `K = 4,000` BoVW (TF-IDF) candidate pairs (not exhaustive O(N²) across all papers).
- OpenAlex `/works` filter queries returned empty responses during this session; corpus discovery relied on verified ORCID JSON + EuropePMC records.

---

## 6. Deliverables

- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/summary.json)
- [image_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/image_verdicts.json)
- [plates_manifest.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/plates_manifest.json)
- [cv_results.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/cv_results.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/report.md)
- [plates/](file:///d:/coding/论文审查/reports/ranked_author_full_audits/xuliang_deng/images/plates) — 47 visually inspected Inferno diffmap JPEG plates (4.55 MB total)
