**[简体中文](../../具体案例/林圣彩_厦门大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Sheng-Cai Lin (Xiamen University): Full-Career Scientific Integrity Audit Dossier

> **Subject**: Sheng-Cai Lin (林圣彩), School of Life Sciences / State Key Laboratory of Cellular Stress Biology, Xiamen University (formerly Hong Kong University of Science and Technology)  
> **Identifier**: ORCID `0000-0003-1993-8376` (OpenAlex `A5030886588`)  
> **Audit Date**: 2026-12-24 · **Status**: Career/Source Data Excel audit, Sequence BLAST/PMC JATS XML audit, and legal OA image forensics **all complete**  
> **Access Boundary**: 100% legal Open Access (Springer Nature raw OOXML/`.xlsx` Source Data and PMC JATS XML; **0 stored PDFs, 0 owner PII**)

---

## Executive Summary

Turning a handful of anomalous spreadsheets into a verdict on a three-decade career in glucose sensing and AMPK biology risks overclaiming; burying reproducible numerical duplications beneath clean controls risks underreporting. A full-career audit of **Sheng-Cai Lin** at Xiamen University’s School of Life Sciences produces a **sharply segregated evidence ledger**.

Strict zero-homonym disambiguation purged **`156` homonyms** from `329` raw candidates—including Xiamen University Chemistry’s Ag180 nanocage paper (*PNAS* 2017, `10.1073/pnas.1711972114`) and *Shenglin Cai*—and separated `3` standalone notice records, establishing a verified corpus of **`170` peer-reviewed papers (1990–2026)**. Across PubMed and Crossref, his official editorial record stands at **`0` retractions, `0` expressions of concern (EOCs), and `6` corrected papers (`7` notice records)**.

Across all three completed forensic modalities, the findings diverge starkly:

1. **Legal OA Source Data Excel OOXML Audit (`14` papers / `156` workbooks)**:
   - **`5/14` papers (`35.7%`) confirmed with priority Source Data anomalies**: All `5` prior corresponding-author seed papers (`0` formulas in every flagged workbook) were re-verified verbatim from raw `xl/worksheets/*.xml`—spanning *Nature* 2017 (`16/16` intra-row exact match), *Sci China Life Sci* 2022 (`50/50` exact match between distinct cytokines `IL-10` and `IL-17A`), *Nature* 2025 `s41586-024-08329-5` (`MOESM9` cross-sheet tail duplication), *Nature* 2025 `s41586-024-08348-2` (`11/12` 9-digit floating-point replicates identical between `dmso` and `LCA`), and *Cell Research* 2025 `s41422-025-01195-4` (**zero-variance constant `(liver − tumor)` offsets across `96/96` mice** in three independent orthotopic experiments).
   - **`9/14` papers (`64.3%`) are clean controls** (`89` workbooks; **`0/9` new priority anomalies**).
2. **Primer / siRNA / sgRNA BLAST & PMC JATS XML Audit (`58` biomedical OA XMLs; `18` oligo papers / `157` unique sequences)**:
   - **Oligo BLAST**: **`18/18` (`100.0%`) clean** (`0` wrong-gene targets, `0` cross-species mismatches, `0` verbatim `F == R` duplicates, `0` negative-control hijacks; **`1` minor copy-edit typo** noted in a 2018 *Nature Communications* mouse `Cd36` reverse primer with an internal 3-nt `GCA` deletion).
   - **Closed-form `OR/HR/RR` table math**: **`58/58` (`100.0%`) clean**.
   - **Official `ICLAC v14` Table-1 cell lines**: **`2` middle-author collaborations** (`PMC5095040`, `SPC-A1`; `PMC9054788`, `SMMC-7721` + `Bel-7402`; last authors `Xiaotong Li` and `Hai-long Piao`), both without false STR/ICLAC declarations. All remaining `56/58` (`96.6%`) biomedical XMLs are clean.
3. **Legal OA Image Forensics (`30` OA papers / `1,722` atomic sub-panels / `8,001` verified pairs)**:
   - **`0/30` papers (`0.0%`) confirmed with new image duplications or splices**: All **`28/28`** compact 300-DPI Inferno diffmap plates were visually acquitted (journal reporting-summary banners, graphical-abstract grayscale copies, mechanistic schematics, repeated chart legends, text-only labels, and visually distinct Western blots/immunofluorescence panels). Separately, the 2025 *Nature* Author Correction (`10.1038/s41586-025-08693-w`) had already addressed the H&E frame duplication in `10.1038/s41586-024-08329-5`.

> **Scope & Fairness Statement**: This dossier renders neither administrative findings nor moral judgments. Without laboratory notebooks, raw instrument exports, or formal author responses, it serves strictly as a reproducible public evidence ledger. Every priority concern identified to date for this investigator resides in the **Source Data Excel modality**—not in legal OA images, oligonucleotide sequences, statistical tables, or retractions.

![Sheng-Cai Lin (Xiamen University) career authorship profile and verified audit summary](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Strict Career Disambiguation & Denominators

Because “Sheng-Cai Lin” and “Lin SC” collide with Xiamen University chemistry records and unrelated investigators, every retained paper was anchored strictly to ORCID `0000-0003-1993-8376` (`165`) or confirmed seed DOI (`5`). Full ledger: [`career_ledger_170.csv`](../../具体案例/林圣彩_厦门大学/tables/career_ledger_170.csv).

| Metric | Count | Notes |
|---|---:|---|
| Raw merged candidates (OpenAlex + PubMed + 5 seeds) | 329 | Cross-registry full-career sweep |
| Homonyms purged — Stage 1 (non-ORCID / non-XMU or HKUST) | 142 | Incl. `A5026375983` (*Shenglin Cai*) |
| Homonyms purged — Stage 2 (XMU Chemistry / Mass-Spec `Lin SC`) | 14 | Incl. *PNAS* 2017 Ag180 nanocage (`10.1073/pnas.1711972114`), *Anal Chem*, *Angew Chem* |
| Total homonyms purged | **156** | Plus `3` standalone notice records separated |
| **Verified career corpus (`n`, 1990–2026)** | **170** | `165` exact ORCID + `5` verified seed DOIs |
| Authorship roles (`n = 170`) | — | Last+Corr **`69`** · Co-Corr non-last **`13`** · Last only **`13`** · First only **`5`** · Middle **`70`** |

> **Cross-modality denominator note**: The sequence/XML arm initially downloaded `59` legal OA PMC JATS XMLs. Post-audit metadata verification flagged `1` of them (`PMC5699068` / `10.1073/pnas.1711972114`, Ag180 nanocage, last author `Zheng LS`; zero oligos, zero ICLAC hits) as an XMU Chemistry homonym collision. All biomedical XML rates reported here use the clean **`n = 58`** denominator.

---

## 2. Official Editorial Notice Census (0 Retractions · 0 EOCs · 6 Corrected Papers)

A 100% PubMed + Crossref census confirms **zero retractions and zero EOCs**, with **`6` career papers** (`7` notice records; full CSV: [`official_notices_6.csv`](../../具体案例/林圣彩_厦门大学/tables/official_notices_6.csv)) carrying corrections or errata. The *PNAS* 2017 Ag180 nanocage correction (`10.1073/pnas.1719225114`) is excluded as an XMU Chemistry homonym.

| Year | Journal | Target DOI | Role | Notice Type & DOI | Scope Summary |
|---:|---|---|---|---|---|
| 2025 | *Nature* | `10.1038/s41586-024-08329-5` | Last+Corr | Author Correction `10.1038/s41586-025-08693-w` (`PMID 39875609`) | Fixed a **duplicated H&E staining frame** between Extended Data Fig. 3c (“LCA minus, CTX-injured muscle”) and Extended Data Fig. 7j (“iso-LCA plus, CTX-injured muscle”). **Does not address the separate `MOESM9` grip-strength Source Data duplication documented below.** |
| 2023 | *Life Metabolism* | `10.1093/lifemeta/load005` | Last+Corr | Correction `10.1093/lifemeta/loaf003` (2025) | Correction to AXIN lysosomal translocation and AMPK inhibition of mTORC1. |
| 2019 | *Cell Metabolism* | `10.1016/j.cmet.2019.05.018` | Last+Corr | Erratum `10.1016/j.cmet.2025.01.003` (2025) | Erratum to TRPV channels and glucose sensing by aldolase and AMPK. |
| 2012 | *Science* | `10.1126/science.1217032` | Last+Corr | Erratum (*Science* 337(6096):799) | Published erratum record. |
| 2009 | *Nature Cell Biology* | `10.1038/ncb1927` | Last+Corr | Erratum `10.1038/ncb1009-1272c` (*Nat Cell Biol* 11:1272) | Minor legend typo in Fig. 2b (`Tip60` replaced with `Pirh2`); ledger records both PubMed and Crossref entries. |
| 2008 | *J Clin Invest* | `10.1172/jci33680` | Middle | Erratum (*J Clin Invest* 118(6):2366) | Published erratum record. |

---

## 3. Legal OA Source Data Excel OOXML Audit (14 Papers / 156 Workbooks)

Every workbook was parsed directly from raw `xl/worksheets/*.xml` (machine-readable ledger: [`verified_anomalies_and_controls.csv`](../../具体案例/林圣彩_厦门大学/tables/verified_anomalies_and_controls.csv)). Result: **`5/14` (`35.7%`) confirmed priority anomalies (`5/5` seeds re-verified verbatim) · `9/14` (`64.3%`) clean controls (`0/9` new priority anomalies)**.

### 3.1 Five Verbatim-Verified Source Data Findings (All Flagged Workbooks: `0` Formulas)

| Year / Journal | DOI | Role | Flagged Workbook & Sheet | Verbatim Raw XML Evidence |
|---|---|---|---|---|
| 2017 *Nature* | `10.1038/nature23275` | Last+Corr | `MOESM12_ESM.xlsx` (`Sheet1`, `wb_<f>=0`) | Row 9 (`d \| siGFP Unstarved`): `C9:R9` matches `T9:AI9` **`16/16` consecutive values verbatim** (`0.41, 0.39, 0.22, 0.36, 0.38, 0.49, 0.36, 0.45, 0.4, 0.63, 0.56000000000000005, 0.41, 0.45, 0.49, 0.43, 0.45`), inflating `n=41` unique cells to published `n=57`. |
| 2022 *Sci China Life Sci* | `10.1007/s11427-021-2099-7` | Corr | `MOESM5_ESM.xlsx` (`wb_<f>=0`) | Distinct cytokine sheets `Figure.4F IL-10` and `Figure.4F IL-17A` share **`50/50` exact numeric matches** (e.g., `B11='1.52'`, `B12='3.47'`); `Figure.4F IL-6` and `Figure.4D IL-6` share **`15` exact decimal overlaps** (e.g., `1098.3699999999999`, `120.29`, `292.87`, `631.28`). |
| 2025 *Nature* | `10.1038/s41586-024-08329-5` | Last+Corr | `MOESM9_ESM.xlsx` (`3d male four limbs`, `wb_<f>=0`) | In tail rows `R42:R76`, male `Col A` (`n=25`) contains **`15` values matching female `Col A`** and **`10` matching female `Col B` (LCA)**; male `Col B` (`n=35`) contains **`31` matching female `Col B`** (incl. consecutive run `B47:B58`: `194.8, 258.1, 232.4, 210.2, 184.7, 382.8, 236.1, 334.2, 179.3, 217.3, 170, 228.6`). **Note**: Author Correction `10.1038/s41586-025-08693-w` fixed a separate H&E duplication without addressing `MOESM9`. |
| 2025 *Nature* | `10.1038/s41586-024-08348-2` | Last+Corr | `MOESM20_ESM.xlsx` (`ED 8a`, `wb_<f>=0`) | **`11/12` 9-digit floating-point replicates** are bit-exact identical between `dmso` (`B:E`) and `LCA` (`F:I`): `R5` conc=100 (**4/4**), `R8` conc=1000 (**4/4**), `R9` conc=2000 (**3/4**). |
| 2025 *Cell Research* | `10.1038/s41422-025-01195-4` | Last+Corr | `MOESM20_ESM.zip` (`Fig. 4`, `Fig. S10`, `Fig. S11`; `wb_<f>=0`) | **Zero-variance constant `(liver − tumor)` residual offsets across `96/96` mice** in three independent orthotopic experiments: (1) JHH-7 (`S11a` vs `S11b`): `Col B` (`n=16`) all `1.18 g`, `Col C` (`n=21`) all `0.83 g`; (2) Huh7 (`S11g` vs `S11h`): `Col B` (`n=17`) all `1.11 g`, `Col C` (`n=17`) all `0.94 g`; (3) anti-CD8 (`4m` vs `S10a`): `Col B` (`n=8`) all `1.1 g`, `Col C` (`n=9`) all `0.908 g`, `Col D` (`n=8`) all `0.93 g`. |

### 3.2 Clean Controls & Benign Exclusions (9 Non-Seed Papers / 89 Workbooks)

| Year / Journal | DOI | Role | Workbooks | Formulas | Verdict & Benign Rationale |
|---|---|---|---:|---:|---|
| 2025 *Nat Metab* | `10.1038/s42255-025-01386-8` | Last+Corr | 19 | 60 | **Clean** — 0 hits. |
| 2024 *Cell Res* | `10.1038/s41422-024-00985-6` | Last+Corr | 2 | 0 | **Clean** — MS phospho-isomers sharing identical precursor m/z. |
| 2024 *Cell Res* | `10.1038/s41422-024-01021-3` | Corr | 2 | 0 | **Clean** — 0 hits. |
| 2023 *Cell Res* | `10.1038/s41422-023-00874-4` | Last+Corr | 1 | 0 | **Clean** — `NOMO1/2/3` paralogs sharing identical MS peptides. |
| 2022 *Nature* | `10.1038/s41586-022-04431-8` | Last+Corr | 16 | 0 | **Clean** — GraphPad Prism Tukey post-hoc `Mean Diff.` mirrors and t-stat rounding ties. |
| 2022 *Nat Metab* | `10.1038/s42255-022-00640-7` | Last+Corr | 18 | 9 | **Clean (benign note)** — `Fig.2d` `R3` and `R43` share values under the same `'5nM aldolazin'` label (split-axis sub-panel assembly), not escalated. |
| 2021 *Nat Cell Biol* | `10.1038/s41556-021-00642-9` | Last+Corr | 16 | 1747 | **Clean** — SPSS ANCOVA `df=1` (`SS == MS`). |
| 2020 *Nat Commun* | `10.1038/s41467-020-19694-w` | Last+Corr | 6 | 0 | **Clean** — `Supp Fig.10d` (lymph node metastasis) is a benign re-stratification of the same cohort as `Supp Fig.10c` (clinical stage). |
| 2015 *Nat Methods* | `10.1038/nmeth.3593` | Middle | 9 | 0 | **Clean** — DIA-Umpire/Group-DIA probability ceilings (`0.999999`) and imputed baselines. |

---

## 4. Sequence BLAST & PMC JATS XML Forensics (58 Biomedical XMLs / 157 Unique Sequences)

### 4.1 Oligonucleotide BLAST (`18` Oligo Papers / `186` Entries / `157` Unique Sequences)
Every oligo was searched with `blastn-short` against five local reference databases (`hg38`/`mm39`/`rat` RefSeq RNA+chrM and `hg38`/`mm39` genomes+chrM):
- **Verdict**: **`18/18` (`100.0%`) clean** (`0` wrong-gene targets, `0` cross-species mismatches, `0` verbatim `F == R` duplicates, `0` NC hijacks). `133/186` matched exactly, `21/186` had 1–2 nt differences or overhangs, and all `32/186` locally unresolved entries were verified verbatim in XML as benign non-mammalian or engineered oligos (*C. elegans* `nduo-1`/`sir-2.1`/`vha-19`, *Drosophila* `16S rRNA`/`ktub`/`Tank`/`Daxin`/`Rp49`, `FRT`/`LacZ`/`FLPo`/`MMTV-PyVT` genotyping, restriction-site cloning primers, and `pLL3.7-Renilla` control shRNA). `19` duplicate entries in `PMC6720459` were parser double-extractions of identical lines.
- **Single minor typo (`Tier 3 / Info`)**: `PMC5953937` (*Nature Communications* 2018, `10.1038/s41467-018-04363-w`, last+corr) mouse `Cd36` forward primer `TCTTGGCTACAGCAAGGCCAGATA` matches `NM_001159555.2` exactly (`24/24 nt`), while the printed reverse primer `AGCTATGCATGGAACATGACG` omits `3 nt` (`GCA`) internally in reverse-complement orientation (~173 bp amplicon, zero off-target matches).

### 4.2 Official `ICLAC v14` Table-1 Cell-Line Scan (`2` Middle-Author Papers, Tier 2)
Scanning `560` official `ICLAC v14` Table-1 entries and acquitting `7` false positives (`C16:0` internal standard/ceramides, `DAPT` inhibitor, `McCoy's 5a` medium, `YAP` gene, and `HEK 293/293T`) yielded **`2` middle-author collaborations** with undisclosed HeLa-contaminated lines (neither makes a false STR/ICLAC claim):

| Year / Journal | DOI (PMCID) | Role & Last Author | Undisclosed Cell Line(s) (Table 1; Contaminant: HeLa) | False STR Claim |
|---|---|---|---|---|
| 2016 *Oncotarget* | `10.18632/oncotarget.9191` (`PMC5095040`) | Middle (`Xiaotong Li`) | `SPC-A1` (RPMI-1640 + 10% FBS, 1 mention) | None |
| 2022 *Cell Death Dis* | `10.1038/s41419-022-04801-0` (`PMC9054788`) | Middle (`Hai-long Piao`) | `SMMC-7721` (3 mentions) + `Bel-7402` (13 mentions) | None |

### 4.3 Closed-Form `OR/HR/RR` Table Math
- **`58/58` (`100.0%`) biomedical OA XMLs clean** (`0` flags).

---

## 5. Legal OA Image Forensics (30 OA Papers / 1,722 Sub-Panels)

Staying strictly within legal Open Access boundaries (public AWS S3 `pmc-oa-opendata` native high-resolution figure sets and direct HTTP-200 OA publisher PDFs; **zero paywall bypass, zero locally stored restricted PDFs**), the image-forensics arm disambiguated **`131`** career papers (1990–2026: `66` last/senior, `7` first, `58` middle/co-author; `167` homonyms purged, including 14 Xiamen University Chemistry *Shui-Chao Lin* papers and 2 *Shu-Yong Lin*-only papers). **`30` papers** yielded legally retrievable imagery and were screened in full; **`101` papers (`77.1%`)** were paywalled or lacked legally downloadable OA imagery (including 21 older or embargoed PMCIDs returning HTTP 403) and are transparently disclosed outside the legal OA audit scope.

| Audit Metric | Count | Notes |
|---|---:|---|
| Legal OA papers harvested & scanned | **30** | `10` native AWS S3 figure sets (incl. *Nature* 2017/2025, *Cell Metab* 2019, *Nat Metab* 2025, *Life Metab* 2026) + `20` direct HTTP-200 OA PDFs |
| Paywalled / non-OA papers (outside scope) | **101** | `77.1%` of the `131`-paper image-arm corpus (incl. 21 PMCIDs returning HTTP 403) |
| Raw images extracted → atomic sub-panels | 522 → **1,722** | Recursive white/black gutter splitting; `1,689` RootSIFT-indexed |
| Geometric pairs verified | **8,001** | `1` exact SHA-256 + `2,000` cross-paper top-K + `6,000` intra-paper (`orig`, `hflip`, `rot90/180/270`) |
| Raw geometric hits (`cross` / `intra`) | 323 | `2` cross-paper + `321` intra-paper; filtered with self-overlap suppression and high-pass residual NCC |
| Compact 300-DPI Inferno plates visually inspected | **28 / 28** | `1.57 MB` total (all cross-paper hits, non-`orig` orientations, and top intra-paper hits) |
| **Confirmed new image duplications or splices** | **0 / 30 (0.0%)** | `0` cross-paper duplications, `0` splices, `0` unresolved candidates |

### 5.1 Headline Verdict & 28/28 Plate-by-Plate Acquittals

**Verdict: `0/30 (0.0%)` confirmed image duplications or splices in the legal OA corpus.** Direct visual inspection of all `28/28` compact 300-DPI Inferno `|A-warp(B)| × 3` diffmap plates cleanly acquitted every candidate as a benign non-biological artifact or distinct experiment sharing a layout template:

- **Journal reporting-summary banners (`3` plates)**: Repeated *Nature* 2022 (`PMC8891018`) red sidebar banner (“nature portfolio | reporting summary”) across pages (`C18`, `C20`, `C26`).
- **Graphical-abstract copy & mechanistic schematic (`2` plates)**: Online color vs print grayscale publisher copies of the same graphical abstract in *Mol Cell Oncol* 2021 (`PMC7849727`, `C17`), and the TRPV/Aldolase/V-ATPase/AMPK model diagram in *Cell Metab* 2019 (`PMC6720459`, `C23`).
- **Repeated chart legend (`1` plate)**: Identical group legend repeated across panels l and m in *Life Metab* 2026 (`PMC13591641`, `C19`).
- **Text-only labels, panel letters, or row label columns (`13` plates)**: Both cross-paper hits—`C01` (`PMC3498349` vs `PMC4559813`, horizontally flipped panel letter “A” only) and `C02` (`PMC4559813` vs `PMC8115481`, white background and text fragments only)—plus intra-paper repeated label columns or protein labels (`C03`, `C04`, `C11`, `C12`, `C15`, `C21`, `C22`, `C24`, `C25`, `C27`, `C28`).
- **Distinct Western blots / IF panels sharing grid templates (`9` plates)**: Panels from *Cell Res* 2012/2015 and *Nature* 2017 sharing box borders, lane headers, or scale bars whose Inferno diffmaps confirm independent band patterns or cell morphologies (`C05`–`C10`, `C13`, `C14`, `C16`).

> **Separate notice log**: The `131`-paper image-arm corpus contains **`0` retractions** and **`6` already-corrected papers** (matching Section 2 above). In particular, the 2025 *Nature* Author Correction (`10.1038/s41586-025-08693-w`) had already addressed the H&E frame duplication in `10.1038/s41586-024-08329-5` and is logged separately rather than counted as a new image finding.

---

## 6. Machine-Readable Tables

- [`career_ledger_170.csv`](../../具体案例/林圣彩_厦门大学/tables/career_ledger_170.csv): Disambiguated `170`-paper career ledger (1990–2026).
- [`official_notices_6.csv`](../../具体案例/林圣彩_厦门大学/tables/official_notices_6.csv): `6` corrected papers (`7` official notice records).
- [`verified_anomalies_and_controls.csv`](../../具体案例/林圣彩_厦门大学/tables/verified_anomalies_and_controls.csv): Unified ledger of `5` confirmed Source Data findings, `9` clean controls, `1` minor primer typo, and `2` middle-author `ICLAC v14` collaborations.

**Disclosure**: Compiled exclusively from legally accessible Open Access records and reproducible automated checks. Zero restricted PDFs stored; zero owner PII included.
