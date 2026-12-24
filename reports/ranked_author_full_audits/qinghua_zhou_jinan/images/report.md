# Rank 120 — Qinghua Zhou (`周庆华`, Jinan University) — Modality 3 Image Forensics Report

- **Author & Institution**: Qinghua Zhou (`周庆华`), Biomedical Translational Research Institute, Jinan University (Guangzhou, China)
- **ORCID**: `0000-0003-0468-9266` | **OpenAlex**: `A5047351745`
- **Seed DOIs**: `10.1038/s41467-022-28469-4` (`PMC8828817`), `10.1038/s41467-026-68813-6` (`PMC12957315`)
- **Prior Career Eras Verified via ORCID**: Yale University (2013–2015), University of Colorado Boulder MCDB (2006–2012), Tsinghua University (2003–2006), Nankai University (1999–2003)
- **Overall Verdict**: **CLEAN (`34/34 = 100.0%` audited legal OA papers with `0` verified `L1`/`L2`/`L3` image integrity findings)**

## 1. Homonym Firewall & Clean Denominators

Explicitly separated **Qinghua Zhou (`周庆华`, Jinan University)** from homonym **Qinghua Zhou (`周清华`, Sichuan University / West China Hospital / Tianjin lung cancer)**:

| Metric | Count |
|---|---:|
| Candidate PMIDs fetched via PubMed EFetch XML | 68 |
| Rejected homonyms (`1` lung cancer topic + `4` no matching author) | **5** |
| Verified total (incl. 4 notices/errata/reply) | 63 |
| Verified research articles (excl. notices) | 59 (`pre-2022`: 26, `2022–2026`: 33; `last_corr`: 19, `first`: 3, `middle`: 37) |
| Verified research articles with PMCID | 44 (`pre-2022`: 18, `2022–2026`: 26) |
| **Audited legal OA papers with readable figures (AWS S3 `pmc-oa-opendata`)** | **34** (`pre-2022`: **13**, `2022–2026`: **21**; `last_corr`: **13**, `first`: **1**, `middle`: **20**) |
| Total harvested figures / CV-readable figures scanned | 210 / **204** (`2` corrupt supplementary MOESM TIFFs skipped) |
| Subpanels extracted / Intra-fig pairs / Intra-paper cross-fig pairs | 724 / 1,875 / 568 |
| Cross-paper dHash pairs / SIFT-verified cross-paper pairs | 20,138 / 4 |
| Raw CV alerts / Top candidate plates inspected via `read_file` (`high` res) | 73 / **30** |
| Native-DPI deep verifications | **2** (`PMC12957315` Fig. 1g gels; `PMC7041755` Fig. 6D worms) |
| **Confirmed `L1` / `L2` / `L3` image findings** | **`0` / `0` / `0`** |

## 2. Key Native-DPI & Notice Checks

1. **`PMC12957315` (*Nat Commun* 2026, Seed, `last_corr`) — Fig. 1g PCR Genotyping Gels**:
   - Flagged by intra-figure copy-move detector (`NCC=0.966`, `HP-NCC=0.871`) due to identical gel layout and lane labels (`1-cell` through `N2`).
   - Native-DPI inspection ([verify_native_PMC12957315_Fig1_gels.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/qinghua_zhou_jinan/images/plates/verify_native_PMC12957315_Fig1_gels.jpg)) confirms **distinct experimental gels** with clearly different band intensities across `64-cell` to `L1` lanes (`mptDf1/+ × N2` vs `alkb-1^D247A; mptDf1/+ × alkb-1^D247A`). Verdict: **CLEAN (benign FP)**.
2. **`PMC7041755` (*Aging* 2020, `last_corr`) — Fig. 6D *C. elegans* `HSP-60::GFP` Images**:
   - Flagged by subpanel similarity (`inliers=49`, `HP-NCC=0.663`, native green-channel unwarped `NCC=0.8239`).
   - Native-DPI inspection ([verify_native_PMC7041755_Fig6D_worms.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/qinghua_zhou_jinan/images/plates/verify_native_PMC7041755_Fig6D_worms.jpg)) confirms **distinct sets of three worms** (`Control` vs `2 mM uric acid`) with different curvature, thickness, and fluorescent GFP foci; high NCC was driven by dark background, parallel orientation, and identical `"HSP-60::GFP"` / `"20 μm"` labels. Verdict: **CLEAN (benign FP)**.
3. **Existing Notices Checked (No Half-Patched Image Errata)**:
   - `10.1038/s41467-024-51312-x` (`PMC11339256`, Author Correction for `PMC10550995` *Nat Commun* 2023): text/methods omission clarifying 24 h starvation in Fig. 1a–f.
   - `10.1093/nar/gkab365` (`PMC8191760`, Erratum for `PMC8053112` *NAR* 2021): co-author affiliation numbering typo.
   - `10.1038/s41467-024-51448-w` (`PMC11339254`): Matters Arising reply regarding ENDOG tissue specificity.
   - `10.1038/s41556-026-02017-4` (`PMID 42303820`, 2026 Author Correction for `10.1038/s41556-025-01829-0`): no PMC full text or abstract available.

## 3. Scope & Limitations

- All 30 top-ranked CV alert plates (`cand_01`–`cand_30`) and 2 native-DPI zoom plates were visually inspected locally at high resolution and are archived under `plates/` (all `<= 200 KB`).
- Non-OA/embargoed articles (`10` PMC records without AWS S3 figures, including 2026 *Autophagy* articles and *Science* 2016 `PMC5469823`, plus `15` non-PMC articles) were outside legal OA figure harvesting scope.
- This Modality 3 image audit establishes zero reproducible image duplication/manipulation anomalies within the 34 readable legal OA papers examined; it does not cover Source Data spreadsheets or reagent sequences (audited separately in sibling modalities).
