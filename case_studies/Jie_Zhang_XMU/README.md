**[简体中文](../../具体案例/张杰_厦门大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Jie Zhang (Xiamen University): Full-Career Multi-Modal Scientific Integrity Audit Dossier

> **Subject**: Jie Zhang (张杰), School of Medicine / Institute of Neuroscience / Fujian Provincial Key Laboratory of Neurodegenerative Disease and Aging Research, Xiamen University (formerly postdoctoral fellow in Karl Herrup’s laboratory at Rutgers University; joint affiliations on select recent papers with Fujian Medical University)  
> **Identifier**: ORCID `0000-0003-1040-5848` (manually purged of homonym contamination inside OpenAlex cluster `A5100436845`, with unlinked Xiamen University neuroscience papers recovered)  
> **Audit Date**: 2026-12-24 · **Access Boundary**: 100% legal Open Access (Springer Nature and PLOS raw OOXML/`.xlsx` Source Data, PMC JATS XML, AWS S3 `pmc-oa-opendata` imagery; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

With a name as common across biomedicine as “Jie Zhang,” uncurated database totals sweep in hundreds of unrelated investigators. Conversely, focusing exclusively on a handful of anomalous tables without documenting clean controls, biochemical false-positive acquittals, and an entirely clean image corpus distorts the record just as badly. A full-career, three-modality audit of **Jie Zhang** at Xiamen University’s School of Medicine—spanning raw Excel Source Data, oligonucleotide sequences and PMC JATS XML full text, and legal open-access imagery—yields a **sharply bounded, verifiable ledger**.

Strict zero-homonym disambiguation establishes **`58–69` verified career papers (2008–2026)** across modalities (`n = 58` in the primary career/Excel ledger, `n = 69` in the sequence/XML ledger, and `n = 63` in the image ledger; differences reflect registry query windows and preprint/early co-authorship filters). Across PubMed and Crossref, his official editorial record stands at **`0` retractions, `0` expressions of concern (EOCs), and `4` published errata/corrections** (plus one non-erratum `new_version` self-update).

Across the three independent forensic modalities, the findings separate cleanly:

1. **OA Source Data Excel (`7` papers / `47` workbooks): `2/7 (28.6%)` priority anomalies vs `5/7 (71.4%)` clean or benign controls**
   - ***Nature Aging* 2025 (`10.1038/s43587-025-01026-6`, last + corresponding author; no editorial notice)**: In `MOESM9`, sheet `ExData Fig. 3` (`0` formulas), **all `23/23` paired cells** between `ExData Fig.3k` (`G53:J58`) and `ExData Fig.3m` (`L53:O58`) share **exact 5–6 decimal-place mantissas shifted by exact integers** (`-1, 0, +2, +4, +6, +7, +8, +9, +10, +20, +30, +40, +60`).
   - ***Nature Metabolism* 2022 (`10.1038/s42255-022-00643-4`, last + corresponding author)**: In `MOESM25`, sheet `E3f` (`0` formulas), panel `TNF-α` reports **`4/4` bit-identical 6-decimal-place floats** for `Control+Lonidamine` (`C22:C25`) and `Aβ+Lonidamine` (`D22:D25`). **Crucially, the published 2022-10-14 Author Correction (`10.1038/s42255-022-00682-x`) revised only the Extended Data Fig. 2 legend text and did NOT address `E3f`.**
2. **Sequence BLAST & Full-Text XML (`24` XMLs + `5` core supplements + `26` Nature ESMs; `92` unique oligos): `2` confirmed wrong-target oligo errors, `1` undisclosed ICLAC v14 cell-line paper, `0` closed-form table math errors**
   - ***PLoS Biology* 2023 (`10.1371/journal.pbio.3002033`, last + corresponding `16/16`, unretracted)**: Table 2 qPCR primers labeled Mouse `Menin` (`Men1`) are a **100% exact match to Mouse `Hk1` (`106 bp` convergent amplicon), with ZERO match to Mouse/Human/Rat `Men1`**.
   - ***Molecular Psychiatry* 2025 (`10.1038/s41380-025-03217-4`, last + corresponding `16/16`, unretracted)**: Methods `AAV-MIR30-shRNA` labeled Mouse `Pvalb` (`GCTGGATGCTTTGCTGAAAGA`) is a **100% exact match to Mouse `Calb1` (`21/21`), with ZERO match to Mouse/Human/Rat `Pvalb`**.
   - **ICLAC v14 Table 1 (`1/24`, Tier 2 disclosure issue)**: *J Exp Clin Cancer Res* 2019 (`10.1186/s13046-019-1297-6`, last author `11/11`) uses undisclosed wet-lab **`SMMC-7721` (35 mentions)** and **`QGY-7701` (1 mention)**, both HeLa-contaminated lines with no false STR authentication claim.
3. **Legal OA Image Forensics (`24/24` papers, `1,285` atomic sub-panels, `57,441` pairs): `100.0%` clean (`0` confirmed image duplications or splices)**
   - Every one of the **`22` retained 300-DPI Inferno diffmap plates** was visually inspected and cleanly excluded as a false positive (including a zoomed row-by-row high-pass correlation check on `PMC12233908` S2 Fig). Outside legal OA scope: `21` paywalled papers and `17` HTTP 403/429 fetches, on which no inference is drawn.

> **Scope & Fairness Statement**: This dossier renders neither administrative findings nor moral judgments. Without original laboratory notebooks, raw instrument exports, or formal author responses, it serves strictly as a reproducible public evidence ledger—identifying specific workbooks, sequences, and cell-line disclosures that warrant technical clarification while giving equal weight to clean OA imagery, five clean Source Data controls, and rigorous biochemical/technical acquittals.

![Jie Zhang (Xiamen University) full-career authorship profile and multi-modal audit scorecard](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation & Denominators

Anchored exclusively to ORCID `0000-0003-1040-5848` and verified career continuity from Rutgers University (Karl Herrup lab) to Xiamen University’s School of Medicine / Institute of Neuroscience, three independent disambiguation passes purged hundreds of homonyms:

| Metric | Excel / Career Ledger | Seq / XML Ledger | Image Audit Ledger | Notes |
|---|---:|---:|---:|---|
| Raw candidate records | 139 | 876 (incl. 800 EPMC) | — | Different registry windows; identical ORCID anchor |
| Homonyms / collisions / non-articles purged | 80 (66 initial collisions + 13 homonyms + 1 empty) | 756 | 39 (30 initial + 9 late-purged) | Incl. 6 contaminations purged from `A5100436845` |
| **Verified primary corpus** | **58** (2008–2026) | **69** (2008–2026) | **63** (2008–2026) | Delta reflects early co-authorships, preprints & OA filters |
| Authorship roles (`n = 58`) | Last+Corr `24` (41.4%) · Co-Corr non-last `15` (25.9%) · Middle `14` (24.1%) · First `3` (5.2%) · Last only `2` (3.4%) | — | — | `39` corresponding total; `26` last total |
| **Retractions / EOCs** | **0 / 0** | **0 / 0** | **0 / 0** | Verified via Crossref (`58/58`, 0 errors) & PubMed |
| **Published errata / corrections** | **4** | — | — | Plus 1 non-erratum `new_version` self-update |

### OpenAlex Cluster Cleanup & Recovery
- **Purged from `A5100436845`**: 1996 Washington University in St. Louis, 2016 Shanghai Univ TCM, 2018 Army Medical Univ, 2020 First Affiliated Hospital of Nanchang Univ, 2020 Kunming Univ Sci Tech, 2026 Shandong Univ, plus Hebei Medical Univ paper `10.1016/j.neuropharm.2025.110565` (distinct ORCID `0000-0003-4335-3546`).
- **Recovered unlinked XMU neuroscience papers**: *Neuron* 2018 (`10.1016/j.neuron.2018.08.031`), *Brain Behav Immun* 2024 (`10.1016/j.bbi.2024.01.009`), and *Developmental Cell* 2025 (`10.1016/j.devcel.2025.09.012`).

Full 58-paper ledger: [`career_ledger_58.csv`](../../具体案例/张杰_厦门大学/tables/career_ledger_58.csv).

---

## 2. Official Editorial Notice Census (0 Retractions · 0 EOCs · 4 Corrections)

Checking `58/58` primary records via Crossref `updated-by` and PubMed confirms **zero retractions and zero EOCs**, alongside **4** published corrections/errata (machine-readable table: [`official_notices_4.csv`](../../具体案例/张杰_厦门大学/tables/official_notices_4.csv)):

| Paper Year | Journal | Target DOI | Notice Type | Notice DOI | Notice Date | Scope Verification |
|---:|---|---|---|---|---|---|
| 2014 | *PNAS* | `10.1073/pnas.1402627111` | Correction | `10.1073/pnas.1510490112` | 2015-06-04 | Published PNAS correction |
| 2019 | *Biological Psychiatry* | `10.1016/j.biopsych.2019.11.013` | Erratum | `10.1016/j.biopsych.2024.03.010` | 2024-05-15 | Published *Biological Psychiatry* erratum |
| 2022 | *Nature Metabolism* | `10.1038/s42255-022-00643-4` | Author Correction | `10.1038/s42255-022-00682-x` | 2022-10-14 | **Extended Data Fig. 2 legend text ONLY; does NOT address `E3f`** |
| 2026 | *Autophagy* | `10.1080/15548627.2026.2615978` | Correction | `10.1080/15548627.2026.2622231` | 2026-01-24 | Published *Autophagy* correction |

---

## 3. OA Source Data Excel Audit (`2/7` Priority Anomalies · `5/7` Clean Controls)

We legally harvested and audited **`47` raw `.xlsx` workbooks across `7` papers** (all magic-byte validated, `0` download failures). Two papers—**both last and corresponding author**—contain priority numerical anomalies, while **`5/7 (71.4%)` are clean or benign controls**.

### 1. *Nature Aging* 2025 — `10.1038/s43587-025-01026-6` (Priority Anomaly)
- **Title**: *CDK3 induces neuronal death and brain atrophy in Alzheimer’s disease* (last + corresponding `24/24`; official notice: none)
- **Artifact**: `43587_2025_1026_MOESM9_ESM.xlsx` (`4` workbook formulas), sheet **`ExData Fig. 3`** (**`0` formulas** in sheet)
- **Finding (Mantissa-locked exact integer shifts)**: **All `23/23` paired cells** between `ExData Fig.3k` (`G53:J58`) and `ExData Fig.3m` (`L53:O58`) carry **no formulas** yet preserve identical 5–6 decimal-place mantissas while shifting by exact integers (`-1, 0, +2, +4, +6, +7, +8, +9, +10, +20, +30, +40, +60`).

| Group | Paired Cells | `ExData Fig.3k` | `ExData Fig.3m` | Exact Shift (`m − k`) |
|---|---|---:|---:|---:|
| `hCDK3-cOE GFP` | `G55` vs `L55` | `3.26761` | `11.26761` | `+8.000000` |
| `hCDK3-cOE GFP` | `G56` vs `L56` | `10.7561` | `9.756098` | `-1.000002` |
| `hCDK3-cOE GFP` | `G57` vs `L57` | `6.82051` | `12.82051` | `+6.000000` |
| `hCDK3-cOE Cre` | `H57` vs `M57` | `34.92754` | `44.92754` | `+10.000000` |
| `hCDK3-cOE Cre` | `H58` vs `M58` | `23.49206` | `63.49206` | `+40.000000` |
| `APP/PS1;hCDK3-cOE GFP` | `I54` vs `N54` | `5.28571` | `14.28571` | `+9.000000` |
| `APP/PS1;hCDK3-cOE GFP` | `I56` vs `N56` | `11.58025` | `13.58025` | `+2.000000` |
| `APP/PS1;hCDK3-cOE GFP` | `I57` vs `N57` | `6.66667` | `16.66667` | `+10.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J53` vs `O53` | `38.92857` | `58.92857` | `+20.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J54` vs `O54` | `39.45946` | `59.45946` | `+20.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J55` vs `O55` | `51.05264` | `71.05264` | `+20.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J56` vs `O56` | `40` | `70` | `+30.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J57` vs `O57` | `37.14286` | `97.14286` | `+60.000000` |
| `APP/PS1;hCDK3-cOE Cre` | `J58` vs `O58` | `52.30769` | `92.30769` | `+40.000000` |

- **Secondary note**: `ExData Fig. 8` row 4 (`BMX-330`) contains an exact arithmetic progression (`L4:N4 = 24.82857, 25.62857, 26.42857`, step `+0.8`) and an exact symmetric midpoint (`Y4:AA4 = 4.991492, 4.424277, 5.558707`, error `0.0`).
- **Biochemical false-positive acquittals**: `m/z` midpoint alerts in `MOESM5`/`MOESM6` were verified as **canonical methionine oxidation mass physics (`+15.9949 / 3 = +5.331638 Da`)**; `Fig. 1` column overlaps reflect shared human-cohort CDK3 axes.

### 2. *Nature Metabolism* 2022 — `10.1038/s42255-022-00643-4` (Priority Anomaly)
- **Title**: *Microglial hexokinase 2 deficiency increases ATP generation through lipid metabolism leading to β-amyloid clearance* (last + corresponding `23/23`)
- **Artifact**: `42255_2022_643_MOESM25_ESM.xlsx` (**`0` workbook formulas**), sheet **`E3f`** (**`0` formulas** in sheet)
- **Finding (Exact replicate clone)**: In panel `TNF-α`, **`Control+Lonidamine` (`C22:C25`) and `Aβ+Lonidamine` (`D22:D25`) share `4/4` bit-identical 6-decimal-place floats** (`max |diff| = 0.00`):
  - `C22 = D22 = 0.89371`
  - `C23 = D23 = 0.927736`
  - `C24 = D24 = 1.463084`
  - `C25 = D25 = 1.570577`
  - Both groups yield identical `mean = 1.213777, sd = 0.352951` (versus `Aβ` `mean = 2.908018, sd = 0.569384`).
- **Notice scope**: The 2022-10-14 Author Correction (`10.1038/s42255-022-00682-x`) **addressed only Extended Data Fig. 2 legend text and did NOT address `E3f`**.
- **Benign alerts excluded**: Lattice spacing (`~8.0602537`) in `MOESM8` sheet `1m` reflects integer-count area normalization; repeated low-abundance values in `MOESM3`/`MOESM4`/`MOESM27` reflect standard omics floor imputation.

### 3. Clean & Benign Source Data Controls (`5 / 7`, 71.4%)

| Year | Journal | DOI | Role | Workbooks | Verdict |
|---:|---|---|---|---:|---|
| 2025 | *Molecular Psychiatry* | `10.1038/s41380-025-03217-4` | Last + Corr | 3 | Benign proteomics matrices (formula-driven) |
| 2026 | *Nature Neuroscience* | `10.1038/s41593-026-02317-w` | Co-Corr non-last | 14 | Benign IEEE-754 2-dp FPKM rounding & `FC` copy |
| 2023 | *PLOS Biology* | `10.1371/journal.pbio.3002033` | Last + Corr | 3 | Clean (3 floor-imputed entries only) |
| 2025 | *PLOS Biology* | `10.1371/journal.pbio.3003259` | Last + Corr | 1 | **Clean (zero high, zero review alerts)** |
| 2026 | *Molecular Neurodegeneration* | `10.1186/s13024-026-01006-3` | Last + Corr | 1 | Benign IP-MS matrix (zero high alerts) |

---

## 4. Sequence BLAST & Full-Text XML Audit

Across **`24` PMC JATS XMLs**, **`5` core supplements**, and **`26` Nature-family ESM workbooks**, we extracted **`123` oligonucleotide occurrences (`92` unique sequences)** from `10` papers and verified them against NCBI RefSeq (`61,094` human/mouse transcripts), live Ensembl REST cDNA alignments, and targeted NCBI QBLAST (`core_nt`).

### 1. Confirmed Wrong-Target Oligo Errors (`2` papers; both `16/16` last + corresponding, both unretracted)

| ID | Year | Journal / DOI / PMCID | Claimed Target & Location | Published Sequence(s) (5'→3') | Actual Target & Verification Proof |
|---|---:|---|---|---|---|
| `JZ-SEQ-01` | 2023 | *PLoS Biology*<br>`10.1371/journal.pbio.3002033`<br>`PMC10019680` | Mouse `Menin` (`Men1`) qPCR pair (Table 2) | F: `TGCCATGCGGCTCTCTGATG`<br>R: `CTTGACGGAGGCCGTTGGGTT` | **100% exact Mouse `Hk1` (`ENSMUSG00000037012`)**, forming a **`106 bp` convergent amplicon** across all 6 tested transcripts. **ZERO match** to Mouse/Human/Rat `Men1`. |
| `JZ-SEQ-02` | 2025 | *Molecular Psychiatry*<br>`10.1038/s41380-025-03217-4`<br>`PMC12602357` | Mouse `Pvalb` `AAV-MIR30-shRNA` (Methods) | `GCTGGATGCTTTGCTGAAAGA` (21 nt) | **100% exact Mouse `Calb1` (`ENSMUSG00000028222`)** across all 6 tested transcripts (`21/21` QBLAST). **ZERO match** to Mouse/Human/Rat `Pvalb`. |

**Technical acquittals**: `CDK5` shRNA in `PMC6147799` matches mouse `Cdk5` across its 19-nt stem (terminal `TT` is a `pLKO.1` overhang), and `CLIC4` shRNA a/b match human `CLIC4` exactly; `SSR` in `PMC10019680` is a minor spelling variant of mouse `Srr`; `Htr5b F` and `Htr6 F` in `PMC11267773` carry single 1-bp mismatches paired with exact reverse primers; `2,998` 16-nt strings in `MOESM3` are 10x Genomics cell barcodes.

### 2. ICLAC v14 Table-1 Misidentified Cell Lines (`1/24` papers, Tier 2 disclosure issue)

Scanning all 24 XML bodies (excluding references, affiliations, acknowledgements, and funding) against **353 official Table-1 entries (`476` regex patterns)** identified one paper using undisclosed misidentified lines:
- ***J Exp Clin Cancer Res* 2019 (`10.1186/s13046-019-1297-6` / `PMC6610961`, last author `11/11`)**: uses **`SMMC-7721` (`ICLAC-00554`, 35 mentions)** and **`QGY-7701` (`ICLAC-00555`, 1 mention)**—both HeLa-contaminated hepatocellular lines with no authentic stock known. No false STR authentication claim appears.

### 3. Closed-Form Table Math
Zero clinical regression `OR/HR/RR` 95% confidence-interval rows appeared in the 24 parsed basic/translational neuroscience XML `<table-wrap>` elements (`0` violations).

---

## 5. Legal OA Image Forensics (`24/24` Clean)

Using strictly legal open-access assets (AWS S3 `pmc-oa-opendata` native figures and direct HTTP-200 OA PDFs), we harvested and scanned **`24` papers and `1,285` atomic sub-panels** (`0` zero-panel papers), running exact pixel SHA-256 deduplication, **`55,441` exhaustive intra-paper pairs**, and **`2,000` cross-paper BoVW/FLANN pairs** (**`57,441` total**).

- **Confirmed image duplications (intra / cross-paper)**: **`0 / 0`**
- **Confirmed image splices**: **`0`**
- **Unresolved suspected pairs**: **`0`**
- **Visual inspection**: All **`22` retained 300-DPI Inferno diffmap plates** were manually inspected and excluded as false positives (axis text labels, workflow timelines, brain atlas schematics, pie-chart templates, distinct immunofluorescence channels, multi-analyte spatial MSI maps, or distinct blots).
- **Deep-dive blot acquittal**: In `PMC12233908` (*PLoS Biology* 2025, S2 Fig), a typography-driven 161-inlier candidate comparing Panel G (3-month cortex) and Panel I (6-month cortex) was ruled unambiguously distinct via row-by-row high-pass correlation (`Gnb5`: `hp_NCC = -0.3065`; `APP`: `hp_NCC = -0.5638`).

> **Access Limitation**: Of the `63` papers in the image ledger, **`21` are paywalled and `17` returned HTTP 403/429 or lacked legal OA assets** (including main-text figures for *Nature Metabolism* 2022, *Nature Aging* 2025, and *Nature Neuroscience* 2026). No inference is drawn for inaccessible papers.

---

## 6. Machine-Readable Tables

- [`career_ledger_58.csv`](../../具体案例/张杰_厦门大学/tables/career_ledger_58.csv) — Verified 58-paper primary career ledger
- [`official_notices_4.csv`](../../具体案例/张杰_厦门大学/tables/official_notices_4.csv) — All 4 published corrections/errata and scope verification
- [`verified_anomalies_and_controls.csv`](../../具体案例/张杰_厦门大学/tables/verified_anomalies_and_controls.csv) — All 4 priority anomalies, 1 Tier 2 cell-line disclosure issue, 5 clean Source Data controls, and 3 representative acquittals / clean image corpus records
