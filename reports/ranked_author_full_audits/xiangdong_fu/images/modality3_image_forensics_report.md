# Modality 3: Legal OA Image Forensics — Rank 81: Xiangdong Fu (傅向东, IGDB CAS)

**Audit Identifiers**: ORCID `0000-0001-9285-7543` | OpenAlex `A5069625727` | Target: Institute of Genetics and Developmental Biology (IGDB), Chinese Academy of Sciences (plant/rice genetics)
**Homonym Guardrail**: Strictly **excluded** `Xiang-Dong Fu` (付向东, UCSD / Westlake University; RNA splicing / PTB / neurobiology) as well as unrelated non-plant homonyms (wireless antennas, metasurfaces, sentiment analysis, Mo isotopes, pulmonary TB, gatifloxacin, surgical endoscopy, wind loads, video recording).

---

## 1. Corpus Disambiguation & Denominators

| Stage / Metric | Count |
|---|---:|
| Raw merged works (ORCID: 113; OpenAlex: 0 [HTTP 429]; EuropePMC ORCID/IGDB/fullname: 103 / 126 / 147) | 180 |
| Stage 1 homonym/noise exclusions (non-plant/UCSD/Westlake/RNA-splicing/unrelated) | 45 |
| Stage 2 strict plant/IGDB affiliation exclusions (incl. TB `PMC8889291`, `PMC8865484`, CRISPR-Argonaute `PMC8445740`) | 15 |
| **Strictly verified Xiangdong Fu (IGDB CAS) publications** | **120** |
| Strictly verified publications with PMCID | 47 |
| **Legally accessible OA PDFs downloaded & audited (native DPI)** | **23** |
| Unreachable/non-OA PMCIDs (bot-gated/HTML redirect at PMC/publisher) | 24 |
| Cross-PDF repeated logo/icon hashes auto-excluded | 1 |
| **Native-DPI embedded images extracted** (non-blank, `>= 120×120 px`) | **263** |
| **Total indexed panels/sub-panels** (native + gutter-segmented sub-panels) | **789** |
| Rich photographic / blot / gel / microscopy panels screened (`is_rich`) | 776 |
| Cropped photographic / blot / gel / microscopy sub-panels (`frac_white < 0.72`, `uniq >= 18`) | 309 |
| Pairwise 8-dihedral `dHash`/`pHash` comparisons (intra: 16,798; cross: 283,902) | 300,700 |
| Pairwise native-image SIFT + RANSAC geometric comparisons | 29,890 |
| Dedicated cropped photo-subpanel 8-dihedral + NCC comparisons | 47,586 |
| Stage 1 hits (`hash`: 1,074; `native SIFT`: 73; `copy-move`: 120) | 1,267 |
| Stage 2 verified candidate pairs (`screening_summary.json`) | 101 |
| Dedicated cropped sub-panel pairs with `NCC >= 0.72` | 25 |
| **Evidence plates rendered & visually inspected locally via `read_file` (`high`)** | **43** |
| **Visually confirmed image-integrity violations (fabrication / inappropriate duplication)** | **0** |

---

## 2. Visual Verification Gate Results (43 High-Resolution Plates Inspected)

Every rendered candidate plate was inspected locally at high resolution (`MediaResolution="high"`):

- **Top 20 Pairwise Candidates (`plates/pair_01_*.jpg` – `plates/pair_20_*.jpg`)**: **0 confirmed hits (20/20 benign)**
  - `P01` (`PMC10606894` vs `PMC10814556`, `dH=0, pH=0, NCC=1.0`): MDPI `CC BY` license badge on page 1.
  - `P02`–`P09`, `P11` (`PMC5829230`, *Sci. Rep.* 2018): Distinct bar charts sharing identical axis/hatch templates; different bar heights and error bars.
  - `P10`, `P15`, `P17` (`PMC11698830`, *Nat. Commun.* 2025): Vector/illustrated rice root clipart reused inside a conceptual model diagram (not experimental data).
  - `P12` (`PMC9363410`, *Nature* 2022): Distinct protein crystal structures and EMSA gels; SIFT matched repeated helix/band geometry.
  - `P13`, `P18`, `P19` (`PMC5981155` vs `PMC9513473`): Distinct rice plants, grains, and assays; SIFT matched shared font labels (`Relative expression level`, `WT`, axis ticks).
  - `P14` (`PMC10606894`): Distinct PCR (459 bp) vs LAMP agarose gels; SIFT matched lane header labels `1–8, M`.
  - `P16` (`PMC2562044`, *Nature* 2008): Overlapping PDF layer export of the `GID1/DELLA/PIF3` conceptual working model and adjacent blots on page 4.
  - `P20` (`PMC9513473`): Distinct rice grain phenotypes (`WT/LGW-OE1/LGW-OE2` vs `WT/lgw/lgw/pActin::GW7`); SIFT matched axis labels.
- **Top 10 Intra-Image Copy-Move Candidates (`plates/cm_01_*.jpg` – `plates/cm_10_*.jpg`)**: **0 confirmed hits (10/10 benign)**
  - All 10 clusters stem from repeated clipart/vector elements (`CM01` root diagram, `CM07` DNA/plant schematic) or repeated text/axis/antibody labels (`WT`, `lgw`, `Anti-OsCESA4/7/9`, `Leaf`, `Sheath`, `Cell length`, `Cell number`). In `CM09` (`PMC7889784`), every Western blot panel under TM, DEX, and PEG is visually distinct.
- **Top 12 Cropped Photographic/Blot/Microscopy Sub-Panel Pairs (`plates/sp_01_*.jpg` – `plates/sp_12_*.jpg`)**: **0 confirmed hits (12/12 benign)**
  - `SP01`–`SP09`, `SP11`, `SP12`: Dark-field single-nucleus fluorescence microscopy or blank controls across papers with distinct shapes, colors, and scale bars.
  - `SP10` (`PMC2562044`, *Nature* 2008, Fig. 4d, `dH=8, pH=16, NCC=0.7994`) + full-page context `plates/context_PMC2562044_p4.jpg`: Confirmed two adjacent **distinct** anti-MYC Co-IP blots (`35S-TAP-RGL1` vs `35S-TAP-RGL2`) showing clearly different upper smear intensities and lower doublet band shapes.

---

## 3. Live Errata / Correction / Retraction Check

- **Retractions**: **0** found in the 120 strictly verified Xiangdong Fu (IGDB CAS) papers.
- **Linked Published Corrections**: **1** notice identified via EuropePMC:
  - `10.1073/pnas.2507697122` (2025): *Correction for Zhou et al., tRNA selectivity during ribosome-associated quality control regulates the critical sterility-inducing temperature in two-line hybrid rice* (linked to `PMC11831146` / `10.1073/pnas.2417526122`). Note: PNAS full PDF was not legally retrievable without subscription/bot-gate, so this is logged as metadata-only.

---

## 4. Limitations & Fairness Note

- This image-forensics pass covers **23 legally accessible OA PDFs** (including *Nature*, *Nature Plants*, *Nature Communications*, *Cell Research*, *Genome Biology*, *PLOS*, *BMC*, *Scientific Reports*, *Frontiers*, and *MDPI*). The remaining 24 PMCIDs and non-OA subscription papers (e.g., *Molecular Plant*, *Nature Genetics*, *The Plant Cell*, *PNAS*, *Plant Biotechnology Journal*) were not downloaded due to access/bot controls.
- Within the 23 audited legal OA PDFs (789 indexed panels / 309 photographic sub-panels), **zero** visually confirmed image duplications, splices, or fabrications were identified.
