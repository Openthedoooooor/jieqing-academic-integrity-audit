# Full-Career Legal OA Image Forensics Audit — Sibao Wang (王四宝)

- **Target Author**: Sibao Wang (王四宝), Center for Excellence in Molecular Plant Sciences (CEMPS / SIPPE), Chinese Academy of Sciences, Shanghai (earlier Johns Hopkins Malaria Research Institute)
- **Identifiers**: ORCID `0000-0002-5880-0815` | OpenAlex `A5012376501`
- **Audit Date (UTC)**: `2026-12-24`
- **Final Image Integrity Verdict**: **CLEAN (`0` confirmed L1, `0` confirmed L2, `0` prior errata/retractions across `26` visually audited OA image papers)**

## 1. Identity-Pinned Corpus & Legal OA Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| Raw merged records (ORCID + OpenAlex + EuropePMC + PubMed) | 236 | Year span 1998–2026 |
| Purged homonyms (`purged_homonyms.json`) | 140 | Removed CEMPS plant-biology `Wang S`, pediatric-cardiology/CHD chest-X-ray `Sibao Wang`, mechanical-engineering, and organic-catalysis homonyms |
| Prior correction/retraction notices (FP9) | 0 | None found in PubMed/ORCID/EuropePMC |
| **Identity-pinned primary papers** | **96** | **39 with PMCID; 49 flagged OA/PMCID/PDF** |
| **Legal OA harvested (`oa_harvested`)** | **28** | 15 publisher HTTP-200 OA PDFs + 11 AWS S3 `pmc-oa-opendata` native figure sets + 2 S3 OA PDFs |
| Paywalled or HTTP 403 (`paywalled_or_403`) | 17 | Strictly respected; zero paywall bypass |
| No OA URL / non-PDF | 51 | 50 `no_oa_url` + 1 `http_200_non_pdf` |
| **Papers with extracted figures/panels** | **26** | 2 S3 OA PDFs (`PMC9723443`, `PMC7076131`) were text-only with 0 rasters |

## 2. Extraction & Bounded Matching Summary

- **Panels extracted**: `784` total (`139` full figures + `645` atomic sub-panels; `0` boilerplate hits across >= 4 papers; `629` feature-indexed atomic panels).
- **Intra-paper matching**: `11,315` pairs exhaustively verified (`IoA < 0.35`, normal + horizontal-flip RANSAC affine).
- **Cross-paper matching**: `2,000` top LSH/pHash shortlisted pairs verified (capped from `9,548` raw voted pairs; bounded `K <= 2,000`).
- **Verified geometric hits**: `180` (`1` cross-paper, `61` intra-paper cross-figure, `9` intra-paper flip/rot, `109` intra-paper same-figure).
- **Auto-tagged benign categories**: `67` `same_fig_plot_template`, `37` `plot_or_text_template`, `17` `same_fig_channel_split`, `1` `same_fig_roi_inset`, `58` `none`.
- **Plates rendered & visually inspected**: **`32/32` (`2.01 MB` total, `< 150 KB` per plate)** via `read_file`.

## 3. Full-Page Deep-Dive Context Verifications (0% FP Control)

Two fluorescence microscopy pairs received high-resolution full-page verification:

1. **Plate #16 — `PMC12647148` (*Nature Communications* 2025;16:10443, `10.1038/s41467-025-65407-6`, Fig. 3e)**
   - Automated alignment: `116/116` inliers, `NCC=0.981`, `hpNCC=0.976`, `gradNCC=0.979`, pure-black diffmap.
   - Full-page inspection (`ctx/PMC12647148_page5.jpg`, `ctx/PMC12647148_p5_x1310_annotated.jpg`): `s04` is **`dsGFP` DAPI** (col 1, row 2) and `s06` is **`dsGFP` Merge** (col 1, row 3). Because the corresponding `dsGFP` **TUNEL** green channel (col 1, row 1) contains zero positive cells (blank black), the `Merge` image is legitimately pixel-identical to the `DAPI` channel. Column 2 (`dsdesat1`) shows a completely distinct tissue field with abundant green TUNEL puncta.
   - **Adjudication**: **`BENIGN`**.

2. **Plate #22 — `PMC13379395` (*Nature Communications* 2026;17:6535, `10.1038/s41467-026-72631-1`, Fig. 1h)**
   - Automated alignment: `17/18` inliers, `NCC=0.769`.
   - Full-page inspection (`ctx/PMC13379395_page2.jpg`, `ctx/PMC13379395_p2_x35_annotated.jpg`): `s07` (`Anta-275`) and `s09` (`Ago-275`) are completely distinct Aag2 cell fields; alignment was driven by the identical white `30 μm` scale bar and black frame.
   - **Adjudication**: **`BENIGN`**.

## 4. Remaining 30 Inspected Plates

All remaining 30 plates (including the single cross-paper hit `#01` `PMC9942893` vs `PMC7096160`) were visually verified via `read_file` as benign non-duplications: distinct bar charts (`#01`, `#03`–`#07`, `#12`–`#15`, `#17`–`#20`, `#25`–`#27`), vector schematics/icons (`#02`, `#08`, `#09`, `#11`, `#28`), chemical structures (`#10`, `#21`, `#23`), distinct tissue fields (`#24`, `#29`, `#32`), and repeated diagonal x-axis text labels (`#30`, `#31`).

## 5. Final Verdict

- **Confirmed L1 (unretracted image duplication)**: **`0`**
- **Confirmed L2**: **`0`**
- **Clean visually audited OA image papers**: **`26`**
- **Caveat**: `17` paywalled/403 papers and `51` papers without legal OA PDFs remain outside the legal OA image-audit denominator.
