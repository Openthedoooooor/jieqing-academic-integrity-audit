# Modality 3 Image Forensics Report — Rank 121: Qingjun Zhou (周庆军)

- **Target**: Qingjun Zhou (`周庆军`), Shandong First Medical University / Shandong Eye Institute
- **ORCID**: `0000-0002-7770-9275` | **OpenAlex**: `A5037001394`
- **Seeds**: `10.1038/s41467-025-60476-z` (2025, *Nat Commun*, `last_or_corr`) & `10.1167/iovs.67.2.16` (2026, *IOVS*, `PMC12889183`, `last_or_corr`)
- **Bottom Line**: **`0` L1 image fabrication findings**, **`2` L2 findings** (both **pre-2022, middle-author** papers: 1 pixel-identical supplementary bar-graph duplication in `PMC8142710` Fig. S4; 1 undisclosed shared baseline control group in `PMC4762577` Fig. 4E vs 6E). **Both seeds and all 26 `last_or_corr` OA papers are 100% CLEAN.**

---

## 1. Corpus, Firewall & Harvest Denominators

- **Strict Homonym Firewall**: Anchored on ORCID `0000-0002-7770-9275`, exact author names (`Qingjun Zhou` / `Qing-Jun Zhou`), and Shandong Eye Institute / Shandong First Medical University / Qingdao Eye Hospital / ophthalmology affiliations. Rejected homonyms: **`3`**.
  - *Note*: OpenAlex works endpoint returned 0 (transient rate limit) and PubMed ESearch returned 0 on the corrected re-run; all **90** harvested PMCIDs were strictly verified via EuropePMC `OPEN_ACCESS` core metadata + firewall.
- **AWS S3 (`pmc-oa-opendata`) Harvest**: **90 / 90 (100%)** papers harvested (`89` `s3_native_figs`, `1` `s3_pdf_embedded`, `0` unavailable) → **636 native figures** → **2,781 subpanels**.

| Era | Total Scanned | L1 | L2 | CLEAN | Clean % |
|---|---:|---:|---:|---:|---:|
| **pre-2022** | 30 | 0 | 2 | 28 | 93.3% |
| **2022–2026** | 60 | 0 | 0 | 60 | 100.0% |
| **Total** | **90** | **0** | **2** | **88** | **97.8%** |

| Authorship Role | Total Scanned | L1 | L2 | CLEAN | Clean % |
|---|---:|---:|---:|---:|---:|
| **last_or_corr** | 26 | 0 | 0 | 26 | 100.0% |
| **first** | 2 | 0 | 0 | 2 | 100.0% |
| **middle** | 62 | 0 | 2 | 60 | 96.8% |

---

## 2. 2-Stage CV Screening & High-Res Local Visual Gate

- Features extracted: **2,616 / 2,781** panels (`165` low-texture skipped).
- Pairs screened: **52,843** intra-paper + **3,420,420** cross-paper Stage-1 (`8,101` Stage-2 RANSAC verified).
- Total CV candidates: **372** (`304` intra-figure, `58` intra-paper cross-figure, `10` cross-paper).
- High-resolution local `read_file` visual gate: **29 plates inspected** (25 primary + 3 extra histology/blot + 1 full-resolution native Figure S4).

---

## 3. Verified Findings (Live Crossref Checked)

### L2-01 — `PMC8142710` (`10.1167/tvst.10.6.27`, 2021, *TVST*, `middle` author)
- **Issue**: **Pixel-identical duplicated bar graph in Supplementary Figure S4 (`HTGFBR2` vs `HTGFBR3`)** (`score=0.890`, `inliers=51`, `hp_ncc=0.977`, `raw_ncc=0.985`, `overlap=0.95`). Every bar height, error bar, donor dot (`n=3`), significance bracket (`*`, `****`), and axis tick (0–200) is identical.
- **Status**: Unretracted, no correction/erratum on Crossref.
- **Calibration**: Likely copy-paste assembly error in a supplementary RNA-seq FPKM bar chart (`middle` author).
- **Evidence Plates**: [`plate_22_intra_figure_PMC8142710.jpg`](plates/plate_22_intra_figure_PMC8142710.jpg), [`PMC8142710_s004_full.jpg`](plates/PMC8142710_s004_full.jpg)

### L2-02 — `PMC4762577` (`10.1371/journal.pone.0149865`, 2016, *PLOS ONE*, `middle` author)
- **Issue**: **Undisclosed shared baseline control bars in `Fig 4E` vs `Fig 6E`** (`ROS`, `GSH`, `TAC`; `score=0.642`, `hp_ncc=0.656`, `raw_ncc=0.883`). Both `550 mOsm` (white) and `550 mOsm+SP` (black) bars appear pixel-identical between the Akt inhibitor V panel (Fig 4E) and the NK-1 receptor antagonist panel (Fig 6E), while neither caption discloses control reuse.
- **Status**: Unretracted, no correction/erratum on Crossref.
- **Calibration**: Common multi-inhibitor experimental baseline reuse lacking explicit caption disclosure — **not** evidence of fabrication (`middle` author).
- **Evidence Plate**: [`plate_07_intra_paper_cross_fig_PMC4762577.jpg`](plates/plate_07_intra_paper_cross_fig_PMC4762577.jpg)

### INFO-01 — Cross-Paper Hits (Benign Official Publisher Correction)
- All **10** cross-paper CV hits (`top score=0.966`) are between `PMC9276680` (`10.1038/s41421-022-00397-z`) and its official **Publisher Correction** `PMC9374743` (`10.1038/s41421-022-00452-9`), confirmed via Crossref `update-to`.
- All other **26** visually inspected candidate plates (including seed `PMC12889183`) were **clean false positives** (expected fluorescence channel merges, UMAP plots, finite-element diagrams, distinct Western blot layouts, and distinct bar charts).
