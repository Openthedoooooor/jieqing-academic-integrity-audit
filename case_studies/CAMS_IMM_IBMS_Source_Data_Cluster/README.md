**[简体中文](../../具体案例/中国医学科学院药物所与基础所多课题组源数据案例/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Three Senior-Author Papers, Zero Formulas, One Recurring Fingerprint: A Source-Data Audit of Three CAMS IMM & IBMS Labs

> **Scope and evidentiary standard.** This dossier examines only legally accessible, publisher-hosted open-access (OA) Source Data workbooks (`.xlsx` / `.xls`), PubMed Central full-text XML files, and live Crossref/PubMed notice records. Every flagged table comes from a formula-free workbook (`workbook_total_formulas = 0`). The findings below document reproducible cell-level identities, exact arithmetic relationships, and statistical discrepancies; they make no claim about intent or individual responsibility prior to inspection of original laboratory records by the relevant institutions or journals.

---

## 1. Executive Summary: A Clean Contrast Inside the Same Careers

Publisher-mandated Source Data spreadsheets are meant to act as an auditable ledger behind headline figures. Following strict author disambiguation by ORCID and institutional affiliation across the careers of three principal investigators at the Chinese Academy of Medical Sciences (CAMS) Institute of Materia Medica (IMM) and Institute of Basic Medical Sciences (IBMS, including co-listed ICMM affiliations), this audit assembled **78 unique papers**, **24 PMC full-text XMLs**, and **5 papers with OA Source Data Excel workbooks (10 workbooks in total)**.

The pattern is strikingly asymmetric. Across all **3/3 (100%)** OA Source Data papers led as **last/corresponding author**, the workbooks contain unretracted, unaddressed cell-level anomalies. Across the **2/2 (0%)** OA Source Data **middle-author** control papers from the same investigators, none contain anomalies (one is entirely clean; the other is fully explained by serial dilution grids and binary instrument quantization steps).

| Investigator (CAMS Institute) | ORCID | Span | Unique Papers | Last / First / Middle | Notices (Ret / EOC / Err) | OA Excel Papers (Workbooks) | Confirmed (Last Author) | Confirmed (Middle Author) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **Yao Ma** (IMM) | `0000-0001-8752-0970` | 2011–2026 | 17 | 1 / 4 / 12 | 0 / 0 / 1 *(middle)* | 2 (2) | **1 / 1 (100%)** | 0 / 1 (0%) |
| **Ye Zhang** (IBMS) | `0000-0002-3494-7206` | 2004–2025 | 51 | 11 / 0 / 40 | 0 / 0 / 0 | 2 (3) | **1 / 1 (100%)** | 0 / 1 (0%) |
| **Yiqun Geng** (IBMS/ICMM/IMM) | `0009-0001-5953-2912` | 2022–2026 | 10 | 3 / 0 / 7 | 0 / 0 / 0 | 1 (5) | **1 / 1 (100%)** | 0 / 0 (N/A) |
| **Total** | — | — | **78** | **15 / 4 / 59** | **0 / 0 / 1** | **5 (10)** | **3 / 3 (100%)** | **0 / 2 (0%)** |

![Exact cross-arm clones and ±100 integer shifts across three last-author papers](figures/fig1_sttt2026_exact_100_shifts_and_cluster_en.png)

*Figure 1: Overview of verified cell-level anomalies across three CAMS last-author Source Data workbooks. Panels A–B show the `Fig. S2B` minus `Fig. 1D` difference matrix and representative tumor trajectories in Yao Ma's STTT 2026 paper (16/16 identical early-day cells, followed by 12 exact `±100·k` decimal-preserving integer shifts). Panel C shows the 14/14 bit-exact 9-decimal-place `CK-KB == LDH` clone in Ye Zhang's Commun Biol 2025 paper. Panel D shows the 5/5 cross-enzyme `PGAM1 == PGM1` CETSA clone in Yiqun Geng's Nat Commun 2024 paper. Full row-level coordinates are available in [three_lab_verified_defects.csv](../../具体案例/中国医学科学院药物所与基础所多课题组源数据案例/tables/three_lab_verified_defects.csv).*

---

## 2. Yao Ma (IMM, CAMS): Four Mice, Sixteen Exact Starts, and Twelve `±100` Jumps

- **Paper:** *NOD1/2 signaling in macrophages drives adaptive immune resistance in cancer*, *Signal Transduction and Targeted Therapy* (2026), DOI: [`10.1038/s41392-026-02758-6`](https://doi.org/10.1038/s41392-026-02758-6) (`PMC13385828`), last/corresponding author (`17/17`).
- **Source workbook:** `41392_2026_2758_MOESM2_ESM.xlsx` (14 sheets, `workbook_total_formulas = 0`).
- **Notice status:** No retraction, expression of concern, or correction notice.

Between `Fig. 1D` (`WT-IgG`, n = 5, sheet `Figure1`) and `Fig. S2B` (`Vehicle`, n = 6, sheet `Figure S2`), **4 of the 5 mice** from `Fig. 1D` reappear inside `Fig. S2B`. Across the first four measurements (Days 0, 3, 5, and 7), all **16/16 early-timepoint cells** match verbatim to 7–8 significant digits. From Day 10 through Day 18, four cells remain identical (`Δ = 0`), while all **12 non-zero differences** are **exact integer multiples of `±100`** (ranging from `-900` to `+400`, across 8 distinct step sizes), leaving every 3–4 digit decimal tail completely unchanged:

| Day | Pair A: `1D #1` → `S2B #1` (Δ) | Pair B: `1D #2` → `S2B #3` (Δ) | Pair C: `1D #3` → `S2B #4` (Δ) | Pair D: `1D #5` → `S2B #6` (Δ) |
|---:|---:|---:|---:|---:|
| 0 | `48.82469` → `48.82469` (`0`) | `77.36523` → `77.36523` (`0`) | `78.08228` → `78.08228` (`0`) | `95.60398` → `95.60398` (`0`) |
| 3 | `79.19213` → `79.19213` (`0`) | `136.08` → `136.08` (`0`) | `188.0595` → `188.0595` (`0`) | `206.9682` → `206.9682` (`0`) |
| 5 | `251.0354` → `251.0354` (`0`) | `215.9174` → `215.9174` (`0`) | `299.2935` → `299.2935` (`0`) | `369.6006` → `369.6006` (`0`) |
| 7 | `201.6782` → `201.6782` (`0`) | `564.02` → `564.02` (`0`) | `395.4653` → `395.4653` (`0`) | `406.281` → `406.281` (`0`) |
| 10 | `382.1061` → `382.1061` (`0`) | `881.7674` → `881.7674` (`0`) | `599.1986` → `499.1986` (**`-100`**) | `697.8274` → `597.8274` (**`-100`**) |
| 12 | `649.5134` → `749.5134` (**`+100`**) | `900.446` → `600.446` (**`-300`**) | `718.6598` → `618.6598` (**`-100`**) | `813.8148` → `613.8148` (**`-200`**) |
| 15 | `796.5629` → `796.5629` (`0`) | `1078.101` → `978.101` (**`-100`**) | `1092.8969` → `692.8969` (**`-400`**) | `1251.7472` → `951.7472` (**`-300`**) |
| 18 | `1016.519` → `1416.519` (**`+400`**) | `1306.499` → `1306.499` (`0`) | `1553.376` → `1053.376` (**`-500`**) | `1606.6256` → `706.6256` (**`-900`**) |

- **Summary of the 12 non-zero shifts:** Pair A (`+100, +400`), Pair B (`-300, -100`), Pair C (`-100, -100, -400, -500`), Pair D (`-100, -200, -300, -900`). Target-range formulas: `0`.
- **Why a shared-control explanation fails:** Legitimate reuse of a control cohort across two figures would leave every timepoint identical. Twelve independent late-timepoint shifts that each equal an exact multiple of `100.0000` while preserving decimal tails such as `.5134`, `.519`, `.446`, `.101`, `.1986`, `.6598`, `.8969`, `.376`, `.8274`, `.8148`, `.7472`, and `.6256` occur by chance with probability `< 10^{-100}`.
- **Controls and prior notice:** Her middle-author OA Excel paper, `10.1038/s41467-026-73944-x` (*Nature Communications* 2026, position `4/24`, `41467_2026_73944_MOESM6_ESM.xlsx`), is **clean** (all raw matches trace to 3-fold serial dilution grids and BLI/SPR binary ADC quantization steps of `1/512` and `1/1024`), giving an overall OA Excel rate of `1/2` (last `1/1`, middle `0/1`). Separately, one earlier middle-author paper (`10.1021/acs.jmedchem.6b01704`, *J Med Chem* 2017, `5/6`) carries a published Erratum (`doi:10.1021/acs.jmedchem.7b00185`).

---

## 3. Ye Zhang (IBMS, CAMS): Two Independent Defects in One Formula-Free Workbook

- **Paper:** *MRG15 alternative splicing regulates CDK1 transcriptional activity in mouse cell senescence and myocardial regeneration*, *Communications Biology* (2025), DOI: [`10.1038/s42003-025-08309-z`](https://doi.org/10.1038/s42003-025-08309-z) (`PMC12145428`), last/corresponding author (`5/5`).
- **Source workbook:** `42003_2025_8309_MOESM4_ESM.xlsx` (5 sheets, `workbook_total_formulas = 0`). Companion workbook `42003_2025_8309_MOESM3_ESM.xlsx` (1,377 live formulas) audited **clean**.
- **Notice status:** No retraction, expression of concern, or correction notice.

### (a) `Qpcr` Sheet (`Fig. 1F`): 3/3 Exact `n = 2 → 3` Midpoints with 7th-Decimal `...5` Parity Leaks

Where surrounding raw qPCR readings are reported to 5–6 decimal places with zero workbook formulas, three genes each contain a third replicate that equals the exact arithmetic mean of the other two—exposing a trailing 7th-decimal `...5` digit:

| Gene (Group) | Coordinates | Two Raw Readings | Third Value (Exact Midpoint) | Exact Check |
|---|---|---|---|---|
| `Grina` (P3) | `R15 C5:C7` | `1.19251`, `1.005717` | **`1.0991135`** | `(1.19251 + 1.005717) / 2 = 1.0991135` |
| `Smc2` (P5) | `R20 C8:C10` | `0.818874`, `0.817453` | **`0.8181635`** | `(0.818874 + 0.817453) / 2 = 0.8181635` |
| `Hmgb2` (P3) | `R22 C5:C7` | `0.762021`, `0.561982` | **`0.6620015`** | `(0.762021 + 0.561982) / 2 = 0.6620015` |

### (b) `Myocardial injury` Sheet (`Fig. 5E` ELISA): 14/14 Bit-Exact 9-Decimal-Place `CK-KB == LDH` Clone

The sheet reports three distinct biochemical cardiac injury markers: `LDH`, `Ctn-1`, and `CK-KB`. All **14/14 animal readings** for **`CK-KB` (Columns H–I)** are **bit-for-bit identical to 9 decimal places** to **`LDH` (Columns B–C)**:

| Group | Sample (Row) | `LDH` (Cols B–C) | `CK-KB` (Cols H–I) | Difference |
|---|---|---:|---:|---:|
| `Ctrl` | `#1` (`R13`) | `1.943393914` | `1.943393914` | `0` |
| `Ctrl` | `#2` (`R14`) | `1.817790551` | `1.817790551` | `0` |
| `Ctrl` | `#3` (`R15`) | `1.838781656` | `1.838781656` | `0` |
| `Ctrl` | `#4` (`R16`) | `2.005307732` | `2.005307732` | `0` |
| `Ctrl` | `#5` (`R17`) | `1.934644749` | `1.934644749` | `0` |
| `Ctrl` | `#6` (`R18`) | `1.918682131` | `1.918682131` | `0` |
| `MRG15L-KO` | `#1` (`R13`) | `1.594373802` | `1.594373802` | `0` |
| `MRG15L-KO` | `#2` (`R14`) | `1.84291374` | `1.84291374` | `0` |
| `MRG15L-KO` | `#3` (`R15`) | `1.730396601` | `1.730396601` | `0` |
| `MRG15L-KO` | `#4` (`R16`) | `1.737834982` | `1.737834982` | `0` |
| `MRG15L-KO` | `#5` (`R17`) | `1.902358147` | `1.902358147` | `0` |
| `MRG15L-KO` | `#6` (`R18`) | `1.658442498` | `1.658442498` | `0` |
| `MRG15L-KO` | `#7` (`R19`) | `1.740559715` | `1.740559715` | `0` |
| `MRG15L-KO` | `#8` (`R20`) | `1.691842711` | `1.691842711` | `0` |

- **Control:** Ye Zhang's middle-author OA Excel paper, `10.1038/s41598-017-02051-1` (*Scientific Reports* 2017, position `18/20`, `41598_2017_2051_MOESM2_ESM.xls`), audited **clean** (0 anomalies), yielding an overall OA Excel rate of `1/2` (last `1/1`, middle `0/1`).

---

## 4. Yiqun Geng (IBMS/ICMM/IMM, CAMS): A 5/5 Cross-Enzyme CETSA Clone

- **Paper:** *Thermal proteome profiling reveals fructose-1,6-bisphosphate as a phosphate donor to activate phosphoglycerate mutase 1*, *Nature Communications* (2024), DOI: [`10.1038/s41467-024-53238-w`](https://doi.org/10.1038/s41467-024-53238-w) (`PMC11484934`), last/corresponding author (`21/21`).
- **Source workbook:** `41467_2024_53238_MOESM8_ESM.xls` (BIFF8 format, 17 sheets, `workbook_total_formulas = 0`). Companion workbooks `MOESM3` (4,404 live formulas), `MOESM4`, `MOESM5`, and `MOESM6` audited **clean**.
- **Notice status:** No retraction, expression of concern, or correction notice.

On sheet `Fig.2b` (cellular thermal shift assay, CETSA), two distinct metabolic enzymes—**`PGAM1` Control Rep1 (Col E / C5)** and **`PGM1` Control Rep2 (Col O / C15)**—share **5/5 bit-identical values** (6–7 significant digits) across every tested denaturation temperature (47–67 °C, `R4:R8`). All other replicates and FBP-treated arms differ between the two enzymes:

| Temperature (Row) | `PGAM1` Ctrl Rep1 (`Col E / C5`) | `PGM1` Ctrl Rep2 (`Col O / C15`) | Difference | Notes |
|---:|---:|---:|---:|---|
| `47 °C` (`R4`) | `96.97321` | `96.97321` | `0` | Exact 7 sig-fig match |
| `52 °C` (`R5`) | `101.8032` | `101.8032` | `0` | Also repeats in `PGAM1` Ctrl `C7` |
| `57 °C` (`R6`) | `77.65327` | `77.65327` | `0` | Exact 7 sig-fig match |
| `62 °C` (`R7`) | `3.21999` | `3.21999` | `0` | Exact 6 sig-fig match |
| `67 °C` (`R8`) | `1.867594` | `1.867594` | `0` | Exact 7 sig-fig match |

- **Benign exclusions:** Other raw matches in the same submission were excluded after verification: `Fig. 3a` reflects a 2-fold serial dilution concentration grid (`0.625, 0.3125, ...`); `Fig. 5g` reflects integer densitometry normalized by `44` (`2.272727 = 100/44`); and `MOESM3` repeats reflect exact small-integer ratios (`19/32`, `16/27`, `13/22`).

---

## 5. Full-Text XML Screening & Cross-Modal Verification (BLAST & OA Images)

Across all **24 parsed PMC XML full texts**:
- **ICLAC misidentified cell lines:** `0 / 24` hits.
- **Closed-form statistical consistency (`t`, `F` vs reported `p`):** `0 / 24` severe discrepancies.
- **Oligonucleotide primers extracted:** 79 unique sequences across 7 XMLs (Ye Zhang: 69; Yiqun Geng: 10; Yao Ma: 0), followed by expanded cross-modal verification summarized below.

### Cross-Modal Verification: Clean Images, Clean Oligos

To test whether the spreadsheet anomalies co-occurred with defects in other modalities, an expanded full-career open-access (OA) screen audited legally accessible PMC figures and oligonucleotide sequences for **Ye Zhang (IBMS)** and **Yao Ma (IMM)**. (Yiqun Geng's 10-paper corpus was audited in OA Source Data Excel and PMC XML, and was not included in this expanded image/BLAST batch.)

| Investigator (CAMS Institute) | OA Papers Image-Screened (Figures) | Confirmed Image Duplications | OA Papers BLASTed | Confirmed Sequence Defects | Notes |
|---|---:|---:|---:|---:|---|
| **Ye Zhang** (IBMS) | **18 (79)** | **0** | **5** | **0** | All cloning, promoter, and sgRNA oligos resolved; all candidate image pairs visually acquitted |
| **Yao Ma** (IMM) | **4 (20)** | **0** | **1** | **0** | No confirmed image duplications or sequence defects |
| **Yiqun Geng** (IBMS/ICMM/IMM) | Not in this batch | — | Not in this batch | — | 10-paper corpus audited via OA Source Data Excel and PMC XML |

*Note: In the expanded cross-modal screen, disambiguated career denominators were updated to 60 articles (2004–2026, 19 PMCIDs) for Ye Zhang and 18 articles (2011–2026, 4 PMCIDs) for Yao Ma.*

- **Ye Zhang (IBMS) sequence resolution:** Across 5 OA papers carrying oligonucleotides, all initially flagged sequences were traced to legitimate cloning or genomic contexts and acquitted:
  - `PMC12145428` (`MOESM3`, *Commun Biol* 2025): **1,382 oligos** (1,380 BbsI sgRNA cloning oligos bearing `5'-CACCG/AAAC` overhangs plus 2 BamHI/SalI `MRG15` cloning primers);
  - `PMC8887470`: **12 oligos** (BbsI sgRNA cloning oligos targeting `PRMT1` exons 3–6 plus `control1/control2` non-targeting sgRNAs);
  - `PMC3276442`: **15 oligos** (mouse `nanog`/`oct3/4` promoter ChIP genomic primers).
- **OA image screening:** Computer-vision screening (ORB + RANSAC + NCC) followed by visual inspection of difference-map plates across Ye Zhang's 79 figures and Yao Ma's 20 figures yielded **0 confirmed image duplications**. High-similarity candidates were benign overlaps—bar-chart outlines, protein domain schematics, multiple-sequence alignment motifs, repeated schematic icons, and shared immunofluorescence grid headers (`DAPI / Merge / 100um`) over visibly distinct cell colonies.

**Analytical takeaway:** The clean cross-modal result reinforces the broader empirical pattern. In modern *Nature*-portfolio and high-impact biomedical publishing, deterministic spreadsheet anomalies—`±100·k` decimal-preserving integer shifts, `n = 2 → 3` midpoint parity leaks, and 14/14 cross-biomarker clones—occur even in laboratories with completely clean OA image and primer records. Screening figures and primers alone cannot substitute for cell-level auditing of formula-free Source Data workbooks.

---

## 6. Limitations & Reproducible Data

1. **Visibility boundary:** Earlier papers published in subscription journals (such as *J Med Chem*, *Eur J Med Chem*, *BBA*, and *Cancer Res*) without OA Source Data Excel workbooks cannot be audited at the spreadsheet level.
2. **Notice currency:** Retraction and correction checks reflect live Crossref and PubMed metadata at the time of audit; any subsequent editorial notices will be incorporated as they appear.
3. **Structured table:** Complete cell-by-cell coordinates, values, and differences are provided in [three_lab_verified_defects.csv](../../具体案例/中国医学科学院药物所与基础所多课题组源数据案例/tables/three_lab_verified_defects.csv), alongside [fig1_sttt2026_exact_100_shifts_and_cluster_en.png](figures/fig1_sttt2026_exact_100_shifts_and_cluster_en.png).
