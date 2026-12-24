# Full-Career Legal OA Image Forensics Audit — R32 Linyong Zhu (朱麟勇)

- **Batch / Rank**: Batch 7 #2 — R32
- **Identity**: Linyong Zhu (朱麟勇), East China University of Science and Technology (ECUST) / Shanghai Jiao Tong University (SJTU)
- **Identifiers**: ORCID `0000-0002-0398-7213` | OpenAlex `A5006050211`
- **Verdict**: **0 confirmed L1 / 0 confirmed L2 image findings** across the entire legally accessible OA corpus (38/38 rendered plates visually verified).

## 1. Identity-Pinned Corpus & OA Coverage Denominator
- Raw OpenAlex author record works: **170** (169 fetched via cursor + ORCID + EuropePMC + PubMed cross-check)
- Homonyms purged (logged): **29**
- Deduplicated career records (2001–2026): **144** (**141** research articles/reviews + **3** official errata/corrections; **0** retractions)
- Strictly legal OA harvest outcome (research denominator = **141**):
  - **OA harvested**: **27 / 141 (19.1%)**
    - AWS S3 `pmc-oa-opendata` native lossless figure packs: **24 papers** (**178 native figures**)
    - AWS S3 `pmc-oa-opendata` OA PDF: **1 paper**
    - Direct publisher HTTP-200 OA PDF: **2 papers**
  - **Paywalled / HTTP 403** (not bypassed): **11**
  - **OA unreachable / HTML only**: **4**
  - **No OA URL listed**: **99**

## 2. Panel Extraction & Bounded Scalable Matching (Executed on R2)
- Raw panels extracted: **1,182** (`s3_subpanel`: 920, `pdf_subpanel`: 175, `pdf_raster`: 64, `s3_native_fig`: 23)
- Valid SIFT panels (`>= 12` keypoints): **1,136**
- Intra-paper exhaustive matching (`IoA < 0.35`): **30,179** pairs checked (**7** overlapping boxes skipped), **651** candidate hits
- Cross-paper bounded BoVW + pHash shortlist: **5,258** raw pool -> capped at **K = 2,000** verified pairs, **2** candidate hits
- Auto-tagging breakdown across 653 hits: `same_figure` (448), `no_auto_tag` (187), `likely_white_bg_plot_or_schematic` (65), `same_fig_fluor_merge_vs_channel` (31), `same_fig_roi_zoom_inset` (22), `very_sparse_white_bg` (20), `same_fig_partial_overlap_possible_inset` (17), `same_fig_fluor_channel_split` (13)

## 3. Visual Verification Summary (38 / 38 Plates Inspected)
All **32** top-ranked candidate plates plus **6** supplementary cross-figure plates (total **2.88 MB**, `< 4 MB` limit; zero original PDFs synced locally) were visually inspected:
- **Cross-paper hits (Plates 01–02)**: Both confirmed **FALSE_POSITIVE** (fluorescence vs TEM micrograph; solubility scatter plot vs cell viability bar chart).
- **Caption-verified workflow reuse (Plate 09, `PMC13626041`, *Science Advances* 2026)**: Fig. 3 (p. 6) representative STED-FLIM Control cell is legitimately reused in Fig. 4A (p. 7) VGG16-UNet demultiplexing workflow schematic.
- **Structural biology comparison (Plate 20, `PMC11511665`, *Nature Chemical Biology* 2024)**: Legitimate comparison of two distinct RNA binding pockets (`A30/G67/C29/G24/C69/A68/U23` in Extended Data Fig. 14 vs `A15/G76/C14/G9/C78/A77/U8` in Fig. 6).
- **Remaining 34 plates**: Graphical abstract / Scheme 1 / publisher summary graphic (`Figa_HTML`) reuses (10), schematic icon/diagram reuses (17), distinct bar/line plot templates (3), and text-only/unrelated false positives (2).

## 4. Official Errata / Corrections Recorded
1. `10.1038/nmeth0917-928b` (2017, *Nature Methods*) — Erratum: *Genetically encoded fluorescent sensors reveal dynamic regulation of NADPH metabolism*
2. `10.1039/d3cc90186f` (2023, *Chemical Communications*) — Correction: *Reinforced hydrogel network building by a rapid dual-photo-coupling reaction for 3D printing*
3. `10.1038/s41589-025-01892-6` (2025, *Nature Chemical Biology*) — Author Correction: *Imaging the dynamics of messenger RNA with a bright and stable green fluorescent RNA*

## 5. Limitations
- **114 / 141** research articles (80.9%) had no legally accessible OA PDF/figures (paywalled, HTTP 403, or subscription-only chemistry journals such as *Angew. Chem.*, *JACS*, *Adv. Mater.*, *Chem. Commun.*). This audit therefore speaks strictly to the **27 legally accessible OA papers** and makes no claims regarding paywalled articles.
