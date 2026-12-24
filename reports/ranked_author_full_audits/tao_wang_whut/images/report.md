# Modality 3 Image Forensics Report — Rank 125: Tao Wang (`王涛`, Wuhan University of Technology)

- **ORCID**: `0000-0002-5887-534X`
- **OpenAlex**: `A5100453558`
- **Seeds**: `10.1038/s41467-023-42071-2` (`PMC10562425`, *Nat. Commun.* 2023) & `10.1038/s41467-024-51359-w` (`PMC11316771`, *Nat. Commun.* 2024)
- **Verified Career Institutions**: Wuhan University of Technology (2015–present, School of Materials Science and Engineering); University of Sheffield (2009–2015, Dept. of Physics and Astronomy); University of Surrey (2005–2009, PhD/Postdoc, Physics)
- **Overall Verdict**: **CLEAN (`0` L1/L2/L3 image anomalies; `0` retractions/EoCs/errata across all 11 legal OA PMCID papers)**

## 1. Strict Homonym Firewall (`Tao Wang`)
- Raw unique candidates (ORCID cached works + EuropePMC ORCID + EuropePMC strict name/WHUT + seeds): **229**
- Total verified works: **206**
- Pass-1 PMCID corpus: **15**
- **Pass-2 Homonym Firewall dropped 4 PMCID papers** (total rejected homonyms/unverified: **27**):
  - `PMC7885730` (`10.1021/acsaelm.0c00985`) — Sheffield EEE GaN/LED Tao Wang homonym
  - `PMC6428818` (`10.1038/s41598-019-41579-2`) — Sheffield EEE ITO-nanowire Tao Wang homonym
  - `PMC10724388` (`10.1002/advs.202304179`) — WHUT electrocatalysis group (no ORCID, no seed/coauthor overlap)
  - `PMC7229212` (`10.1038/s41598-020-64510-6`) — unverified Chiang Mai Univ TiO2 collaboration (no ORCID, no coauthor overlap)
- **Final clean PMCID corpus**: **11 papers** (2016–2026), including both *Nature Communications* seeds.

## 2. Legal OA Harvest & 2-Stage CV Screening Denominators
- **Harvest Source**: AWS S3 `pmc-oa-opendata` (legal OA native figures + JATS XML captions)
- **Papers harvested**: **11 / 11 (100% native figures, 0 unavailable)**
- **Total native figures**: **72**
- **Total extracted subpanels**: **271** (`265` feature-extracted, `6` skipped low-texture)
- **Intra-paper pairs checked**: **3,952**
- **Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC)**: **34,980** (`28` promoted to Stage 2 RootSIFT + RANSAC Homography)
- **Total CV candidates**: **111** (`2` cross-paper, `47` intra-paper cross-figure, `62` intra-figure)
- **Comparison plates rendered**: **26** (`88–147 KB` each)

## 3. Visual Gate & Caption Verification Findings
1. **Cross-paper hits (`2 / 2` — BENIGN, attributed review reproduction)**
   - `plates/plate_01_cross_paper_PMC6096983_PMC4746663.jpg` (`score=0.962`, `inliers=126`, `hp_ncc=0.940`)
   - `plates/plate_02_cross_paper_PMC6096983_PMC4746663.jpg` (`score=0.960`, `inliers=207`, `hp_ncc=0.936`)
   - *Evidence*: `PMC6096983` (*Adv. Sci.* 2018 review) Figure 5a–b explicitly states: *"Reproduced under the terms and conditions of the Creative Commons Attribution license 4.0.32 Copyright 2016, the authors."* (citing `PMC4746663`, *Sci. Rep.* 2016).
2. **AFM candidate (`PMC11316771`, Seed 2 — BENIGN false positive)**
   - `plates/plate_03_intra_paper_cross_fig_PMC11316771_PMC11316771.jpg` (`score=0.657`, `inliers=28`, `overlap=0.22`)
   - *Evidence*: Different scale bars and roughness values (`RMS=1.4 nm, 200 nm` vs `RMS=1.2 nm, 400 nm`); 4x Inferno diffmap shows unstructured mismatch inside the fibril region.
3. **2D GIWAXS, J-V, bar chart, and chemical schematic candidates (`BENIGN`)**
   - Plates 04–05, 09, 14–17, 21–22, 25–26: Shared legend/axis labels (`Control`, `Overlap`, `Overlap-DIO`, `Overlap-BN`) or plot templates across distinct scientific panels.
   - Plates 18, 20, 24 (`PMC11316771`): Distinct 2D GIWAXS scattering patterns sharing identical axes/beamstops (`Fig3_s6` displays `(021)` and `(11-1)` Bragg reflections absent in `Fig1_s6/s7`).
   - Plate 23 (`PMC13496198`): Chemical reaction schematic (`O` anhydride monomer vs `N` imide derivative).

## 4. Live Crossref Retraction / Erratum Check
- All **11 / 11** verified PMCID papers returned `0` retractions, `0` expressions of concern, and `0` errata/corrections via Crossref REST API.
