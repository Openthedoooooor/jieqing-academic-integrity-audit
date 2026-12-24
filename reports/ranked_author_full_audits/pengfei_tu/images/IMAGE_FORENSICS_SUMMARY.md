# Modality 3: Legal OA Image Forensics — Pengfei Tu (屠鹏飞, Rank 62)

- **Author**: Pengfei Tu (屠鹏飞), School of Pharmaceutical Sciences, Peking University
- **ORCID**: `0000-0003-3553-1840` | **OpenAlex**: `A5004244911` (author metadata `works_count`: 712)
- **Local Output Directory**: `reports/ranked_author_full_audits/pengfei_tu/images/`

## 1. Clean Corpus & Screening Denominators

| Stage | Count | Notes |
|---|---|---|
| EuropePMC OA records retrieved | 149 | PKU / Natural & Biomimetic Drugs / BUCM affiliation query |
| Strict PKU/BUCM disambiguated PMC OA papers | **124** | 66 Pre-Proofig (`<=2021`), 58 (`2022–2026`) |
| Legal S3 OA retrieval (`pmc-oa-opendata`) | **124 / 124 (100%)** | 752 raw figures + 5 native PDFs (both seeds included) |
| Valid subpanels extracted & screened | **1,304** | 508 photo/blot/microscopy + 796 chart/schematic |
| Stage-1 D4 patch-NCC candidates | 948 | 6 symmetries (`orig`, `hflip`, `vflip`, `rot90/180/270`) |
| Stage-2 native-resolution matches | **116** | 116 intra-paper, 0 cross-paper |
| Evidence plates inspected via `read_file` (`high`) | **18** key plates inspected directly | 30 total PNGs synced (`plates/`) |
| **Net-new confirmed uncorrected duplications** | **0** | `0%` false-positive rate enforced via visual gate |
| **Published erratum independently detected** | **1** | `10.1038/s41392-025-02218-7` (corrects `10.1038/s41392-020-00447-6`) |

## 2. Seed Re-Verification & Live Errata / Retraction Status

1. **`10.18632/aging.102240` (`PMC6756895`, `PMID 31503007`, 2019 *Aging*)**
   - **Live status**: No retraction, no erratum, no expression of concern (checked live on EuropePMC & PubMed).
   - **Native PDF audit**: 25 pages, 14 high-resolution embedded `xref` images (`2021×1390`–`2087×2159` px) audited via D4 patch-NCC and native SIFT+RANSAC.
   - **Visual gate verdict**: **Not independently reproduced in the automated D4/ORB/SIFT pass**. Automated matches on this dense composite paper were dominated by repeated y-axis labels (`Relative expression of lnc miat`, `NCC=0.9765`), legend strips, and `P<0.001 ***` text blocks (all visually rejected as FPs via `read_file`). The tightly packed multi-panel layouts lack wide white gutters, so the previously recorded `ADV-6` flag (cross-cell-line `HepG2` vs `SMMC-7721` cell staining field reuse) was not cleanly isolated by automated gutter-splitting/single-SIFT and should be flagged for manual grid-free verification if escalated.

2. **`10.3389/fphar.2021.642480` (`PMC8097150`, `PMID 33967776`, 2021 *Frontiers in Pharmacology*)**
   - **Live status**: No retraction, no erratum, no expression of concern (checked live on Crossref, EuropePMC & PubMed).
   - **Native PDF audit**: 13 pages, 8 embedded `xref` images + full-page 150/300-DPI renders (`seed_fphar642480_page08.png`, `seed_fphar642480_page09.png`).
   - **Visual gate verdict**: **Confirmed derived bar-chart pair with fairness caveat**. Visually inspecting Figure 4 on page 8 confirms that **Figure 4D** (*Total swimming distance of embryos at seven dpf (cm)*) and **Figure 4E** (*Swimming velocity of embryos at 7 dpf (m/min)*) exhibit indistinguishable **5/5 bar heights and 5/5 SD error bars** across all five concentrations (`0.00, 0.73, 2.42, 7.27, 8.23 µM`). **Crucial fairness caveat**: because *swimming velocity = total distance / constant recording time*, plotting both distance and velocity naturally yields mathematically proportional/identical normalized bars (a redundant/derived metric, **not** standalone proof of fabrication). An automated match in Figure 6 (AO/TUNEL fluorescence, `Raw-NCC=0.9615`, `ORB=0`) was visually rejected as two distinct zebrafish embryos.

## 3. Independently Detected Published Erratum (Excluded from Uncorrected Hits)

- **`10.1038/s41392-025-02218-7` (`PMC11971254`, `PMID 40185741`)** — *Signal Transduction and Targeted Therapy* (2025).
  - Visual inspection of `netnew_PMC11971254_10_1038_s41392-025-02218-7.png` (`ORB inliers=232`) revealed an almost-identical Nissl staining composite (`Figa` vs `Figb`) differing only in the `ECH` `DG` panel.
  - Live EuropePMC metadata confirmed `pubType = ['Published Erratum', 'correction']` correcting **`10.1038/s41392-020-00447-6`** (`PMID 33602894`, 2021).

## 4. Visually Rejected Benign Net-New Candidates (0% FP Gate)

| DOI | PMCID | Year | Reason for Benign Rejection |
|---|---|---|---|
| `10.1186/s13046-026-03645-2` | `PMC12892724` | 2026 | Same-field multi-channel split (`HSPA8` green vs `Merge`) |
| `10.1080/10717544.2018.1428385` | `PMC6058673` | 2018 | Same-field multi-channel split (green vs `Merge`) |
| `10.1038/srep40454` | `PMC5238372` | 2017 | Same-field dark-background edge strip (`DAPI` vs `Merge`) |
| `10.2147/ijn.s183796` | `PMC6263247` | 2018 | Same-field multi-channel split (`F-actin` vs `Merge`) |
| `10.3389/fphar.2020.00236` | `PMC7089931` | 2020 | Border/label match on distinct fluorescence fields (`ORB=0`) |
| `10.1186/s13020-023-00726-8` | `PMC10021936` | 2023 | Background/gridline match on distinct `Model` vs `RAF-H` fields (`ORB=7`) |
| `10.1172/jci.insight.164793` | `PMC9977500` | 2023 | Duplicate editorial graphical abstract asset (`g093` vs `g102`) |
| `10.1038/s41522-026-00919-7` | `PMC12946347` | 2026 | Repeated schematic banner (`Fig8` vs `Figa`) |
| `10.1039/d0ra04133e` | `PMC9054772` | 2020 | Repeated restriction-site text motif (`AAGCTT`) across tables |
