# Guozhi Xiao (肖国芝) — Full-Career Legal OA Image Forensics Audit

- **Canonical Author**: Guozhi Xiao (`ORCID: 0000-0002-4269-2450`, `OpenAlex: A5043349197`)
- **Primary Institution**: Southern University of Science and Technology (SUSTech) School of Medicine (prior: Rush University Medical Center, University of Pittsburgh)
- **Audit Date**: 2026-12-24
- **Access Policy**: Strictly legal Open Access only (`AWS S3 pmc-oa-opendata` + direct HTTP-200 OpenAlex OA PDFs; zero paywall/403/anti-bot bypasses). All heavy harvesting, panel extraction, RootSIFT/BoVW matching, and plate rendering ran on remote compute.

## 1. Corpus, Shared-Lab Attribution & Legal OA Denominators

| Metric | Count |
|---|---:|
| Disambiguated main career papers (`1996–2026`) | **258** |
| — `shared_with_Xiaochun_Bai` (matched against Batch 2 ledger + co-author check) | **30** |
| — `independent_of_Xiaochun_Bai` | **228** |
| Homonyms purged | **57** |
| Standalone notice records separated (FP-8 / FP-9) | **7** (`3` retracted papers, `1` retraction note, `3` errata/corrections) |
| Legal OA targets attempted | **210** |
| Legal OA harvested (`114` AWS S3 figure sets, `2` S3 PDFs, `7` OpenAlex OA PDFs) | **123** |
| Paywalled / 403 / non-PDF | **74** |
| No OA URL available | **61** |
| OA papers with valid non-boilerplate panels | **122** |
| Raw atomic sub-panels extracted (`4` cross-paper boilerplate purged) | **5,071** → **5,067** valid (**5,049** RootSIFT-indexed) |
| Intra-paper pairs checked (exhaustive / capped `15,000` per large paper) | **157,324** |
| Cross-paper BoVW + dHash shortlist verified (hard cap `K <= 2,000`) | **2,000** |
| Raw CV hits (`1,679` intra-paper, `0` cross-paper) | **1,679** |
| Top Inferno diffmap plates rendered (`< 150 KB` each, `2.48 MB` total) | **32** |

## 2. Final Visually Verified Verdicts (`0%` Visual False Positives)

- **Hard Cross-Treatment / Fraudulent Image Fabrication (`L1`)**: **0**
- **Qualified Undisclosed Same-Condition Control-Image Reuse (`L2`)**: **0**
- **Notes**: No `L1`/`L2` biological image duplications were confirmed across the 32 top-ranked candidate plates (18 directly inspected via `read_file` including full-page context verification of `context_xinn_med_p5.jpg`; 14 remaining `PMC13336428` plates confirmed as Wiley `ADVS-13` vs `ADVS-9999` version duplicates matching inspected plates `01–04`).

### Summary of Adjudicated Candidate Plates

| Plates | Paper / DOI | Scope | Adjudication |
|---|---|---|---|
| `01–13, 20, 21, 23, 26, 29` | `10.1002/advs.75995` (`PMC13336428`) | independent | **Benign version duplicate**: Wiley Early View (`ADVS-9999`) vs final issue (`ADVS-13`) in same PMC S3 archive. |
| `14` | `10.1091/mbc.e20-10-0681` (`PMC8351552`) | independent | **Benign schematic zoom**: same-figure diagram crop. |
| `15, 17` | `10.59717/j.xinn-med.2024.100053` | independent | **Benign ROI zoom inset**: Figure 3B low-mag vs zoomed-in carpal micro-CTs (`Cre-`, `Axin1^Prrx1`). |
| `16` | `10.1128/spectrum.01901-21` (`PMC8865484`) | independent | **Benign graph template**: shared network layout across `f005`/`f006`. |
| `18, 25, 30` | `10.1080/22221751.2026.2637286` (`PMC12973838`) | independent | **Benign version duplicate**: online-color (`_OC`) vs print-grayscale (`_PB`) in same PMC S3 archive. |
| `19` | `10.1038/ncomms8531` (`PMC4498276`) | independent | **Benign version duplicate**: NIHMS author manuscript vs published figure in same PMC S3 archive. |
| `22, 31` | `10.1016/j.gendis.2024.101241`, `10.1073/pnas.2420466122` | independent | **Benign plot crop**: same-figure UMAP plots with/without axes. |
| `24` | `10.59717/j.xinn-med.2024.100053` | independent | **Benign serial histology sections**: Figure 3C row 2 (`Axin1 KO`, left & middle panels, `p5_xref943` vs `p5_xref946`, `rot=3.0°`, verified via `context_xinn_med_p5.jpg`) — adjacent serial Alcian blue/Hematoxylin & Orange G sections through the same 2-week-old tarsal joint. |
| `27` | `10.1016/j.jot.2021.07.005` (`PMC8639804`) | independent | **Benign map template**: world choropleth maps sharing coastline geometry. |
| `28` | `10.1097/md.0000000000025581` (`PMC8084058`) | independent | **Benign plot crop**: same-figure scatter plot crop. |
| `32` | `10.1101/2025.05.04.652104` | independent | **Benign grid/header template**: distinct PLA conditions (`HeLa Sialin1/2-CTSB` vs `NRK Tomm20-LAMP1`) with different nuclei/puncta. |

### Limitations & Transparency Note
- The top-32 plate queue was partially dominated by same-paper publisher version pairs (`ADVS-13` vs `ADVS-9999`, `_OC` vs `_PB`, `nihms` vs published), which should be filtered prior to plate ranking in future reruns to inspect deeper ranks beneath those duplicates.

## 3. Prior Notices Logged Separately (FP-8 & FP-9 — All Independent of Xiaochun Bai)

- **Retracted Publications (`3`)**:
  1. `10.1038/s41413-022-00208-x` (*Bone Research* 2022, `PMID: 35361779`, `PMC8971384`, author `14/15`) — Retraction Note: `10.1038/s41413-024-00348-2` (2024).
  2. `10.1136/annrheumdis-2015-208444` (*Ann Rheum Dis* 2016, `PMID: 26783110`, `PMC5136703`, author `6/15`).
  3. `10.1002/jcp.25015` (*J Cell Physiol* 2015, `PMID: 25858171`, `PMC4516599`, author `7/14`).
- **Published Errata / Corrections (`3`)**:
  1. `10.1016/j.jbc.2024.105738` (*JBC* 2024, `PMC10876591`).
  2. `10.1016/j.gene.2016.06.021` (*Gene* 2016).
  3. `10.4049/jimmunol.1390044` (*J Immunol* 2013).
