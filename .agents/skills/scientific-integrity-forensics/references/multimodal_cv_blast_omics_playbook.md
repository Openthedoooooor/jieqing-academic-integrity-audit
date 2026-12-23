# Multi-Modal Forensics Playbook: Image CV/GPU, BLAST+ESM, ICLAC v14, Omics & Statcheck

This reference codifies the battle-tested pipelines across **3,009 visually audited image papers (`0.0%` FP), 4,674 BLAST-audited papers (`0.0%` FP), 245 ICLAC v14 hits, and 278+ live multi-API omics audits**.

---

## 1. Image Forensics (2-Stage CV / GPU + Mandatory Full-DPI Lossless Gate)

### Strategic Targeting (Pre- vs Post-Proofig Migration Law)
- **Post-Proofig (2022–2026) flagship OA** has very low image duplication (`< 0.5%`–`1.0%` — e.g., `0/150` across 6 heavy Excel-L1 hubs in Wave-5) because major publishers deployed automated pre-publication screeners (Proofig / ImageTwin).
- **Highest-Yield Image Targets**:
  1. **Pre-Proofig Historical Era (`2013–2020`)** in oncology/cell-biology OA (*Cell Death Dis*, *Mol Cancer*, *Theranostics*, *JECCR*, *Int J Biol Sci*, *Cell Prolif*, *Front Oncol*, *Oncogene*);
  2. **Half-Patched Erratum / Corrigendum Papers**: Papers with an existing `Published Erratum` that fixed Panel A while leaving Panel B, a WB lane, a bar/scatter plot, or a DAPI channel flip completely uncorrected! (Always segregate panels ALREADY fixed by the erratum into `ground_truth_recalls` — never count them as new findings!)
  3. **Composite Vector/Scatter/KM-Survival Plots**: Bar+dot plots and Kaplan-Meier survival curves pasted across different treatment protocols (e.g., `+RTX` vs `+Fer-1` with unedited `"HHcy+RTX"` header; `mKLF4` plasmid vs oral `Pravastatin` 100.0% identical sub-day KM steps labeled `*` vs `P=0.07`).

### Mandatory Two-Stage Pipeline & Zero-FP Visual Gate
1. **Stage 1 (Fast Indexing & Sub-Panel Segmentation)**:
   - Segment composite figures into atomic sub-panels (`photo/fluorescence` vs `Western blot strips` vs `charts`) so whole-figure borders and text headers do not dominate matching.
   - Screen both **intra-paper** and **within-lab cross-paper** pairs across $D_4$ dihedral transforms (`Orig`, `HFlip`, `VFlip`, `Rot90`, `Rot180`) + single-channel `R/G/B` and pseudo-color `R↔G` swaps.
   - Use **RootSIFT + RANSAC** (server CPU) or **DINOv2 + LightGlue** (local GPU, `<= 5.5 GiB` VRAM, 300-DPI native PDF rasterization).
2. **Stage 2 (Automated High-Pass & Spatial-Spread Filtering)**:
   - Reject matches driven solely by rectangular black borders, scale bars, `kDa` text labels, or uniform backgrounds using **Bio-HP-NCC** (high-pass interior correlation excluding 10% border margin) + spatial inlier spread + valid homography determinant (`det ≈ ±1`).
   - Auto-separate same-row fluorescence single-channel vs Merge panels and declared low-mag/high-mag inset zooms.
3. **Stage 3 (NON-NEGOTIABLE 300-DPI / 4K Lossless PDF & Human-Eye Verification Gate)**:
   - **Empirical Warning**: 640px automated CV frequently scores **`HP-NCC = 0.89–0.995` on 100% BENIGN Western blots and IVIS mice** (proven on 5 flagship papers in Wave-5!).
   - NEVER call an image L1 from low-res thumbnails. Always extract the **lossless native-DPI raster from the official OA PDF / supplementary PDF**, render:
     - Full original context of Panel A and Panel B (showing labels & captions);
     - Warped A vs Target B + Cyan/Red overlay + 4–5× Inferno diffmap + 400–600% CLAHE zoom on background micro-grain;
   - Verify against full JATS XML + Supplementary PDF that the two panels represent **genuinely independent experimental protocols/cohorts** (not declared shared controls) AND check PubMed/Crossref/PubPeer for prior errata.

---

## 2. Primer / shRNA / sgRNA BLAST + ESM `.docx/.xlsx` Harvester

### Why ESM Table Extraction Is Mandatory
- Across our Wave-5 & Wave-6 sweeps (`1,586` OA papers, `18,307` sequences), **`67%–73%` of all oligonucleotide sequences and `67%–79%` of all verified L1 units lived inside Springer Nature / publisher ESM `.docx` and `.xlsx` supplementary tables**, NOT in the PMC main-text XML!
- Always harvest BOTH PMC JATS XML tables AND publisher ESM `.docx` / `.xlsx` / BioC tables.

### Strict Zero-FP BLAST Verification Rules
- Build local NCBI RefSeq `blastn-short` databases (Human, Mouse, Rat, *C. elegans*, *Drosophila*, Yeast, common vectors `pEGFP`/`Luciferase`).
- **Confirmed Hard `L1` Categories** (requiring `0` mismatches to wrong target and `>= 4–6` mismatches or non-alignment to claimed target):
  1. **Wrong-Target Gene** (e.g., `siACSS2` -> `Human HDAC3`; `shFTSJ3` -> `Human USP13`; `CCL20` -> `Human TIGIT`; `Parkin` -> `GATD1`);
  2. **Cross-Species Mismatch** (e.g., human primer amplifying mouse ortholog in human cells, or 4/4 mouse BMSC primers amplifying human genes);
  3. **Negative-Control Hijack** (`siRNA-NC` / `shCtrl` 100% matching the paper's OWN headline target gene!);
  4. **Broken Identical/Same-Strand Pair** (`F == R` verbatim copy-paste or non-identical `+`/`+` same-strand pair incapable of exponential PCR amplification — note: track pure `F == R` separately from non-copy-paste wrong-target errors in global comparisons!).
- **Reject as Benign (`0%` FP)**:
  - Valid gene aliases/synonyms (`HGNC` / `MGI` official alias lookup required before flagging!);
  - Intron-spanning genomic primers where one primer sits in a promoter/intron (verify against genome assembly, not just mRNA RefSeq, for ChIP-qPCR / genotyping primers!);
  - Minor 1-nt internal typo at 5' end with intact `>= 15 bp` 3' match and valid amplicon (`L3` info only).

---

## 3. Official ICLAC v14 Misidentified Cell Lines (Strictly Harmonized as `L2`)

- Always load the official **ICLAC Register v14 Table 1** (`540+` misidentified cell lines + synonyms: `L-02/LO2/HL-7702`, `BGC-823`, `MGC-803`, `SMMC-7721`, `BEL-7402`, `BEL-7404`, `SPC-A1`, `SGC-7901`, `CNE-1/2`, `HONE-1`, `HEp-2`, `Tca8113`, `HO-8910`, `WRL-68`, `EC9706`, `QSG-7701`, `SUNE1`, `QBC-939`, `MKN28`, `OCM-1`).
- **Four Mandatory FP Filters**:
  1. Confirm **active wet-lab culture/assay use** in Methods/Results/Figures (reject passing mentions in Introduction/Discussion/Citations — e.g., `"Bel7402 [68]"` or `"McCoy's 5A medium"`!);
  2. Check full XML for **explicit disclosure** (e.g., `"OCM-1 (a M14 derivative)"` -> BENIGN);
  3. Flag **High-Severity Aggravating Contexts** (still harmonized as `L2` in counters, highlighted in narrative): false `"obtained from ATCC"` claims, false STR authentication claims, or verbatim `"none of the cell lines used appear in the ICLAC register"` declarations while actively using `HL-7702/L-02`;
  4. Segregate **ICLAC Table-2** lines (`U-87 MG`, `U-937`, `J-82`, `Eca-109`) as `L3` info-only.

---

## 4. Live Multi-API Omics Verification & Biomedical `statcheck`

### Omics Lockout Best Practices (Lessons from C102 & C109)
- Always filter out third-party reused accessions (verify the accession is **author-generated** in Data Availability Statement) and restrict lockout audits to **`>= 12 months` post-publication**.
- **Dual-API Anti-FP Check for Proteomics (`PXD`)**: ProteomeCentral frequently exhibits sync lag (HTTP 404) for Chinese submissions hosted publicly on iProX — ALWAYS double-check `iProX ProXI API` before calling a `PXD` accession locked!
- **Secondary Mirror Check**: Search the paper's Data Availability Statement for public mirrors (Figshare, Zenodo, OMIX, GitHub, ScienceDB); locked primary + public mirror = `L2`, not `L1`.
- **Anti-Confirmation-Bias Reporting**: Report live omics non-availability **transparently alongside (and separable from)** hard data-manipulation/reagent-error `L1` counts (C109 proved MetaboLights `63.7%` HTTP-401 lockouts reflect systemic EBI ISA-Tab curation failure rather than specific Excel fraud).

### Biomedical `statcheck` Guardrails
- Recompute exact two-tailed p-values via `scipy.stats` (`t`, `F`, `chi2`, `r`) from reported test statistics & degrees of freedom.
- **ALWAYS check for multiple-testing adjustments** (Bonferroni, Holm, Benjamini-Hochberg FDR, Tukey/Dunnett post-hoc) and one-tailed test declarations before flagging a mismatch — over 80% of naive XML `statcheck` hits are benign adjusted p-values!
- Highest-value `statcheck` hits come from **recomputing raw Source Data Excel tables directly** (catching missing-zero typos like `p = 0.0097` printed as `0.097` that invert biological conclusions).
