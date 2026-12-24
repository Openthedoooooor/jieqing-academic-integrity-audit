# Modality 3 Image Forensics Report — Rank 139 (`overall_rank 141`): Yuhua Sun (`孙玉华`, IHB CAS)

- **ORCID**: `0000-0001-7902-9022`
- **OpenAlex**: `A5056919239`
- **Institution**: Institute of Hydrobiology, Chinese Academy of Sciences (IHB CAS); career history includes University of Georgia (2008–2015) and Max Planck Institute for Developmental Biology (2007–2008)
- **Seed DOIs**: `10.1038/s41467-020-16799-0` (*Nature Communications* 2020, `PMC7293280`) & `10.7554/eLife.108272` (*eLife* 2026, `PMC13549621`)
- **Final Verdict**: **CLEAN — `0` undisclosed image integrity concerns (`0` `L1`, `0` `L2`, `0` `L3`)**.

## 1. Disambiguation & Clean Denominators

| Metric | Count |
|---|---|
| Total unique candidates screened (PubMed EFetch XML + EuropePMC + ORCID + seeds) | 260 |
| Rejected homonyms / non-target records (incl. 1 purged clinical trisomy-7 paper) | 233 |
| Verified target records | 30 |
| Verified records with PMCID | 20 |
| Legal OA PMCID papers harvested successfully via AWS S3 `pmc-oa-opendata` | **17 / 20 (85%)** |
| — By period: `2022–2026` | **10 / 10 (100%)** |
| — By period: `pre-2022` | **7 / 10 (70%)** *(3 older middle-author manuscripts lacked S3 media)* |
| — By role: `last/corr` | **15 / 15 (100%)** |
| — By role: `middle` | **2 / 5 (40%)** |
| Raw native-resolution OA figures downloaded | 147 |
| Subpanels extracted (`panels_index`) | 563 |
| Subpanels retained for CV (excluding 13 low-feature panels) | 550 |
| Live Crossref/PubMed retraction or erratum notices | **0** (24 DOIs checked) |

## 2. Two-Stage CV Screening Results

- **Stage 1 Shortlist**: 1,028 candidate pairs (347 intra-paper, 681 cross-paper) using vectorized high-pass normalized cosine similarity + dihedral dHash (orig, hflip, vflip, rot180).
- **Stage 2 Geometric Verification** (RootSIFT + RANSAC Homography + Bio-HP-NCC): **16** geometric hits (`0` cross-paper, `3` intra-paper cross-figure, `13` intra-figure).
- All **16** comparison plates plus **1** full-resolution verification figure (`verify_PMC2680843_fig5_full.jpg`) were synced locally and inspected at `MediaResolution="high"`.

## 3. Noteworthy Positive-Control Finding (Disclosed Benign Reuse — 0% FP)

- **Paper**: Webster DM, Teo CF, Sun Y, Wloga D, Gay S, Klonowski KD, Wells L, Dougan ST (2009), *BMC Developmental Biology*, `10.1186/1471-213X-9-28` (`PMC2680843`, `PMID: 19383152`). **Role**: Middle author (3rd of 8, University of Georgia — pre-IHB).
- **Plate**: [plate_09_intra_figure_PMC2680843_PMC2680843.jpg](plates/plate_09_intra_figure_PMC2680843_PMC2680843.jpg) & full figure [verify_PMC2680843_fig5_full.jpg](plates/verify_PMC2680843_fig5_full.jpg).
- **CV Measurement** (Fig. 5B vs 5C top-half embryo crop): `45` RANSAC inliers, `Pearson r = 0.85825`, `MAE = 9.608`, `MedianAE = 2.0/255` over `12,583` overlapping pixels.
- **JATS XML Figure 5 Caption Verification**:
  > *"B and C are duplicate images of the same control embryo."*
- **Verdict**: **DISCLOSED DUPLICATE CONTROL (BENIGN)** — demonstrates high CV sensitivity while enforcing strict `0%` false-positive caption gating.

## 4. Remaining 15 Plates (All Confirmed False Positives)

- **3 intra-paper cross-fig** (`#01` `PMC11395604` distinct zebrafish swimming-tank heatmaps; `#02`, `#03` `PMC9475114` distinct WISH embryos with different `n/N` counts).
- **12 intra-figure** (`#04` `PMC9475114` distinct WISH probes; `#05` `PMC10083224`, `#06`/`#12`/`#15`/`#16` `PMC11395604`, `#10` `PMC6172302` bar/line plots; `#07` `PMC7341970` distinct uncropped IP-Western blots `1°IP: FLAG` vs `2°IP: CHD4`; `#08` `PMC11395604` distinct confocal IF brain montages; `#11` `PMC11395604` & `#14` `PMC13549621` color legends; `#13` `PMC2680843` distinct flow cytometry plots).

## 5. Deliverables & Hygiene

- All outputs stored locally in this directory: [summary.json](summary.json), [image_verdicts.json](image_verdicts.json), [report.md](report.md), and `plates/*.jpg` (17 compact JPGs).
- Bulky temporary `raw_figs/`, `panels/`, `pdfs/`, and `xmls/` deleted from R2.
- Verified `0` server home-path leaks and `0` raw email leaks across all synced JSON/MD files.
