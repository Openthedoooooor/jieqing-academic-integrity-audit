**[简体中文](../../具体案例/刘文_厦门大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Wen Liu (Xiamen University): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Wen Liu (刘文), School of Pharmaceutical Sciences / State Key Laboratory of Cellular Stress Biology, Xiamen University (formerly Sanford-Burnham Xiao-Kun Zhang lab and UCSD Michael G. Rosenfeld postdoc)  
> **Identifier**: ORCID `0000-0003-3434-4162` (manually disambiguated from the contaminated OpenAlex cluster `A5100320351` and merged with 2026 split profile `A5123198418`)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xlsx` Source Data, PMC JATS XML, AWS S3 `pmc-oa-opendata` imagery; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

Turn one anomalous spreadsheet into a verdict on an entire career and you risk overclaiming; flatten a reproducible numerical pattern beneath clean controls and you risk underreporting. A full three-modality audit of cancer epigenetics researcher **Wen Liu** at Xiamen University—spanning raw Excel Source Data, primer/RNA sequences and PMC JATS XML full text, and legal open-access imagery—produces a **sharply bounded, verifiable ledger**.

Strict zero-homonym disambiguation purged **`297` homonyms and non-articles** from `414` raw candidates, establishing a verified corpus of **`115` peer-reviewed papers (2005–2026)**. Across PubMed and Crossref, his official publication record stands at **`0` retractions, `0` expressions of concern (EOCs), and `5` published errata/corrigenda**.

Across the three independent forensic modalities, the findings separate cleanly:

1. **Flagship Multi-Workbook Source Data Anomaly — *Nature Cancer* 2025 (`10.1038/s43018-025-00958-7`, last + corresponding author; `0` formulas in all 4 flagged workbooks)**:
   - **`MOESM9` (`Fig. 4e` & `Fig. 4f`)**: **20 newly identified exact symmetric `n=2→3` midpoint triplets** (`11` in Fig. 4e + `9` in Fig. 4f), plus **`4`× `3/3` bit-identical `Mock` rows**.
   - **`MOESM23` (`Extended Data Fig. 8b`)**: Newly identified tumor-volume segment match where **`EGFR CAR-T` (`Col K`) and `Anti-PILRα Ab (C21mut)` (`Col AA`) are bit-for-bit identical across 5 consecutive days (Days 6, 9, 12, 18, and 23)** (Day 15 diff `+0.000008`), while Day 1 and Day 27 differ completely.
   - **`MOESM13` (`Fig. 6m`) & `MOESM14` (`Fig. 7f`)**: Reverified exact **`+100,000` / `+110,000` / `+986` / `+17,268` / `+47,000` integer offsets** preserving 4-decimal mantissas across distinct antibody stains (`CD8`, `IFNγ`, `GzmB`), treatment arms, and figures.
2. **Primer Sequence BLAST & Cell-Line Audit (`62` XMLs, `286` unique oligos, `560` official `ICLAC v14` Table-1 entries)**:
   - **`2` confirmed `L1` primer errors**: `10.1158/1078-0432.ccr-22-3836` (*Clin Cancer Res* 2023, claimed `OASL` primers match `OAS1` 100% as a convergent 122 bp amplicon with zero match to `OASL` ~8.1 Mb away) and `10.1038/s41392-026-02742-0` (*STTT* 2026, `RAD51` forward and reverse primers are verbatim identical 22-nt plus-strand strings `CAACCCATTTCACGGTTAGAGC`). All `26` other automated BLAST flags were cleanly acquitted.
   - **`6` live undisclosed misidentified cell-line papers (`ICLAC v14`, Tier 2)**: involving `SMMC-7721`, `EC9706`, `LO2` (used as a "normal liver" control), and `QSG-7701`. One paper (*Cell Death Discovery* 2023, `10.1038/s41420-023-01593-w`) carries an aggravating `"identified by STR profiling"` statement. Closed-form table math showed **`0` violations**.
3. **Clean Controls & Image Forensics**:
   - **OA Image Forensics (`56/56` legal OA papers, `3,213` atomic sub-panels)**: Exhaustive visual inspection of all **`27` retained 300-DPI Inferno diffmap plates** found **`0` confirmed image duplications or splices** (including the zoomed `GAPDH` lane-edge acquittal in `PMC6643226`).
   - **Newly Audited OA Excel Clean Controls (`11/13`, 84.6%)**: Including `5` papers where automated alerts were rigorously rejected as known false-positive traps (paralog rows, Cox PH complete separation, DESeq2 low-count ties, axis grids, and shared baseline controls).

> **Scope & Fairness Statement**: This dossier renders neither administrative findings nor moral judgments. Without laboratory notebooks, raw instrument exports, or formal author responses, it serves strictly as a reproducible public evidence ledger—pinpointing workbooks, primer sequences, and cell-line disclosures that warrant technical clarification while giving equal weight to clean controls, clean OA imagery, and rigorous homonym exclusions.

![Wen Liu (Xiamen University) full-career authorship profile and multi-modal audit scorecard](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation & Denominators

Because "Wen Liu" is a high-frequency name across biomedical publishing, raw database clustering merges unrelated investigators across institutions. Anchored to ORCID `0000-0003-3434-4162` and verified continuity from Sanford-Burnham to UCSD (Michael G. Rosenfeld lab) to Xiamen University, three independent disambiguation passes establish the following denominators:

| Metric | Excel / Career Ledger | Seq / XML Ledger | Image Audit Ledger | Notes |
|---|---:|---:|---:|---|
| Raw candidate records | 414 | 404 | — | Minor window delta across registries; same ORCID anchor |
| Homonyms & non-articles purged | **297** | 301 | 133 | Incl. extensive pollution inside OpenAlex `A5100320351` |
| **Verified primary corpus** | **115** (2005–2026) | 102 (2010–2026) | 87 (2010–2026) | Delta reflects early co-authorships & OA/PMCID filters |
| Authorship roles (`n=115`) | `35` Last+Corr · `20` Co-Corr non-last · `1` First+Corr · `4` Last only · `2` First only · `53` Middle non-corr | — | — | `56` corresponding total; `39` last total |
| **Retractions / EOCs** | **0 / 0** | **0 / 0** | **0 / 0** | Verified via live PubMed & Crossref |
| **Published errata / corrigenda** | **5** | — | — | Listed in full below |

### Key Seed Homonym Adjudications
- **`10.1038/s41419-026-08499-2`** (*Cell Death & Disease* 2026, `PMC12920621`): **CONFIRMED XMU Wen Liu** (`12/14`, corresponding, ORCID `0000-0003-3434-4162`, split OpenAlex `A5123198418`). **Clean on both modalities**: `0` Excel anomalies (`1` workbook) and all `12` extracted oligos in `MOESM3_ESM.xlsx` verified `CLEAN_ON_TARGET` (incl. `CCL5` 0-mm human match).
- **`10.3389/fimmu.2026.1921455`** (*Frontiers in Immunology* 2026, `PMC13624099`): **HOMONYM EXCLUDED** (Department of Stomatology, Qilu Hospital (Qingdao), Shandong University; ORCID `0000-0002-7364-0469`, OpenAlex `A5124109983`).

---

## 2. Official Editorial Notice Census (0 Retractions · 0 EOCs · 5 Errata)

Checking `109/115` papers via Crossref `updated-by` alongside PubMed `CommentsCorrectionsList` confirms **zero retractions and zero EOCs**, with **5** published errata/corrigenda (machine-readable table: [`official_notices_5.csv`](../../具体案例/刘文_厦门大学/tables/official_notices_5.csv)):

| Year | Journal | Target DOI | Notice DOI | Notice Date | What Was Corrected |
|---:|---|---|---|---|---|
| 2011 | *Cell* | `10.1016/j.cell.2011.08.054` | `10.1016/j.cell.2013.09.024` | 2013-10-10 | *Cell* 155(2):478 erratum (paywalled full text; verified via PubMed + Crossref metadata). |
| 2012 | *Molecular Cell* | `10.1016/j.molcel.2012.05.014` | `10.1016/j.molcel.2018.08.024` | 2018-09-06 | Fig. 3C middle panel: accidentally included one extra last lane (SRPK1-51A mutant with no functional impact) due to a gel-cropping error. |
| 2020 | *Advanced Science* | `10.1002/advs.202001129` | `10.1002/advs.202509004` | 2025-07-17 | Fig. S8b: representative images for `'TO'` and `'TC'` groups at 48 h were mistakenly duplicated. |
| 2023 | *Non-coding RNA Research* | `10.1016/j.ncrna.2022.12.004` | `10.1016/j.ncrna.2025.02.002` | 2025-02-11 | Corrigendum notice published (`PMID 40124961` / `PMC11929946`; empty XML body in NCBI efetch). |
| 2022 | *Life Metabolism* | `10.1093/lifemeta/loac003` | `10.1093/lifemeta/loag036` | 2026-11-30 | Supplementary Fig. S5f: representative BAT H&E image for `'Cul4b f/y'` was wrongly chosen. |

---

## 3. Legal OA Source Data Excel OOXML Forensics (13 Papers / 65 Workbooks)

Every downloaded workbook was inspected directly at raw OOXML level (`xl/worksheets/*.xml`, `xl/comments*.xml`, `docProps/core.xml`). Outcome: **`1` Priority Investigation (`L1`) · `1` Prior Seed Qualified Recheck · `11/13` Clean OA Excel Controls** (incl. `5` FP-trap rejections).

### 3.1 Flagship Multi-Workbook Finding — *Nature Cancer* 2025 (`10.1038/s43018-025-00958-7`, last + corr)
All **4** flagged workbooks contain **`<f>=0` formulas** (static values only):

| Workbook / Figure | Anomaly Pattern | Verified Evidence & Examples | Status |
|---|---|---|---|
| `MOESM9_ESM.xlsx` (`Fig. 4e`) | Exact symmetric `n=2→3` midpoints | **11** exact midpoint triplets (e.g., `1.565224, 1.548942, 1.557082`; `243.7396, 222.5332, 233.1364`; `177.41554, 192.17968, 184.79760`). | **New unflagged** |
| `MOESM9_ESM.xlsx` (`Fig. 4f`) | Midpoints + identical `Mock` rows | **9** exact `n=2→3` midpoint triplets (e.g., `DMSO 160.93020 = (156.34078 + 165.51962)/2`; `NFκBi 182.68918 = (183.90904 + 181.46932)/2`) **plus 4× `3/3` bit-identical `Mock` rows** (`0.17819436`, `0.1404572`, `0.18508042`, `0.14730138`). | **New unflagged** |
| `MOESM23_ESM.xlsx` (`ED Fig. 8b`) | Cloned tumor-curve segment | `Col K` (`EGFR CAR-T`) vs `Col AA` (`Anti-PILRα Ab (C21mut)`): **5 consecutive days (Days 6, 9, 12, 18, 23) bit-for-bit identical** (`154.638`, `228.2665`, `227.8125`, `389.344`, `539.4632`), Day 15 diff `+0.000008`, while Day 1 (`92.16` vs `107.911`) and Day 27 (`584.7448` vs `601.126`) differ. | **New unflagged** |
| `MOESM13_ESM.xlsx` (`Fig. 6m`) & `MOESM14_ESM.xlsx` (`Fig. 7f`) | Exact integer offsets preserving 4-dec mantissas | Exact **`+100,000` / `+110,000` / `+986` / `+17,268` / `+47,000`** integer shifts preserving `.6667/.3333/.583/.711` mantissas across distinct antibodies (`CD8`, `IFNγ`, `GzmB`), arms (`Mock` vs `C126`), and figures. | Reverified |

### 3.2 Prior Verified Seeds & Fetch Limitations
- **`10.1038/s41467-021-21963-1`** (*Nature Communications* 2021, `MOESM10`): Conservatively classified as **qualified recheck** pending raw MS-spectrum review; normalized columns `Q` vs `S` match across 51 rows (likely duplicated display/calculation column), with no new independent offset or midpoint found.
- **`10.1002/advs.202206663`** (*Adv Sci* 2023) & **`10.1073/pnas.2607452123`** (*PNAS* 2026): Previously verified in the master ledger; automated re-fetch hit HTTP `403/404` on legacy PMC `bin/` endpoints. Zero bypasses were attempted.
- **Clean Controls (`11/13`)**: `10.1038/s41392-026-02742-0` (9 workbooks; paralog & Cox boundary FPs rejected), `10.1038/s41419-026-08499-2` (1), `10.1038/s41421-026-00888-3` (1), `10.1007/s00018-024-05172-9` (6), `10.1038/s41467-022-34209-5` (1), `10.1186/s12943-022-01539-3` (5), `10.1038/s41467-021-25202-5` (7; 4 anonymized clinical cause-of-death comments confirmed benign), `10.7150/thno.45302` (3), `10.1038/s42003-020-0983-4` (2), `10.7150/thno.39241` (3), and `10.1038/s41467-018-06968-7` (2).

---

## 4. Sequence BLAST & Full-Text PMC XML Forensics (62 XMLs / 286 Unique Oligos)

### 4.1 Confirmed `L1` Primer Errors (2 Papers; All 26 Other Automated Flags Acquitted)

| Finding ID | Year / Journal | DOI (PMCID) | Role | Category | Claimed Target & Sequences (5'→3') | Live Verification Proof |
|---|---|---|---|---|---|---|
| `WL-SEQ-L1-001` | 2023 *Clin Cancer Res* | `10.1158/1078-0432.ccr-22-3836` (`PMC10233356`) | 6/7 | `WRONG_GENE_TARGET` | Human `OASL` (Supp Table S2): F `TGTCCAAGGTGGTAAAGGGTG` / R `CCGGCGATTTAACTGATCCTG` | **100% exact match to Human `OAS1`** (`ENSG00000089127`, `122 bp` convergent amplicon); **zero exact match** to `OASL` (~8.1 Mb away). |
| `WL-SEQ-L1-002` | 2026 *STTT* | `10.1038/s41392-026-02742-0` (`PMC13287748`) | 8/9 (corr) | `F_EQUALS_R_IDENTICAL` | Human `RAD51` (`MOESM10` `R10–R11`): F == R `CAACCCATTTCACGGTTAGAGC` (22 nt) | **Verbatim identical 22-nt strings on the same `+` strand**; physically incapable of exponential PCR amplification (other 5 pairs in sheet distinct). |

> **False-Positive Control**: All **`26`** other raw automated BLAST candidates (incl. RefSeq descriptor collision on `PAK6` vs `RAC1`, intronic RIP-qPCR `RAB27B`, trailing-digit stripping, and ortholog/isoform matches) were acquitted via HGNC/MGI aliases and live Ensembl `hg38`/`mm39` lookup.

### 4.2 Official `ICLAC v14` Table-1 Misidentified Cell-Line Scan (6 Papers, Tier 2)

Body-text XML scanning against all `560` official `ICLAC v14` Table-1 entries flagged **`6` live undisclosed papers**, with **`5` false positives acquitted** (`HEK-293T`, `McCoy's 5A` medium, chemokine `CCL3`, and review citation table `PMC9166687`):

| Year | Journal | DOI (PMCID) | Role | Undisclosed Cell Line(s) (ICLAC ID; Contaminant) | Notes |
|---:|---|---|---|---|---|
| 2021 | *J Hematol Oncol* | `10.1186/s13045-021-01165-4` (`PMC8465765`) | 14/16 | `SMMC-7721` (`ICLAC-00554`; HeLa) | Active undisclosed wet-lab use |
| 2022 | *Mol Cancer* | `10.1186/s12943-022-01539-3` (`PMC8900330`) | 6/7 (corr) | `EC9706` (`ICLAC-00633`; HeLa) | 5 Excel workbooks clean; 151 oligos on-target |
| 2022 | *PNAS* | `10.1073/pnas.2200753119` (`PMC9407455`) | XMU co-author | `LO2` (`ICLAC-00550`; HeLa) | Used as "normal liver" cytotoxicity control |
| 2023 | *Cell Death Discov* | `10.1038/s41420-023-01593-w` (`PMC10415397`) | 8/9 (corr) | `QSG-7701` (`ICLAC-00553`), `SMMC7721` (`ICLAC-00554`; HeLa) | **Aggravating claim: `"identified by STR profiling"`** |
| 2024 | *Cell Mol Life Sci* | `10.1007/s00018-024-05172-9` (`PMC10924007`) | 9/10 (corr) | `EC9706` (`ICLAC-00633`; HeLa) | 6 Excel workbooks clean (DESeq2 ties rejected) |
| 2024 | *Cell Death Discov* | `10.1038/s41420-024-01881-z` (`PMC10908791`) | 11/12 (corr) | `EC9706` (`ICLAC-00633`; HeLa, 26 mentions) | OA image plates `C21`/`C23` acquitted clean |

- **Closed-Form Table Math**: `0` `OR/HR/RR` 95% CI rows were present across the 62 parsed `<table-wrap>` XML elements (`0` violations).

---

## 5. Full-Career Legal OA Image Forensics (56/56 Papers, 3,213 Sub-Panels)

Using exclusively the public AWS S3 `pmc-oa-opendata` bucket and direct HTTP-200 OA publisher figures, we screened **`56` legal OA papers (`3,213` atomic sub-panels)** via intra-paper and cross-paper exact SHA-256, 64-bit dHash LSH, RootSIFT + `USAC_MAGSAC`, and raw/high-pass NCC across `orig`, `hflip`, and `rot90/180/270`, visually inspecting all **`27` retained 300-DPI Inferno diffmap plates**:

- **Confirmed image duplications / splices**: **`0`** (`0%` FP target).
- **Zoomed Western-blot acquittal (`C18`, `PMC6643226`, *Int J Biol Sci* 2019)**: A dedicated zoomed 300-DPI Inferno diffmap proved that two saturated `GAPDH` loading-control strips are **distinct blots** with independent vertical band-edge shifts across all 6 lanes (`raw NCC = 0.8947`, `HP_NCC = 0.3224`).
- **Other acquittals**: Cross-paper hits `C04`/`C05` matched the shared Ivyspring publisher emblem (`NCC = 1.000`); `C01`/`C03` (`PMC7403662`) are split-channel fluorescence overlays of the same cell; `C02` (`PMC10786316`) matched rotated y-axis text.
- **Limitation**: `30` paywalled papers lacking legal OA figures are classified as `unverifiable_paywalled`.

---

## 6. Machine-Readable Tables & Verification Notes

- Disambiguated career ledger (`115` papers): [`career_ledger_115.csv`](../../具体案例/刘文_厦门大学/tables/career_ledger_115.csv)
- Official editorial notice census (`5` errata/corrigenda, `0` retractions, `0` EOCs): [`official_notices_5.csv`](../../具体案例/刘文_厦门大学/tables/official_notices_5.csv)
- Combined verified anomalies, qualified rechecks, homonym checks & clean controls: [`verified_anomalies_and_controls.csv`](../../具体案例/刘文_厦门大学/tables/verified_anomalies_and_controls.csv)

> **Compliance Notice**: All findings derive exclusively from legal public data sources. Zero paywall bypasses, zero stored PDFs, and zero owner PII appear anywhere in this dossier.
