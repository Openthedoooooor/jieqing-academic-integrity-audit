# Modality 3 Image Forensics Report — Rank 103: Guilian Zhang (张桂莲)

- **Affiliation**: Second Affiliated Hospital of Xi'an Jiaotong University, Dept. of Neurology
- **Identifiers**: ORCID `0000-0002-9682-093X` | OpenAlex `A5062617303`
- **Seed DOIs**: `10.1002/advs.202411873` (`PMC12463099`, *Adv Sci* 2025, last 22/22); `10.1038/s41598-024-53788-5` (`PMC10859379`, *Sci Rep* 2024, last 13/13)
- **Final Verdict**: **CLEAN (`24/24 = 100.0% CLEAN`, `0` L1 violations, `0` L2 violations, `2` L3 informational notes)**

## 1. Corpus Discovery & Legal OA Harvest
- **Candidate PMIDs fetched**: `61` (PubMed E-utilities + EuropePMC; OpenAlex API returned HTTP 429 during this run)
- **Accepted papers**: `47` (`14` rejected homonyms/unmatched; `0` already retracted)
- **PMCID papers**: `26` (`24/26` harvested legally via AWS S3 `pmc-oa-opendata.s3.amazonaws.com`; `PMC13109821` and `PMC6765588` had no legal OA figures available)
- **Unique figure images screened**: `106` (`0` Wiley early-view duplicates, `5` exact SHA-256 duplicates removed)

## 2. Two-Stage CV Screening & Mandatory Local High-Res Visual Gate
- Screening ran strictly on **R2** (`OMP_NUM_THREADS=4`, 4 workers) checking within-figure (`none/hflip/vflip`), cross-figure same-paper (`none/hflip/vflip`), and cross-paper pairs.
- Raw CV hits: `within=98`, `cross_figure_same_paper=8`, `cross_paper_incl_correction=2` (exclusively the known correction pair `PMC12921126` ↔ `PMC13053707`).
- Rendered **27 comparison plates** and inspected **27/27** locally via high-resolution visual review (`read_file`, `MediaResolution="high"`).

## 3. Informational Notes (L3 — Non-Violations)
1. **`PMC7155271` (`10.1186/s12883-020-01706-3`, *BMC Neurol* 2020, last author 12/12)** — Plates `P15`, `P16`, `P18`, `P19`:
   - Fig. 1b (`XJTU-YXYEM8892`, `2019-02-26 09:04`, `x3.0k`, `30 um`) and Fig. 1d (`XJTU-YXYEM8895`, `2019-02-26 09:10`, `x4.0k`, `20 um`) show the same field of view of the **same `non-rtPA` thrombus specimen** captured 6 minutes apart at `1.32x` magnification ratio (`inliers=57`, `NCC=0.9461`).
   - Exact caption: *"SEM of the rt-PA (a, c) and the non-rtPA thrombus (b, d). The red arrow indicates erythrocytes, blue is platelets, and yellow is fibrin"*. Both panels belong to the same group (`non-rtPA`); zero cross-condition misrepresentation.
   - Live Crossref status: `updated-by=0`, `update-to=0` (unretracted, no notices).
2. **`PMC12921126` (`10.1007/s10571-026-01682-1`) ↔ `PMC13053707` (`10.1007/s10571-026-01721-x`, *Cell Mol Neurobiol* 2026, middle 8/10)** — Plate `P01`:
   - Published Correction notice comparing original schematic `Fig 2` (`AMPK` box) vs corrected schematic `Fig a` (blank box). Verified via live Crossref `updated-by`/`update-to` links.

## 4. Cleanup & Hygiene
- Bulky `raw_figures/` directory deleted on R2 after plate sync.
- Automated hygiene scan confirms `0` server-home path leaks and `0` raw email strings across all synced JSON/MD deliverables.
