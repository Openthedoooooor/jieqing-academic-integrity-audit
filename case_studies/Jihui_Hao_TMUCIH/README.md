**[简体中文](../../具体案例/郝继辉_天津医科大学肿瘤医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Jihui Hao (Tianjin Medical University Cancer Institute & Hospital): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Jihui Hao (郝继辉), Tianjin Medical University Cancer Institute & Hospital (TMUCIH; Pancreatic Cancer Surgery / Digestive Oncology / National Clinical Research Center for Cancer)  
> **Identifiers**: ORCID `0000-0002-1607-1730` | OpenAlex `A5079537374` (merged with `A5121069028`, `A5140394560`, `A5157896379`)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xls` Source Data, PubMed/PMC JATS XML; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

When a clinician-scientist leads a high-volume oncology centre and authors nearly three hundred papers over two decades, condemning an entire career from a handful of spreadsheets is unfair—yet overlooking recurring numerical fingerprints would be equally negligent. A full-career, disambiguated audit of **Jihui Hao** at Tianjin Medical University Cancer Institute & Hospital (2003–2026)—combining official editorial notices, raw Excel Source Data forensics, primer/oligo BLAST, and PMC JATS XML checks—yields a **sharply stratified, reproducible ledger**.

From `303` raw candidate records, strict disambiguation purged **`13` homonyms**, leaving **`290` verified career papers** (`166` last author, `130` corresponding author, `10` first author). The official publication census records **`3` distinct last-author retractions** (*Signal Transduction and Targeted Therapy* 2023 retracted `2026-01-02` after a 2024 correction; *Cancer Letters* 2019 retracted `2023-02-21`; *Medical Oncology* 2015 retraction note), **`0` expressions of concern (EoCs)**, and **`5–6` erratum/corrigendum-linked papers**.

Across the completed legal Open Access audit streams:

1. **OA Source Data Excel Forensics (`20` papers / `69` workbooks: `67` `.xlsx` + `2` `.xls`)**:
   - **All `3/3` seed L1 workbooks re-verified verbatim from raw `xl/worksheets/*.xml` (`0` `<f>` formulas)**:
     - `10.1038/s41467-025-67197-3` (*Nature Communications* 2025, **last & corr `25/25`**): clustered sequential keyboard-mash digits (`5.6789e-2`, `4.5678e-2`, `1.98765`, `1.6789`, `9.01234`, etc.) plus exact linear arithmetic progressions.
     - `10.1038/s41467-025-68099-0` (*Nature Communications* 2025, **co-corr `25/26`**): `G6PD == PGLS` 5-cell, 8–9-decimal-place bit-exact clone across two distinct genes.
     - `10.1038/s42003-026-09770-0` (*Communications Biology* 2026, **co-corr `12/13`**): wall-to-wall 8–15-digit sequential keyboard-mash digits (`0.912345678`, `0.865432109`, `0.0218765432987654`, `0.0823456789012345`, etc.).
   - **Non-seed unretracted OA Excel controls (`n = 16`)**: **`0/16` new L1 fabrication**; **`1` non-seed L2 packaging/column-shift error** (`10.1038/s41467-025-60495-w`, *Nature Communications* 2025, last & corr: `GAPDH` replicate-1 column pasted into the `FOXA1` column, shifting genuine replicates right by 1 column); **`15/16` strictly clean controls (`16/16` free of new L1 fabrication)**.
2. **Sequence BLAST & PMC JATS XML Forensics (`104` OA XMLs + `77` valid ESMs; `513` unique oligos across `9` papers)**:
   - **`9/9` (100%) BLAST clean (`0` L1 violations)**, including one conserved cross-species ortholog primer acquitted via targeted online NCBI QBLAST (`PMC9652997` `ODC-F`).
   - **`1` co-corresponding ICLAC v14 Tier 2 undisclosed cell-line issue (`L2`)**: `PMC12541617` (*Acta Pharmaceutica Sinica B* 2025, `8/9`), citing active use of `SGC7901` and `LO2` (both HeLa-contaminated) while stating all lines were obtained from ATCC and BFB.
   - **`1` last-author clinical-table copy-paste error (`L2`)**: `PMC5253665` (*Nature Communications* 2017, `15/15`), Table 2 multivariate Cox RFS *Tumour size* row copied the adjacent *Nodal involvement* 95% CI and *P*-value.
   - **`102/104` (98.1%) clean within this audit stream.**
3. **OA Image Forensics (`88` disambiguated OA papers / `6,006` atomic sub-panels / `34/34` plates visually inspected)**:
   - Across `186` verified primary papers in the image branch and an initial `116`-paper OA harvest, strict disambiguation purged **`83` homonyms** (including **`28` non-Jihui `Hao J` homonyms** removed post-harvest). An incidental Transwell duplication in a same-hospital **`Jian Hao`** paper (`PMC4844873`, PI `Xiong-Zhi Wu`) was **strictly excluded** to preserve zero misattribution.
   - **Confirmed visual duplication = `1 / 88`** (**`87/88` clean; `0` net-new** beyond the re-verified seed): **`10.1038/s41392-026-02641-4`** (`PMC13121634`, *Signal Transduction and Targeted Therapy*, Apr 2026, **Fig. 7d orthotopic pancreatic tumor ultrasound**), where `GPR34a+Surufatinib Last test` matches `GPR34a+Chemotherapy+Surufatinib Day 0` (`31/32` inliers `96.9%`, `raw_ncc = 0.8706`, `hp_ncc = 0.7960`), independently blind-rediscovered in the full-career run.

> **Fair-Attribution Statement**: Without raw laboratory notebooks, instrument exports, primary regression outputs, and formal author responses, this dossier reports verifiable public-record anomalies—not determinations of intent.

![Jihui Hao (TMUCIH) full-career authorship profile and multi-modal audit scorecard](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation & Role Stratification (`290` Papers)

Records from PubMed and OpenAlex (including a page-based top-up that closed an initial 200-work cursor cap on `A5079537374`) were verified per paper for TMUCIH affiliation, ORCID, and biomedical scope (machine-readable ledger: [`career_ledger_290.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/career_ledger_290.csv)):

| Metric | Count | Notes |
|---|---:|---|
| Raw merged candidates | 303 | PubMed + OpenAlex cursor & page top-up |
| Homonyms purged | **13** | Non-TMUCIH / no ORCID / unverified |
| **Verified career corpus (`2003–2026`)** | **290** | — |
| Last author (`last`) | **166** | 57.2% of corpus |
| Co-corresponding non-last (`corr_non_last`) | **37** | 12.8% (collaborative co-correspondence) |
| Other co-author role (`other`) | **87** | 30.0% |
| Total corresponding-author flag (incl. last) | **130** | 44.8% |
| First author (`first`) | **10** | 3.4% |

> **Top-Up Note**: The OpenAlex page-based top-up recovered **`60` additional valid papers** (0 homonyms purged), including the 2015 *Medical Oncology* retraction note (`10.1007/s12032-014-0436-3`).

---

## 2. Official Editorial Notices (`3` Retractions · `0` EoCs · `5–6` Corrections)

Cross-checking `218` Crossref DOIs alongside the full PubMed XML census flagged `17` notice-bearing records (full table: [`official_notices.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/official_notices.csv)), resolving after deduplication and preprint exclusion to:

| Notice Type | Year | Journal | Primary DOI (PMID) | Role | Notice Date / Notice DOI (PMID) |
|---|---:|---|---|---|---|
| **Retraction** | 2023 | *Signal Transduct Target Ther* | `10.1038/s41392-023-01478-5` (`37443111`) | Last (`17/17`) | Corrected `2024-01-05` (`38177109`) → **Retracted `2026-01-02`** · `10.1038/s41392-025-02561-9` (`41484065`) |
| **Retraction** | 2019 | *Cancer Lett* | `10.1016/j.canlet.2019.03.036` (`30922919`) | Last (`14/14`) | **Retracted `2023-02-21`** · `10.1016/j.canlet.2023.216059` (`36813650`) |
| **Retraction** | 2013 | *Med Oncol* | `10.1007/s12032-013-0756-8` (`24198204`) | Last (`10/10`) | **Retracted `2015-02`** · `10.1007/s12032-014-0436-3` (`25572808`) |
| Correction | 2025 | *J Med Chem* | `10.1021/acs.jmedchem.4c02116` (`39918588`) | Last & corr | `10.1021/acs.jmedchem.5c01059` (`40263944`) |
| Corrigendum | 2025 | *Drug Resist Updat* | `10.1016/j.drup.2025.101252` (`40382984`) | Last & corr | `10.1016/j.drup.2025.101268` (`40517065`) |
| Correction | 2019 | *ACS Nano* | `10.1021/acsnano.8b08823` (`30676731`) | Middle | `10.1021/acsnano.0c00042` (`31927949`) |
| Corrigendum | 2015 | *Biomaterials* | `10.1016/j.biomaterials.2014.12.028` (`25678112`) | Last & corr | `10.1016/j.biomaterials.2021.121296` (`34890971`) |
| Correction | 2015 | *Oncotarget* | `10.18632/oncotarget.2948` (`25544770`) | Last | `10.18632/oncotarget.27205` (`31565190`) |

> **Count & Exclusion Notes**: Including the prior correction on the subsequently retracted *STTT* 2023 paper (`PMID 37443111`) yields `6` erratum-linked articles (`5` unretracted correction pairs; reported as `5–6`). Separately, the `PM_CC:UpdateOf:39763887` flag on `10.1038/s41467-025-68099-0` was confirmed as a benign **bioRxiv preprint link (`2024-12-17`)**, not an erratum or retraction.

---

## 3. Legal OA Source Data Excel OOXML Audit (`20` Papers / `69` Workbooks)

All `67` `.xlsx` workbooks (plus `2` `.xls` files) were parsed verbatim from `xl/worksheets/*.xml` (unified ledger: [`verified_anomalies_and_controls.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/verified_anomalies_and_controls.csv)).

### 3.1 Seed L1 Workbooks — All `3/3` Re-Verified Verbatim

| Year / Journal | DOI | Role | Workbook / Sheet / Range | Raw-XML Evidence (`0` `<f>` Formulas) |
|---|---|---|---|---|
| 2025 *Nat Commun* | `10.1038/s41467-025-67197-3` | **Last & corr (`25/25`)** | `41467_2025_67197_MOESM6_ESM.xlsx` · `Extended Fig.18` · `C3:S6` | Clustered sequential keyboard-mash digits (`H3=5.6789e-2`, `R3=4.5678e-2`, `H5=1.98765`, `Q5=1.6789`, `H6=9.01234`, `I6=8.45678`, `J6=9.6789`, `P6=5.87654`, `R6=6.90123`) plus exact linear arithmetic progressions (`K4:N4` step `-0.0207`; `K5:N5` step `+0.0093`). |
| 2025 *Nat Commun* | `10.1038/s41467-025-68099-0` | **Co-corr (`25/26`)** | `41467_2025_68099_MOESM4_ESM.xlsx` · `Figure S4` · `K54:Q57` | Bit-exact clone of `5` consecutive 8–9dp floats between distinct genes `G6PD` (`L56:Q56`) and `PGLS` (`L57:Q57`): `1`, `1.23849235`, `0.938237784`, `1.293829132`, `1.173823949`, `1.398273923`. |
| 2026 *Commun Biol* | `10.1038/s42003-026-09770-0` | **Co-corr (`12/13`)** | `42003_2026_9770_MOESM4_ESM.xlsx` · `Figure S10` & `Figure S4` | Wall-to-wall 8–15-digit sequential keyboard-mash digits: `Figure S10` `B29=0.912345678`, `C29=0.865432109`, `D29=0.987654321`; `Figure S4` `B47=0.0218765432987654`, `C47=0.0823456789012345`, `D47=0.00567890123456789`. |

### 3.2 Non-Seed Findings & Clean Controls (`16` Unretracted + `1` Retracted)

- **New L1 Excel fabrication**: **`0/16`** (the retracted non-seed *STTT* 2023 paper `10.1038/s41392-023-01478-5` contains only a public TCGA PAAD expression matrix, with no L1 Excel fabrication).
- **New L2 data-packaging column-shift error (`1` paper)**: `10.1038/s41467-025-60495-w` (*Nature Communications* 2025, **last & corr `17/17`**), `MOESM9_ESM.xlsx` · `S1` (`Supple Figure 1J`): `GAPDH` replicate-1 values (`B40:B45`: `0.074932`, `0.110763`, `0.044776`, `0.244383`, `0.251556`, `0.024355`) were verbatim pasted into the `FOXA1` column (`J40:J45`), shifting the three genuine `FOXA1` replicates right by one column (`K40:M45`). Fairly classified as an **editorial/packaging error (`L2`)**, not intentional fabrication.
- **Clean non-seed controls**: **`15/16`** strictly clean (**`16/16`** free of new L1 fabrication).
- **Benign alerts dismissed**: legitimate heatmap-to-summary reuse of `MYC-1 CC11A` (`s42003-026-09770-0`), baseline construct reuse (`s41467-025-60495-w`), shared clinical cohort (`s41467-026-68409-0`), and multi-phosphorylated peptide sharing one MS intensity (`s41467-025-67197-3`).

---

## 4. Sequence BLAST & PMC JATS XML Forensics (`104` OA XMLs / `77` Valid ESMs)

- **Primer / siRNA / sgRNA BLAST (`513` unique oligos across `9` papers)**: **`9/9` (100%) clean (`0` L1 violations)**. The sole human/mouse RefSeq miss (`PMC9652997` `ODC-F`) was acquitted via targeted online NCBI QBLAST (`RID=JT22D9KZ016`) as a `100%` exact match to *Rattus norvegicus* `Odc1`. All `8` mis-grouped qPCR primers in `PMC10476466` and `Prkcb-F/R` in `PMC9652997` were confirmed `mm=0` on-target.
- **ICLAC v14 Table-1 Cell-Line Scan (`104` XMLs)**: **`1` confirmed Tier 2 disclosure issue (`L2`)** — `PMC12541617` (*Acta Pharmaceutica Sinica B* 2025, `10.1016/j.apsb.2025.07.040`, **co-corr `8/9`**) reports active wet-lab use of **`SGC7901`** (`ICLAC-00577`, HeLa-contaminated) and **`LO2`** (`HL-7702/L-02`, HeLa-contaminated) without disclosure, stating all lines were obtained from ATCC and BFB (note: ATCC does not distribute SGC-7901). Two benign text hits (`Hep2` reference citation and chemokine gene symbol `CCL3`) were acquitted.
- **Closed-Form Clinical Table Math (`104` XMLs / `135` tables / `283` `OR/HR/RR` cells)**: **`0` fraction-% errors**; **`1` confirmed `L2` copy-paste error** — `PMC5253665` (*Nature Communications* 2017, `10.1038/ncomms14035`, **last `15/15`**), Table 2 multivariate Cox RFS:

| Row | Variable | Reported HR (95% CI) | Reported *P* | Geometric Midpoint $\sqrt{L \times U}$ | Forensic Check |
|---|---|---|---:|---:|---|
| R14 | **Tumour size** (`≥5/<5`) | `2.369 (1.147–3.234)` | `0.0130*` | **`1.9260`** | Copy-paste mismatch (`log_gap = 0.2065`, ~23% shift) |
| R15 | **Nodal involvement** (`+/−`) | `1.926 (1.147–3.234)` | `0.0130*` | **`1.9260`** | Exact match (source row of duplicated CI & *P*) |

- **Stream-level clean denominator**: **`102/104` (98.1%) clean**.

---

## 5. Legal OA Image Forensics (`88` Disambiguated Papers · `34/34` Plates Inspected)

The fourth audit stream combined strict author disambiguation, exhaustive intra-paper matching, cross-paper similarity retrieval, and visual inspection of all **`34/34`** rendered high-resolution difference plates (`3.51 MB`).

| Metric | Count | Notes |
|---|---:|---|
| Verified primary papers (image branch) | **186** | Matched by ORCID / `Jihui Hao` / `Ji-Hui Hao` |
| Total homonyms purged | **83** | `36` initial + `47` post-harvest `ForeName` check (incl. **`28` `Hao J` homonyms** in the OA pool) |
| **Verified Jihui Hao legal OA papers (`2012–2026`)** | **88** | `607` verified native OA figures |
| Atomic sub-panels & rasters screened (full pool) | **6,006** | `5,985` S3 sub-panels + `21` PDF-embedded rasters |
| Exhaustive intra-paper / cross-paper top-K pairs | **249,239 / 2,000** | Exhaustive intra-paper (`IoA < 0.35`); top `2,000` cross-paper |
| Raw geometric hits (intra / cross) | **3,835** | `3,829` intra / `6` cross |
| Plates rendered & **visually inspected** | **34 / 34** | `3.51 MB` total; benign layout/plot/diagram alerts dismissed |
| **Confirmed visual duplication (Jihui Hao)** | **1 / 88** | **`87/88` clean; `0` net-new** beyond the re-verified seed |
| Excluded incidental homonym duplication | **1** | `PMC4844873` (`Jian Hao`), **strictly excluded from Jihui Hao** |

### 5.1 Confirmed Visual Duplication (Seed Re-Verified & Blind-Rediscovered)

- **Paper**: *Signal Transduction and Targeted Therapy* (Apr 2026) | `PMID 42045172` | `PMCID PMC13121634` | DOI `10.1038/s41392-026-02641-4`
- **Location (`Fig. 7d` orthotopic pancreatic tumor ultrasound)**: **Col 7 Row 2** (`GPR34a+Surufatinib Last test`) matches **Col 8 Row 1** (`GPR34a+Chemotherapy+Surufatinib Day 0`).
- **Quantitative Verification**: Re-verified directly from freshly harvested native Figure 7 at **`31/32` inliers (`96.9%`)**, scale **`0.983×`**, angle **`-0.04°`**, **`raw_ncc = 0.8706`**, and **`hp_ncc = 0.7960`**, with a near-black 4× Inferno difference map across the ultrasound field. Independently blind-rediscovered during the full-career run (`23/40` inliers, `raw_ncc = 0.832`, `hp_ncc = 0.795`).
- **Editorial Status**: Strictly unflagged (`0` errata, `0` retractions).

![STTT 2026 (PMC13121634) Fig. 7d orthotopic pancreatic tumor ultrasound duplication plate](../../具体案例/郝继辉_天津医科大学肿瘤医院/figures/fig2_sttt2026_fig7d_ultrasound_plate.jpg)

### 5.2 Disambiguation Safeguard: Excluded Same-Hospital Homonym Discovery

Post-harvest PubMed `ForeName` verification identified and **purged `28` non-Jihui `Hao J` homonyms** from the initial `116`-paper OA harvest (including `17` `Jie Hao`, `5` `Jian Hao`, and `2` `Jiaru Hao`). One purged homonym—**`PMID 27190997` (`PMC4844873` / DOI `10.1155/2016/7396392`, *BioMed Research International*, 2016)**, authored by **`Jian Hao`** (PI: `Xiong-Zhi Wu`, TMUCIH)—contains an unflagged Transwell microscopy duplication in Fig. 2c (Panel A vs Panel D: `324/324` inliers `100.0%`, `raw_ncc = 0.9800`, `hp_ncc = 0.9771`). To uphold **zero misattribution**, this incidental finding is **strictly excluded** from Jihui Hao's metrics and attached plates.

> **Image-Stream Verdict**: Across `34/34` visually inspected plates spanning `88` strictly disambiguated legal OA papers, **only the single known *STTT* 2026 Fig. 7d ultrasound duplication was confirmed (`0` net-new duplications; `87/88` clean)**. The remaining `31` benign candidate plates (grid borders, chart templates, pathway diagrams, text labels, and paired single-cell embeddings) were visually ruled out.

---

## Reproducible Machine-Readable Files

- Disambiguated career ledger (`290` papers, sanitized): [`career_ledger_290.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/career_ledger_290.csv)
- Official editorial notices (`17` records with resolved categories): [`official_notices.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/official_notices.csv)
- Verified anomalies & clean controls (`22` rows): [`verified_anomalies_and_controls.csv`](../../具体案例/郝继辉_天津医科大学肿瘤医院/tables/verified_anomalies_and_controls.csv)
- Full-career authorship & multi-modal audit chart (300 DPI): [`fig1_career_and_audit_profile_en.png`](figures/fig1_career_and_audit_profile_en.png)
- *STTT* 2026 Fig. 7d orthotopic pancreatic tumor ultrasound verification plate: [`fig2_sttt2026_fig7d_ultrasound_plate.jpg`](../../具体案例/郝继辉_天津医科大学肿瘤医院/figures/fig2_sttt2026_fig7d_ultrasound_plate.jpg)
