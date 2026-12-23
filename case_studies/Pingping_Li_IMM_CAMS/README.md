**[简体中文](../../具体案例/李平平_中国医学科学院药物研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Pingping Li (Institute of Materia Medica, CAMS): full-career record and open-access source-data audit

> **Audit date**: 23 December 2026 · **Sources**: Public PubMed records, Europe PMC JATS XML full text, and open-access (OA) publisher Source Data Excel workbooks · **Attribution & privacy standard**: Zero personally identifiable information (PII); strict separation between sole-last corresponding papers and middle-author collaborations.

## Summary of findings

Across **68 disambiguated journal articles** (2005–2026) attributed to Pingping Li at the Institute of Materia Medica, Chinese Academy of Medical Sciences and Peking Union Medical College (IMM, CAMS), the public literature record shows **zero retractions**, **zero expressions of concern**, and **six corrections or errata**. None of those six notices addresses Excel Source Data.

Within the **8 OA Source Data papers (9 workbooks)** available for cell-level inspection, responsibility divides cleanly. As **sole last and corresponding author**, Pingping Li has **one unretracted, uncorrected Tier-1 duplication paper (`PMID 38693121`)** containing both a relabelled 72/72-cell matrix clone and a 900/900-cell row duplication, plus **one secondary Tier-2 assembly-overwrite defect (`PMID 38514666`)** held below Tier-1 because it retains the original header. Two additional Tier-1 Excel papers bearing her name (`PMID 37996458` and `PMID 38342927`) are **middle-author collaborations** led by other senior corresponding authors and are reported separately rather than added to her sole-last count. The remaining **4 OA Excel papers** are clean or acquitted benign controls.

![Pingping Li: disambiguated career record and OA source-data audit](figures/fig1_career_and_excel_forensics_en.png)

*Data tables: [Verified anomalies and controls CSV](../../具体案例/李平平_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv) · [Six official notices CSV](../../具体案例/李平平_中国医学科学院药物研究所/tables/official_notices_6.csv)*

---

## 1. Disambiguated career denominator and official notice census

After excluding three homonym papers from unrelated institutions (`PMID 30946966`, Peking University Cancer Hospital; `PMID 32787764` and `PMID 33053441`, China National Center for Biotechnology Development), the career denominator stands as follows:

| Metric | Count | Scope |
|---|---:|---|
| Disambiguated career articles (2005–2026) | **68** | 3 homonym papers excluded |
| Last or sole author | **11** | Direct senior-lab anchor |
| Corresponding-like role | **16** | Sole and co-corresponding combined |
| Articles with PMCID | **39** | Open-access full-text pool |
| PMC XML articles screened | **33** | Cell-line and closed-form CI checks |
| OA Excel papers (workbooks audited) | **8 (9)** | Raw OOXML `<v>` / `<f>` verification |
| Retractions / Expressions of Concern | **0 / 0** | As of audit date |
| Corrections / errata | **6** | `24893984`, `31471107`, `31814879`, `32565730`, `34407391`, `37996458` |

Automated screening of the 33 audited PMC JATS XML articles returned **0** ICLAC v14 misidentified cell-line hits and **0** closed-form `OR/HR/RR` values falling outside their reported 95% confidence intervals.

Full details of the six notices are listed in [`official_notices_6.csv`](../../具体案例/李平平_中国医学科学院药物研究所/tables/official_notices_6.csv). Only **`PMID 37996458`** falls inside the 8 audited OA Excel papers; the other five sit outside that workbook set.

---

## 2. Independent senior / sole-last findings (Pingping Li lab)

Both papers below appeared in *Nature Communications* in 2024 with Pingping Li as **sole last and corresponding author**. Neither has been retracted or corrected.

### Tier-1 (unretracted, uncorrected): `PMID 38693121` (*Nat Commun* 2024)

- **Identifiers**: DOI `10.1038/s41467-024-47959-1` · `PMC11063119` · *Galectin-3 impairs calcium transients and β-cell function.*
- **Authorship role**: Sole last and corresponding author (16/16).
- **Source workbook**: `41467_2024_47959_MOESM4_ESM.xlsx` (**1** formula in the entire workbook; **0** formulas in either target range).
- **Notice status**: Unretracted, no correction.

Two independent exact duplications cannot be reconciled with shared controls, rounding, or live spreadsheet links:

1. **Relabelled cross-experiment matrix clone (`Fig3c` → `Fig4c`, 72/72 cells)**:
   `Fig3c` reports glucose-tolerance values for `WT` vs `Gal3+/-` mice across **0, 1, 5, 10, 30, and 60 min** (`D4:I9`, `M4:R9`). `Fig4c` presents `Con` vs `Clodronate` groups across **0, 15, 30, 60, 90, and 120 min** (`D5:O10`). Despite rewritten genotype/treatment labels and time axes, **all 72 floating-point entries match verbatim** (e.g., `104.4, 491.875, 411.875, 458.125, 414.375, 356.875` and `207, 341.875, 460.625, 475.625, 393.125, 261.875`).
2. **Exact calcium-imaging block duplication (`Fig6o`, 900/900 cells)**:
   Twenty consecutive 45-cell rows representing Time 1–20 s (`R4:R23`) are duplicated verbatim as Time 21–40 s (`R24:R43`) — **900/900 identical cells** (e.g., `R4` and `R24` both begin `1.004965, 1.007407, 1.005152, 1.00545, 1.005336`).

### Tier-2 (secondary assembly defect): `PMID 38514666` (*Nat Commun* 2024)

- **Identifiers**: DOI `10.1038/s41467-024-46829-0` · `PMC10957941` · *Trimethylamine N-oxide impairs β-cell function and glucose tolerance.*
- **Authorship role**: Sole last and corresponding author (18/18).
- **Source workbook**: `41467_2024_46829_MOESM8_ESM.xlsx` (**0** formulas in workbook; **0** formulas in target range).
- **Notice status**: Unretracted, no correction.
- **Evidence**: The entire `Figure 1j` tab (intended for human Ctrl vs NAFLD data) is overwritten verbatim by **12/12 cells** copied from `Figure 1b` (`Ctrl`: `0.285, 0.827, 1.38, 3.08`; `db/db`: `1038.332, 828.999, 792.265, 298.059, 672.139, 3115.24, 288.461, 1218.484`).

> **Why `PMID 38514666` is held at Tier-2 (L2) rather than Tier-1 (L1).**
> Crucially, the overwritten `Figure 1j` sheet still retains the unedited **`'db/db'` label** from `Figure 1b`. That pattern is consistent with an unflagged whole-sheet paste error during workbook assembly, rather than the rewritten group labels and shifted time axes seen in `PMID 38693121`. Holding it at Tier-2 records the real defect without overstating intent in the absence of journal review or laboratory notebooks.

---

## 3. Middle-author collaborative overlaps (attributed to respective senior leads)

To keep attribution strictly proportional, the following **two** confirmed Tier-1 Excel papers are **not** counted under Pingping Li's sole-last tally. Each was led by a different corresponding author.

### `PMID 37996458` (*Nat Commun* 2023 · Lead corresponding: Fang Hua\*, IMM CAMS)

- **Identifiers**: DOI `10.1038/s41467-023-43548-w` · `PMC10667515` · Pingping Li is a **middle co-author (18/21)**; senior last/corresponding author is **Fang Hua\* (21/21, IMM CAMS)**.
- **Source workbook**: `41467_2023_43548_MOESM4_ESM.xlsx` (**2** formulas in workbook; **0** formulas in target ranges).
- **Verified anomalies**:
  - **`Fig. 5n` tumour-volume clone (13/14 cells)**: `Id1f/f-SerpinB2kd+Ccl4Kd` (`cols F:G`) matches `Id1Lyz-KO-SerpinB2kd+Ccl4Kd` (`cols I:J`) verbatim across `R31` (`G == I = 82.82531`) and `R32:R37` (12/12 exact 7–9 significant-digit values from `71.15533/97.8123` to `1526.415/1835.618`).
  - **Excess ascending two-decimal sequential endings** (vs 8% uniform random expectation): `Fig. 6S` **29/79 (36.7%, `p = 9.30e-13`)**, `Fig. 5S` **11/37 (29.7%, `p = 1.03e-04`)**, `Fig. 7S` **19/85 (22.4%, `p = 3.47e-05`)**, and workbook total **131/698 (18.77%, `p = 8.48e-20`)**.
- **Partial correction check**: An Author Correction published on 9 February 2026 (`PMC12887014`, DOI `10.1038/s41467-026-69408-x`) amended **only the `Fig. 5p` bioluminescence photograph**. Both the `Fig. 5n` duplication and the `Fig. 6S/5S/7S` digit-ending anomalies remain **unaddressed**.

### `PMID 38342927` (*Nat Commun* 2024 · Lead corresponding: Xiaojun Xu\*, China Pharmaceutical University)

- **Identifiers**: DOI `10.1038/s41467-024-45520-8` · `PMC10859387` · Pingping Li is a **middle co-author (7/11)**; lead corresponding author is **Xiaojun Xu\*** (China Pharmaceutical University).
- **Source workbook**: `41467_2024_45520_MOESM4_ESM.xlsx` (**0** formulas in workbook).
- **Verified anomalies**:
  - `Figure S7c` (`Hsp90α`, `R6:R9`) matches `Figure S7d` (`Hsp90β`, `R16:R19`) verbatim across 6-decimal qPCR values (e.g., `1.216166, 1.150563, 0.836443, 0.796828, 1.081855`).
  - `Figure S1` (HFFC serum HDL-c, `R112:R116`) matches `Figure S5` (Vehicle serum HDL-c, `R40:R44`) across **5/8 mice** (`11.14054, 11.14054, 11.87027, 11.96757, 12.89189`), while the remaining 3 mice differ.

---

## 4. Clean and acquitted OA Excel controls (4 of 8 audited papers)

A fair audit records negative controls alongside positive findings. Beyond the two sole-last papers and two middle-author overlaps above, **four of the eight audited OA Excel papers** showed no substantiated manipulation. Two had initially triggered automated similarity alerts but were acquitted upon direct header and value inspection:

| PMID | Journal & year | Pingping Li role | Initial alert | Disposition | Basis for acquittal |
|---|---|---|---|---|---|
| `31844113` | *Nat Commun* 2019 | Middle co-author | 3 midpoint triplets in `Fig.8 Data` (`Fig.8f`, rows 26, 27, 29) | **Acquitted (benign)** | Each triplet consists of legitimate `n=2` replicates followed by their arithmetic mean pasted as values — e.g., `(1.1+0.95)/2=1.025` and `(1.125508+0.9427673)/2=1.03413765`. |
| `34907199` | *Nat Commun* 2021 | Co-corresponding (18/20) | 1 five-step overlap in `Fig.S10` col 19 (`R245:R249` vs `R340:R344`) | **Acquitted (benign)** | Discrete quantized continuous trace (step size ~`0.00078` / `0.00391`), where short five-point collisions occur naturally. |
| Remaining 2 workbooks | OA Excel set | Non-sole-last / collaborative | No priority alert | **Clean** | Together with the two acquitted files above, these account for all 4 clean/acquitted controls among the 8 audited OA Excel papers. |

---

## 5. Open-access image forensics and primer/siRNA verification

To ensure that this dossier does not rely on spreadsheets alone, it incorporates completed image-duplication screening and oligonucleotide (`primer`/siRNA) BLAST verification across Pingping Li's open-access (OA) corpus (aggregate screening report: [`extra_cams_blast_img/report.md`](../../reports/cams_full_career_audits/extra_cams_blast_img/report.md)).

### Open-access image forensics: **32 papers / 189 figures screened, 0 confirmed duplications**

- **Coverage and method**: High-resolution OA figures from **32 papers** (**189 figures**) were retrieved legally via AWS S3 `pmc-oa-opendata`, screened with automated computer-vision matching (ORB+RANSAC+NCC), and inspected visually as top candidate plates alongside Inferno `|diff| × 3` difference maps.
- **Outcome**: **0 confirmed image duplications or undisclosed splices.** Every candidate pair reviewed in the top-ranked plates proved benign (e.g., online-colour versus print-greyscale copies of the same schematic, repeated flowchart boxes, MALDI-MSI layout labels, chemical-structure analogues, and distinct Western blot panels sharing text headers).
- **Key caption acquittal (`PMC4000217`)**: In *PLoS ONE* `PMC4000217` (DOI `10.1371/journal.pone.0095684`, where Pingping Li is a middle author, 6/10), an identical MARS-depleted control serum two-dimensional gel (`NCC = 0.8923`, 72 inliers) appears in both `Fig. 1B` and `Fig. 2A`. Figure captions confirm that `Fig. 1B` uses this gel to demonstrate MARS serum depletion relative to whole serum, whereas `Fig. 2A` presents it as the representative MARS-depleted control gel — caption-consistent same-sample reference reuse, acquitted as benign.

### Primer and siRNA BLAST verification: **10 OA papers screened, 0 confirmed L1 primer swaps**

- **Coverage and method**: Oligonucleotide sequences extracted from PMC JATS XML full text and OA supplementary files (`xlsx`, `docx`, `pdf`) across **10 Pingping Li papers** were queried with `blastn-short` against local human/mouse RefSeq RNA and `hg38` reference databases.
- **Outcome**: **0 confirmed Tier-1 (L1) primer swaps or fabricated sequences.** Every sequence initially lacking a direct human/mouse RefSeq hit was resolved upon context inspection:
  - **Rat-species primers acquitted**: `PMC10289017` (`PMID 37359004`, **11** primers) and `PMC5925395` (`PMID 29719778`, **2** `Irs-1`/`Il-6` primers) derive from rat (*Rattus norvegicus*) studies (57 and 80 rat mentions in the respective XML texts) and are absent from the human/mouse RefSeq RNA index for legitimate species reasons.
  - **Universal scramble siRNA acquitted**: `PMC10859387` (DOI `10.1038/s41467-024-45520-8`) contains **2** standard non-targeting scramble siRNA negative-control sequences (`TTCTCCGAACGTGTCACGTTT` / `ACGTGACACGTTCGGAGAATT`).
- **Qualified item held outside Tier-1**: **1** mouse `Serca2 all` reverse primer (`AAACTGAATTCAACTCACCAGC`, from supplementary `.docx`) in `PMC10957989` lacked an exact hit in the local human/mouse RefSeq RNA or `hg38` databases. It is transparently flagged as **pending full mouse `mm39` gDNA/isoform reference verification** and is **not** counted as a confirmed L1 defect.

### Balanced synthesis

Combining spreadsheet, image, and sequence checks sharpens the empirical picture: verified integrity concerns in Pingping Li's sole-last record are driven specifically by Source Data Excel cloning in `PMID 38693121` (*Nat Commun* 2024: `Fig. 3c→4c` 72/72 and `Fig. 6o` 900/900), alongside the lower-tier `PMID 38514666` assembly overwrite. Screening **32 OA papers (189 figures)** for image reuse and **10 OA papers** for primer/siRNA accuracy produced **zero additional confirmed anomalies**.

---

## 6. Verification scope and limits

- All counts and raw cell values derive strictly from public PubMed records, Europe PMC JATS XML articles, and open-access publisher `.xlsx` workbooks. No paywalled files, private correspondence, or personally identifiable information were used.
- **Limits of attribution**: Spreadsheet forensics establish whether published data files contain exact duplications, relabelled blocks, or assembly overwrites; they do not identify which individual entered or copied specific values. Responsibility here follows formal journal authorship roles only.
- **Reproducible tables**: [`verified_anomalies_summary.csv`](../../具体案例/李平平_中国医学科学院药物研究所/tables/verified_anomalies_summary.csv) · [`official_notices_6.csv`](../../具体案例/李平平_中国医学科学院药物研究所/tables/official_notices_6.csv)
