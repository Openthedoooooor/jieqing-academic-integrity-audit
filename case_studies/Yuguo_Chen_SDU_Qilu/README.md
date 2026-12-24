**[简体中文](../../具体案例/陈玉国_山东大学齐鲁医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Yuguo Chen (Qilu Hospital of Shandong University): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Yuguo Chen (陈玉国), Qilu Hospital of Shandong University (Emergency Medicine / Cardiovascular / ALDH2 / Chest Pain Center)  
> **Identifiers**: ORCID `0000-0001-9501-2546` | OpenAlex `A5042332666`  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xls` Source Data, PubMed/PMC JATS XML; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

When a clinician-scientist publishes nearly five hundred papers over two decades, singling out an isolated spreadsheet exaggerates the signal, while treating every co-authorship as equivalent blurs accountability. A full-career, disambiguated audit of **Yuguo Chen** at Qilu Hospital of Shandong University (2004–2026)—combining official editorial notices, raw Excel Source Data forensics, primer/oligo BLAST, and closed-form clinical regression checks—yields a **sharply stratified, verifiable ledger**.

From `580` deduplicated candidate records, strict disambiguation purged **`94` homonyms**, leaving **`480` substantive career papers** (plus `6` standalone erratum/correction records; `486` total). Official publication records show **`1` retraction** (*Oxidative Medicine and Cellular Longevity* 2021, retracted `2024-01-09`), **`1` expression of concern (EoC)** (*PLoS One* 2016, EoC `2026-07-15`), and **`6–7` corrected papers**.

Across all three completed legal Open Access audit streams:

1. **OA Source Data Excel Forensics (`13` papers / `37` workbooks / `411` sheets)**: **`5/13` (38.5%) Confirmed L1**, **`1/13` (7.7%) L2**, and **`7/13` (53.8%) CLEAN controls**.
   - **Twin 2024 *Nature Communications* co-corresponding keyboard-walk signature**: `s41467-024-49315-9` (`{3,4,5} = 60.51%`, `χ² = 3,887.84`, `p ≈ 0`) and `s41467-024-51030-4` (`6/6` tenths-digit-only edits `Z44:Z49` vs `AA44:AA49`, corroborated by `{3,4,5} = 41.70%` across `14,321` decimal digits in `MOESM7_ESM.xlsx`).
   - **2026 senior/co-corresponding papers**: *Communications Biology* (`s42003-026-10815-7`, last/corr) contains **`320/320` exact `-37.50000` / `-25.00000` OCR shifts** plus `4/4` duplicated columns in `Fig.4i`; *STTT* (`s41392-026-02952-6`, co-corr) contains a **`16/16` mouse-to-human exact clone**.
   - **NEW *Nature* 2022 (`s41586-022-05030-3`, second-last `pos 15/16`, non-corr)**: `ED Fig.1m` (CRC) vs `ED Fig.1o` (fibrosarcoma) shows **`9/10` exact 7-sig-fig clones**, and `ED Fig.7a` shows **`57/60` exact pairwise midpoints** (`0 <f>` formulas).
2. **Sequence BLAST & Full-Text XML (`166` OA XMLs audited)**: **`161/166` (97.0%) clean** in this stream.
   - **2 Confirmed BLAST L1 papers**: `10.1038/s41419-026-08809-8` (*Cell Death & Disease* 2026, co-corr: `Human ANT1` verbatim copy of `mtND1`, `76 bp` `chrM` amplicon) and `10.1038/s41467-020-18379-8` (*Nature Communications* 2020, middle `17/19`: `mCyclinA1 → Ccna2` and `mNppa F == mAXL R`).
   - **NEW closed-form clinical `OR/HR/RR` vs 95% CI violations (`3` papers, `10` violations)**: `2` senior/last-author L1s—`PMC8457649` (*Infection and Drug Resistance* 2021, last `14/14`: 4 impossible/asymmetric HRs incl. `0.45 (1.11–1.82)` and `1.10 (0.99–1.03)`) and `PMC5629992` (*Medical Science Monitor* 2017, last `6/6`: `OR=1.672, 95% CI=0.501–0.600`)—plus `1` middle-author L2 (`PMC5085110`, *Oncotarget* 2016, `17/25`).
   - **`0/166` ICLAC v14 cell-line hits** (`13/13` raw hits acquitted) and **`0/47` inline `n/N (%)` arithmetic errors**.
3. **Full-Career OA Image Forensics (`137` OA papers / `771` valid figures)**:
   - **Directly re-verified `1` unretracted, uncorrected cross-figure IHC reuse (`L1`)**: in `10.2147/jir.s179814` (`PMC6239100`, PMID `30519072`, *Journal of Inflammation Research* 2018, last author), **`Fig. 5C (TNF-α, B group)`** and **`Fig. 6C (CD36, B group)`** represent the same tissue field after `1.464×` zoom, `3.2°` rotation, cropping, and white-balance adjustment (**`202` RANSAC inliers / `773` RootSIFT matches** on lossless native PDF renders, `45.0%` overlap; residual sliver of adjacent `A2` panel on the left margin of `Fig. 6C B`).
   - **Non-seed career screening**: `0` new confirmed image duplications across `136` non-seed OA papers at whole-figure screening resolution (`22/22` candidate plates cleanly acquitted), with an explicit caveat that whole-figure screening can miss heavily zoomed or recolored sub-panel reuse.

> **Fair-Attribution Statement**: Without raw laboratory notebooks, primary regression outputs, and formal author responses, this dossier reports reproducible quantitative, spreadsheet, and sequence anomalies warranting verification—not determinations of intent.

![Yuguo Chen (Qilu Hospital of Shandong University) full-career authorship stratification and multi-modal audit scorecard](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation & Role Stratification (`480` Substantive Papers)

Candidates from OpenAlex (`A5042332666`), a secondary cluster, and PubMed were audited individually against Qilu Hospital affiliation and biomedical domain (machine-readable ledger: [`career_ledger_480.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/career_ledger_480.csv)):

| Metric | Count | Notes |
|---|---:|---|
| Raw deduplicated candidates | 580 | OpenAlex + secondary profile + PubMed query |
| Homonyms purged | **94** | Non-SDU/non-Qilu (36), insufficient Qilu evidence (32), non-biomed (26) |
| **Substantive career papers (2004–2026)** | **480** | Excludes `6` standalone erratum/correction records (`486` total) |
| Last author (`last`) | **215** | 44.8% of substantive papers |
| Corresponding non-last (`corresponding_non_last`) | **77** | 16.0% (collaborating-lab co-corresponding) |
| Second-last (`second_last`) | **55** | 11.5% |
| First author (`first`) | **15** | 3.1% |
| Middle author (`middle`) | **118** | 24.6% (consortium / collaborative co-authorships) |
| OpenAlex `is_corresponding` flag | **225** | — |
| Large consortium papers (≥25 authors) | **20** | Distinguished from senior-led lab papers |

> **Homonym Cluster Note**: Secondary OpenAlex profile `A5101687014` (`wc=62`) conflated power-grid, civil-engineering, and heat-transfer papers with 3 genuine Qilu Hospital biomedical records; per-paper verification retained only verified Qilu records.

---

## 2. Official Editorial Notices (`1` Retraction · `1` EoC · `6–7` Corrections)

Live PubMed `PublicationType` / `CommentsCorrectionsList` and OpenAlex `is_retracted` screening covered 100% of the disambiguated corpus (full table: [`official_notices.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/official_notices.csv)):

| Notice Type | Year | Journal | Primary DOI (PMID) | Role | Notice Date / Notice DOI (PMID) |
|---|---:|---|---|---|---|
| **Retraction** | 2021 | *Oxid Med Cell Longev* | `10.1155/2021/3309944` (`34527170`) | Second-last (non-corr) | 2024-01-09 · `10.1155/2024/9869057` (`38234523`) |
| **Expression of Concern** | 2016 | *PLoS One* | `10.1371/journal.pone.0147322` (`26807981`) | Co-corr non-last | 2026-07-15 · `10.1371/journal.pone.0353814` (`42455805`) |
| Erratum | 2014 | *Nat Rev Cardiol* | `10.1038/nrcardio.2014.177` (`25384847`) | Middle | 2015-06 · `10.1038/nrcardio.2015.60` (`25837526`) |
| Corrigendum | 2018 | *J Mol Cell Cardiol* | `10.1016/j.yjmcc.2018.07.006` (`29981795`) | Co-corr non-last | 2019-02 · `10.1016/j.yjmcc.2018.10.019` (`30579147`) |
| Corrigendum | 2021 | *Front Cardiovasc Med* | `10.3389/fcvm.2021.645867` (`34381822`) | Second-last (non-corr) | 2021-10-29 · `10.3389/fcvm.2021.784904` (`34782857`) |
| Erratum | 2022 | *Arterioscler Thromb Vasc Biol* | `10.1161/atvbaha.121.317204` (`35354308`) | Second-last (non-corr) | 2022-08 · `10.1161/ATV.0000000000000156` (`35895806`) |
| Correction | 2024 | *BMC Med Educ* | `10.1186/s12909-024-05226-3` (`38439054`) | Middle | 2024-04-17 · `10.1186/s12909-024-05387-1` (`38632574`) |
| Corrigendum | 2025 | *J Inflamm Res* | `10.2147/jir.s485163` (`39931165`) | Second-last (non-corr) | 2025-07-18 · `10.2147/JIR.S545659` (`40703638`) |

> **Count Reconciliation**: The separate `seq_xml` PubMed notice sweep (`329` verified PMIDs) also captured an earlier corrected record (`PMID 21958412`), yielding **`6–7` corrected papers** across the career ledger. All Excel, BLAST, clinical CI, and image-audit papers detailed below remain **unretracted** as of the audit date.

---

## 3. Legal OA Source Data Excel OOXML Audit (`13` Papers / `37` Workbooks)

Screening `189` OA/PMC/Nature-portfolio candidates (including all `25` `10.1038/*` articles) yielded **`13` papers / `37` workbooks (`411` sheets, `18` `<f>` formula tags)** inspected verbatim inside `xl/worksheets/*.xml` (unified table: [`verified_anomalies_and_controls.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/verified_anomalies_and_controls.csv)).

> **Transparent Exclusion**: `10.1038/s41467-023-36409-z` (*Nature Communications* 2023), previously audited via co-author Feng Xu, is **not authored by Yuguo Chen** and is strictly excluded from his denominator. A seed image-audit paper (`10.2147/jir.s179814`, last/corr) carries no OA Excel Source Data and is tracked in the career ledger only.

### 3.1 Confirmed L1 (`5`) & Qualified L2 (`1`) Workbooks

| Tier | Year | Journal | DOI | Role | Files / `<f>` | Key Raw-XML Evidence |
|---|---:|---|---|---|---|---|
| **L1** | 2026 | *Commun Biol* | `10.1038/s42003-026-10815-7` | **Last (corr)** | 1 / 0 | `Fig.3i` vs `Fig.3j`: **`320/320` exact Seahorse OCR shifts** (`224/224` at `-37.50000`, `96/96` at `-25.00000`, `max_err = 1.25e-5`); `Fig.4i` `4/4` duplicated 6-float columns; `Fig.S1d` exact ratio `0.58631922` |
| **L1** | 2026 | *STTT* | `10.1038/s41392-026-02952-6` | Co-corr non-last | 1 / 0 | Cross-species clone: `Figure 1!A76:B83` (murine SARS-CoV-2 lung CA9 IHC) == `Figure 6!B4:C11` (human COVID-19 lung CA9 IHC), **`16/16` exact cells** |
| **L1** | 2024 | *Nat Commun* | `10.1038/s41467-024-49315-9` | Co-corr non-last | 1 / 0 | Workbook-wide keyboard-walk clustering: **`{3,4,5} = 60.51%`** (`4,622/7,638` decimal digits, 16 sheets, 3,144 non-int floats, `χ² = 3,887.84`, `p ≈ 0`) |
| **L1** | 2024 | *Nat Commun* | `10.1038/s41467-024-51030-4` | Co-corr non-last | 3 / 0 | `supplementary Fig2!Z44:Z49` vs `AA44:AA49`: **`6/6` tenths-digit-only edits** (`-0.1, 0.0, -0.1, -0.1, +0.1, -0.1`); corroborating signal in `MOESM7_ESM.xlsx`: **`{3,4,5} = 41.70%`** (`5,972/14,321` digits) |
| **L1 (NEW)** | 2022 | *Nature* | `10.1038/s41586-022-05030-3` | Second-last (`15/16`, non-corr) | 13 / 18 | `MOESM10::ED Fig.1m!B4:B13` (CRC) == `ED Fig.1o!N4:N13` (fibrosarcoma) **`9/10` exact 7-sig-fig clones** (`0 <f>`); `MOESM16::ED Fig.7a` **`57/60` exact pairwise midpoints** (`0 <f>`); `MOESM6` has 18 benign `AVERAGE()` formulas |
| **L2** | 2022 | *Nat Metab* | `10.1038/s42255-022-00697-4` | Middle (non-corr) | 10 / 0 | Systemic 2×2 Cartesian RT-qPCR ratio-locks (`0 <f>` across 10 workbooks; conservatively tiered L2) |

### 3.2 All `7` CLEAN OA Excel Controls (`53.8%`)

| Verdict | Year | Journal | DOI | Role | Files / `<f>` | Notes |
|---|---:|---|---|---|---|---|
| **CLEAN (Excel only)** | 2026 | *Cell Death Dis* | `10.1038/s41419-026-08809-8` | Co-corr non-last | 1 / 0 | `MOESM9_ESM.xlsx` clean (`{3,4,5} = 26.69%`); L1 status stems from primer BLAST |
| **CLEAN** | 2026 | *JCI Insight* | `10.1172/jci.insight.197555` | Second-last (non-corr) | 1 / 0 | Clean, zero anomalies |
| **CLEAN** | 2025 | *Resusc Plus* | `10.1016/j.resplu.2025.101170` | Co-corr non-last | 1 / 0 | Clean, zero anomalies |
| **CLEAN** | 2024 | *Nat Commun* | `10.1038/s41467-024-50125-2` | **Last (corr)** | 2 / 0 | Clean (repeated values in `Fig s6/s14a` are benign KEGG topology scores) |
| **CLEAN** | 2022 | *Resusc Plus* | `10.1016/j.resplu.2022.100259` | Co-corr non-last | 1 / 0 | Clean, zero anomalies |
| **CLEAN** | 2021 | *Nat Commun* | `10.1038/s41467-021-21085-8` | Co-corr non-last | 1 / 0 | Clean, zero anomalies |
| **CLEAN** | 2020 | *Nat Commun* | `10.1038/s41467-020-17525-6` | Second-last (non-corr) | 1 / 0 | Clean, zero anomalies |

---

## 4. Primer BLAST, Cell-Line & Clinical XML Forensics (`166` OA XMLs)

All `166/166` legal OA PMC JATS XMLs were downloaded and scanned; magic-byte validation purged `173` HTML stubs, retaining `56` valid ESM files (including `19` `.docx`). Overall, **`161/166` (97.0%) OA XMLs are clean** in this stream.

### 4.1 Primer / Oligo BLAST (`8` Table-Bearing Papers: `2` L1, `6` Clean)

1. **`PMC13342642` (`10.1038/s41419-026-08809-8`, *Cell Death & Disease* 2026, co-corr `13/15`, L1)**: In `MOESM1_ESM.docx` Table 2, `Human ANT1` (nuclear *SLC25A4*) carries the **verbatim copied primer pair** of adjacent `Human mtND1` (`F: ACGGGCTACTACAACCCTTC` / `R: ATGGTAGATGTGGCGGGTTT`), yielding an exact **`76 bp` `hg38 chrM:3434–3509` amplicon** and `0` hits on nuclear `SLC25A4`.
2. **`PMC7494909` (`10.1038/s41467-020-18379-8`, *Nature Communications* 2020, middle `17/19`, L1)**: In `MOESM4_ESM.docx` Table 4, declared `mCyclinA1` (*Ccna1*) maps cleanly to *Mus musculus* **`Ccna2`** (`NM_009828.3`, `118 bp`, `0 mm`); declared `mNppa` forward primer `GGGTCTTCAGGAGGATCTGA` is a **verbatim copy of `mAXL` reverse primer**, leaving both primers on the minus strand of two distinct genes. Benign aliases (`hXinβ→XIRP2`, `mcTnT→TNNT2`, `mN-cadherin→CDH2`) were properly acquitted.

### 4.2 NEW: Closed-Form Clinical `OR/HR/RR` vs 95% CI Violations (`3` Papers, `10` Violations)

Across `244` tables and `438` strictly checked ratios, **`163/166` (98.2%) OA XMLs are clean** and `3` unretracted papers show verifiable mathematical contradictions:

| Tier | Year | Journal | PMCID / DOI | Role | Key Violations |
|---|---:|---|---|---|---|
| **L1** | 2021 | *Infect Drug Resist* | `PMC8457649` / `10.2147/idr.s322803` | **Last (`14/14`)** | **4 violations**: Table 3 `Age`: `HR = 1.10 (0.99–1.03)`; Table 3 `Catheter-related`: `HR = 0.45 (1.11–1.82)`; Table 5 `APACHE II`: `HR = 1.12 (1.15–1.20)`; Table 5 `MIC 1–2`: `HR = 1.20 (0.86–4.64)` (`4.06×` log-CI asymmetry) |
| **L1** | 2017 | *Med Sci Monit* | `PMC5629992` / `10.12659/msm.905206` | **Last (`6/6`)** | **1 violation**: Text citing Table 4 (90-day mRS): `OR = 1.672, 95% CI = 0.501–0.600, P = 0.013` |
| **L2** | 2016 | *Oncotarget* | `PMC5085110` / `10.18632/oncotarget.9358` | Middle (`17/25`) | **5 log-scale OR asymmetries** (`sym_ratio = 2.33×–3.43×`, e.g., `rs700926`: `1.40 (1.08–1.51)`) plus missing decimal `1.23 (1.10–152)` |

### 4.3 Misidentified Cell Lines & Inline Percentages (100% Clean)

- **`ICLAC v14` cell lines**: `0/166` confirmed hits (**100.0% clean**). All `13/13` raw hits were acquitted (`12` reference year `"2008"` colliding with `OV2008`; `1` citation-only mention of `L132`).
- **Inline `n/N (%)` arithmetic**: `0/47` anomalies (**100.0% clean**).

---

## 5. Open-Access Image Forensics (`137` Legal OA Papers / `771` Figures)

Restricted strictly to legal Open Access sources (`pmc-oa-opendata` AWS S3 and direct HTTP-200 Crossref OA PDFs, **zero paywall bypass**), this stream indexed **`137` OA papers** (`127` S3 native + `10` OA PDF fallback; `792` images collected, **`771` valid figures indexed**). Automated multi-scale RootSIFT + similarity-RANSAC screening evaluated **`771` intra-figure self-tests, `2,570` intra-paper pairs, and `1,500` cross-paper top-K pairs**. From `272` raw automated candidates, **`22/22` non-seed Inferno diffmap plates** plus the seed paper's lossless native-resolution verification plate were visually inspected.

### 5.1 Directly Re-Verified Priority Image Duplication (Unretracted & Uncorrected)

- **Paper**: *The upregulated scavenger receptor CD36 is associated with the progression of nontarget lesions after stent implantation in atherosclerotic rabbits* (*Journal of Inflammation Research*, 2018; DOI `10.2147/jir.s179814` | PMCID `PMC6239100` | PMID `30519072`)
- **Role & Notice Status**: **Last / senior author** (`Yuguo Chen`). Live PubMed and Crossref checks as of `2026-12-24` confirm **no retraction, no expression of concern, and no erratum or corrigendum**.
- **Finding**: Cross-figure IHC panel reuse across two *different* antibody stains—**`Fig. 5C` (`TNF-α`, B group)** vs **`Fig. 6C` (`CD36`, B group)**—with **`1.464×` zoom, `3.2°` rotation, cropping, and white-balance/color adjustment**.
- **Lossless Native-PDF Registration** (`1876×1636` & `1963×1485` PNG renders):
  - RootSIFT ratio matches: **`773`**; RANSAC geometric inliers: **`202`** (`mode = orig`); overlap: **`45.0%`**.
  - Visual inspection confirms pixel-level locking of individual blue nuclei, wavy elastic lamina folds, and lumen debris. A thin vertical sliver of the adjacent **`A2` panel** also remains visible along the left margin of `Fig. 6C` (`B group`).
- **Within-Paper Negative Control**: `Fig. 5B` (`MMP-9`, A1 group) vs `Fig. 5C` (`TNF-α`, A1 group) verified distinct (**`2` inliers** across `orig`/`hflip`/`vflip`; `raw_ncc = -0.0073` to `-0.0810`).

![PMC6239100 Fig 5C TNF-alpha B group vs Fig 6C CD36 B group lossless native-PDF registration and Inferno diffmap](../../具体案例/陈玉国_山东大学齐鲁医院/figures/fig2_jir2018_ihc_reuse_plate.jpg)

### 5.2 Full-Career Non-Seed Screening & Honest Methodological Caveat

Across the remaining **`136` non-seed OA papers**, **`0` new confirmed image duplications** were found at whole-figure screening resolution. All **`22/22` visually inspected non-seed candidate plates** were cleanly acquitted: CONSORT flowchart templates, RevMan forest-plot summary headers and overlapping study rows, bar-chart axis/tick labels and symmetric hatch fills, reused schematic icons, and morphologically distinct immunofluorescence panels (`PMC11808051`: `MR-1 siRNA` vs `ROCK1 siRNA`).

> **Methodological Caveat**: Whole-figure `RootSIFT` (`MAX_KPS=2500`, similarity RANSAC) **missed** the zoomed (`1.464×`), re-white-balanced sub-panel IHC duplication inside seed `PMC6239100`, which was confirmed only via lossless PDF sub-panel extraction and dedicated panel-to-panel registration. Accordingly, the `0` new hits across `136` non-seed OA papers reflect **whole-figure screening resolution only—not proof of zero sub-panel duplication career-wide**. Any follow-up deep audit should prioritize atomic sub-panel registration on pre-2021 wet-lab papers (particularly `PMC4726758`, which carries a `2026-07-15` Expression of Concern).

---

## 6. Reproducible Tables & Visuals

- [`career_ledger_480.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/career_ledger_480.csv) — Sanitized full-career ledger (`480` substantive papers, standalone notices excluded)
- [`official_notices.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/official_notices.csv) — Official notice census (`19` linked entries)
- [`verified_anomalies_and_controls.csv`](../../具体案例/陈玉国_山东大学齐鲁医院/tables/verified_anomalies_and_controls.csv) — Unified anomaly and clean-control table (`13` Excel + `5` BLAST/CI entries)
- [`fig1_career_and_audit_profile_en.png`](figures/fig1_career_and_audit_profile_en.png) — 300-DPI career profile, multi-modal scorecard, and digit-signature chart
- [`fig2_jir2018_ihc_reuse_plate.jpg`](../../具体案例/陈玉国_山东大学齐鲁医院/figures/fig2_jir2018_ihc_reuse_plate.jpg) — `PMC6239100` (`10.2147/jir.s179814`) `Fig. 5C (TNF-α, B)` vs `Fig. 6C (CD36, B)` lossless native-PDF verification plate
