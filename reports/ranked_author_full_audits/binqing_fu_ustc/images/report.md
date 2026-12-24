# Modality 3 Image Forensics Report — Binqing Fu (傅斌清, USTC)

- **Rank**: 147 (`overall_rank 149`)
- **ORCID**: `0000-0002-7713-0001` | **OpenAlex**: `A5008578743`
- **Affiliation**: University of Science and Technology of China (USTC — Immunology / NK cells / Reproductive Immunology)
- **Overall Verdict**: **CLEAN** (`0` confirmed image duplications, `0` confirmed manipulations, `0` evidence plates retained)

## 1. Homonym Firewall & Legal OA Image Corpus
- **Total PubMed/OA candidates**: 138
- **Accepted (USTC Immunology)**: 77 (`first=9`, `co_first=2`, `corresponding_last=10`, `middle=56`)
- **Purged homonyms**: 61 (e.g., Biao Fu=12, Bina Fu=11, Bo Fu=6, Baoyue Fu=6, B/C Fu=5, Bowen Fu=4)
- **Accepted with PMCID**: 52
- **Legal OA native-DPI figures retrieved via AWS S3 (`pmc-oa-opendata`, versioned `{PMCID}.{v}/` layout)**: **43 / 52 papers (277 images, 2012–2026)**
  - Roles in screened OA image corpus: `first=2`, `co_first=1`, `corresponding_last=4`, `middle=36`
  - **Seed papers screened**:
    - `PMC10983113` (`10.1016/j.xcrm.2024.101476`, *Cell Rep Med* 2024, `middle`): 8 figs — **0** top-30 hits (**CLEAN**)
    - `PMC13021972` (`10.1038/s41467-026-69620-9`, *Nat Commun* 2026, `corresponding_last`): 7 figs — **0** top-30 hits (**CLEAN**)
- **Official Notices**: 0 retractions, 0 expressions of concern, 1 prior erratum (`PMC10653097`, *Blood* 2022, `10.1182/blood.2022015474` → Erratum `10.1182/blood.2023020134`, PMID `37052937`).

## 2. 2-Stage CV Forensics Summary
- **Figures screened**: 277 native-DPI images (`0` exact MD5 duplicate groups)
- **Panels segmented**: 3,081
- **Stage 1 within-figure SIFT self-matches**: 2
- **Stage 2 pairwise panel hash-triage hits**: 366 → **66** high-NCC (`≥ 0.88`) verified pairs
- **Total raw candidates**: 69 (top 30 plated: `within_figure=28`, `within_paper=2`, `cross_paper=0`)
- **Distinct PMCIDs represented in top 30**: 9 (`PMC10628888`, `PMC10653097`, `PMC11994419`, `PMC13589504`, `PMC13715253`, `PMC3305436`, `PMC3614924`, `PMC7413381`, `PMC8854499`)

## 3. Mandatory High-Resolution Visual Inspection (`0%` FP Gate)
15 candidate evidence plates (side-by-side native DPI + 400% CLAHE + Inferno diffmap), covering **all 9 distinct PMCIDs** and every figure cluster in the top 30, were inspected visually at `MediaResolution: "high"`:
- **All 15 inspected plates were rejected as benign false positives** (zero true duplications or manipulations):
  - **Shared plot/axis templates** (distinct data curves/bars/error bars/P-values): `CAND_02` (`PMC8854499`), `CAND_04`/`CAND_07` (`PMC3614924`), `CAND_17` (`PMC11994419`), `CAND_23` (`PMC3305436`)
  - **Shared flow-cytometry gating/contour templates** (distinct dot/contour distributions): `CAND_12`/`CAND_19`/`CAND_29` (`PMC10653097`)
  - **Same tissue/embedding, different gene/marker channel**: `CAND_09` (`PMC13589504` spatial transcriptomics), `CAND_25` (`PMC7413381` UMAP `CCL3` vs `CXCL2`)
  - **Comparative network/timeline schematics**: `CAND_01`/`CAND_05` (`PMC13715253` reused mouse icon schematic), `CAND_03` (`PMC7413381` `control` vs `stage` ligand-receptor diagram)
  - **Multi-panel microscopy layout grid template** (distinct cells/nuclei/CD41a spots/DIC contours): `CAND_10`/`CAND_11` (`PMC10628888` `NCI-H358`/`NCI-H520` vs `SK-MES-1`)

No evidence plates were retained locally because zero image integrity defects were confirmed.
