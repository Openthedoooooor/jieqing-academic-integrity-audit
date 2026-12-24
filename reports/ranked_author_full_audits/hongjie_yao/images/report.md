# Modality 3: Legal OA Image Forensics — Rank 107 Hongjie Yao (姚红杰)

- **ORCID**: `0000-0003-2144-0147` | **OpenAlex**: `A5051729484`
- **Seeds**: `10.1038/s41392-026-02696-3` (*STTT* 2026, `PMC13179957`), `10.1038/s44318-024-00086-5` (*The EMBO Journal* 2024, `PMC11099042`)
- **Overall Verdict**: **CLEAN — `25/25` (`100.0%`) legally OA S3-available papers CLEAN (`0` confirmed L1/L2 image duplications; `22/22` CV candidate plates visually rejected as benign)**

## 1. Corpus Disambiguation & Exact Clean Denominators

- **Discovery**: EuropePMC ORCID (`22`), PubMed ORCID (`22`), expanded PubMed full-name disambiguated search (`58` raw -> `49` verified Hongjie Yao records; `9` homonyms rejected cleanly).
- **Non-notice research records**: `47` (`Guangzhou_China`: `44`, `NIH_US`: `3`).
- **Prior notices excluded from main denominator**: `2` (`2017 Cell Stem Cell` `10.1016/j.stem.2017.03.014`, `2015 Nature Cell Biology` Corrigendum `10.1038/ncb3235`).
- **PMC full-text non-notice papers**: `29` (`Guangzhou_China`: `26`, `NIH_US`: `3`).
- **Legal AWS S3 `pmc-oa-opendata` harvest**: **`25/29`** downloaded cleanly (`149` figures total; `4` unavailable non-OA manuscripts: `3` `NIH_US` 2008–2012 + `1` `2013 JBC`).
  - **Era split (audited)**: `Guangzhou_China`: `25/25` (2015–2026); `NIH_US`: `0/3` (non-OA author manuscripts without S3 figure deposits).
  - **Authorship role split (audited)**: `last_or_corr`: `21/25`; `co_senior_or_late`: `1/25`; `middle`: `3/25`.

## 2. Benign EMBO Press S3 Duplicate-Numbering Artifact (`PMC11099042`)

In seed paper #2 (`PMC11099042`, `10.1038/s44318-024-00086-5`, *The EMBO Journal* 2024), `PMC11099042.xml` mapped Expanded View figures and main figures onto colliding filenames, producing **3 byte-identical MD5 duplicate pairs on PMC S3**:
- `44318_2024_86_Fig1_HTML.jpg` (`Figure EV1`) ≡ `44318_2024_86_Fig2_HTML.jpg` (`Figure 1`)
- `44318_2024_86_Fig3_HTML.jpg` (`Figure EV2`) ≡ `44318_2024_86_Fig6_HTML.jpg` (`Figure 3`)
- `44318_2024_86_Fig5_HTML.jpg` (`Figure EV3`) ≡ `44318_2024_86_Fig10_HTML.jpg` (`Figure 5`)

These are classic **benign EMBO Press PMC S3 export overwrite artifacts** (NOT author-introduced image duplication) and were excluded from CV hits.

## 3. 2-Stage CV Screen & Mandatory Local High-Res Visual Gate

- **Unique figures screened**: `146` (`149` downloaded minus `3` benign EMBO MD5 duplicates).
- **Comparisons executed**: Intra-figure copy-move (`146` figures) + all pairwise intra-paper and cross-paper RootSIFT/HP-NCC checks (`10,585` pairs, original + HFlip).
- **Raw CV candidates**: `22` (`14` intra-figure copy-move, `4` intra-paper cross-figure, `4` cross-paper).
- **Visual inspection**: All `22/22` rendered comparison plates were synced locally (`3.73 MB`) and inspected via `read_file` at `MediaResolution="high"`:
  - `5` text/header/ruler label matches (plates 01, 02, 03, 05, 16)
  - `10` chart/heatmap/plot/legend/schematic templates (plates 04, 07, 10, 11, 13, 17, 18, 20, 21, 22)
  - `3` expected split-channel IF overlays (plates 08, 15, 19)
  - `2` repeated blot/axis label stacks with distinct underlying bands (plates 06, 14)
  - `1` bisulfite lollipop-dot grid self-shift (plate 09)
  - `1` conserved 3D protein structure schematic (`STAG2-RAD21` bound to ANKRD11 vs CTCF in `PMC11789155`, plate 12)
- **Confirmed L1 / L2 duplications**: **`0`**

## 4. Live Crossref Notice Check & Hygiene

- **Crossref live check**: `15/25` DOIs resolved (`0` retractions, `0` updates); remaining `10` returned HTTP 429 / read timeout under Crossref rate limiting.
- **Hygiene**: Bulky temp directories (`figures/`, `xmls/`, `raw_papers/`) deleted on R2 (`4.2 MB` residual metadata/plates). Local deliverables verified clean (`0` server home-path leaks, `0` raw email leaks).
