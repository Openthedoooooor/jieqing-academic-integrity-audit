**[简体中文](../../具体案例/杨祥良_华中科技大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xiangliang Yang (College of Life Science and Technology, Huazhong University of Science and Technology): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0003-0683-8763` · **OpenAlex:** `A5029849389` · **Verified Institution:** College of Life Science and Technology, Huazhong University of Science and Technology (HUST, Wuhan, China) · **Disambiguated Primary Corpus:** `500` papers (`880` namesakes purged; anchored via `ORCID`, `Europe PMC`, `PubMed`, and `Crossref`; `147` senior/corresponding roles) · **Last Updated:** 2026-12-24

> **At a Glance:** Xiangliang Yang represents a rare **tri-modal convergence** across legally accessible open-access forensics. Once `880` namesake records are purged, the primary disambiguated corpus (`n = 500` papers; independent modality-specific disambiguated denominators of `584` and `509` are transparently detailed below) records **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`8` official Corrections / Errata** (including two Author Corrections on the same 2019 *Nature Biomedical Engineering* paper). Across all three independent forensic modalities, hard anomalies are confirmed: (1) **Source Data Excel OOXML:** among **`12` Nature-family papers with Source Data** (`31` `.xlsx` workbooks, incl. `10` zip-extracted), **`3/12` (`25.0%`)** show confirmed numeric/block anomalies and **`9/12` (`75.0%`)** are clean—reproducing both co-corresponding seed papers (*Nat Commun* 2019 `10.1038/s41467-019-11718-4`: `Fig. S33` `480` cells collapsing into 2 pasted blocks + `Fig. 4d` `12/12` symmetric midpoints; *Nat Commun* 2025 `10.1038/s41467-025-61675-4`: `Fig. S3` tail-preserving edits **plus a net-new `Fig. S8` hit** with exact `+2.0`/`+3.0` integer shifts and spliced tails), and uncovering **1 net-new middle-author (`5/8`, NOT corresponding — fair attribution!)** paper (*Nat Commun* 2022 `10.1038/s41467-022-34462-8`, `Fig. 5g/5h/S8` 10-digit mantissa edits); (2) **Primer / BLAST & PMC JATS XML:** across **`104` OA XMLs** (`20` oligo papers / `96` unique oligos), **1 net-new `co_corresponding` (`8/9`) BLAST mismatch** is confirmed—*Theranostics* 2018 (`PMC6276087`, `10.7150/thno.27631`), where declared mouse **`IL-6`** primers have `0` hits to `Il6` and instead amplify **`mouse:Il6ra`** (`108 bp`, `0` mm)—alongside **`14/104` (`13.5%`) ICLAC v14 Table-1 `L2` reagent flags** (`17` instances: `L-02/HL-7702` ×9, `BEL-7402` ×5, `ECV-304` ×3) and **`0/104` (`100.0%` clean) closed-form math / `statcheck` errors**; and (3) **Legal OA Image Forensics:** across **`105` AWS S3 OA papers** (`816` full-res figures, `5,394` atomic sub-panels, `45` diffmap plates visually verified), **`104/105` (`99.0%`)** are clean, with **1 net-new `last_author` (`7/7`) unretracted intra-figure duplication**—*Int J Nanomedicine* 2018 (`PMC5823071`, `10.2147/ijn.s146955`), **Figure S2** (`4 h / 2 µg/mL DOX` == `6 h / 1 µg/mL DOX`, `NCC = 0.9353`, `35/37` SIFT inliers).

![Xiangliang Yang Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Modality Denominators & Official Notice Census

Because "Xiangliang Yang" carries namesake noise in biomedical indices and the anonymous OpenAlex API rate limit halted pagination (reported `works_count = 590`, `0` works fetched via API), full disambiguation anchored **ORCID `0000-0003-0683-8763`** across **ORCID Public API, Europe PMC, PubMed E-utilities, and Crossref**.

### A. Disambiguation Funnel, Transparent Cross-Modality Denominators & Role Breakdown

| Metric / Modality Ledger | Count | Verification Basis |
|---|---:|---|
| Primary funnel: PubMed candidate PMIDs | `1,403` | Cross-queried with ORCID (`471`), Europe PMC (`315`/`346`), and PubMed |
| — Namesakes excluded | `880` | Non-HUST / non-nanomedicine namesake records purged |
| **Primary career corpus (Modality I baseline)** | **`500`** | Includes `177` ORCID-only records, `112` OA/PMCID, `26` `10.1038/*` DOIs |
| — Senior / corresponding roles total | **`147`** | `139` `last_or_corresponding` + `8` `co_corresponding` |
| — Middle / other roles total | **`352`** | `348` `middle_or_other` + `4` verified `middle` |
| — First author roles | **`1`** | `0.2%` of primary corpus |
| Modality II independent ledger (XML/BLAST) | `584` | `628` merged candidates, `44` homonyms excluded; `113` PMCID, **`104` XMLs audited** |
| Modality III independent ledger (OA Images) | `509` | `10` Europe PMC homonyms purged; `112` PMCID, **`105` S3 OA papers fetched** |

### B. Official Notice Census (`0` Retractions, `0` EOCs, `8` Corrections / Errata)

Live Crossref checks across **`496`** DOIs combined with PubMed and Europe PMC notice searches yield **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`8` official Author Corrections / Errata / Corrigenda** (including two separate Author Corrections on `10.1038/s41551-019-0405-4`):

| Year | Journal | Notice Type | Notice DOI / PMID | Linked Primary Paper / Note |
|---|---|---|---|---|
| 2026 | *Nature Biomedical Engineering* | Author Correction | `10.1038/s41551-026-01752-1` / `42432317` | 2nd correction for 2019 *Nat Biomed Eng* (`10.1038/s41551-019-0405-4`) |
| 2026 | *Current Pharmaceutical Biotechnology* | Corrigendum | `10.2174/1389201027999260805093208` | `last_or_corresponding` |
| 2025 | *Advanced Materials* | Correction | `10.1002/adma.202502404` / `40026023` | `middle_or_other` |
| 2024 | *Small* | Correction | `10.1002/smll.202404265` | Linked to `10.1002/smll.201902647` |
| 2024 | *Advanced Functional Materials* | Correction | `10.1002/adfm.202417678` | Linked to `10.1002/adfm.202010587` |
| 2024 | *ACS Appl. Mater. Interfaces* | Correction | `10.1021/acsami.4c08187` / `38805211` | `middle_or_other` |
| 2022 | *Theranostics* | Erratum | `10.7150/thno.70279` / `35198068` | Linked to `10.7150/thno.39507` (excluded as benign prior erratum in image audit) |
| 2021 | *Nature Biomedical Engineering* | Author Correction | `10.1038/s41551-021-00694-0` / `33558736` | 1st correction for 2019 *Nat Biomed Eng* (`10.1038/s41551-019-0405-4`) |

---

## 2. Modality I: OA Source Data Excel OOXML Forensics (`3/12` Confirmed; `9/12` Clean)

Among `24` non-notice `10.1038/*` articles checked, **`12` Nature-family papers carried Source Data workbooks** (**`31` `.xlsx` workbooks**, incl. `10` zip-extracted), inspected directly at the raw `xl/worksheets/*.xml` `<v>` and `<f>` layer. Separately, `101` non-Nature PMC OA articles yielded `0` direct `.xlsx/.xls` links.

### A. Clean Denominators by Authorship Role (`.xlsx`, `n = 12`)

| Role Group | Audited Papers | Confirmed Hard Numeric Anomaly | Audited Clean | Clean Share |
|---|---:|---:|---:|---:|
| **All Audited `.xlsx` Papers** | **`12`** | **`3`** | **`9`** | **`75.0%`** |
| — Co-corresponding | `8` | `2` (2 seed papers + 1 new sheet) | `6` | `75.0%` |
| — Middle co-author | `4` | `1` (**net-new, NOT corresponding**) | `3` | `75.0%` |

### B. Confirmed Findings & Fair Attribution

#### 1. `10.1038/s41467-019-11718-4` (*Nature Communications*, 2019 — Seed Reproduced · Co-Corresponding)
- **Corresponding authors:** Lu Gan, Hélder A. Santos, or Xiangliang Yang; workbook `<f> = 0`, comment XMLs `= 0`, live errata status `CLEAN`.
- **`Figure S33` (`target_formulas = 0`):** **`480` cells** across 5 treatment arms (16 days × 6 mice) collapse into exactly **2 pasted blocks**:
  - `PBS (C48:H63)` ≡ `DOX@E-PSiNPs (C67:H82)` ≡ `High DOX@E-PSiNPs (C86:H101)` (`3 × 96 = 288` identical cells);
  - `ATRA (K48:P63)` ≡ `DOX@E-PSiNPs+ATRA (K67:P82)` (`2 × 96 = 192` identical cells).
- **`Figure 4d` (headers labeled `#1/#2/#3`):** **`12/12`** time points show exact symmetric mean–SD construction (`#1 = (#2 + #3) / 2` to `0.00` precision, e.g., `26.29` vs `25.06 / 27.52`, ±`1.23`; `33.44` vs `32.56 / 34.32`, ±`0.88`; `3.38` vs `3.09 / 3.67`, ±`0.29`).

#### 2. `10.1038/s41467-025-61675-4` (*Nature Communications*, 2025 — Seed Reproduced + **NEW `Fig. S8` Hit** · Co-Corresponding)
- **Corresponding authors:** Xiangliang Yang or Qin Wang; `10` workbooks scanned (`<f> = 511` across workbook, comment XMLs `= 0`, live errata status `CLEAN`).
- **Seed — `Figure S3` (`D26:U28`, `target_sheet_formulas = 0`):** Day 4/5 values copied from Day 3 (`R26`) with manual prefix or digit-insert edits preserving 14–15 IEEE-754 mantissa digits (e.g., `D26 = 94.01424459571484` → `D27 = 96.37424459571484` [`+2.36`] → `D28 = 98.37424459571484` [`+4.36`]; `E26 = 94.13756247174264` → `E27 = 96.25375624717427` [digit insertion]; `F26 = 94.28017102173591` → `F27 = 94.68017102173592` [`+0.4`]).
- **NEW HIT — `Figure S8` (Cumulative Fe release, pH 7.4 raw rows `R5:R8`, `target_row_formulas = 0`; all `84` formulas in the sheet reside strictly in normalization rows `R9:R15`):**

| Raw Row | `2 h` (Col D) | `12 h` (Col E) | `24 h` / `48 h` Spliced Mantissa Tails |
|---|---|---|---|
| `R5` | `3.39421316920287` | `5.39421316920287` (**exact `+2.0`**) | `48 h = 6.6920287` (tail **`6920287`** spliced) |
| `R6` | `3.416239` | `5.4162391333374` (**exact `+2.0` prefix**) | `48 h = 6.1333374` (tail **`1333374`** spliced) |
| `R7` | `3.095625` | `6.09562522203281` (**exact `+3.0` prefix**) | `24 h = 6.2203281` → `48 h = 7.03281` (tails spliced) |
| `R8` | `3.22382076818981` | `6.22382` (**exact `+3.0`**) | `24 h = 6.818981` → `48 h = 7.18981` |

- **Benign exclusions:** `Figure S16` uniform offset `−0.1263` (blank subtraction) and `Figure S8` `K8/K9`, `M8/M9` (`R9` formula `=AVERAGE(...)` cells) were strictly excluded.

#### 3. `10.1038/s41467-022-34462-8` (*Nature Communications*, 2022 — **NET-NEW · Middle Author `5/8` Fair Attribution**)
- **Fair Attribution:** Xiangliang Yang is a **middle author (`5/8`), NOT a corresponding author** (corresponding authors: **Yan Zou, Bingyang Shi, or Liang Luo**). Primary Source Data responsibility should **NOT** be attributed solely to Xiangliang Yang's group. Workbook `<f> = 0`; `1` benign Tecan instrument metadata comment XML.
- **`Figure 5g` (`target_formulas = 0`):** `4` replicate pairs (`F`/`G`) sum to exact rounded decimals (`R15` heart `5.70`, `R25` spleen `13.40`, `R26` lung `9.67`, `R42` lung `10.11`) AND `E` vs `F` preserve 7–10 digit IEEE-754 mantissa tails (e.g., `E15 = 4.0177483947992` vs `F15 = 3.2407483947992`, Δ = `−0.777`).
- **`Figure 5h` (`target_formulas = 0`):** `6` rows show digit-shifted or constant-delta 10–13 digit mantissa edits (e.g., `R10` liver `10.1839910666258` vs `13.5139910666258` [`+3.33`]; `R11` spleen `6.19612501598232` vs `5.7612501598232`; `R14` brain `5.62342897680282` vs `5.32042897680282` [`−0.303`]; `R17` heart `3.17452473094314` vs `2.50452473094314` [`−0.67`]).
- **`Supplementary Fig. 8` (`target_formulas = 0`):** `PBS+L R20` (`G20 = 22.8933702028247` vs `H20 = 24.6903702028247` vs `J20 = 19.6903702028247`, exact Δ = **`−5.0`**, 10-digit tail `3702028247`); `ARNGs@TMZ R26`; `PBS R30` (Δ = `−0.1795`).

### C. Clean Source Data Papers (`9/12 = 75.0%`)
After filtering benign division-by-3 means (`.3333/.6667`), log-spaced DLS bins, RGB-204 normalization, and symmetric baseline sign flips, 9 papers audited clean: `10.1038/s41551-019-0405-4` (co-corr, 2 Author Corrections), `10.1038/s41467-019-12771-9` (middle), `10.1038/s41467-019-13784-0` (middle), `10.1038/s41467-020-20723-x` (co-corr), `10.1038/s41467-022-32160-z` (middle), `10.1038/s41467-023-41438-9` (co-corr), `10.1038/s41467-026-72847-1` (co-corr), `10.1038/s41467-026-79002-w` (co-corr), and `10.1038/s41565-024-01803-1` (co-corr).

---

## 3. Modality II: Primer / BLAST & PMC JATS XML Forensics (`1` Net-New Mismatch; `14` Cell-Line Flags; `100%` Clean Math)

From the independent `584`-work ledger, **`104` PMC JATS XML full texts** were legally fetched and audited (`103` NCBI + `1` Europe PMC; roles: `28` `corresponding_last`, `26` `co_corresponding`, `11` `last_non_corr`, `39` `middle`), alongside `15` downloaded ESM files (incl. `10` inner `.xlsx`, yielding `0` nucleotide sequences ≥17 nt). In total, **`134` oligo entries (`96` unique sequences)** across `20` papers were blasted locally with `blastn-short` against human and mouse RefSeq transcripts.

### A. Net-New BLAST Mismatch (`1/20` Oligo Papers; `19/20 = 95.0%` Clean)

- **Paper:** *Theranostics* 2018 — *A biomimetic gold nanocages-based nanoplatform for efficient tumor ablation and reduced inflammation* (`PMC6276087` | PMID `30555552` | DOI `10.7150/thno.27631`).
- **Role:** **`co_corresponding` (`8/9`)**.
- **Verified defect:** Primers reported in Methods (mouse RAW264.7 RT-qPCR) as targeting **`IL-6`** return **`0` hits** to mouse or human `IL6` and instead align at **100.0% identity (0 mm)** to **`mouse:Il6ra`** (interleukin-6 receptor alpha, `ENSMUST00000029559`, **`108 bp` amplicon** at `1275..1382`; receptor/ligand swap across chr 3 vs chr 5):

| Strand | Declared Sequence (5'→3') | Local `blastn-short` Verified Target |
|---|---|---|
| Forward (`23 nt`) | `CCTGAGACTCAAGCAGAAATTGG` | `mouse:Il6ra` `+` strand `1275–1294` (bases `1–20`, **100.0%, 0 mm**) |
| Reverse (`21 nt`) | `AGAAGGAAGGTCGGCTTCAGT` | `mouse:Il6ra` `−` strand `1382–1362` (bases `1–21`, **100.0%, 0 mm**) |

- **Internal controls:** Companion primers for `Il1b` and `Gapdh` in the same Methods paragraph match their claimed mouse mRNAs at `0` mm.
- **Benign exclusions:** `15` alphabetical `Gapdh`/`Ldha` pseudogene hits, `21` regex-label extraction artifacts, and `23` non-mRNA/overhang oligos (16S rRNA, `siNC`, ChIP, sgRNAs with `CACC`/`AAAC` cloning overhangs) were cleared with zero false positives.

### B. `ICLAC v14` Table-1 Misidentified Cell Lines (`L2` Reagent Issue: `14/104 = 13.5%`)

After excluding 2 false-positive abbreviations (`T1` MRI relaxivity, `SH2` domain) and collapsing variant spellings, **`14/104` papers (`90/104 = 86.5%` clean)** used misidentified cell lines registered in `ICLAC v14` Table 1 (**`17` unique instances**; classified as reagent-authentication risk **`L2`**, **not data fabrication**):

| Cell Line | ICLAC ID | Contaminant | Papers |
|---|---|---|---:|
| `L-02` (`HL-7702`) | `ICLAC-00575` | **HeLa** | **9** |
| `BEL-7402` | `ICLAC-00549` | **HeLa / HCT 8** | **5** |
| `ECV-304` | `ICLAC-00117` | **T-24** | **3** |

By role: `4` `corresponding_last`, `1` `co_corresponding`, `5` `last_non_corr`, `4` `middle` (including *Nat Commun* 2019 `PMC6707218` [`BEL-7402`], *Adv Sci* 2020 `PMC7001653` [`BEL-7402`], and *Cells* 2022 `PMC9265408` [`BEL-7402` + `L-02`]).

### C. Closed-Form Table Math & `statcheck` (`104/104 = 100.0%` Clean)
Across all `104` PMC JATS XMLs, **`0` `statcheck` errors** and **`0` closed-form math issues** were detected.

---

## 4. Modality III: Legal OA Image Forensics (`1` Unretracted Duplication; `104/105 = 99.0%` Clean)

Strictly using NIH/NLM **PMC Open Data AWS S3** (`pmc-oa-opendata.s3.amazonaws.com`), **`105` OA papers** were harvested (`7` absent from S3 OA assets; **zero** paywall or anti-bot bypasses), yielding **`816` full-resolution figures** and **`5,394` indexed atomic sub-panels**. Two-stage D4-invariant pHash (`280` cross-paper, `238` intra-paper candidates) plus native-DPI SIFT/RANSAC/NCC verification (`518` pairs) fed **`45` visually verified high-resolution plates**.

### A. Net-New Unretracted Image Duplication (`PMC5823071`, *Int J Nanomedicine* 2018)

![PMC5823071 Figure S2 DOX fluorescence duplication forensic plate](figures/fig2_pmc5823071_figs2_dox_plate.jpg)

| Attribute | Verified Finding |
|---|---|
| Title | *Polyaspartic acid-anchored mesoporous silica nanoparticles for pH-responsive doxorubicin release* |
| Identifiers & Journal | `PMC5823071` · PMID `29497295` · DOI `10.2147/ijn.s146955` · *International Journal of Nanomedicine* (2018) |
| Author Role | **Last / Senior Author (`7/7`: Xiangliang Yang)** |
| Live Status | **Unretracted; no erratum, corrigendum, or retraction** (Europe PMC + Crossref API verified) |
| Affected Figure | **Figure S2** (`ijn-13-1029s2.tif`, `4 × 4` DOX concentration × incubation time grid) |
| Duplicated Panels | **Panel A:** Row 3 (**`4 h`**), Col 2 (**`2 µg/mL` DOX**) vs **Panel B:** Row 4 (**`6 h`**), Col 1 (**`1 µg/mL` DOX**) |
| Quantitative CV Metrics | `D4 = id` · direct **`NCC = 0.9353`** · warped `NCC = 0.9057` · **`SIFT = 35/37` inliers** · affine shift `tx = −0.92 px, ty = −1.90 px` |

- **Visual reading:** More than 10 red fluorescent cells (including ring-shaped cells, the bright top-right crescent cell, bottom-left scale-bar dot, and bottom-right doublet) align sub-cellularly across two distinct `(time, concentration)` conditions. The **Cyan/Red Overlay** collapses to neutral grayscale, and the **4× Inferno Diffmap** stays predominantly dark outside sub-pixel shift edges. Without raw microscope files and author explanations, this establishes a reproducible image-duplication anomaly warranting priority investigation.

### B. Clean Image Denominator (`104/105 = 99.0%`) & Benign Exclusions
`41` visually inspected plates were ruled benign, including `XY_01` (2025 *Nat Commun* Review reproducing the lab's own 2023 schematic), `XY_02` & `XY_07` (2022 *Theranostics* erratum `PMC8825593` republishing corrected bar charts from 2020), and `XY_30` (`PMC4356700` Fig. 8 single-channel `DAPI` vs `Merge` of the same field).

---

## 5. Scope, Fairness & Deliverables

All findings rely exclusively on legally accessible public metadata and open-access files (ORCID, PubMed, Crossref, Europe PMC, PMC Open Access S3, and HTTP-200 supplementary files), with zero paywall bypasses, explicit authorship-role separation (highlighting that Xiangliang Yang is a `5/8` non-corresponding middle author on `10.1038/s41467-022-34462-8`), clear separation between `L2` cell-line flags and `L1` anomalies, zero email addresses, and zero internal system paths.

- **Summary Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Image Evidence Plate:** [fig2_pmc5823071_figs2_dox_plate.jpg](figures/fig2_pmc5823071_figs2_dox_plate.jpg) (*Int J Nanomedicine* 2018 Figure S2)
- **Chinese Dossier:** [README.md](../../具体案例/杨祥良_华中科技大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/杨祥良_华中科技大学/figures/fig1_career_and_audit_profile.png)
