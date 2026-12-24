**[简体中文](../../具体案例/白晓春_南方医科大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xiaochun Bai (Southern Medical University): Full-Career Multi-Modal Data Integrity Dossier

> **Subject**: Xiaochun Bai (白晓春), School of Basic Medical Sciences / The Third Affiliated Hospital of Southern Medical University, ORCID [`0000-0001-9631-4781`](https://orcid.org/0000-0001-9631-4781)  
> **Audit status**: Full-career disambiguation and editorial-notice census, legal Open Access (OA) Source Data Excel OOXML forensics, full-career PMC JATS XML primer-BLAST and cell-line screening, and legal OA image forensics (121 OA PDFs, 11,637 valid sub-panels) are all complete and merged into this dossier.  
> **Companion sanitized datasets**: [`career_ledger_264.csv`](../../具体案例/白晓春_南方医科大学/tables/career_ledger_264.csv) · [`official_notices_19.csv`](../../具体案例/白晓春_南方医科大学/tables/official_notices_19.csv) · [`verified_anomalies_and_controls.csv`](../../具体案例/白晓春_南方医科大学/tables/verified_anomalies_and_controls.csv)

---

## 1. The Verdict at a Glance

Across the cross-institution open Source Data screening ledger, Xiaochun Bai ranked #1 among previously unaudited investigators by confirmed priority anomaly count. Placing his record against a disambiguated full-career denominator (**264 peer-reviewed papers**, 2001–2026) does not dilute the signal. Instead, it reveals a persistent, multi-modal pattern stretching from **2019 through 2026**—alongside clean negative controls and explicit acquittals that keep the audit calibrated.

![Xiaochun Bai (SMU) full-career multi-modal integrity audit profile](figures/fig1_career_and_audit_profile_en.png)

Any single flawed table might be shrugged off as a hurried formatting slip. Placed side by side across four independent modalities, isolated carelessness becomes harder to sustain:

| Audit Modality | Denominator Checked | Confirmed Anomalies | Clean Controls / Acquittals | Core Pattern |
|---|---:|---:|---:|---|
| **Official Editorial Notices** | 264 papers (239 PMIDs / 264 DOIs) | **15 unique papers / 19 notices** | 249 papers without notice | **1 Retraction**, **1 Expression of Concern (EoC)**, **13 Corrected papers (16 notices)**; two double-corrected papers did not address the verified primer or Excel defects |
| **OA Source Data Excel (OOXML)** | 22 unique papers / 113 deduplicated workbooks | **13 L1 (59.1%) + 1 L2 (4.5%)** | **8 clean (36.4%)** | Two raw alerts thoroughly inspected and cleared as benign; every anomaly verified down to exact cell ranges and raw `<f>` formula tags |
| **Full-Career Primer BLAST (NCBI)** | 115 JATS XMLs / 398 unique oligos | **3 unretracted L1 papers (5 broken pairs)** | **50/60** queried oligos acquitted | 1 re-verified + **2 net-new** cross-species primer swaps; internal positive-control primers in the same paragraphs match `mm39` at 100% |
| **ICLAC v14 Cell Lines** | 115 JATS XMLs | **0 confirmed** | **6/6** raw hits acquitted | All raw matches are benign acronym collisions (`HEK 293T`, `YAP1`, acute kidney injury `AKI`, inhibitor `DAPT`) |
| **Closed-Form Table Math** | 115 JATS XMLs | **0 errors** | All passed | No hard `OR / HR / RR` versus confidence-interval math contradictions detected |
| **Legal OA Image Forensics** | 121 OA PDFs / 117 with valid panels (11,637 sub-panels, 207,564 pairs) | **0 cross-treatment fabrication; 2 undisclosed control reuses (L2)** | **115/117 (98.3%) clean** | 18 top Inferno diffmap plates visually verified; both reuses involve same-condition controls and are conservatively tiered as L2 (one also carries a confirmed Excel anomaly) |

> **Forensic Calibration Note**: All findings establish reproducible quantitative anomalies and verification priority tiers based solely on public bibliographic records, legal OA PMC JATS XML files, and publisher-open Source Data Excel OOXML workbooks. Without access to original laboratory notebooks, raw instrument exports, and formal author responses, this dossier makes no claim of intentional misconduct and does not equate co-authorship with personal culpability.

---

## 2. Career Disambiguation & Authorship Stratification

Homonym inflation is the quickest way to corrupt a bibliometric denominator. Starting from **472 raw candidate records**, disambiguation anchored to ORCID, institutional affiliation, and co-authorship graphs produced a clean career corpus:

- **Homonyms purged**: **177** records (strictly quarantining a different-ORCID profile, `A5103126019` / `0000-0001-9087-1376`, at an unrelated hospital).
- **Editorial notice records separated**: **22** records (cataloged separately in the notice census).
- **eLife peer-review / version duplicates removed**: **9** records.
- **Verified OpenAlex IDs**: `A5100636559`, `A5114030385`.
- **True deduplicated career corpus**: **264** papers spanning **2001–2026** (**176** flagged open access).

Stratified by authorship role (with 3 overlapping first-and-corresponding papers):
- **Last and corresponding (`last_and_corr`)**: **76**
- **Corresponding, non-last (`corr`)**: **70**
- **Last, not flagged corresponding (`last`)**: **14**
- **Total last or corresponding authorships**: **163 (61.7% of career)**
- **First author (`first`)**: **8** (including 3 also corresponding)
- **Middle author (`middle`)**: **96**

Full 264-paper ledger: [`career_ledger_264.csv`](../../具体案例/白晓春_南方医科大学/tables/career_ledger_264.csv).

---

## 3. Official Editorial Notices: One Retraction, One EoC, and Two Incomplete Double Corrections

Cross-checking all 264 papers across both PubMed and Crossref returned **19 official notices** across **15 unique papers** (full table in [`official_notices_19.csv`](../../具体案例/白晓春_南方医科大学/tables/official_notices_19.csv)):

1. **Retraction (1 paper, last & corresponding)**: *Molecular Therapy* 2017 ([`10.1016/j.ymthe.2016.12.020`](https://doi.org/10.1016/j.ymthe.2016.12.020), PMID `28139355`) was retracted on **July 30, 2025** (`10.1016/j.ymthe.2025.07.035`, Vol. 33, Issue 9, p. 4655).
2. **Expression of Concern (1 paper, middle author)**: *Bone & Joint Research* 2025 ([`10.1302/2046-3758.144.bjr-2024-0327.r1`](https://doi.org/10.1302/2046-3758.144.bjr-2024-0327.r1), PMID `40237708`) received an EoC on **January 23, 2026** (`10.1302/2046-3758.151.bjr-2026-00002`) citing α-Tubulin Western blot duplication/overlap (`Fig. 6a/6b` vs `Fig. 4m`) and statistical graph duplication (`Fig. 6b` vs `6d`).
3. **Corrections (13 unique papers, 16 notices)**: Three papers carry **double corrections**. Critically, on two of them the published errata did **not** address the independently verified defects documented here:
   - ***Bone Research* 2019** ([`10.1038/s41413-018-0041-8`](https://doi.org/10.1038/s41413-018-0041-8), last & corresponding): Corrections in 2019 and 2025 addressed only figure legends and image layout (`Fig. 2b/5j/6b/6c/6f/6j`, `Supp Fig. 3g`). **Neither corrected the two cross-species primer swaps.**
   - ***Nature Aging* 2022** ([`10.1038/s43587-022-00285-x`](https://doi.org/10.1038/s43587-022-00285-x), middle 12/14): Author Corrections in August 2023 (`Fig. 5m` only) and August 2026 (`Fig. 3k, 5l, 5s` only) **did not cover the `MOESM9 Fig. 5j/5o` or `MOESM7 Fig. 3f/3p` Source Data Excel anomalies.**

One additional flagged paper, *Nature Communications* 2021 (`10.1038/s41467-021-26302-y`, last & corresponding), carries an Author Correction dated July 3, 2025 (`10.1038/s41467-025-61622-3`).

---

## 4. OA Source Data Excel Forensics (13/22 L1 + 1/22 L2 vs 8/22 Clean Controls)

Across **22 unique OA Excel papers** (**113 deduplicated workbooks**), raw OOXML inspection and `<f>` formula audits confirmed **14 anomaly papers (13 Priority L1 + 1 L2)**. Eleven involve corresponding or last-and-corresponding roles; two are middle-author papers flagged transparently as such.

### 4.1 Complete Table of 13 Confirmed L1 and 1 L2 Papers

| No. | Year | Journal | DOI | Role (pos) | Tier | Workbook `<f>` Audit | Verified Reproducible Anomaly Pattern |
|---:|---:|---|---|---|---|---|---|
| 01 | 2021 | *Nature Communications* | [`s41467-021-26302-y`](https://doi.org/10.1038/s41467-021-26302-y) | last & corr (18/18) | **L1** | `wb_f=0` (1 sheet) | Confirmed Source Data Excel L1; Author Correction published July 2025 (`s41467-025-61622-3`) |
| 02 | 2023 | *Nature Communications* | [`s41467-023-41858-7`](https://doi.org/10.1038/s41467-023-41858-7) | corr (11/12) | **L1** | `wb_f=0` (`sh_f=0`) | 40/40 cross-experiment table cloning with small manual jitter between `S-Fig 10a (B3:U4)` and `S-Fig 10e (B13:U14)` |
| 03 | 2025 | *Nature Communications* | [`s41467-025-60474-1`](https://doi.org/10.1038/s41467-025-60474-1) | corr (17/18) | **L1** | `wb_f=0` (`sh_f=0`) | Multi-figure exact constant offsets (`Fig4!H59:H68 → Fig7!H4:H13` exact `+10.0`; `Fig1!B82:B87 → FigS5!B4:B9` exact `-0.3`) plus verbatim cloning |
| 04 | 2026 | *Nature Communications* | [`s41467-026-68399-z`](https://doi.org/10.1038/s41467-026-68399-z) | corr (15/16) | **L1** | `wb_f=0` (`sh_f=0`) | `Supp Fig 10g`: 2-row shifted 9-decimal exact splicing across both `IL-36Ra fl/fl` and `cKO` genotypes |
| 05 | 2026 | *Nature Communications* | [`s41467-026-78662-y`](https://doi.org/10.1038/s41467-026-78662-y) | corr (15/17) | **L1** | `wb_f=0` (`sh_f=0`) | `Supp Fig 4!M39:O44` (IL-1β) vs `M69:O74` (IL-4): 12/18 cells exact `2.0000000000×` scaling across distinct cytokines |
| 06 | 2026 | *Nature Neuroscience* | [`s41593-026-02422-w`](https://doi.org/10.1038/s41593-026-02422-w) | last & corr (17/17) | **L1** | `wb_f=0` (`sh_f=0`) | `ED Fig 3!B3:D18` (MAP2 IF) vs `G3:I18` (Nissl count): 39/46 cells preserve exact 3-decimal tails with integer-only edits (e.g., `13.487→63.487`, `15.572→55.572`) |
| 07 | 2022 | *Nature Aging* | [`s43587-021-00165-w`](https://doi.org/10.1038/s43587-021-00165-w) | corr (13/15) | **L1** | `wb_f=39`; `sh_f=3`; `target_f=0` | `MOESM5 Fig 3t!L3:L25` (Runx2 Cq) vs `R3:R25` (COL10A1 Cq): 15/23 identical to 15 sig figs + 8/23 exact `+1.0/+0.3/+0.7` tail-preserving shifts |
| 08 | 2025 | *PLoS Biology* | [`journal.pbio.3002961`](https://doi.org/10.1371/journal.pbio.3002961) | corr (12/13) | **L1** | `wb_f=0` (53 sheets) | `pbio.3002961.s010.xlsx` `figS7I!E4:E13 → G4:G13` exact `+29.31630` (10/10 mice); `D4:D13 → F4:F13` exact `+17.10118/+17.10117` (10/10 mice) |
| 09 | 2023 | *eLife* | [`elife.81792`](https://doi.org/10.7554/elife.81792) | corr (12/13) | **L1** | `wb_f=0` | `Fig 5k/5l` and `Fig 6b/6c/6i/6j`: exact constant-multiplier scaling across distinct genotypes and genes |
| 10 | 2024 | *eLife* | [`elife.89912`](https://doi.org/10.7554/elife.89912) | last & corr (14/14) | **L1** | `wb_f=0` (`sh_f=0`) | `Fig 2E!I4:N4` (`128.0209..139.5163`) vs `Fig 2I!J5:O5` (`76.8125..83.70975`): exact `0.600000×` scaling across distinct mouse cohorts (18/18 cells) |
| 11 | 2022 | *Nature Aging* | [`s43587-022-00285-x`](https://doi.org/10.1038/s43587-022-00285-x) | middle (12/14) | **L1** | `wb_f=0` (`sh_f=0`) | *Additional career hit:* `MOESM9 Fig 5j` (Csta) vs `Fig 5o` (P1NP): 4-decimal tail-preserving leading-digit edits (`0.3952→31.3952`, `0.3511→33.3511`, `0.4506→27.4506`); neither erratum covers it |
| 12 | 2020 | *Nature Communications* | [`s41467-019-14186-y`](https://doi.org/10.1038/s41467-019-14186-y) | middle (4/15) | **L1** | `wb_f=3146`; `sh_f=582`; `target_f=0` | *Additional career hit:* `MOESM3 Fig 1d!N26:N30` vs `N82:N86`: exact 13-decimal offset `+0.247659` across independent qPCR experiments |
| 13 | 2024 | *eLife* | [`elife.87935`](https://doi.org/10.7554/elife.87935) | corr (16/17) | **L1** | `wb_f=0` (`sh_f=0`) | *Additional career hit:* `elife-87935-fig1-data2.xlsx` `Fig1!B29:E29` (`0, 517.6536, 579.3021, 492.7734`) == `B34:E34` verbatim clone across distinct conditions |
| 14 | 2024 | *eLife* | [`elife.89613`](https://doi.org/10.7554/elife.89613) | corr (12/13) | **L2** | `wb_f=0` | *Additional career hit:* `Figure_2_Source_Data_1.xlsx` `B7:M10` (A549 CCK-8) == `B17:M20` (NCI-H23 CCK-8), 48/48 exact 3-decimal clone |

### 4.2 Clean OA Excel Controls & Benign Alert Acquittals (8/22 = 36.4%)

Fair reporting requires listing clean controls alongside anomalies. **Eight of 22** deduplicated OA Excel papers passed screening cleanly:

- **Direct clean passes (6)**: `s41388-023-02874-5` (*Oncogene* 2023, last & corr), `s41413-024-00357-1` (*Bone Res* 2024, corr), `s41422-025-01206-4` (*Cell Res* 2026, middle), `s41467-020-19255-1` (*Nat Commun* 2020, middle), `s42003-021-01950-4` (*Commun Biol* 2021, middle), and `s42003-026-10753-4` (*Commun Biol* 2026, middle).
- **Raw alerts cleared as benign (2)**:
  1. [`10.1038/s41556-023-01232-7`](https://doi.org/10.1038/s41556-023-01232-7) (*Nature Cell Biology* 2023, middle 23/27): 137 raw alerts in `MOESM9/MOESM19` are exact `x - 1.0` complementary methylation/fraction columns—purely benign.
  2. [`10.1038/s41467-025-63551-7`](https://doi.org/10.1038/s41467-025-63551-7) (*Nature Communications* 2025, middle 9/11): A single raw alert in `Figure S6` (`+0.014` across 4/5 rows) reflects 3-decimal IEEE-754 float encoding tripping a 4-decimal gate—non-actionable.

---

## 5. Full-Career Sequence BLAST & PMC JATS XML Forensics (3 Unretracted Cross-Species L1 Papers)

Across **115 deduplicated legal OA PMC JATS XMLs** (530 oligo entries / **398 unique sequences**) checked against `hg38`, `mm39`, `chrM`, NCBI `nt`, `refseq_rna`, and mouse `txid:10090`, **3 unretracted papers** carry **5 broken cross-species primer pairs (10 primers)**—one re-verified and **two net-new**.

| ID | Status | Year | Journal / DOI / PMCID | Role | Claimed Target | Actual NCBI Target & Match |
|---|---|---:|---|---|---|---|
| `XB-SEQ-L1-01` | Re-verified | 2019 | *Bone Research*<br>[`s41413-018-0041-8`](https://doi.org/10.1038/s41413-018-0041-8) / `PMC6381187` | Last author | Mouse `ACAN`<br>Mouse `Col10` | **Human/primate `GAPDH`** (19/19 F, 20/20 R)<br>**Rabbit `COL10A1`** (20/20 F, 20/20 R) |
| `XB-SEQ-L1-02` | **Net-new** | 2022 | *Cell Death & Disease*<br>[`s41419-022-04962-y`](https://doi.org/10.1038/s41419-022-04962-y) / `PMC9226026` | Co-senior (3rd-from-last) | Mouse `COL2`<br>Mouse `SOX9` | **Chicken/Human `COL2A1`** (25/25 F, 24/24 R)<br>**Turkey/Chicken `SOX9`** (21/21 F, 21/21 R) |
| `XB-SEQ-L1-03` | **Net-new** | 2021 | *Aging*<br>[`aging.202708`](https://doi.org/10.18632/aging.202708) / `PMC8064147` | Co-senior (3rd-from-last) | Mouse `BMP5` | **Pig/Warthog `BMP5`** (20/20 F, 20/20 R) |

**Exact sequence evidence**:
- ***Bone Research* 2019** (unretracted; 2019 & 2025 corrections did not touch primers):
  - Claimed mouse `ACAN`: `F: 5'-GAAGGTGAAGGTCGGAGTC-3'` (19 nt), `R: 5'-GAAGATGGTGATGGGATTTC-3'` (20 nt) → exact `hg38` **human/primate `GAPDH`**; `mm39` miss.
  - Claimed mouse `Col10`: `F: 5'-AAGTGGACCGAAAGGAGACA-3'` (20 nt), `R: 5'-TGGAAACCCATTCTCACCTC-3'` (20 nt) → exact **rabbit (*Oryctolagus cuniculus*) `COL10A1`** (`XM_051854386`).
  - Internal controls `Cxcl12`, `Col2`, `MMP-13`, and `GAPDH` in the same paragraph match `mm39` at 100% (`20/20`, `25/25`, `20/20`, `23/23`).
- ***Cell Death & Disease* 2022** (unretracted; 0 Crossref notices):
  - Claimed mouse `COL2`: `F: 5'-CACCCTCAAATCCCTCAACAATCAG-3'` (25 nt), `R: 5'-TGTCTTTCGTCTTGCTGGTCCACC-3'` (24 nt) → exact **chicken/human `COL2A1`** (`AF452711` / `AH007400`).
  - Claimed mouse `SOX9`: `F: 5'-TACCTACGGCATCAGCAGCTC-3'` (21 nt), `R: 5'-TTGCCTTCACGTGGCTTTAAG-3'` (21 nt) → exact **turkey/chicken `SOX9`** (`XM_010721506`, `NM_204281`; mouse `Sox9` matches only 15/21).
- ***Aging* 2021** (unretracted; 0 Crossref notices):
  - Claimed mouse `BMP5`: `F: 5'-CCACGTACCAAAACCTTGCT-3'` (20 nt), `R: 5'-CAATGCTGTTAAGGCGAACA-3'` (20 nt) → exact **pig/warthog `BMP5`** (`NM_001204901`, `CT954213` / `XM_047796978`).
  - Internal controls `Col2a1` (25/25) and `Mmp13` (20/20, 21/21) match `mm39` at 100%.

**Clean XML arms & acquittals**:
- **50/60 NCBI-queried oligos acquitted**: transgene/vector genotyping primers (`Osx1-GFP::Cre`, `OC-Cre`, `Prrx1-Cre`, `WPRE`), commercial scrambled controls (`siNC`, `miR-NC`), sequencing adapters, and species-matched exon-spanning reagents.
- **0/115 ICLAC v14 confirmed**: all 6 raw alias hits acquitted (`HEK 293(T)` shorthand in `PMC12765898`/`PMC10646818`/`PMC10289648`; signaling protein `YAP1` in `PMC12462494`; acute kidney injury `AKI` in `PMC5906659`; γ-secretase inhibitor `DAPT` in `PMC4524707`).
- **0/115 closed-form `OR/HR/RR` math errors**.

---

## 6. Legal Open Access Image Forensics (0/117 Cross-Treatment Fabrication; 2/117 Undisclosed Control Reuses)

Restricted strictly to legal Open Access sources (AWS `pmc-oa-opendata` and direct publisher-open PDFs, with zero paywall or access-control bypasses), the full-career image audit downloaded **121** OA PDFs, of which **117** yielded valid non-boilerplate panels. From **12,177** extracted atomic sub-panels (**540** cross-paper boilerplate elements purged), **11,637** valid panels underwent **207,564** pairwise geometric and pixel-correlation checks (`93,608` intra-paper + `113,956` cross-paper BoVW top-K). The top **18** Inferno diffmap comparison plates were inspected visually.

- **Hard cross-treatment image fabrication (L1)**: **0 / 117**
- **Undisclosed same-condition control-image reuse (L2)**: **2 / 117**
- **Clean within the audited OA image corpus**: **115 / 117 (98.3%)**

### 6.1 Two Visually Confirmed Undisclosed Same-Condition Control Reuses (Tiered Strictly as L2)

Because both reuses involve the **same experimental control condition** rather than misrepresentation across distinct treatments, both are fairly and conservatively classified as **Tier 2 / L2 (Undisclosed Control Reuse)** and are **not** inflated to cross-treatment fabrication:

1. ***eLife* 2023** ([`10.7554/elife.81792`](https://doi.org/10.7554/elife.81792), `PMC9848388`, corresponding author `12/13`, unretracted/no erratum; note: this paper separately carries a confirmed Source Data Excel anomaly in Section 4)  
   - **Matched panels**: `Fig. 5d (con, H/E)` (p. 10) vs `Fig. 6d (con, H/E)` (p. 12).  
   - **Metrics**: `292` geometric inliers (`inlier_ratio = 1.000`), `NCC = 0.940`, `HP-NCC = 0.931`, `scale = 1.004×`, `rot = 0.0°`, `overlap = 77,682 px`.  
   - **Verification summary**: The two liver H&E control micrographs are identical, yet surrounding staining panels (F4/80, Ki67, CK19, α-Sma, TUNEL) and bar plots in `Fig. 5` (`N=6`) and `Fig. 6` (`N=8`) represent distinct cohorts, with no shared-control disclosure in the `Fig. 6` caption.

   ![eLife 2023 Fig. 5d vs Fig. 6d liver H&E control micrograph reuse diffmap plate](../../具体案例/白晓春_南方医科大学/figures/fig2_elife2023_control_he_reuse_plate.jpg)

2. ***Mucosal Immunology* 2018** ([`10.1038/s41385-018-0018-3`](https://doi.org/10.1038/s41385-018-0018-3), PMID `30082707`, last & corresponding `18/18`, unretracted/no erratum)  
   - **Matched panels**: `Fig. 2f (WT, DSS, H/E)` (p. 4) vs `Fig. 4c (WT+DSS, Control, H/E)` (p. 6).  
   - **Metrics**: `200` geometric inliers (`inlier_ratio = 1.000`), `NCC = 0.982`, `HP-NCC = 0.954`, `scale = 0.676×`, `rot = 0.0°`, `overlap = 51,300 px`.  
   - **Verification summary**: `Fig. 4c` (`WT+DSS Control`) is a **`0.676×` cropped and rescaled reuse** of the exact same colonic H&E control micrograph from `Fig. 2f`. The Inferno diffmap exhibits near-zero residual across overlapping intestinal crypts and epithelium (only scale bars shift), with no shared-control disclosure in the `Fig. 4` caption.

   ![Mucosal Immunology 2018 Fig. 2f vs Fig. 4c colonic H&E cropped/rescaled control reuse diffmap plate](../../具体案例/白晓春_南方医科大学/figures/fig3_mucosal_immunol2018_control_he_reuse_plate.jpg)

### 6.2 Benign Visual Candidates Cleanly Acquitted

Every other candidate inspected visually was acquitted as benign and excluded from the anomaly tally:
- **eLife same-paper peer-review version duplicates** (8 plates): `.sa2/.sa3` decision-letter PDFs matching the corresponding PMC full-article PDFs.
- **Duplicate PDF xref layer** (`10.1038/s41413-018-0041-8`): redundant transparency-layer extraction on the same page.
- **Single-channel fluorescence vs Merge overlays** (`10.21037/atm-21-5583`, 2 plates): benign channel containment within the same microscopic field.
- **Shared chart templates and rotated labels**: `10.64898/2026.07.05.736555` (identical stacked-bar legend), `10.1038/s41593-026-02422-w` (distinct Morris Water Maze trajectories on the same tracking template), `10.1038/s43587-021-00165-w` (distinct bar+dot plots sharing a Prism color/axis template), and `10.3389/fcell.2021.653724` (repeated rotated group label `OE-SPTBN1`).

---

## 7. Public Sanitized Data Tables

- [`career_ledger_264.csv`](../../具体案例/白晓春_南方医科大学/tables/career_ledger_264.csv) — 264 disambiguated career publications (zero PII, zero email metadata).
- [`official_notices_19.csv`](../../具体案例/白晓春_南方医科大学/tables/official_notices_19.csv) — 19 PubMed/Crossref official notice records across 15 unique papers.
- [`verified_anomalies_and_controls.csv`](../../具体案例/白晓春_南方医科大学/tables/verified_anomalies_and_controls.csv) — Unified ledger of 31 confirmed anomalies, clean OA Excel controls, and acquitted raw alerts.
