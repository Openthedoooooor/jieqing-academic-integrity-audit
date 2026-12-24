# Rank 108 — Jiang Wei Wu (`吴江维`) Full-Career & Source Data Excel OOXML Audit (Modality 1)

- **Official Verified Identity**: **吴江维 (Jiang Wei Wu)**, Professor, College of Animal Science and Technology, Northwest A&F University (西北农林科技大学动物科技学院); PhD (2006–2011 NWAFU, joint training at Université de Montréal 2008–2011); Research Associate/Postdoc at Université de Montréal (2011–2016); Professor at NWAFU (2016–present).
- **Identifiers**: ORCID `0000-0002-6183-6368` | OpenAlex `A5108608848` (profile `works_count = 53`).
- **Disambiguation**: Strict rejection of `Jiawei Wu` / `Jianwei Wu` / `Jingwei Wu` / `Junwei Wu` and unanchored initials (`171` homonyms/outliers rejected).

## 1. Career Denominators, Era & Role Breakdown

- **Verified Career Total**: **`46`** PubMed-indexed records (`9` `ORCID_EXACT`, `37` `FULLNAME_EXACT`), `23` with PMCID.
- **Era Breakdown**: `NWAFU_China`: **`40`** | `Canada_US`: **`6`**
- **Authorship Role Breakdown**:
  - `last_corresponding`: **`23`**
  - `co_corresponding_middle`: **`2`**
  - `second_last`: **`7`**
  - `first`: **`6`**
  - `middle`: **`8`**

## 2. Official Notices Audit (PubMed XML + Crossref)

- **Retracted Primary Article (`1`)**: `PMID 20683642` / `10.1007/s11010-010-0558-7` (*Mol Cell Biochem* 2010, `"SOCS3 inhibits insulin signaling in porcine primary adipocytes."`, `second_last`, `NWAFU_China`) — retracted by Retraction Note `PMID 37946014` / `10.1007/s11010-023-04894-x` (2024).
- **Erratum / Corrigendum (`1`)**: `PMID 38056430` / `10.1016/j.cmet.2023.11.003` (*Cell Metab* 2023, `"GDF15 is a major determinant of ketogenic diet-induced weight loss."`, `last_corresponding`, `NWAFU_China`) — erratum `PMID 38325339` / `10.1016/j.cmet.2024.01.004` (2024).
- **Unflagged / Clean Official Status**: **`43`** records (including all 5 Priority Investigation Excel papers below).

## 3. Legal OA Source Data Excel OOXML Forensics (`9` papers, `28` workbooks)

- **Probed OA/PMCID Papers**: `23` (via legal PMC E-utilities XML + PMC `/bin/` + PLOS/Nature/Springer direct OA; HTML stubs cleanly skipped).
- **Papers with Harvested Excel Workbooks**: **`9`** (`28` workbooks total).
- **Exact Clean Denominators**: **`4/9` CLEAN**, **`5/9` Priority Investigation** (**`3` confirmed seed/master-ledger papers + `2` net-new papers**, ALL 5/5 `last_corresponding`, `NWAFU_China`, currently `CLEAN` official status).

> **Note on Calibrated Forensic Language**: Without lab notebooks, raw instrument files, and author responses, these findings document reproducible quantitative anomalies warranting priority investigation rather than confirmed intent.

| Status | Year | Journal | DOI | Role | Workbook (wb `<f>` / target `<f>`) | Summary of Verified Quantitative Anomaly |
|---|---|---|---|---|---|---|
| **SEED** | 2026 | *PLoS Biol* | `10.1371/journal.pbio.3003581` | `last_corresponding` | `s009.xlsx` (`0` / `0`) | Constant-ratio scaling (`k = 0.480417`, `r = 1.000000`, `n = 50` each) between `Fig. 5B` (`Vector`/`OPTN`) and `S3B Fig` (`Dex`/`Vector`). |
| **SEED** | 2026 | *PLoS Biol* | `10.1371/journal.pbio.3004061` | `last_corresponding` | `Fig._4.xlsx` (`0` / `0`) | `6/6` consecutive rows in `Fig. 4I` (`FGR`: `B5:B10` vs `B11:B16`) shifted by exact `-0.001100`. Benign `Fig. 1`/`S10` replots excluded. |
| **MASTER** | 2026 | *PLoS Genet* | `10.1371/journal.pgen.1012329` | `last_corresponding` | `s013.xlsx` (`0` / `0`) | Multi-figure integer shifts across `Fig 1`/`Fig 2`/`Fig 6`/`Fig S8` (`+100`, `-100`, `+200`, `-150`, and 10/10 heterogeneous integer shifts). |
| **NET-NEW** | 2021 | *PLoS Genet* | `10.1371/journal.pgen.1009891` | `last_corresponding` | `s021.xlsx` (`879` / `0`) | `Fig 4G` (`dpm/mg protein`): all `12/12` values in Row 18 equal Row 17 + exact `+0.310000`, and all `12/12` in Row 19 equal Row 17 + exact `+0.248000` across both `Control siRNA` and `ASGR1 siRNA`; live formula in `R20` (`=_xlfn.T.TEST(B20:G20,K20:O20,2,2)`) also omits `J20`. `Fig 4O` (`Dil-LDL Uptake`): exact same `+0.310000`/`+0.248000` shifts in `Control siRNA` and `+1.910000`/`+1.648000` in `ASGR1 siRNA`. |
| **NET-NEW** | 2020 | *PLoS Biol* | `10.1371/journal.pbio.3000688` | `last_corresponding` | `s018.xlsx` (`2395` / `0`) | `Fig6J and K` (`BAT` vs `iWAT`): `UA(PTU)` replicate #6 is bit-for-bit identical across all `6/6` genes (`P3:P8` vs `P11:P16`) and `Vehicle(PTU)` replicate #6 across `3/6` genes (`H6:H8` vs `H14:H16`), while replicates #1–#5 differ completely. |
| **CLEAN** | 2021 | *PLoS Genet* | `10.1371/journal.pgen.1009862` | `second_last` | `s013.xlsx` (`1447` / `0`) | Automated qPCR alerts rejected as benign 3-housekeeping-gene normalization (`GAPDH`/`18S`/`Actin`). |
| **CLEAN** | 2022 | *PLoS Biol* | `10.1371/journal.pbio.3001619` | `last_corresponding` | `s011.xlsx` | No anomalies detected. |
| **CLEAN** | 2022 | *PLoS Biol* | `10.1371/journal.pbio.3001517` | `last_corresponding` | `s025.xlsx` | No anomalies detected. |
| **CLEAN** | 2017 | *PLoS Genet* | `10.1371/journal.pgen.1007110` | `last_corresponding` | `s003.xlsx` | No anomalies detected. |
