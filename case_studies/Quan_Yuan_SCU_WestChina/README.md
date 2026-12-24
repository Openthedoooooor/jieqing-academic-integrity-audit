**[简体中文](../../具体案例/袁泉_四川大学华西口腔医院/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Quan Yuan (West China Hospital of Stomatology, SCU): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Quan Yuan, West China Hospital of Stomatology, Sichuan University (Oral Implantology / Bone Metabolism & Epigenetics)  
> **Identifiers**: ORCID `0000-0002-2836-1081` | OpenAlex `A5045136980` (severely conflated; paper-level disambiguation applied)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (ORCID, OpenAlex, PubMed, Crossref, Springer Nature / JCI / PLOS raw OOXML, and PMC JATS XML; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

When a prolific clinician-scientist shares a common name with hundreds of unrelated researchers inside public bibliographic databases, raw profile metrics mislead in both directions: inflating career totals while blurring accountability across co-authorship roles. A disambiguated, twenty-year audit of **Quan Yuan** at the West China Hospital of Stomatology, Sichuan University (`2007–2026`)—combining official editorial notices, raw Excel Source Data forensics, and legal Open Access oligonucleotide BLAST and XML verification—produces a **sharply stratified, reproducible evidentiary ledger**.

From `632` merged candidate records, strict affiliation, ORCID, and domain checks purged **`341` homonyms** (spanning chemistry, virology, and plastic surgery), leaving **`291` true career papers** (`111` last author, `134` corresponding author, `18` first author). Editorial-notice checks across the full corpus record **`0` retractions** (excluding a benign orthodontic title phrase, *"Anterior retraction"*), **`0` expressions of concern (EoCs)**, and **`11` unique corrected primary papers**.

Across the three completed legal Open Access audit streams:

1. **OA Source Data Excel Forensics (`12` audited papers / `25` `.xlsx` workbooks / `292` sheets)**: **`2/12` (16.7%) Confirmed L1 anomalies**, paired with **`10/10` clean non-baseline OA Excel controls (`10/12 = 83.3%` clean)**.
   - *Nature Communications* 2020 (`10.1038/s41467-020-19360-1`, last + corresponding author): hardcoded body-weight entries in `Suppl Fig. 2a` vs `2b` exhibit **`5/6` exact `−10.00 g` and `1/6` exact `−14.00 g` shifts** across age cohorts.
   - *Journal of Clinical Investigation* 2024 (`10.1172/jci177220`, last + corresponding author): `Figure S13B` contains **`6/6` verbatim 17-digit IEEE-754 exact matches** between `m+3 PEP` and `m+3 PYR` across both WT and knockout replicates.
2. **Sequence BLAST & PMC JATS XML Forensics (`113` OA XMLs + `21` ESMs; `381` unique oligos across `30` papers)**: **`3/30` (10.0%) Confirmed L1** (`27/30 = 90.0%` clean among oligo-bearing papers; **`110/113 = 97.3%` clean** across the full OA XML corpus).
   - **Re-verified last-author *Advanced Science* 2024 (`10.1002/advs.202308786`)**: all 3 siRNAs labeled `human TNFAIP3-siRNA` match **mouse `Tnfaip3`** at `100%` identity (`0` mismatches).
   - **Re-verified last-author *Advanced Science* 2024 (`10.1002/advs.202407346`)**: the claimed `mouse Glut1` siRNA matches **human `SLC2A1`** at `21/21` (`0` mismatches) on both strands.
   - **NEW Middle-Author L1 (strictly separated from last-author attribution)**: *Cell Proliferation* 2019 (`10.1111/cpr.12631`, `PMC6668979`; first author Hongke Luo, last author Weiqing Liu) lists human **`ADIPOQ`** (adiponectin ligand) Forward and Reverse primers in `Table 1` that both match **`Homo sapiens ADIPOR2`** (receptor 2) at `100%` identity (`21/21` and `22/22`, `0` mismatches).
   - **`0/113` ICLAC v14 cell-line hits** (*McCoy's 5A* culture medium acquitted) and **`0/113` closed-form table-math violations**.
3. **Legal Open Access Image Forensics (`249` kept main papers / `99` OA PDFs / `94` yielding `6,516` valid atomic sub-panels)**: Across `20,000` intra-paper pairs and `2,000` cross-paper top-K pairs, with visual inspection of `24` Inferno diffmap plates and `3` additional context pages, **unresolved / net-new unauthorized image duplications stand at `0 / 94`** (`93/94` clean, **`0`** unresolved severe or moderate image duplications). The blind scan independently rediscovered the Fig. 6I vs. Fig. 7F ALP & ARS well-strip cross-treatment duplication (`177/187` inliers, `NCC = 0.976`; `104/113` inliers, `NCC = 0.973`) in *The EMBO Journal* 2018 (`10.15252/embj.201899398`, `PMC6187217`), which was **already formally corrected in 2020** via Corrigendum `10.15252/embj.2020105578` (`PMC7560212`) — transparently documented here as a corrected positive control, not an unaddressed anomaly.

> **Fair-Attribution Statement**: Without raw laboratory notebooks, instrument exports, oligonucleotide synthesis orders, and formal author responses, this dossier documents reproducible spreadsheet and sequence anomalies warranting verification—not determinations of intent.

![Quan Yuan (West China Hospital of Stomatology, SCU) full-career authorship stratification and multi-modal audit profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Zero-Homonym Disambiguation & Authorship Roles (`291` True Career Papers)

OpenAlex ID `A5045136980` severely conflates Quan Yuan at West China Hospital of Stomatology (WCHS), Sichuan University with unrelated scholars in Xiamen University virology, Ningbo University of Technology, Tongji/HUST plastic surgery, and Case Western Reserve chemistry. Merging ORCID public API records, OpenAlex, and PubMed enabled paper-by-paper institutional and domain verification (machine-readable ledger: [`career_ledger_291.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/career_ledger_291.csv)):

| Metric | Count | Notes |
|---|---:|---|
| Raw merged candidates | 632 | OpenAlex ORCID ∪ `A5045136980` ∪ PubMed ∪ ORCID public API |
| Homonyms purged | **341** | No WCHS/ORCID (208), SCU non-dental (94), explicit homonym institutions (39) |
| **Disambiguated career corpus (2007–2026)** | **291** | Includes 6 verified WCHS dental-implant items & 2 ORCID API records |
| Last author | 111 | Includes all 4 baseline L1 papers (2 Excel + 2 siRNA) |
| Corresponding author | 134 | OpenAlex / PubMed metadata |
| First author | 18 | Primarily early-career publications |

*Denominator reconciliation*: The independent PubMed-anchored XML harvest confirmed `251` unique PMIDs (purging `45` homonyms from `296` candidates), `140` with PMCIDs, and **`113` valid legal OA JATS XMLs** (`0` parse errors). The broader `291`-paper career ledger additionally retains non-PubMed monographs and materials-engineering articles.

### Major Purged Homonym Groups
- **No WCHS affiliation & no ORCID match (`208`)**: e.g., Case Western Reserve chemistry, China Medical University / Shengjing Hospital.
- **Sichuan University / Chengdu non-dental homonyms (`94`)**: including manually reviewed items from the Polymer Research Institute (`10.1002/app.56877`, `10.1021/acs.iecr.4c01017`), School of Architecture (`10.1016/j.ijimpeng.2024.105158`), and West China Hospital Ophthalmology (`10.3389/fphar.2022.1029584`).
- **Explicit homonym institutions (`39`)**: Xiamen University virology/vaccinology, Ningbo University of Technology, Tongji/HUST plastic surgery, Wuhan/Hunan University chemistry.

---

## 2. Official Editorial Notice Census (`291` Papers Screened)

Every disambiguated career paper was queried via Crossref REST API (`272` DOIs resolving `200 OK`) and PubMed XML (`pub_types` and `CommentsCorrections`):

| Official Notice Category | Count | Notes |
|---|---:|---|
| Retractions | **0** | Orthodontic title *"Anterior retraction"* (`10.2319/041624-302.1`) excluded |
| Expressions of Concern (EoC) | **0** | — |
| Removals | **0** | — |
| **Author Corrections / Corrigenda / Errata** | **11** | Full list in [`official_notices_11.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/official_notices_11.csv) |
| PLOS `new_version` updates | 2 | `10.1371/journal.pbio.3003739`, `10.1371/journal.pgen.1010425` |

None of the **`5` unresolved Confirmed L1 papers** (`2` Excel + `3` BLAST) carries a retraction, EoC, or correction. By contrast, the single image-duplication case blindly rediscovered in *The EMBO Journal* 2018 (`10.15252/embj.201899398`) **was already formally corrected in 2020** (`10.15252/embj.2020105578`).

---

## 3. Legal OA Source Data Excel OOXML Audit (`12` Papers / `25` Workbooks)

Screening `162` Open Access targets surfaced `14` papers with public Source Data Excel URLs. Twelve (`12/14`, **`25` `.xlsx` workbooks**, **`292` worksheets**, `0` `.xls`) were legally retrieved and parsed at raw `xl/worksheets/*.xml` level. Two (`10.1016/j.stem.2017.02.003` and `10.1016/j.gendis.2020.07.004`) were unavailable via official OA APIs (PMC HTML challenge / EuropePMC ZIP timeout at 15 s cap); no bypass was attempted.

### 3.1 Confirmed L1 Anomalies (`2/12`, Both Last + Corresponding Author)

1. **`10.1038/s41467-020-19360-1`** (*Nature Communications*, 2020, PMID `33154378`, `PMC7645772`; last + corresponding)
   - **Location**: `41467_2020_19360_MOESM3_ESM.xlsx` → `Supplementary figure2` (`xl/worksheets/sheet9.xml`), `I6:N6` (`Suppl Fig. 2a`, `0.25%AKG`, `2w`) vs `I14:N14` (`Suppl Fig. 2b`, `AKG`, `2m`); **all 12 cells hardcoded (`<f>=null`)**.
   - **Verbatim raw XML values**: `30.82 → 20.82` (`−10.00`), `31.8 → 21.8` (`−10.00`), `32.4 → 22.4` (`−10.00`), `32.81 → 22.81` (`−10.00`), `33.93 → 23.93` (`−10.00`), `39.19 → 25.19` (`−14.00`).
   - **Finding**: `5/6` exact `−10.00 g` and `1/6` exact `−14.00 g` hardcoded shifts across distinct age cohorts.
   - **Exclusions**: `18` repeated `IgG` negative-control values in `Figure7` are permissible if shared from the same ChIP batch; repeated 16-digit floats in `Figure1` reflect standard-curve back-calculation quantization.

2. **`10.1172/jci177220`** (*Journal of Clinical Investigation*, 2024, PMID `39255038`, `PMC11473147`; last + corresponding)
   - **Location**: `JCI177220.sdval.xlsx` → `FigureS13` (`xl/worksheets/sheet17.xml`), `G7:L7` (`m+3 PEP`) vs `G8:L8` (`m+3 PYR`) across WT (`n=3`) and `Prrx1-Cre;Mettl1fl/fl` (`n=3`); **all 12 cells hardcoded (`<f>=null`)**.
   - **Verbatim raw XML values (`6/6` exact IEEE-754 matches)**: `59.164900000000003`, `58.718119999999999`, `59.594819999999999`, `60.59478`, `61.161549999999998`, `63.382010000000001`.
   - **Finding**: Physically implausible 17-digit identity between distinct metabolites (`m+3 PEP` and `m+3 PYR`) across all 6 biological replicates under unlabeled pyruvate tracing.
   - **Exclusions**: `Figure4!B2:B193 == FigureS14!A1:A192` (`192/192`) are both explicitly labeled `TE-non` (same unchanged reference gene set).

### 3.2 Clean Non-Baseline OA Excel Controls (`10/10` Clean)

All 10 clean controls—including 5 last-and-corresponding-author papers (*Nature Communications* 2018, *JCI Insight* 2026 [×2], *PLOS Biology* 2026, *PLOS Genetics* 2026)—are cataloged in [`verified_anomalies_and_controls.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/verified_anomalies_and_controls.csv) with documented derivative-table exclusions (`Fig 7K/7L` ΔFS/ΔEF, companion `aKG release` plots, and chance 1-dp weight collisions).

---

## 4. Sequence BLAST & PMC JATS XML Forensics (`113` OA XMLs)

Across `113` legal OA JATS XMLs and `21` ESM files, **`416` oligo entries (`381` unique sequences in `30` oligo-bearing papers)** were aligned against local human/mouse RefSeq RNA (`hm_refseq_rna`) and `hg38`.

### 4.1 Confirmed L1 Sequence Anomalies (`3/30` Oligo Papers)

| Attribution Tier | Paper | Journal (Year) | Role | Verified Evidence |
|---|---|---|---|---|
| **Last-Author L1** | `10.1002/advs.202308786` (`PMC11234428`) | *Adv Sci* (2024) | Last | All 3 siRNAs labeled `human TNFAIP3-siRNA-1/-2/-3` (HGFs) match **mouse `Tnfaip3`** `100%` (`0` mm); co-listed `human METTL3-siRNA` matches `Homo sapiens METTL3` (`21/21`, `0` mm). |
| **Last-Author L1** | `10.1002/advs.202407346` (`PMC11653653`) | *Adv Sci* (2024) | Last | Claimed `mouse Glut1` siRNA for BM neutrophils matches **human `SLC2A1`** `21/21` (`0` mm) on both strands (best mouse RNA hit: `Sh2d4b`, `4` mm). |
| **NEW Middle-Author L1** | `10.1111/cpr.12631` (`PMC6668979`) | *Cell Prolif* (2019) | Middle (first: Hongke Luo; last: Weiqing Liu) | `Table 1` human **`ADIPOQ`** (ligand) F & R primers both target **`Homo sapiens ADIPOR2`** (receptor 2; `21/21` & `22/22`, `0` mm); mouse `Adipoq` F in the same table matches `Mus musculus Adipoq` (`18/18`, `0` mm). |

### 4.2 Zero-False-Positive Exclusions & Negative Results

- **ICLAC v14 (`0/113`)**: The sole raw hit (`PMC13133405`, *STTT* 2026) referenced *"McCoy's 5A medium"*, a culture medium rather than the misidentified mouse fibroblast line — acquitted.
- **Closed-form table math & `OR/HR/RR` (`0/113`)**: No violations detected.
- **Other BLAST candidates**: `3` alias/paralog/ChIP enhancer candidates (`OCN → Bglap2/3`, `BMP-2 → Bmp2`, `RANKL -23kB → Gm30662`) and `47/47` non-human/mouse RNA entries (genotyping, Cre/loxP, bacterial 16S, rat, mitochondrial, and non-targeting control siRNA) were verified benign.

---

## 5. Legal Open Access Image Forensics (`94` Valid OA PDFs / `6,516` Atomic Sub-Panels)

Under a strictly legal Open Access boundary (anonymous AWS S3 `pmc-oa-opendata` plus direct HTTP-200 publisher OA PDFs, with zero paywall or challenge bypassing), `133` OA targets from **`249` kept main papers** (`61` homonyms purged in the image pull) yielded **`99` downloaded OA PDFs** (`0` open errors: `42` from S3 `pmc-oa-opendata`, `35` direct Nature, `2` direct JCI, and `20` other direct HTTP-200 OA). Of these, **`94` PDFs yielded `6,516` valid atomic sub-panels** (`1,638` raw embedded images; `19` recurring publisher boilerplate panels removed). All four prior-screen baseline papers (`10.1002/advs.202308786`, `10.1002/advs.202407346`, `10.1038/s41467-020-19360-1`, and `10.1172/jci177220`) were acquired and scanned.

| Metric | Count / Verdict |
|---|---:|
| Kept main papers in image pull (`61` homonyms purged) | 249 |
| Legal OA PDFs downloaded (`0` open errors) | 99 |
| OA PDFs yielding valid atomic sub-panels | **94** |
| Valid atomic sub-panels indexed | 6,516 (`6,377` with local descriptors) |
| Intra-paper pairs / cross-paper top-K pairs verified | 20,000 / 2,000 |
| Inferno diffmap plates / extra context pages visually inspected | 24 / 3 |
| **Unresolved / net-new unauthorized image duplications** | **`0 / 94`** (`93/94` clean) |
| **Blind rediscovery of already-corrected positive control** | **`1` paper** (corrected 2020) |

### 5.1 Blind Rediscovery of an Already-Corrected Positive Control (Not an Unaddressed Anomaly)

- **`10.15252/embj.201899398`** (`PMC6187217`, *The EMBO Journal*, 2018; Quan Yuan, corresponding author): Without prior cueing, geometric matching independently rediscovered two high-confidence well-strip duplications between **Figure 6I (p.10; `Ad-GFP`/`Ad-Smad1` adenoviral rescue)** and **Figure 7F (p.12; `siCtrl`/`siSmurf1` knockdown rescue)**, with minor brightness/exposure shifts alongside distinct quantitative bar graphs:
  - **ALP blue-stained well strip**: `177/187` RANSAC inliers (ratio `0.95`), **`NCC = 0.976`**, overlap `0.98`, scale `0.94×`.
  - **ARS red mineral-stained well strip**: `104/113` RANSAC inliers (ratio `0.92`), **`NCC = 0.973`**, overlap `0.99`, scale `0.94×`.
- **Correction Status**: Cross-checking published editorial notices confirmed that this paper **was formally corrected in 2020** via *The EMBO Journal* Corrigendum `10.15252/embj.2020105578` (`PMC7560212`), which replaced Figure 7F (and separately corrected Figure 6M). It is transparently logged here as an in-corpus positive control validating detection sensitivity—not as an unresolved fabrication.

### 5.2 Visual Adjudication of All Remaining Plates (`0` False Positives)

Every remaining rendered plate (`22`) and `3` additional context/cross-paper images were visually inspected and excluded as benign or boilerplate: Wiley *Advanced Science* p.2 masthead glyphs (`DVA`/`S`/`C`, `9` plates), PLOS Crossmark badge (`1` plate), experimental timeline schematic templates (`2` images), repeated figure text labels (`5` plates), paired unshaded vs. red-annotated 3D micro-CT periodontal bone-loss renders in `10.1002/advs.202308786` (`4` plates), and paired PDF-layer scRNA-seq UMAP plots on p.2 of `10.1126/sciadv.adl6343` (`2` plates). No unresolved image duplication or undisclosed control reuse was identified in the remaining `93` valid OA papers.

---

## 6. Machine-Readable Tables

- Disambiguated career ledger (291 rows): [`career_ledger_291.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/career_ledger_291.csv)
- Official corrections & errata (11 original papers): [`official_notices_11.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/official_notices_11.csv)
- Verified anomalies, clean controls & benign exclusions: [`verified_anomalies_and_controls.csv`](../../具体案例/袁泉_四川大学华西口腔医院/tables/verified_anomalies_and_controls.csv)
