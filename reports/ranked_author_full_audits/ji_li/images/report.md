# Full-Career Legal OA Image Forensics Audit — R38 Ji Li (李吉)

**Batch**: Batch 8 #3  
**Identity Anchor**: Ji Li, Department of Dermatology / Hunan Key Laboratory of Aging Biology, Xiangya Hospital, Central South University  
**ORCID**: `0000-0003-0931-5562` | **OpenAlex**: `A5089118003`  
**Audit Execution**: All downloads, raster/sub-panel extraction, SIFT/BoVW/dHash matching, and Inferno diffmap rendering executed remotely on R2 (`OMP_NUM_THREADS=1`, max 3 threads, HTTP timeout ≤ 15 s). Strictly legal open-access sources only.

---

## 1. Identity Disambiguation & OA Denominator

- **Raw OpenAlex claimed works**: `389` (OpenAlex `A5089118003` contained numerous homonym merges)
- **Homonyms purged**: **`600`** total (`531` during Step 1 strict affiliation/topic gating + `69` during post-clean removal of non-Xiangya/non-dermatology OpenAlex merges)
- **Verified career corpus (1995–2026)**: **`483`** papers (`234` with PMCID, `474` with DOI)
- **Legal OA harvest**:
  - **`oa_harvested`**: **`219`** (`45.3%` of verified corpus; `93.6%` of PMCID papers)
    - `s3_pmc_oa_figs`: `199` papers (**`1,101`** native high-res figures)
    - `s3_pmc_oa_pdf`: `15` papers
    - `openalex_oa_pdf`: `4` papers
    - `epmc_ft_pdf`: `1` paper
  - `paywalled_or_403`: **`32`**
  - `oa_unreachable_or_html_only`: **`3`**
  - `no_oa_url`: **`218`**
  - `skipped_notice`: **`11`** (plus `1` bracketed `[Corrigendum]`, `PMC10705037`, retained in image pool and rediscovered as a live positive control)

---

## 2. Extraction & Bounded Matching Summary

- **Papers with extracted panels**: **`206`**
- **Total extracted image units**: **`4,605`** (`1,107` parent figures + `3,498` atomic sub-panels)
  - `plot_or_white_bg`: `1,895`
  - `brightfield_or_color`: `1,632`
  - `western_or_gray`: `786`
  - `fluorescence_dark`: `292`
- **Units indexed with ≥ 6 SIFT descriptors**: **`4,581`**
- **Intra-paper exhaustive matching (`IoA < 0.35`)**: **`56,047`** pairs checked → `2,263` raw geometric hits
- **Cross-paper bounded BoVW/TF-IDF + dHash shortlist (cap `K ≤ 2,000`)**: **`768`** candidates verified → **`2`** geometric hits (both from the same figure pair `PMC10705037` vs `PMC6203154`)
- **Auto-tags**: `10` `same_figure_channel_split`, `25` `same_figure_roi_zoom`, `976` `plot_template_risk`

---

## 3. Mandatory Visual Verification & Adjudication

We visually inspected **`34` unique rendered plates** via `read_file` (primary `plates/` plus `plates_bio/` filtered to remove publisher `_OC`/`_PB` twins and repeated plot templates, ensuring **100%** of cross-paper and top non-plot biological candidates were inspected).

### Headline Result: **0 New Unaddressed L1 / L2 Image Duplications**

1. **Cross-Paper Live Positive Control (`BIO#01`: `PMC10705037` vs `PMC6203154`)**
   - `PMC10705037` (*International Journal of Oncology* 2024, `10.3892/ijo.2023.5591`, `[Corrigendum] Downregulation of CD147 induces malignant melanoma cell apoptosis via the regulation of IGFBP2 expression`) vs `PMC6203154` (*IJO* 2018, `10.3892/ijo.2018.4579`).
   - **Visual match**: Panels A–D (all 14 Western blot bands + quantification bar graphs) are identical (`inliers=47/118`, `NCC=0.876`, `scale=0.872`), while Panel E (`LY294002`, IGFBP2/CD147/β-actin/GAPDH) and Panel F are replaced.
   - **Adjudication**: **Published Corrigendum / Known Post-Publication Record** (NOT a new unaddressed duplication). Confirms pipeline sensitivity to single-panel Western blot replacements across papers.
2. **All Remaining 33 Inspected Unique Plates**: **Clean False Positives / Benign** (publisher `_OC`/`_PB` color/B&W twins, PCA/bar/GSEA/ROC/Venn/LD plot templates, flow cytometry axis templates with distinct dot distributions, graphical abstract/overview schematics, UniProt text list, and distinct skin histology/IF/Western/colony panels matched on shared headers).

---

## 4. Historical Notices Catalogued in Corpus (`12` total)

| Year | Journal | DOI | Type / Title |
|---|---|---|---|
| 2026 | *Biochemical Pharmacology* | `10.1016/j.bcp.2026.118166` | Corrigendum: RJT-101 in melanoma |
| 2025 | *Cell Death & Disease* | `10.1038/s41419-025-08184-w` | Correction (2nd): miR-377 skin fibroblasts |
| 2025 | *Food & Function* | `10.1039/d5fo90087e` | Correction: Probiotics / LL37 rosacea |
| 2024 | *Int. J. Oncology* | `10.3892/ijo.2023.5591` | **[Corrigendum]**: CD147 / IGFBP2 melanoma (`PMC10705037`, Figure 4 Panel E) |
| 2024 | *JMIR Medical Informatics* | `10.2196/57654` | Correction: CNN diagnosis of rosacea |
| 2024 | *JAAD* | `10.1016/j.jaad.2023.11.050` | Response to comments (paroxetine rosacea RCT) |
| 2022 | *BMC Cancer* | `10.1186/s12885-022-09368-9` | **Retraction Note**: Baicalein / Ezrin A431 skin carcinoma |
| 2021 | *Biochemical Pharmacology* | `10.1016/j.bcp.2020.114372` | Corrigendum: CX-F9 RSK2 melanoma |
| 2021 | *JAAD* | `10.1016/j.jaad.2020.05.064` | Reply (vitiligo epidermic grafting) |
| 2021 | *JAAD* | `10.1016/j.jaad.2021.01.091` | Reply |
| 2019 | *Cell Death & Disease* | `10.1038/s41419-019-2097-9` | Correction (1st): miR-377 skin fibroblasts |
| 2017 | *IJMS* | `10.3390/ijms18091899` | Correction: Whole exome sequencing in psoriasis |

---

## 5. Limitations

- `253` of `483` verified papers (`32` paywalled/403, `218` no OA URL, `3` unreachable/HTML-only) were legally inaccessible without bypassing paywalls; this audit covers the **219** legally harvested OA papers (**206** with extracted panels).
- Zero original PDFs were synced locally; only compact JSON summaries, `report.md`, `image_verdicts.json`, and JPEG verification plates are stored locally.
