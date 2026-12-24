# Full-Career Legal OA Image Forensics Audit — Guangxun Meng (孟广勋)

- **Target**: Batch 9 #2 — R42 Guangxun Meng (孟广勋)
- **ORCID**: `0000-0003-4634-4661` | **OpenAlex**: `A5019495448`
- **Affiliations**: Shanghai Institute of Immunity and Infection / Institut Pasteur of Shanghai, Chinese Academy of Sciences (2010–present); National Institute of Allergy and Infectious Diseases (NIAID), NIH (2005–2010)
- **Execution**: Legal Open Access only (AWS S3 `pmc-oa-opendata` native high-res figures + direct HTTP-200 OA PDFs); all downloads, SIFT/RANSAC/BoVW matching, and plate rendering performed remotely.

## 1. Corpus Disambiguation & Legal OA Coverage

| Metric | Count |
|---|---:|
| Total unique identity-pinned papers | **115** |
| Papers with DOI / PMID / PMCID | 112 / 102 / 55 |
| Purged homonyms | 1 |
| OpenAlex-flagged retractions | 0 |
| **Legal OA harvested (`oa_harvested`)** | **38** (33 native S3 `pmc-oa-opendata` + 5 direct OA PDF) |
| Paywalled / HTTP 403 (`paywalled_or_403`) | 16 |
| OA without downloadable PDF / blocked | 19 |
| Non-OA skipped | 42 |
| **Total figures/rasters extracted & audited** | **391** |

## 2. Priority Seed Re-Verification (2/2 Image L1 Seeds Confirmed)

1. **SEED-IMG-01 — `10.1371/journal.ppat.1011789` (`PMC10664894`, *PLoS Pathog* 2023)** — **CONFIRMED L1 IMAGE DUPLICATION**
   - **Panels**: Fig. 2G (Spike R685A mutant) vs Fig. 3C (siFURIN knockdown)
   - **Finding**: Within composite panels whose top bar graphs, supernatant S1 blots, hIgG Hc blots, and bottom 250 kDa S blots are all distinct, the third-row 4-lane cell-lysate Western blot labeled `S/S1` (250/150/100 kDa) is pixel-identical in band morphology, spacing, faint lane-1 band (~110 kDa), and background smear (`26` full-panel high-res SIFT inliers, `NCC=+0.6893`, `HP-NCC=+0.2753`; master ledger cropped-blot metric: `248` inliers, `NCC=0.9817`, `HP=0.8262`).
   - **Live Notice Status**: *PLoS Pathog.* 2025 Aug 4;21(8):`e1013394` (`10.1371/journal.ppat.1013394`) — Correction issued (master ledger records funding statement fix only; image duplication unaddressed).
   - **Plate**: [seed01_PMC10664894_fig2G_vs_fig3C.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/guangxun_meng/images/plates/seed01_PMC10664894_fig2G_vs_fig3C.jpg)

2. **SEED-IMG-02 — `10.1155/2017/9692546` (`PMC5694574`, *Oxid Med Cell Longev* 2017)** — **CONFIRMED L1 IMAGE DUPLICATION**
   - **Panels**: Fig. 2a (NLRP3 KO + BSA) vs Fig. 5c (WT AGEs + NAC)
   - **Finding**: Over 100 DAPI-stained blue nuclei forming the exact same distinctive pancreatic islet crescent/arc outline align 1-to-1 across both panels (`70` high-res SIFT inliers, `B->B NCC=+0.7181`, `HP-NCC=+0.1553`), with near-zero structural residual across the entire islet interior in the normalized Inferno diffmap, while contrast and sparse red/magenta TUNEL dots differ.
   - **Live Notice Status**: Clean (no live Crossref or EuropePMC erratum/correction/retraction notice).
   - **Plate**: [seed02_PMC5694574_fig2a_vs_fig5c.jpg](file:///d:/coding/论文审查/reports/ranked_author_full_audits/guangxun_meng/images/plates/seed02_PMC5694574_fig2a_vs_fig5c.jpg)

> **Note on Excel L1 Seed**: `10.1038/s41467-023-36323-4` (`PMC9901394`, *Nat Commun* 2023) is a **Source Data Excel** L1 seed, not an image seed. Its 16 native S3 figures were audited with zero confirmed image duplications (`cand_21` is a signaling schematic template).

## 3. Career-Wide Sweep Summary (Net-New Findings)

- **Matching**: Exhaustive intra-paper matching (self-figure with `IoA < 0.35`, cross-figure normal + horizontal flip) + bounded cross-paper BoVW shortlist (`K <= 2,000` verified pairs) across **38 papers / 391 figures**.
- **Visual Inspection**: **32 rendered plates** (2 priority seeds + top 28 diverse non-trivial candidates + 2 full-resolution zoom controls; total `2.48 MB`) were individually inspected via `read_file`.
- **Net-New Confirmed L1 Image Duplications**: **0**
- **Net-New Confirmed L2 Image Duplications**: **0**
- **Minor Observation (Rejected from L1)**: `10.1155/2017/1592365` (`PMC5474261`, *Biomed Res Int* 2017, Fig. 7b vs Fig. 7c) — the 9-lane `β-Actin` (p43) loading control strips appear visually very similar across panels (b) `IL-1β` and (c) `Caspase-1`, but the caption states both blots derive from the exact same infected BMDM lysate set (`WT`, `RIP3-/-`, `RIP3-/-Caspase-1-/-`; 0/12/24 h), so this is consistent with a shared loading control rather than L1 fabrication.
- **False Positives Visually Rejected**: **29** (8 text headers/axis labels, 7 bar/plot templates, 3 pathway schematics/icons, 8 distinct biological panels matched on shared labels — including `PMC5902503` Fig. 2E vs Fig. 3E verified as distinct fields at full resolution — 1 legitimate fluorescence channel split in `PMC4875552`, and 1 auxiliary zoom crop).

## 4. Live Crossref / EuropePMC Notices Check (18 Unique Audited Papers)

- `10.1371/journal.ppat.1011789` (`PMC10664894`): Erratum/Correction `10.1371/journal.ppat.1013394` (2025 Aug 4)
- `10.1016/j.cellin.2026.100310` (`PMC12954318`): Erratum `10.1016/j.cellin.2026.100329` (2026 May 15; audited plate `cand_15` was a graphical-abstract TNFR1 icon FP)
- All other 16 audited papers: **0 live notices**
