# Modality 1 Audit Report — Rank 84: Shuai Chen (陈帅)

- **Canonical Identity**: Shuai Chen (陈帅), Professor, Model Animal Research Center / Medical School, Nanjing University / Nanjing Drum Tower Hospital (earlier: University of Dundee, MRC Protein Phosphorylation Unit, 2006–2011).
- **ORCID**: `0000-0002-8511-911X` (employments verified; `0` works listed directly on ORCID record)
- **OpenAlex**: `A5100396687` (HTTP 200, 86 raw works, 3,406 citations — heavily polluted by homonym institutions, purged via strict affiliation/co-author/ORCID anchoring)
- **Known Seeds**: `10.1038/s41467-022-31735-0` (retained, `corresponding_last 14/14`), `10.1038/s41467-025-65141-z` (retained, `co_corresponding 8/9`)

## 1. Strict Homonym-Purged Career Disambiguation

`Shuai Chen` is an extremely common Chinese name:
- Broad PubMed `"Chen, Shuai"[Author]`: **1,744** hits
- Broad EuropePMC `AUTH:"Shuai Chen"`: **1,947** hits
- Fetched PubMed XML candidate pool: **723** records
- **Exact `Shuai Chen` homonyms purged inside fetched pool**: **178** (e.g., Nanjing University of Chinese Medicine radiology/orthopaedics, NJU State Key Lab of Coordination Chemistry organic chemistry/photocatalysis including `10.1038/s41467-023-44097-y`, NJUST/NUAA/NUIST engineering, Fujian Medical Univ, Yangzhou Univ, Xiamen Univ, Shanghai Jiao Tong Univ, etc.)
- **Clean kept total (deduplicated)**: **67** (**66 primary works** + **1 official notice record**)
  - Era breakdown (primary): `Dundee_MRC_era` = **10**, `NJU_MARC_PI_era` = **56**
  - Role breakdown (primary): `corresponding_last` = **24**, `co_corresponding` = **10**, `first` = **4**, `middle` = **28**

## 2. Full-Career Official Notices (Crossref + PubMed + EuropePMC)

- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **5**

| Target DOI | Notice DOI | Type | Date | Journal | Author Role |
|---|---|---|---|---|---|
| `10.1016/j.cmet.2015.04.003` | `10.1016/j.cmet.2015.05.001` | Erratum | 2015 | Cell Metab | middle (10/13) |
| `10.1016/j.molcel.2022.10.030` | `10.1016/j.molcel.2024.02.012` | Erratum | 2024-05-01 | Molecular cell | middle (17/22) |
| `10.1038/s41467-022-31992-z` | `10.1038/s41467-022-33574-5` | Author Correction | 2022-10-10 | Nature communications | corresponding_last (15/15) |
| `10.4049/jimmunol.1800115` | `10.4049/jimmunol.1900198` | Erratum | 2019-03-27 | Journal of immunology (Baltimore, Md. : 1950) | middle (6/7) |
| `10.1161/circresaha.118.313916` | `10.1161/res.0000000000000312` | Correction | 2019-12-05 | Circulation research | corresponding_last (13/13) |

> Note: Two PLoS `new_version` entries (`10.1371/journal.pbio.3001522`, `10.1371/journal.pgen.1009488`) are routine publisher versioning records, not errata/corrections. A TCM *Phytomedicine* corrigendum (`10.1016/j.phymed.2026.158500`) belongs to a *Nanjing University of Chinese Medicine* homonym and was purged.

## 3. Legal OA Source Data Excel OOXML Forensics

- **Total DOIs scanned**: 14 Nature Portfolio, 7 Springer, 3 PLoS, 1 legacy EMBO Press
- **Downloaded archives/workbooks**: 32 (46 total `.xlsx`/`.xls` files unpacked & audited across **11 DOIs**)
- **Summary verdicts**:
  - **`CONFIRMED_L1`**: **0**
  - **`QUALIFIED_L2`**: **1** (`10.1038/s41467-020-18565-8`, new non-seed discovery, `co_corresponding 16/17`)
  - **`AUDITED_CLEAN`**: **10** (including both seed papers `10.1038/s41467-022-31735-0` and `10.1038/s41467-025-65141-z`)

### Verified Finding (`QUALIFIED_L2` — Non-Fabricated Formula Denominator Error)
- **Paper**: `10.1038/s41467-020-18565-8` (*Nature Communications*, 2020, *"CD36 facilitates fatty acid uptake by dynamic palmitoylation-regulated endocytosis"*, `co_corresponding 16/17`)
- **File / Sheet**: `41467_2020_18565_MOESM9_ESM.zip::Figure 7.xlsx` -> sheet `Fig. 7a`
- **Issue**: In the `WT treated with DMSO` group (`Rows 5–16`, `n = 12` cells; Mean uses `=AVERAGEA(C5:C16)..G5:G16` and `TTEST` uses `D5:D16` vs `L5:L13`), all **5 `SEM` formulas** (`C18:G18`) hardcode `/SQRT(13)` instead of `/SQRT(12)`:
  - `C18`: `=STDEV(C5:C16)/SQRT(13)` (cached `0`, true `0`)
  - `D18`: `=STDEV(D5:D16)/SQRT(13)` (cached `0.06915`, true `0.07197`, ~3.92% underestimate)
  - `E18`: `=STDEV(E5:E16)/SQRT(13)` (cached `0.13879`, true `0.14446`, ~3.92% underestimate)
  - `F18`: `=STDEV(F5:F16)/SQRT(13)` (cached `0.16253`, true `0.16916`, ~3.92% underestimate)
  - `G18`: `=STDEV(G5:G16)/SQRT(13)` (cached `0.16836`, true `0.17523`, ~3.92% underestimate)
- **Cross-check**: All other groups on `Fig. 7a` (`WT+PP2`: `n=9` `/SQRT(9)`; `Cd36-/-+DMSO`: `n=8` `/SQRT(8)`; `Cd36-/-+PP2`: `n=8` `/SQRT(8)`) and all other 14 Excel workbooks in `MOESM9_ESM.zip` have **0** `STDEV/SQRT` mismatches.
- **Fair Attribution**: Reproducible unintentional off-by-one spreadsheet formula denominator error (`SQRT(13)` vs `SQRT(12)`). Zero indication of data fabrication or manipulation.

### Benign Export Artifacts Cleared (0% FP Enforcement)
- **`10.1038/s41467-022-31735-0` (Seed #1, `corresponding_last 14/14`)**: `MOESM3_ESM.xlsx` (`proteinGroups.txt`) has `133` `#DIV/0!` cells (`=G<Response [200]>/F<Response [200]>` where basal intensity = `0`); `MOESM5_ESM.xlsx` (RNA-seq) has `5` `#NAME?` cells (`F5:F9`, raw `-inf` imported as formula `=-inf`). Both are classic benign proteomics/RNA-seq export artifacts. -> **`AUDITED_CLEAN`**.
- **`10.1038/s41589-023-01355-w` (`middle 11/14`)**: `40,478` static `#N/A` cells in `MOESM2_ESM.xlsx` and `3` static `#VALUE!` cells in `MOESM8/MOESM9` (`0` formulas). -> **`AUDITED_CLEAN`**.
- **`10.1038/s41467-026-78642-2` (`middle 13/15`)**: `1` stray formula `F3!P4 = R22/P3` pointing to empty `R22` (`0`). -> **`AUDITED_CLEAN`**.
