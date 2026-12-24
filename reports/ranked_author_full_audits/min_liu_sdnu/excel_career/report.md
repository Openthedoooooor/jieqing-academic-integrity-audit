# Modality 1 Career & Source Data Excel Audit — Rank 118: Min Liu (Shandong Normal University / formerly Nankai University)

- **ORCID**: `0000-0002-1626-7100`
- **OpenAlex ID**: `A5100343883` *(homonym-polluted mega-bucket of 351 works across unrelated institutions including UGA, Moffitt, Lanzhou, Chengdu TCM, Shandong Univ, etc.; rate-limited HTTP 429 during harvest, so disambiguation was anchored strictly on ORCID + PubMed XML + EuropePMC affiliation/coauthor firewall)*
- **Seed DOIs Verified in Master Ledger**:
  1. `10.1038/s41467-026-76995-2` (PMID `42764307`, `PMC13590520`, *Nature Communications* 2026) — `SEED_L1_PRIOR_VERIFIED` (`cluster_C24_sdu_nankai`); 1 Source Data `.xlsx` listed in AWS S3 `pmc-oa-opendata` (download timed out over tunnel).
  2. `10.1371/journal.pbio.3003975` (PMID `42691060`, `PMC13541193`, *PLoS Biology* 2026) — `SEED_L1_PRIOR_VERIFIED` (`cluster_C41_jci_plosb_w3; cluster_C62_nankai_sdnu_sdph_r3`); 2 Source Data `.xlsx` harvested.

---

## 1. Full-Career Disambiguation & Homonym Firewall

| Metric | Count |
|---|---:|
| Raw union PubMed XML records screened | **267** |
| Notice records separated (errata/corrigenda) | **2** |
| **Purged homonyms / non-matches** | **120** (`no_min_liu_author_exact`: 57, `external_institution_homonym`: 37, `homonym_non_core_lab`: 24, `homonym_nonbio_chem_materials`: 2) |
| **Verified career papers (clean denominator)** | **145** (`89` with PMCID) |

### Era, Lab-Overlap & Authorship Breakdown (n = 145)
- **Era**: `SDNU_China`: **93** | `Nankai_China`: **50** | `Both_SDNU_Nankai`: **1** | `Other` (ORCID-locked, Haihe Lab Tianjin): **1**
- **Shared with Jun Zhou**: `True`: **127** (87.6%) | `False`: **18** (12.4%)
- **Authorship Role**: `senior_co`: **56** | `middle`: **46** | `last`: **34** | `first`: **9**

---

## 2. Official Notices Audit (All 145 Verified DOIs/PMIDs)

Checked via **PubMed `CommentsCorrectionsList`** AND **Crossref API `updated-by` / `relation`**:
- **Retractions**: **0**
- **Expressions of Concern (EOCs)**: **0**
- **Corrections / Errata**: **4 papers**
  1. `36815049` (2023, *Acta Pharm Sin B*, `10.1016/j.apsb.2022.05.019`, middle author `21/28`, not Jun Zhou) — Erratum `40486830` (`10.1016/j.apsb.2025.02.006`, 2025)
  2. `34958389` (2022, *J Mol Cell Biol*, `10.1093/jmcb/mjab081`) — Erratum `35639540` (`10.1093/jmcb/mjac030`, 2022)
  3. `25161703` (2014, *Theranostics*, `10.7150/thno.9727`) — Erratum `32373226` (`10.7150/thno.45566`, 2020)
  4. `18477699` (2008, *PNAS*, `10.1073/pnas.0710018105`) — Correction `10.1073/pnas.0804731105` (2008)

---

## 3. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)

- **Priority 2015–2026 PMCID papers probed on S3**: **39** (`32` present in S3)
- **Harvested & scanned**: **10 papers, 68 valid `.xlsx`/`.xls` workbooks** (after unpacking `.zip` bundles and rejecting HTML stubs)
- **Results Breakdown**:
  - **NET-NEW `L1` (Priority Investigation)**: **1 paper** (`40155750`, *EMBO reports* 2025)
  - **Prior Verified `L1` in Master Ledger (re-harvested)**: **4 papers** (`42691060` seed #2, `40593606`, `39621784`, `38351372`)
  - **CLEAN on screened OOXML checks**: **5 papers** (`40817369` *Cell Death Discov* 2025, `40394046` *Nat Commun* 2025, `31924791` *Nat Commun* 2020, `29343685` *Nat Commun* 2018 [7 workbooks], `25311840` *Protein & Cell* 2015 [2 workbooks])
  - **Rejected False-Positive Alerts**: **1** (`39621784` `pbio.3002940.s011.xlsx` `ratio=0.0` comparing `% Ciliated cells` against `Ligand Concentration [M]`, caught by raw-header gate)
  - **S3-listed but download timed out over R2 tunnel**: **5 papers** (`42764307` seed #1, `41559041`, `41818339`, `42417609`, `40410380`)

### 🔴 NET-NEW `L1` Priority Investigation Finding — *EMBO reports* 2025 (`40155750` / `PMC12116779`)
- **Title**: *HDAC6 deacetylates ENKD1 to regulate mitotic spindle behavior and corneal epithelial homeostasis.*
- **DOI**: `10.1038/s44319-025-00438-0` | **Status**: UNRETRACTED (0 official notices in PubMed/Crossref)
- **Attribution**: **Min Liu `13/13` LAST/SENIOR AUTHOR**; Jun Zhou `10/13`; Jie Ran `12/13`; Ting Song `1/13` first author; Era: `Both_SDNU_Nankai`.
- **Quantitative Anomaly (`340` exact zero-formula cloned cells across `6` pairs / `4` distinct experimental figures, `<f>=0` in all 6 workbooks)**:
  1. `Fig. EV3H.xlsx` Col 2 (`Spindle length μm`, Control) **==** `Fig. S1E.xlsx` Col 2 (`siControl`): **60/60 exact**, `max_diff = 0.000000`
  2. `Fig. EV3H.xlsx` Col 3 (`Tubacin`, pharmacological HDAC6 inhibitor) **==** `Fig. S1E.xlsx` Col 3 (`siHDAC6#1`, genetic siRNA knockdown): **60/60 exact**, `max_diff = 0.000000`
  3. `Fig. EV3I.xlsx` Col 2 (`Spindle angle °`, Control) **==** `Fig. S1F.xlsx` Col 2 (`siControl`): **60/60 exact 5-decimal values**, `max_diff = 0.000000`
  4. `Fig. EV3I.xlsx` Col 3 (`Tubacin`) **==** `Fig. S1F.xlsx` Col 3 (`siHDAC6#1`): **60/60 exact 5-decimal values**, `max_diff = 0.000000`
  5. `Fig. S2E.xlsx` Col B (`HA-HDAC6 / GFP`) **==** Col E (`HA-HDAC6 / GFP-α-tubulin-K40R`): **50/50 exact**, `max_diff = 0.000000` (`t = 0.0000, p = 1.0`)
  6. `Fig. S2I.xlsx` Col D (`HA-HDAC6 / GFP-α-tubulin-K40Q`) **==** Col E (`HA-HDAC6 / GFP-α-tubulin-K40R`): **50/50 exact**, `max_diff = 0.000000` (`t = 0.0000, p = 1.0`)
- **OOXML `docProps/core.xml` provenance**: All 6 workbooks share creator `Songting` / last modified by `Ting Song`: `S1E` (`2025-01-09T01:04:24Z`), `S1F` (`01:04:55Z`), `S2E` (`01:09:23Z`), `S2I` (`01:10:55Z`), `EV3H` (`2025-01-10T01:48:40Z`), `EV3I` (`01:49:00Z`).
- **Calibrated Forensic Language**: Without lab notebooks, raw microscopy files, and author replies, these findings represent **reproducible quantitative anomalies** warranting **Priority Investigation**.

---

## 4. Hygiene Confirmation
- Raw email addresses in deliverables: **0**
- Local `server-home` path leaks in deliverables: **0**
- Bulky temporary `.xlsx`/`.xls`/`.zip` files removed from R2 after deliverable sync.
