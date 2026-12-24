**[简体中文](../../具体案例/卞小莹_山东大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Xiaoying Bian (State Key Laboratory of Microbial Technology, Shandong University): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-1356-3211` · **OpenAlex:** `A5036716997` · **Verified Institutional Trajectory:** Helmholtz Institute for Pharmaceutical Research Saarland / Saarland University (HIPS, Rolf Müller group, earlier training) → Helmholtz International Lab for Anti-Infectives / State Key Laboratory of Microbial Technology, Shandong University (Qingdao) · **Disambiguated Primary Corpus:** `142` papers (`159` homonyms purged) · **Last Updated:** 2026-12-24

> **At a Glance:** After strictly purging `159` homonym collisions (including clinical lupus papers, retracted psychology articles, and Qingdao fisheries researcher `Xueqiong Bian`), Xiaoying Bian's disambiguated career bibliography (`n = 142` papers) records **`0` Retractions**, **`0` Expressions of Concern (EOCs)**, and **`2` corrected papers** (**`3` unique notice DOIs**: *Nature Communications* 2024 → 2025 Author Correction `10.1038/s41467-025-56968-7`; *Engineering Microbiology* 2022 → 2023 and 2025 Errata). Across three legally open-access forensic modalities, confirmed anomalies concentrate entirely in the **OOXML Source Data Excel layer**: **`4/5` (`80.0%`)** papers with legally harvested Source Data `.xlsx` workbooks (all corresponding or co-corresponding) exhibit confirmed, formula-free numeric anomalies—**`3/3` (`100.0%`) sole corresponding-last papers** (including a **net-new 2026 *Nature Chemical Biology* discovery**, `10.1038/s41589-026-02413-9`, where the `doxorubicin` positive control shows exact symmetric midpoints across `6/6` cell lines, plus verbatim re-verification of *Nature Communications* 2021 and 2023) and **`1/2` (`50.0%`) co-corresponding papers** (*Nature Communications* 2024, `94/103` independent mutants locked to exact `B/C = 1.24000000`)—alongside **`1/5` (`20.0%`)** verified clean control (*Nature Communications* 2021, `10.1038/s41467-020-20548-8`). By stark contrast, **microbial-safe oligo/primer forensics** (`38` full-body XMLs, `771` oligos) yield **`0/771` (`0.0%`) anomalies** (`5/5` NCBI QBLAST spot-checks on-target), **closed-form statistical checks** (`38` XMLs) yield **`0` errors**, and **legal OA image forensics** (`38` verified identity-pinned S3 OA papers, `792` extracted panels, `32/32` rendered plates visually inspected) yield **`0/38` (`0.0%`) confirmed image duplications**. Two cytotoxicity-panel papers contain **`3` `ICLAC v14` Table-1 misidentified cell-line uses** (*Nat Commun* 2023 `SGC-7901`; *NAR* 2022 `SMMC-7721` and normal hepatic control `LO2`, both without STR profiling).

![Xiaoying Bian Full-Career Three-Modality Research Integrity Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation, Career Trajectory & Official Notice Census

Identity pinning anchored **ORCID `0000-0002-1356-3211`** (`96` DOIs retrieved via the ORCID Public API), EuropePMC, PubMed, and **OpenAlex `A5036716997`** (OpenAlex works pagination was rate-limited on the shared endpoint during collection; coverage was completed via ORCID, EuropePMC, and PubMed). The researcher's verified domain spans **microbial natural products, PKS-NRPS biosynthesis, Red/ET recombineering, and *Burkholderia*/*Myxobacteria* chassis engineering**.

### A. Disambiguation Funnel

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw candidates merged | `301` | ORCID Public API + EuropePMC + PubMed |
| Purged homonyms | `159` | Excluded clinical lupus (`10.1007/s10875-019-00695-4`), retracted psychology (`10.1007/s10803-023-06095-3`), and Yellow Sea Fisheries Research Institute `Xueqiong Bian` (`10.1038/s41597-024-03512-9`) |
| **Retained career papers** | **`142`** | Full trajectory from HIPS Saarland University to State Key Laboratory of Microbial Technology, Shandong University |
| Prior seed retention | **`3/3`** | All three prior *Nature Communications* Source Data papers retained and re-verified |

### B. Official Notice Census (Crossref + PubMed + EuropePMC)

- **Retractions:** **`0`**
- **Expressions of Concern:** **`0`**
- **Unique Corrected Papers:** **`2`** (**`3` unique notice DOIs**)

| Year | Journal | Primary DOI | PMID | Notice History | Unique Notice DOI(s) |
|---|---|---|---|---|---|
| 2024 | *Nature Communications* | `10.1038/s41467-024-54191-4` | `39532871` | Author Correction (2025; PMID `39948095`) | `10.1038/s41467-025-56968-7` |
| 2022 | *Engineering Microbiology* | `10.1016/j.engmic.2021.100007` | `39628616` | **2 Errata** (2023; 2025 PMID `40538710`) | `10.1016/j.engmic.2023.100125`, `10.1016/j.engmic.2025.100195` |

---

## 2. Modality I: OA Source Data Excel OOXML Forensics (`4/5` Flagged, `1/5` Clean Control)

Five papers carried legally harvested Source Data `.xlsx` workbooks (all corresponding or co-corresponding; two legacy *Frontiers in Plant Science* 2016 `.XLS` links were outside OOXML parsing scope). Raw inspection of `xl/worksheets/*.xml` `<v>` and `<f>` elements confirms severe formula-free numeric anomalies in **`4/5` (`80.0%`)** papers:

| Authorship Role | Papers Audited | Confirmed Severe | Clean Control | Flagged Rate |
|---|---:|---:|---:|---:|
| **Sole corresponding last (`corresponding_last`)** | `3` | **`3`** | `0` | **`100.0%`** |
| **Co-corresponding (`co_corresponding`)** | `2` | **`1`** | `1` | **`50.0%`** |
| Middle author (`middle`) | `0` | `0` | `0` | — |
| **Total** | **`5`** | **`4`** | **`1`** | **`80.0%`** |

### A. Net-New Discovery — *Nature Chemical Biology* 2026 (`10.1038/s41589-026-02413-9` | PMID `43224019`)

- **Role:** `8/8` (**sole corresponding last**)
- **Workbook / Sheet:** `41589_2026_2413_MOESM6_ESM.xlsx` → `Cytotoxicity screening` (**`<f>=0`** across entire sheet)
- **Finding (exact symmetric midpoints, `P ≈ 6.9×10⁻¹¹`):** The positive control **`doxorubicin`** block (`E46:J48`) across **`6/6` independent cell lines** is strictly sorted ascending (`R46 < R47 < R48`) AND satisfies exact **`R47 = (R46 + R48)/2` to IEEE floating-point precision (`err = 0`)**:

| Cell Line (Range) | `R46` (Low) | `R47` (Exact Midpoint) | `R48` (High) | Exact Half-Width (`±Δ`) |
|---|---:|---:|---:|---:|
| `HepG2` (`E46:E48`) | `0.69` | **`1.23`** | `1.77` | `±0.54` |
| `ACHN` (`F46:F48`) | `0.57` | **`0.98`** | `1.39` | `±0.41` |
| `H1299` (`G46:G48`) | `1.51` | **`1.63`** | `1.75` | `±0.12` |
| `HT-29` (`H46:H48`) | `1.18` | **`1.71`** | `2.24` | `±0.53` |
| `AGS` (`I46:I48`) | `0.73` | **`0.96`** | `1.19` | `±0.23` |
| `AC-16` (`J46:J48`) | `0.46` | **`0.53`** | `0.60` | `±0.07` |

> **Fair attribution note:** Unlike *Nat Commun* 2021 (`DC5` unsorted `.xx5` half-steps), all six columns in `E46:J48` are strictly sorted ascending (`R46 < R47 < R48`), which is mathematically consistent with either synthetic midpoint generation or accidental backfill of `[mean − SD, mean, mean + SD]` into three replicate rows. Either way, they do not represent three independent raw replicate measurements (in contrast to unsorted raw replicates in `R03:R36` on the same sheet). Two benign traps were cleared: `MOESM5` `Comparative proteomics data` (`D2:D105 == F2:F105`, duplicate plotting column `P-VALUE` vs `P-VALUE(plot)`) and `MOESM6` `Swarming motility test` (day headers `1..7` and discrete `0.1`-cm ruler measurements).

### B. Verbatim Re-Verification of Three Prior *Nature Communications* Findings

1. ***Nature Communications* 2021 (`10.1038/s41467-021-24645-0` | PMID `34301933` | `16/16` sole corresponding last)**
   - Workbook / Sheet: `41467_2021_24645_MOESM7_ESM.xlsx` → `growth curve-Fig. 2a, 3a` (block **`<f>=0`**, sheet summary `<f>=15`).
   - Finding (exact symmetric midpoints, `P < 10⁻¹⁸`):
     - Strain **`DC5`** (`R23:R25`): **`14/14` consecutive timepoints** satisfy `R23 = (R24 + R25)/2` to exact IEEE precision; sample (`C..G`): `(0.731, 0.774, 0.688)`, `(0.975, 1.02, 0.93)`, `(1.16, 1.22, 1.10)`, `(1.695, 1.74, 1.65)`, `(1.835, 1.86, 1.81)`.
     - Strain **`DT8`** (`R63:R65`): **`7/14` timepoints** satisfy exact symmetric midpoints; sample: `C=(0.754, 0.757, 0.76)`, `E=(5.44, 5.48, 5.52)`, `F=(7.61, 7.72, 7.83)`, `G=(10.04, 9.96, 9.88)`, `I=(10.42, 10.46, 10.5)`.

2. ***Nature Communications* 2023 (`10.1038/s41467-023-42387-z` | PMID `37857663` | `11/11` sole corresponding last)**
   - Workbook / Sheet: `41467_2023_42387_MOESM6_ESM.xlsx` → `Fig.5, Fig.S30` (block **`<f>=0`**, sheet summary `<f>=51`).
   - Finding (affine ratio synthesis, `P < 10⁻²⁵`): Independent mutants share locked 7-significant-figure inter-replicate ratios:
     - `RzmA* M1` (`A5:C5`): `470.4439, 465.5388, 468.5998` → `r2/r1 = 0.9895735`, `r3/r1 = 0.9960801`
     - `RzmA* M2` (`E5:G5`): `708.4999, 701.1126, 705.7226` → `r2/r1 = 0.9895733`, `r3/r1 = 0.9960800`
     - `HolA M6` (`E14:G14`): `140.0398, 130.3509, 135.5453` → `r2/r1 = 0.9308132`, `r3/r1 = 0.9679056`
     - `HolA M7` (`I14:K14`): `46.67993, 43.45029, 45.18176` → `r2/r1 = 0.9308131`, `r3/r1 = 0.9679055`
     - `HolA M8` (`M14:O14`): `54.61552, 50.83684, 52.86266` → `r2/r1 = 0.9308131`, `r3/r1 = 0.9679055`

3. ***Nature Communications* 2024 (`10.1038/s41467-024-54191-4` | PMID `39532871` | `11/12` co-corresponding | Corrected 2025)**
   - Workbook / Sheet: `41467_2024_54191_MOESM7_ESM.xlsx` → `fig.7` (**`<f>=0`**).
   - Finding (partial constant-ratio lock, `P < 10⁻¹⁰⁰`): In `B4:C106` (`Malonyl-CoA` vs `Glidobactins`), **`94/103` independent mutants** satisfy exact **`B/C = 1.24000000`** (`C/B = 0.80645161`), e.g., `R4` (`2.45242574 / 1.97776269 = 1.24000000`), `R5` (`2.274430804 / 1.8342184 = 1.23999999`), `R6` (`2.1028886 / 1.69587791 = 1.24000000`), `R7` (`2.3007114 / 1.85541242 = 1.24000000`), `R8` (`1.98542197 / 1.60114675 = 1.24000000`).
   - Meanwhile, **`9/103` mutants** deviate substantially (`R46: 1.480×`, `R48: 1.416×`, `R61: 1.383×`, `R67: 1.417×`, `R71: 1.339×`, `R76: 1.855×`), ruling out a benign uniform unit conversion.

### C. Verified Clean Control (`1/5 = 20.0%`)

| Year | Journal | DOI | PMID | Role | Scope & Verdict |
|---|---|---|---|---|---|
| 2021 | *Nature Communications* | `10.1038/s41467-020-20548-8` | `33436600` | `11/11` (co-corresponding) | **`4` `.xlsx` workbooks, `12` sheets, `<f>=0` — Verified Clean Control** |

---

## 3. Modality II: Microbial-Safe Oligo, ICLAC Cell-Line & JATS XML Forensics

Across **`38` legally downloaded PMC JATS full-body XMLs** and **`8` direct OA publisher supplementary `.xlsx` workbooks** (*Nature Communications* × 6, *eLife* × 2), a microbial-safe zero-false-positive protocol was applied:

| Dimension | Denominator | Confirmed Verdict | Notes & Benign Exclusions |
|---|---:|---:|---|
| Microbial oligos / primers (`15–120 nt`) | **`771`** (`755` supp `.xlsx` + `16` XML) | **`0` anomalies (`100%` clean)** | `0` `F == R` pairs; NCBI QBLAST spot-check **`5/5` on-target** |
| Closed-form math / statcheck | **`38` XMLs** | **`0` errors** | No APA `t/F/χ²/r` or `OR/HR/RR` CI tables reported |
| `ICLAC v14` **Table-1** cell lines | **`38` XMLs** (`10` mention mammalian lines) | **`2` papers / `3` uses** | See details below; no STR profiling reported |
| `ICLAC v14` **Table-2** advisory | `38` XMLs | `1` advisory note | `PMC10574677` (`BT-20`, authentic stocks exist; excluded from Table-1 count) |

### A. Benign Oligo Exclusions & QBLAST Spot-Check

- **Nested domain-truncation construct excluded:** In `PMC10587159` (`41467_2023_42387_MOESM5_ESM.xlsx`, sheet `primer`), `ET28b-gdnCsAT-A` (row 57) and `28b-gdnA1T1-primer-A` (row 59) share an identical `63 nt` reverse primer because they are nested domain-truncation constructs (`Cs-A-T` vs `A1-T1`) of the same `gdn` NRPS gene cloned into `pET-28b(+)` with distinct forward primers.
- **Complementary mutagenic pair excluded:** In `PMC3950717` (*NAR* 2014, `10.1093/nar/gkt1339`), `gryA1`/`gyrA2` (`88 nt`) are intentional reverse-complement dsDNA mutagenic oligos for *E. coli* `gyrA462` seamless recombineering.
- **NCBI QBLAST (`core_nt`) spot-check (`5/5` passed):** `gyrA1` & `gyrA2` (*E. coli* genome, `E = 1e-29`, 95% with intentional mutations); `BACccdB-amp1` (synthetic vector, `E = 2e-09`, 98%); `PMC3880125 inline_1` (*Lyngbya majuscula* lyngbyatoxin BGC, `E = 5e-10`, 100%); `inline_2` (bacterial genome, 100%).

### B. Cytotoxicity-Panel `ICLAC v14` Table-1 Misidentified Cell-Line Notes (`2` Papers / `3` Uses)

1. **`PMC10587159`** (*Nature Communications* 2023, `10.1038/s41467-023-42387-z`)
   - **`SGC-7901`** (`ICLAC-00577`, `CVCL_0520`, **Table 1**, no authentic stock exists; misidentified as **`HeLa`** `CVCL_0030`). Authentication cites *"morphology and gene/protein expression"* only — **no STR profiling**.
2. **`PMC8860599`** (*Nucleic Acids Research* 2022, `10.1093/nar/gkab1076`)
   - **`SMMC-7721`** (`ICLAC-00554`, `CVCL_0534`, **Table 1**, no authentic stock exists; misidentified as **`HeLa`** `CVCL_0030`).
   - **`LO2` (alias of `L-02`)** (`ICLAC-00575`, `CVCL_6926`, **Table 1**, no authentic stock exists; misidentified as **`HeLa`** `CVCL_0030`), used as a normal human hepatic selectivity control (`IC50 > 400 μM`). No STR, authentication, or mycoplasma statement reported.

> **False-positive exclusions:** `BT-20` (`PMC10574677`, *Molecules* 2023, `10.3390/molecules28196937`) appears in `ICLAC v14` **Table 2** (authentic stocks exist; advisory only). Tokens `ACN` (acetonitrile HPLC solvent) and `wish` (English verb) were strictly excluded.

---

## 4. Modality III: Legal OA Image Forensics (`38/38` Clean, `0` Duplications)

Strictly using legal open-access routes (direct AWS S3 `pmc-oa-opendata` native figures; **zero** paywall bypasses; `3` paywalled/403 items skipped), **`38` verified identity-pinned OA papers** were screened visually (while `3` papers flagged as homonyms during plate review were purged: `10.3389/fnmol.2022.822129`, `10.3389/fped.2021.800677`, and `10.1002/jsfa.11645`).

- **Extraction & matching scale:** **`792` panels** extracted (`244` native S3 figures + `548` atomic sub-panels); **`10,022` exhaustive intra-paper pairs** (`0` papers exceeded the 250-panel cap) and **`2,000` cross-paper BoVW (`k=256`) + pHash shortlisted pairs** (capped from `3,817`).
- **Zero unrendered misses:** Verified `0` unrendered exact-SHA or high-confidence photographic candidates (`inliers ≥ 50`, `NCC ≥ 0.90`, `photo ≥ 0.50`).
- **Visual adjudication (`32/32` plates inspected):**
  - **Plates #01–#12 (Cross-paper):** All `12` were degenerate SIFT affine matches (`NCC = 0.000`) between completely unrelated micrographs, agarose gels, chemical structures, bar charts, or docking renders.
  - **Plates #13–#32 (Intra-paper):** All `20` were legitimate templates or distinct data figures (comparative COG bar charts, BGC arrow diagrams, plasmid and CRISPR locus schematics, distinct flow cytometry plots, disk-diffusion plates with different inhibition halos, sequence-similarity heatmaps, and explicitly repeated control bars `H7029-1`/`H7029-2`).
- **Outcome:** **`0/38` (`100.0%`) confirmed image duplications**.

---

## 5. Scope, Fairness & Deliverables

All evidence derives exclusively from legally accessible public records and open-access files (ORCID, PubMed, Crossref, PMC OA S3, and HTTP-200 publisher OA supplements), with zero paywall bypasses, explicit separation of sole corresponding-last versus co-corresponding authorship roles, fair disclosure of the `[mean − SD, mean, mean + SD]` backfill possibility for the sorted *Nature Chemical Biology* 2026 doxorubicin block, no rejected benign image plates copied into `figures/`, no PDFs archived, and no personal contact details included.

- **Chart:** [fig1_career_and_audit_profile_en.png](figures/fig1_career_and_audit_profile_en.png) (300-DPI four-panel summary)
- **Chinese Dossier:** [README.md](../../具体案例/卞小莹_山东大学/README.md) · [fig1_career_and_audit_profile.png](../../具体案例/卞小莹_山东大学/figures/fig1_career_and_audit_profile.png)
