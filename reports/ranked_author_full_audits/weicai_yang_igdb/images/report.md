# Modality 3: Plant-Safe Legal OA Image Forensics — Rank 129: Wei-Cai Yang (杨维才)

- **Institution**: Institute of Genetics and Developmental Biology, CAS (IGDB CAS)
- **ORCID**: `0000-0003-0252-7079` | **OpenAlex**: `A5068046498`
- **Seeds**: `10.1038/s41467-025-62067-4` (*Nat Commun* 2025, `PMC12311136`, **SCREENED**, 6 figs / 38 panels, 0 anomalies); `10.1038/s41477-020-0599-1` (*Nature Plants* 2020, paywalled / no PMCID)
- **Overall Verdict**: **CLEAN** — **0 `L1`**, **0 `L2`**, **0 `L3`** verified image anomalies.

## 1. Strict Disambiguation & Clean Denominators
- PubMed EFetch XML inspected: **144** unique articles (`Yang, Wei-Cai` + `Yang, Weicai` + anchored `Yang, W C` + EuropePMC + ORCID+seed DOIs).
- Verified clean corpus: **116** papers (`pre-2022`: **82**, `2022-2026`: **34**; `last/corr`: **76**, `middle_or_first`: **40**).
- Rejected homonyms / unanchored: **28** ({"target_author_not_found": 17, "reject_insufficient_anchor": 10, "reject_ambiguous_initial_unanchored": 1}).
- Legal OA PMCIDs targeted (AWS S3 `pmc-oa-opendata`): **57** (`pre-2022`: **41**, `2022-2026`: **16**; `last/corr`: **40**, `middle_or_first`: **17**).
- **Readable OA papers screened with figures**: **33** / 57 (`unavailable on S3`: **24**).
  - Screened era breakdown: `{"2022-2026": 15, "pre-2022": 18}`
  - Screened role breakdown: `{"last/corr": 26, "middle": 7}`
  - Screened era x role: `{"2022-2026|last/corr": 12, "2022-2026|middle": 3, "pre-2022|last/corr": 14, "pre-2022|middle": 4}`
- **Total native figures harvested**: **197** | **Extracted panels**: **647** (feature-extracted: **636**, low-texture skipped: **11**).

## 2. Two-Stage CV Screening Results (R2, `OMP_NUM_THREADS=4`)
- Intra-paper pairs checked: **9472**
- Cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC): **201930** (Stage 2 SIFT/RANSAC: **561**)
- Total CV candidates: **57** (`intra_paper_cross_fig`: 10, `intra_figure`: 47, `cross_paper`: **0**).
- Compact comparison plates rendered & visually inspected locally (`MediaResolution=high`): **26**.

## 3. Mandatory Visual Inspection Summary (`0%` FP)
Every single rendered comparison plate (`plate_01` to `plate_26`) was inspected locally at high resolution alongside figure captions/JATS XML. All **26/26** plates were conclusively cleared as benign false positives:

| Category | Count | Details |
| :--- | :---: | :--- |
| `other_benign` | 26 | Cleared via high-res visual + caption/XML check |

### Key Verified Clears
- **`PMC12678686` (*J Integr Plant Biol* 2025, `10.1111/jipb.70037`, `last/corr`) — Plates #07 & #08**: Full-figure + JATS XML verification confirmed `JIPB-67-3167-g006.jpg` (`jats-graphic-5`) is the publisher Graphical Abstract / TOC graphic reusing **Figure 3A–B** (`JIPB-67-3167-g002.jpg`, WT & *cpop1* nodules and O₂ microsensor profile) verbatim. Not a numbered figure reuse or scientific duplication.
- **`PMC7336374` (*Plant Biotechnol J* 2020, `10.1111/pbi.13380`) — Plates #21, #22, #24**: Co-IP Western blot panels (`MADS16-GFP`, `PIN1a-GFP`, `PIN1b-GFP`) matched strictly on identical printed labels (`FLAG-PID`, `FLAG-GST`, `Anti-FLAG`, `Anti-GFP`). 4x Inferno diffmaps confirm genuinely distinct band morphologies and intensities.
- **`PMC7513868` — Plate #01**: Publisher color (`_OC`) vs grayscale print (`_PB`) duplicate asset of the same kinesin/microtubule schematic.
- **`PMC3324470` — Plate #02**: Distinct data tables (Table 2 vs Table 3) sharing identical column header templates.
- **`PMC13084079` (*Plant Commun* 2026, `10.1016/j.xplc.2025.101678`, `corr`) — Plates #12, #25, #26**: Distinct agronomic trait bar charts (Figure 1B–H).
- **`PMC12392965` (*Plant Biotechnol J* 2025) — Plate #20**: Distinct chromosome copy-number plots (`WT/#748` vs different aneuploid line).
- **Live Crossref Check**: `0` retractions, corrections, or expressions of concern across `10.1038/s41467-025-62067-4`, `10.1038/s41477-020-0599-1`, `10.1111/jipb.70037`, and `10.1111/pbi.13380`.

## 4. Cleanup & Privacy Hygiene
- Bulky temporary `raw_figs/`, `pdfs/`, `xmls/`, and `panels/` deleted on R2 after verification.
- Verified `0` `[redacted-path] path leaks and `0` raw email leaks across all synced JSON/MD deliverables.
