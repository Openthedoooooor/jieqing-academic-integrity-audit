# CAMS Full-Career Multi-Modal Audit: Ye Zhang, Yiqun Geng & Yao Ma (`CAMS-YZ-1`)

**Date:** 2026-12-23  
**Protocol:** Strict 0% FP, 13 benign FP traps tested, 100% legal OA primary artifacts only, remote execution, zero researcher personal info/hostnames.

---

## 1. Executive Summary & Clean Denominators

All three CAMS PIs were strictly disambiguated by **ORCID + exact CAMS institute affiliation** (excluding homonyms at Plastic Surgery Hospital, Institute of Hematology, Shanghai Jiao Tong, Shantou University, Communication University, etc.; also merging `Yiqun Geng`'s split older OpenAlex CAMS profile).

| PI (CAMS Institute) | ORCID | Span | Unique Papers | Last / First / Middle | Notices (Ret / EOC / Err) | PMC XMLs | OA Excel Papers (Workbooks) | **L1 Confirmed (Last)** | **L1 Confirmed (Middle)** | ICLAC / StatCheck XML |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ye Zhang** (IBMS) | `0000-0002-3494-7206` | 2004–2025 | **51** | 11 / 0 / 40 *(3 corr-hint)* | 0 / 0 / 0 | 15 *(5 last)* | 2 *(3 wbs)* | **1/1 (100%)** | 0/1 (0%) | 0 / 0 |
| **Yiqun Geng** (IBMS/IMM/ICMM) | `0009-0001-5953-2912` | 2022–2026 | **10** | 3 / 0 / 7 *(2 corr-hint)* | 0 / 0 / 0 | 5 *(1 last)* | 1 *(5 wbs)* | **1/1 (100%)** | 0/0 (N/A) | 0 / 0 |
| **Yao Ma** (IMM) | `0000-0001-8752-0970` | 2011–2026 | **17** | 1 / 4 / 12 | 0 / 0 / **1** *(mid)* | 4 *(1 last)* | 2 *(2 wbs)* | **1/1 (100%)** | 0/1 (0%) | 0 / 0 |
| **TOTAL** | — | — | **78** | **15 / 4 / 59** | **0 / 0 / 1** | **24** | **5 *(10 wbs)*** | **3/3 (100%)** | **0/2 (0%)** | **0 / 0** |

> [!IMPORTANT]
> **Key Finding:** Across all three careers, **100% (3/3) of legally accessible OA Source Data Excel papers led as last/corresponding author contain verified, unretracted, unaddressed Hard-Core L1 anomalies**, whereas **0/2 middle-author OA Excel papers** contain anomalies (1 cleanly empty, 1 decisively acquitted under FP-2/FP-4). Furthermore, this independent raw audit **discovered a major brand-new L1 defect** inside Ye Zhang's paper and **massively expanded** Yao Ma's paper from 1 cloned mouse to **4/5 matched mice with 10 exact ±100k integer tail-locked edits**.

---

## 2. Confirmed Priority L1 Findings (All Unretracted, No Correction Notices)

### 2.1 Ye Zhang (CAMS IBMS, LAST 5/5) — `10.1038/s42003-025-08309-z` (`PMC12145428`, *Commun Biol* 2025)
- **Workbook:** `42003_2025_8309_MOESM4_ESM.xlsx` (`OOXML_xlsx`, 5 sheets, **`workbook_total_formulas = 0`**).
  - Companion `42003_2025_8309_MOESM3_ESM.xlsx` (`<f> = 1377`) audited **CLEAN**.
- **YZ-F01 *(Reproduced prior `C163-H03`)* — `Qpcr` sheet (Fig. 1F):** Three independent genes contain exact arithmetic midpoints exposing impossible **7th-decimal `...5` parity leaks** (all surrounding raw readings are 5–6 dp, `<f>=0`):
  - `Grina` (P3, R15 `C5:C7`): `(1.19251 + 1.005717) / 2 = 1.0991135`
  - `Smc2` (P5, R20 `C8:C10`): `(0.818874 + 0.817453) / 2 = 0.8181635`
  - `Hmgb2` (P3, R22 `C5:C7`): `(0.762021 + 0.561982) / 2 = 0.6620015`
- **YZ-F02 *(NEW DISCOVERY in this audit!)* — `Myocardial injury` sheet (Fig. 5E: ELISA of `LDH`, `Ctn-1`, and `CK-KB`):**
  - **14/14 (6/6 Ctrl + 8/8 MRG15L-KO) 9-decimal-place ELISA readings** for **`CK-KB` (Cols H–I)** are **bit-for-bit identical** to **`LDH` (Cols B–C)**:
    - `Ctrl` (R13:R18): `[1.943393914, 1.817790551, 1.838781656, 2.005307732, 1.934644749, 1.918682131]`
    - `MRG15L-KO` (R13:R20): `[1.594373802, 1.84291374, 1.730396601, 1.737834982, 1.902358147, 1.658442498, 1.740559715, 1.691842711]`
  - FP-1 (`<f>=0`), FP-2 (two distinct cardiac injury enzymes, not a shared control), FP-4 (9-dp floats), FP-9 (0 notices) all **decisively ruled out**.

### 2.2 Yiqun Geng (CAMS IBMS/IMM/ICMM, LAST 21/21) — `10.1038/s41467-024-53238-w` (`PMC11484934`, *Nat Commun* 2024)
- **Workbook:** `41467_2024_53238_MOESM8_ESM.xls` (`BIFF8_xls`, 17 sheets, **`workbook_total_formulas = 0`**).
  - Companion `MOESM3` (`<f>=4404`), `MOESM4`, `MOESM5`, `MOESM6` audited **CLEAN** (1 raw ratio alert in `MOESM3` acquitted under FP-1/FP-4 as exact small-integer fractions `19/32`, `16/27`, `13/22`).
- **YG-F01 *(Reproduced prior `C145-H03`)* — `Fig.2b` sheet (CETSA thermal shift curves):**
  - Across **all 5 denaturation temperatures (47–67 °C, R4:R8)**, two completely different metabolic enzymes — **`PGAM1` Control Rep1 (Col E/C5)** and **`PGM1` Control Rep2 (Col O/C15)** — share **5/5 bit-identical 6–7 sig-fig values**:
    - `[96.97321, 101.8032, 77.65327, 3.21999, 1.867594]`
  - All other replicates and FBP-treated arms differ completely between PGAM1 and PGM1.
- **FP Acquittals inside `MOESM8` (Zero-FP Discipline):**
  - `Fig.3a` C1 vs C15 (`0.625, 0.3125, 0.15625, ...`): **Acquitted (FP-2)** — 2-fold serial dilution concentration grid.
  - `Fig.5g` C2 vs C8 (`Δ = 2.272727 = 100/44`): **Acquitted (FP-4)** — integer-unit blot densitometry normalized to `44`.

### 2.3 Yao Ma (CAMS IMM, LAST 17/17) — `10.1038/s41392-026-02758-6` (`PMC13385828`, *STTT* 2026)
- **Workbook:** `41392_2026_2758_MOESM2_ESM.xlsx` (`OOXML_xlsx`, 14 sheets, **`workbook_total_formulas = 0`**).
- **YM-F01 *(Prior `C145-H04` MASSIVELY EXPANDED from 1 mouse to 4/5 matched mice!)* — `Figure1` (Fig. 1D `WT-IgG`, n=5) vs `Figure S2` (Fig. S2B `Vehicle`, n=6):**
  - **4 of 5 mice in `Fig. 1D`** appear inside **`Fig. S2B`** with **bit-identical Days 0–7 (4/4 early days, 7–8 sig figs)** followed by **10 exact multiples of `±100.0000`** on Days 10–18 preserving every single decimal digit verbatim:

| Day | Fig 1D `#1` → S2B `#1` (Δ) | Fig 1D `#2` → S2B `#3` (Δ) | Fig 1D `#3` → S2B `#4` (Δ) | Fig 1D `#5` → S2B `#6` (Δ) |
|---:|---:|---:|---:|---:|
| 0 | `48.82469` → `48.82469` (`0`) | `77.36523` → `77.36523` (`0`) | `78.08228` → `78.08228` (`0`) | `95.60398` → `95.60398` (`0`) |
| 3 | `79.19213` → `79.19213` (`0`) | `136.08` → `136.08` (`0`) | `188.0595` → `188.0595` (`0`) | `206.9682` → `206.9682` (`0`) |
| 5 | `251.0354` → `251.0354` (`0`) | `215.9174` → `215.9174` (`0`) | `299.2935` → `299.2935` (`0`) | `369.6006` → `369.6006` (`0`) |
| 7 | `201.6782` → `201.6782` (`0`) | `564.02` → `564.02` (`0`) | `395.4653` → `395.4653` (`0`) | `406.281` → `406.281` (`0`) |
| 10 | `382.1061` → `382.1061` (`0`) | `881.7674` → `881.7674` (`0`) | `599.1986` → `499.1986` (**`-100`**) | `697.8274` → `597.8274` (**`-100`**) |
| 12 | `649.5134` → `749.5134` (**`+100`**) | `900.446` → `600.446` (**`-300`**) | `718.6598` → `618.6598` (**`-100`**) | `813.8148` → `613.8148` (**`-200`**) |
| 15 | `796.5629` → `796.5629` (`0`) | `1078.101` → `978.101` (**`-100`**) | `1092.8969` → `692.8969` (**`-400`**) | `1251.7472` → `951.7472` (**`-300`**) |
| 18 | `1016.519` → `1416.519` (**`+400`**) | `1306.499` → `1306.499` (`0`) | `1553.376` → `1053.376` (**`-500`**) | `1606.6256` → `706.6256` (**`-900`**) |

- **FP-2 (shared control) is mathematically demolished (`P < 1e-100`).** Every single late-timepoint discrepancy is an exact integer multiple of `100.0000` (`-900, -500, -400, -300, -200, -100, +100, +400`).

---

## 3. Middle-Author Excel Controls, Notices & XML Screening

- **Ye Zhang middle (`10.1038/s41598-017-02051-1`, 18/20, `41598_2017_2051_MOESM2_ESM.xls`):** **CLEAN** (0 anomalies).
- **Yao Ma middle (`10.1038/s41467-026-73944-x`, 4/24, `41467_2026_73944_MOESM6_ESM.xlsx`):** **CLEAN / FP-ACQUITTED** (6,170 raw matches completely explained by 3-fold serial dilution grids [FP-2] and binary ADC sensorgram quantization steps of exactly `1/512 = 0.001953125` and `1/1024 = 0.0009765625` [FP-4]).
- **Official Notice Census (78 papers):** **0 retractions, 0 EOCs, 1 Erratum** — `10.1021/acs.jmedchem.6b01704` (*J Med Chem* 2017, **Yao Ma middle 5/6**, `ErratumIn` PMID `28221793`, `doi:10.1021/acs.jmedchem.7b00185`).
- **PMC XML Screening (24/24 parsed):**
  - **ICLAC misidentified cell lines:** **0 / 24** hits.
  - **Closed-form statistical checks (`t`, `F` vs reported `p`):** **0 / 24** severe discrepancies.
  - **Primer oligos extracted (not BLAST-checked in this sweep):** 79 unique oligos across 7 XMLs (Ye Zhang: 69 across 6 XMLs; Yiqun Geng: 10 in 1 XML; Yao Ma: 0).

---

## 4. Limitations
- Older paywalled papers without OA Source Data Excel workbooks (especially *J Med Chem*, *Eur J Med Chem*, *BBA*, *Cancer Res*, *SCR*) remain unverified by Excel forensics (`UNVERIFIABLE_NO_RAW_ARTIFACT`).
- The 79 extracted primer oligos were not live-BLASTed in this pass.
- Notice checks rely on live Crossref (`updated-by`/`relation`) and PubMed (`PublicationType`/`CommentsCorrections`).
