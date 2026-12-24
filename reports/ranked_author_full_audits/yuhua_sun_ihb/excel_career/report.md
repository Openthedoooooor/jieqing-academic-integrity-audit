# Modality 1 Audit Report — Yuhua Sun (孙玉华, IHB CAS)

- **Rank**: 139 (`overall_rank 141` in CSV)
- **ORCID**: `0000-0001-7902-9022` | **OpenAlex**: `A5056919239`
- **Primary Affiliation**: Institute of Hydrobiology, Chinese Academy of Sciences (IHB CAS), Wuhan, China
- **Verified Education (ORCID)**: Sichuan University (Bachelor); Wuhan University (Doctor)
- **Verified Career Eras (ORCID + PubMed XML)**:
  1. Max Planck Institute for Developmental Biology, Tübingen, Germany (2007–2008) — `1` paper
  2. University of Georgia, Athens, US (Postdoc, 2008–2015) — `7` papers
  3. Institute of Hydrobiology, CAS, Wuhan, China (PI, 2018–2026) — `20` papers

## 1. Career Disambiguation & Clean Denominators
- **Total Verified Peer-Reviewed Corpus**: **`28` papers** (`2009–2026`: `26` PubMed-indexed + `2` non-PubMed ORCID *Water Biology and Security* papers).
- **Authorship Role Split**: `20` `corresponding_last`, `2` `first`, `6` `middle`.
- **Purged Homonyms**: **`217` PubMed candidates purged**:
  - `28` `Yonghua Sun` (`孙永华`, IHB CAS zebrafish/China Zebrafish Resource Center PI — same institute, different researcher!)
  - `5` `Y H Sun` (Zuoyan Zhu group, IHB CAS 2000–2008 — distinct researcher!)
  - `1` unverified 2002 Wuhan University Chinese-language record without DOI (`PMID:12561225`)
  - `183` unrelated `Yuhua Sun` / `Yu-Hua Sun` homonyms across physics, chemistry, hematology, and other institutions.

## 2. Official Journal Notices (Live PubMed & Crossref)
- **Retractions**: `0`
- **Expressions of Concern**: `0`
- **Errata / Corrigenda**: `0`

## 3. Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)
- **Papers with S3 Excel/archive supplements**: `12` PMCIDs (`7` papers / `34` workbooks unpacked & scanned completely; `5` larger files timed out on the low-bandwidth S3 tunnel and are listed transparently below).
- **Seed Reproduction**: **`2/2` reproduced — BOTH remain 🔴 Priority Investigation (`L1`)**.
- **Net-New Excel Findings**: **`0` new L1**, **`0` new L2** (`5/5` scanned net-new papers clean).

### Seed 1 — `PMC7293280` (*Nature Communications* 2020, `10.1038/s41467-020-16799-0`) — 🔴 `L1` Priority Investigation
- **Workbook**: `41467_2020_16799_MOESM4_ESM.xlsx` (`46` sheets; `workbook_total_formulas = 63`).
- **83 exact IEEE-754 `n=2 → n=3` symmetric midpoint triplets** (`error <= 5e-14`) across `6` sheets:
  - `Figure 1e`: `23` (`12` hardcoded `<f>=None`, `11` live `<f>AVERAGE(...)</f>`)
  - `Figure 1h`: `36` (`36` hardcoded `<f>=None`, `0` formulas)
  - `Figure 2c`: `4` (`4` hardcoded `<f>=None`)
  - `Figure 2g`: `12` (`12` hardcoded `<f>=None`)
  - `Figure 4e`: `5` (`5` hardcoded `<f>=None`)
  - `Figure s2a`: `3` (`1` hardcoded `<f>=None`, `2` live `<f>AVERAGE(...)</f>`)
- **SourceData-Statcheck (`Figure 1e`, rows `11–16`)**: Live `AVERAGE()` synthetic 3rd replicates feed directly into `_xlfn.T.TEST(C11:C13,C14:C16,2,2)`, flipping **`3/5`** comparisons from significant (`P < 0.05`) to non-significant (`P > 0.05`):
  - `Adnp`: Excel `n=3` `P = 1.65e-5` → true `n=2` `P = 0.00496` (**301.1×** inflation)
  - `Nestin`: Excel `n=3` `P = 0.00591` → true `n=2` `P = 0.0907` (**NS**, **15.3×**)
  - `Pax6`: Excel `n=3` `P = 0.000712` → true `n=2` `P = 0.0323` (**45.3×**)
  - `T`: Excel `n=3` `P = 0.0151` → true `n=2` `P = 0.1428` (**NS**, **9.4×**)
  - `Gsc`: Excel `n=3` `P = 0.0381` → true `n=2` `P = 0.2206` (**NS**, **5.8×**)
- **Exact `-2.0000000000000` constant-offset decimal-tail lock & cross-gene clone (`Figure s2a`)**:
  - `Sox1` (`O2:O4`, `control-D0`) vs `Foxd3` (`P2:P4`, `control-D0`): exact `-2.0000000000000` preserving 13 decimal places (`37.3737295118538 → 35.3737295118538`; `37.4208446662259 → 35.4208446662259`; `37.3972870890398 → 35.3972870890398 [F=AVERAGE(P2:P3)]`).
  - `Sox1` (`O5:O7`, `Adnp-/--D0`) vs `Foxd3` (`P5:P7`, `Adnp-/--D0`): bit-identical 12–13 dp clone across two distinct genes (`36.876685400413`, `36.3792636318381`, `36.8827978941157`).

### Seed 2 — `PMC13549621` (*eLife* 2026, `10.7554/elife.108272`) — 🔴 `L1` Priority Investigation
- **`14` Source Data workbooks scanned** (`workbook_total_formulas = 0`, `0` comments).
- **High-precision exact midpoints (`err = 0.0000000000000`)**:
  - `Figure 2C` `A5:A7` (`dmrt1`, `25℃`): `0.79465`, `1.01263`, `1.23061` (exact 5-dp midpoint)
  - `Figure 2C` `B5:B7` (`dmrt1`, `33℃`): `5.40886`, `4.59760`, `6.22012` (exact 5-dp midpoint)
  - `Figure 2C` `H11:H13` (`trpm7`, `33℃`): `0.49884`, `0.54928`, `0.59972` (exact 5-dp midpoint)
  - `Figure 3B` `A21:A23` (`sox9a`, `25℃+DMSO`, `n=5`): `0.97990`, `1.00150`, `1.02310` (exact 4-dp midpoint)
- **Guardrail #5 precision segregation**: `13` additional exact midpoints on 2-decimal-place rounded values (e.g., `Figure 3-figure supplement 1D`, `Figure 4C/D`, `Figure 6`) are segregated as lower-precision observations rather than escalated to `L1`.

### Net-New Scanned Papers (Clean)
- `PMC4618451` (*Stem Cell Reports* 2015, `3` workbooks, UGA middle author) — **CLEAN** (Chr `8/18` ratio = benign FP).
- `PMC9161502` (*Molecular Autism* 2022, `8/9` workbooks) — **CLEAN** (overlapping IP-MS protein table = benign FP #8).
- `PMC10778729` (*Int J Mol Sci* 2023, `1` workbook) — **CLEAN**.
- `PMC11718004` (*Communications Biology* 2025, `4/6` workbooks) — **CLEAN** (scRNA-seq `1e-9` P-values = benign FP).
- `PMC12859677` (*J Mol Cell Biol* 2026, `3` files) — **CLEAN**.

### Transparently Logged S3 Timeout Skips
The following `5` large files exceeded the R2 low-bandwidth AWS S3 transfer timeout:
- `PMC11718004/42003_2025_7455_MOESM3_ESM.xls` (`13,777 KB`)
- `PMC11718004/42003_2025_7455_MOESM7_ESM.xlsx` (`9,654 KB`)
- `PMC8421482/42003_2021_2571_MOESM4_ESM.xlsx` (`16,562 KB`)
- `PMC9161502/13229_2022_502_MOESM5_ESM.xlsx` (`14,734 KB`)
- `PMC9180834/ijms-23-05861-s001.zip` (`11,068 KB`)

## 4. Calibrated Forensic Statement & Privacy Hygiene
- Consistent with Guardrail #6, these findings establish **reproducible quantitative anomalies and Priority Investigation tiers** from publicly accessible Source Data XMLs; definitive intent attribution requires original raw instrument files, lab notebooks, and author responses.
- Programmatically verified: **`0` home-directory path leaks**, **`0` raw email leaks**, **`0` third-party Excel `docProps/core.xml` usernames**.
