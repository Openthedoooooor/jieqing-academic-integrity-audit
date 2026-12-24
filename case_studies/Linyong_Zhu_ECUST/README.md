**[简体中文](../../具体案例/朱麟勇_华东理工大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Linyong Zhu (East China University of Science and Technology / Shanghai Jiao Tong University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-0398-7213` · **OpenAlex:** `A5006050211` · **Verified Institutional Trajectory:** Technical Institute of Physics and Chemistry, CAS (`1999–2009`) → Washington State University (`2005–2012`) → East China University of Science and Technology (ECUST, `2009–2025`; State Key Laboratory of Bioreactor Engineering, `2014–2025`) → Shanghai Jiao Tong University (SJTU, `2021–2026`) · **Disambiguated Primary Corpus:** `168` papers (`6` homonyms / unattributed records purged; `99` senior/corresponding roles) · **Last Updated:** 2026-12-24

> **At a Glance:** After stripping out `6` homonym or unattributed records (including `1` Taizhou chemical-company patent homonym), Linyong Zhu's disambiguated primary corpus (`n = 168` papers) shows **`0` retractions**, **`0` expressions of concern (EOCs)**, and **`5` official errata/corrections**. Across three legally open-access forensic modalities, confirmed anomalies concentrate strictly in the **Source Data Excel OOXML layer**: among **`13` Springer Nature papers (`69` `.xlsx` workbooks)**, **`4/13` (`30.8%`)** exhibit formula-free (`<f>=0`) verbatim numeric cloning—exclusively in **corresponding or last-author papers (`4/9`)**—comprising **`2` net-new severe discoveries** (*Nature Methods* 2023 `48/48` exact 10-sig-digit block copy in `Figure 1g`, `P < 1e-200`; *Nature Communications* 2025 `5/5` exact 3-decimal rebleeding clone between Rabbit 1 and Rabbit 5 in `Supplementary fig 18c`, `P < 1e-12`) and **`2` re-verified prior findings** (*Nature Communications* 2019 `25` cloned 5-decimal cells across three cardiac biomarkers; *Nature Communications* 2021 `63` exact `lag=21` periodic cycle duplicates). One additional paper (*Nature Methods* 2026) is calibrated as a **qualified secondary watch item** because the shared `LSSmO` reference fluorophore spectrum was excluded as benign. Overall, **`8/13` (`61.5%`) Excel papers audited clean** (`4/9` senior clean + `4/4` middle clean). By contrast, **oligo BLAST & PMC JATS XML forensics** (`33` full-body XMLs, `24` endogenous mammalian oligos) found **`0` wrong-gene BLAST hits** (`100%` target-verified) and **`1` structural `F == R` identical `GAPDH` primer pair** in a **middle co-author (`9/10`)** paper (*Stem Cells Int* 2018, `PMC5932483`), plus `3` conservative `U-87 MG` lineage notes (`0` classic HeLa-contaminated lines) and **`0` closed-form math/statcheck errors**. In **legal OA image forensics** (`27` papers / `1,182` panels / **`38/38` plates visually inspected**), the outcome is **`0/27` (`100.0%` clean)**.

![Linyong Zhu Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Career Trajectory & Official Notice Census

Identity disambiguation anchored **ORCID `0000-0002-0398-7213`** and **OpenAlex `A5006050211`**, cross-checked against PubMed, Europe PMC, and Crossref records to trace a single researcher moving continuously across TIPC-CAS (`1999–2009`), Washington State University (`2005–2012`), ECUST (`2009–2025`), and SJTU (`2021–2026`).

### A. Disambiguation Funnel & Authorship Roles

| Metric | Count | Notes / Verification Basis |
|---|---:|---|
| Disambiguated retained career papers | **`168`** | Continuous 1999–2026 career profile (snapshot note: sequence/XML merged corpus = `170`; image research-article denominator = `141`) |
| Purged homonyms / unattributed records | **`6`** | `1` confirmed industrial homonym (*Taizhou Repow Chemical & Material Institute*, 2005 epoxy resin curing agent) + `5` unattributed/erratum records lacking parsed author names |
| — `corresponding_last` | **`79`** | `47.0%` of retained corpus |
| — `co_corresponding` | **`20`** | `11.9%` of retained corpus (**`99` senior/corresponding roles = `58.9%`**) |
| — `first` | **`9`** | `5.4%` of retained corpus |
| — `middle` | **`60`** | `35.7%` of retained corpus |

### B. Official Notices Sweep (Crossref + PubMed + Europe PMC)

Comprehensive polling across Crossref, PubMed, and Europe PMC identifies **`0` retractions**, **`0` expressions of concern**, and **`5` errata/corrections** (`18` linked notice rows):

| Year | Journal | Primary DOI / PMID | Notice Type | Official Notice DOI / Citation |
|---|---|---|---|---|
| 2017 | *Nature Methods* | `10.1038/nmeth.4306` | Erratum | `10.1038/nmeth0917-928b` |
| 2020 | *Developmental Cell* | `10.1016/j.devcel.2020.02.017` | Erratum | `10.1016/j.devcel.2026.09.013` (PMID `42858750`) |
| 2023 | *Chemical Communications* | `10.1039/d2cc05677a` | Correction | `10.1039/d3cc90186f` (PMID `37249565`) |
| 2024 | *Nature Chemical Biology* | `10.1038/s41589-024-01629-x` | Author Correction | `10.1038/s41589-025-01892-6` (PMID `40155717`) |
| 2014 | *Advanced Materials* | `10.1002/adma.201306061` (PMID `24652710`) | ErratumIn | *Adv Mater.* 2014 Aug 6;26(29):4919 |

---

## 2. Modality I: Source Data Excel OOXML Forensics (`13` Papers / `69` `.xlsx` Workbooks)

| Cohort | Total with Source Data | Confirmed Severe Findings | Qualified Watch Item | Audited Clean |
|---|---:|---:|---:|---:|
| **All papers** | **`13`** | **`4`** (`2` re-verified + **`2` net-new**) | **`1`** | **`8` (`61.5%`)** |
| **Corresponding / Last (`corresponding_last` + `co_corresponding`)** | **`9`** | **`4`** | **`1`** | **`4` (`44.4%`)** |
| **Middle author** | **`4`** | **`0`** | **`0`** | **`4` (`100.0%`)** |

### A. Net-New Severe Findings (`2` Papers; Formula-Free Hard-Coded Values)

1. **Net-New #1 — *Nature Methods* 2023 (`10.1038/s41592-023-01997-7`, `co_corresponding`)**
   - **File & Sheet:** `41592_2023_1997_MOESM7_ESM.xlsx` → `Figure 1g` (**`0` formulas**)
   - **Mechanism:** Inside single-cell fluorescence column `C` (`NBSI` / `Clivia`, independent cells `No.1–No.100`), **`C4:C51` (`No.1–48`) is a `48/48` exact verbatim 10-sig-digit copy of `C55:C102` (`No.52–99`, `P < 1e-200`)**, while the parallel `Mock`/`Chili` control columns `D–H` are **`0/48` identical** across those exact same rows.
   - **Exact Cell Proofs:**
     - Sample verbatim pairs: `C4==C55` (`2013.795699`), `C5==C56` (`2169.310976`), `C6==C57` (`1646.063415`), `C7==C58` (`1969.807018`), `C8==C59` (`730.2340426`), `C9==C60` (`383.8888889`), `C10==C61` (`591.5245902`), `C50==C101` (`913.6`), `C51==C102` (`1637.766169`).
     - Plus a 49th float-equivalent match: `C54` (`No.51`: `1315.040404`) vs `C103` (`No.100`: `1315.0404040404`).

2. **Net-New #2 — *Nature Communications* 2025 (`10.1038/s41467-025-58204-8`, `corresponding_last`)**
   - **File & Sheet:** `41467_2025_58204_MOESM10_ESM.xlsx` → `Supplementary figure 18` (**`0` formulas**)
   - **Mechanism:** In `Supplementary figure 18c` (`Surgicel` control block, rows `17–24`; note `BICMs` rows `5–15` are distinct), **`5/5` non-zero exact 3-decimal rebleeding values** are cloned verbatim between **Rabbit 1 (`col L`)** and **Rabbit 5 (`col P`)** at identical timepoints (`P < 1e-12`):

| Timepoint | Rabbit 1 (`col L`) | Rabbit 5 (`col P`) | Exact Verbatim Value |
|---|---|---|---|
| `T = 0 min` | `L18` | `P18` | **`1.618`** |
| `T = 15 min` | `L21` | `P21` | **`10.299`** |
| `T = 20 min` | `L22` | `P22` | **`0.131`** |
| `T = 25 min` | `L23` | `P23` | **`19.024`** |
| `T = 30 min` | `L24` | `P24` | **`2.632`** |

### B. Re-Verified Prior Findings (`2` Papers; Formula-Free)

3. **Re-Verified #1 — *Nature Communications* 2019 (`10.1038/s41467-019-10004-7`, `co_corresponding`)**
   - **File & Sheets:** `41467_2019_10004_MOESM12_ESM.xlsx` → `Figure 5` and `Figure S6` (**`0` formulas**)
   - **Exact Cell Proofs:** `Figure 5` shows **`25` verbatim 5-decimal cloned cells** across three distinct biomarkers—`BNP` (rows `9–13`), `cTn-T` (rows `30–34`), and `LDH` (rows `37–41`) (`N9:O13 == N30:O34 == N37:O41`; `P30:P34 == P37:P41`; e.g., `1178.08397`, `1364.21039`, `1112.26773`, `1788.78694`, `1347.57874`, `P < 1e-100`). `Figure S6` additionally shows a `3/3` cross-group clone between `GelMA/HA-NB` (`I13:I15`) and `GelMA/LAP` (`J13:J15`: `5.6179`, `5.61784`, `3.74532`).

4. **Re-Verified #2 — *Nature Communications* 2021 (`10.1038/s41467-021-21964-0`, `co_corresponding`)**
   - **File & Sheet:** `41467_2021_21964_MOESM3_ESM.xlsx` → `Figure3A` (**`0` formulas**)
   - **Exact Cell Proofs:** **`63` exact `lag=21` periodic cycle duplicates** in `col D` (`2.5% HA-NB/HA-CDH+6%PL`, `P < 1e-80`), e.g., `D22==D43` (`5.621`), `D23==D44` (`5.677`), `D24==D45` (`5.644`), `D25==D46` (`5.589`), `D26==D47` (`5.566`), `D27==D48` (`5.677`), `D29==D50` (`5.544`), `D30==D51` (`5.589`), `D31==D52` (`5.533`).

### C. Nuanced Calibration — Qualified Secondary Watch Item (`1` Paper)

- ***Nature Methods* 2026 (`10.1038/s41592-026-03061-6`, `corresponding_last`, `14` `.xlsx` files, `0` formulas):** The largest raw automated match (`Figure 5a!E3:E142 [LSSmO-Em]` == `Figure 5c!F3:F142 [LSSmO]`) was **strictly excluded as a benign shared `LSSmO` fluorophore reference spectrum** re-plotted across panels. Rather than inflating confirmed counts, this paper is retained as a **qualified secondary watch item** pending separate targeted verification of symmetric-midpoint patterns.

### D. Audited Clean Controls & Benign Exclusions (`8/13 = 61.5%`)

| Year | Journal | DOI | Role | Rationale for Clean Verdict |
|---|---|---|---|---|
| 2021 | *Nature Communications* | `10.1038/s41467-021-20913-1` | `middle` | `Fig. 4j` vs `Suppl. Fig. 13b` explicitly labeled shared `Dark` control re-plotted |
| 2024 | *Nature Chemical Biology* | `10.1038/s41589-024-01629-x` | `co_corresponding` | `SFig 10c`: 9,996 cells span only 37 discrete quantized foci/ratio bins |
| 2024 | *Nature Chemical Biology* | `10.1038/s41589-024-01633-1` | `co_corresponding` | Legitimate Excel normalization formulas (`<f>`) and detector baseline floor (`-1.38122`) |
| 2023 | *Nature Materials* | `10.1038/s41563-023-01648-4` | `corresponding_last` | Discrete instrument quantization steps (`0.00234`, `0.00196`) in force/modulus curves |
| 2026 | *Nature Communications* | `10.1038/s41467-026-78658-8` | `middle` | Fluorescence spectrum `0.00001` ADC quantization step |
| 2022 | *Nature Biotechnology* | `10.1038/s41587-021-01112-1` | `middle` | Zero automated hits |
| 2021 | *Nature Chemical Biology* | `10.1038/s41589-021-00884-6` | `co_corresponding` | Zero automated hits (`1,954` live Excel formulas) |
| 2026 | *Nature Protocols* | `10.1038/s41596-026-01343-z` | `middle` | Zero automated hits |

---

## 3. Modality II: Oligo BLAST & PMC JATS XML Forensics (`33` Full-Body XMLs)

Domain guardrails tailored for fluorescent biosensors, optogenetics, synthetic biology, and biomaterials excluded `4` non-endogenous sequences (bacterial `16S rRNA` `338F`, `SP6` promoter, `SV40` terminator, and `PGK-neo` cassette) prior to mammalian BLAST verification.

| Audit Metric | Outcome |
|---|---:|
| PMCIDs resolved / XMLs downloaded | `36` / `36` (**`33` full-body JATS XMLs**, `3` stubs) |
| 15–60 nt oligo occurrences extracted | `33` (`27` unique; `4` synthetic/vector/bacterial excluded) |
| Endogenous mammalian oligos verified (NCBI QBLAST + Ensembl) | **`24`** (`23` unique sequences) |
| **Confirmed wrong-gene BLAST hits** | **`0` (`100%` target-verified)** |
| **Confirmed structural error (`F == R` identical pair)** | **`1`** (`PMC5932483`, **middle co-author `9/10`**) |
| **ICLAC v14 cell-line audit** | **`0`** classic HeLa-contaminated lines; **`3`** conservative `U-87 MG` lineage notes |
| **Closed-form math / statcheck / clinical CI flags** | **`0 / 0`** (no applicable tests found in corpus) |

- **Structural `F == R` Primer Pair (Fairly Separated Middle Co-Author):** In *Stem Cells International* 2018 (`PMC5932483` / `10.1155/2018/7061898`), Table 1 lists **identical** Forward and Reverse sequences for **`GAPDH`** (`532 bp`): `5′-GGAGTTGCTGTTGAAGTCGCA-3′`. Ensembl REST maps this oligo to mouse *Gapdh* (`ENSMUST00000484841`, minus strand, pos `915`), showing the Reverse primer was pasted verbatim into the Forward row. The other 3 primer pairs (`Aggrecan`, `Col2a1`, `Sox-9`) are verified on-target. *Fair attribution:* Linyong Zhu is a **non-corresponding middle co-author (`9th of 10`; `Qiang Zhou*` corresponding)**.
- **Verified On-Target Endogenous Oligos:** `PMC10560847` (human `MT-ND1`, `HBB`), `PMC10701361` (rat `Arg1`, `Mrc1`, cross-species `GAPDH`), `PMC5555402` (human `NADK` and `G6PD` shRNAs #1/#2), `PMC5932483` (`Aggrecan`, `Col2a1`, `Sox-9`), and `PMC7323873` (mouse `Terc` `mTRWtF` / canonical `mTRR`).
- **`U-87 MG` Lineage Notes (`ICLAC-00535` / `CVCL_0022`; non-misconduct):** `PMC10264356` (*Cell Discovery* 2023), `PMC7840992` (*Nature Communications* 2021, middle `7/10`), and `PMC4427571` (*Cell Metabolism* 2015, middle `15/20`, pre-2016 re-characterization).

---

## 4. Modality III: Legal OA Image Forensics (`27` Papers / `1,182` Panels / `38/38` Plates Clean)

Strictly using legal open-access sources (`24` AWS S3 `pmc-oa-opendata` native lossless figure packs = `178` native figures, `1` S3 OA PDF, `2` publisher HTTP-200 OA PDFs), **`27 / 141` (`19.1%`)** research articles were harvested legally; the remaining **`114 / 141` (`80.9%`)** were paywalled, HTTP-403 gated, HTML-only, or without OA links and remain explicitly outside legal visual coverage (zero bypasses).

- **Pairwise Screening Scale:** **`1,182` raw panels** (`1,136` valid SIFT panels `≥ 12` keypoints) checked across **`30,179`** exhaustive intra-paper pairs (`7` skipped `IoA ≥ 0.35`) and **`2,000`** bounded cross-paper BoVW+pHash verified pairs (from `5,258` raw pool) → `653` candidate hits (`651` intra, `2` cross).
- **Visual Verification (`38/38` rendered plates inspected):** **`0/27` (`100.0%` clean)** confirmed image duplications or undisclosed reuses.
  - **Key benign exclusions:**
    - *Science Advances* 2026 (`PMC13626041`, Plate 09): Caption-verified reuse of the representative STED-FLIM Control cell (`Fig. 3`, p. 6) as the example input in the `Fig. 4A` (p. 7) VGG16-UNet demultiplexing **workflow diagram**.
    - *Nature Chemical Biology* 2024 (`PMC11511665`, Plate 20): Structural comparison of **two distinct RNA binding pockets** (`A30/G67/C29/G24/C69/A68/U23` in Extended Data Fig. 14 vs `A15/G76/C14/G9/C78/A77/U8` in Fig. 6).
    - Cross-paper Plates 01–02: Unrelated modalities (fluorescence microscopy vs TEM micrograph; solubility scatter plot vs cell viability bar chart).
    - Remaining `34` plates: Graphical abstract / Scheme 1 reuses, publisher summary graphics, schematic icons, and distinct bar/line plot templates.

---

## 5. Scope, Fairness & Deliverables

All findings rest strictly on public bibliographic records and legally accessible open-access supplements, XMLs, and figures, with zero paywall bypasses, clear separation of senior/corresponding versus middle co-author roles, zero rejected benign plates copied into `figures/`, and zero personal contact information.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/朱麟勇_华东理工大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/朱麟勇_华东理工大学/figures/fig1_career_and_audit_profile.png)
