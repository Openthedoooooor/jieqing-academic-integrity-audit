# Batch 9 #4 — R44 Huisheng Liu (刘会生): Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit

## 1. Author Identity & Disambiguation
- **Canonical Name**: Huisheng Liu (刘会生)
- **ORCID**: `0000-0001-5371-7943`
- **OpenAlex ID**: `A5101467551`
- **Affiliations**: Guangzhou National Laboratory / Bioland Laboratory / Guangzhou Medical University / SCUT / formerly Institute of Biophysics, CAS (Tao Xu lab)
- **Retained Career Works**: **64 papers** (52 OA, 52 PMC)
- **Purged Homonyms**: **56 papers** (39 negative affiliation — primarily Lanzhou veterinary virologist publishing on foot-and-mouth disease / African swine fever virus + Xinjiang hospital endocrinology homonym; 17 unrelated name-only hits)
- **Authorship Role Split (64 retained)**: `corresponding_last` = 15, `co_corresponding` = 3, `last_non_corr` = 8, `first` = 1, `middle` = 37
- **Seed Retention & Role Verification (3/3 retained)**:
  - `10.1038/s41392-024-01790-8` (*STTT* 2024): `corresponding_last` (18/18) — BLAST-only seed; 0 published `.xlsx` Source Data
  - `10.1038/s41467-024-50611-7` (*Nat Commun* 2024): `corresponding_last` (12/12) — Excel + BLAST seed
  - `10.1038/s41467-025-59735-w` (*Nat Commun* 2025): `co_corresponding` (24/25) — Excel seed

## 2. Official Notices Sweep (Crossref + PubMed XML + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrigenda / Author Corrections / Errata**: **0**
- *(Benign preprint link)*: `10.7554/elife.105199` carries a PubMed `UpdateOf` link to its bioRxiv preprint `10.1101/2024.08.12.607578`.

## 3. Legal OA Source Data Excel OOXML Audit Denominators
| Stratum | `total_with_source_data` | `.xlsx` Files | `confirmed_l1` | `qualified_l2` | `audited_clean` |
|---|---:|---:|---:|---:|---:|
| **Corresponding / Co-corresponding** | 4 | 27 | **2** | 0 | 2 |
| **Middle** | 3 | 28 | **0** | 0 | 3 |
| **Total** | **7** | **55** | **2** | **0** | **5** |

Total sheets parsed via raw OOXML: **308 sheets**, **6,539 `<f>` formula tags**.

## 4. Confirmed Hard L1 Proof (Cell-Level Verbatim)

### 4.1 `10.1038/s41467-024-50611-7` (*Nature Communications* 2024, `corresponding_last` 12/12)
File: `41467_2024_50611_MOESM10_ESM.xlsx`
1. **`Fig. 1` (Seed Reproduced — Live Hardcoded Constant-Offset qPCR `Cq` Formulas)**:
   - **173** live arithmetic constant-offset formulas (out of `<f>=209`).
   - Top offsets: `-0.335` (n=13), `+0.5` (n=12), `-0.5324` (n=12), `-1.2` (n=12), `-0.2254` (n=12), `-1.3` (n=12), `+0.142` (n=12), `-1.253` (n=12), `+0.157` (n=12), `-2.334` (n=12).
   - Verbatim cells: `BY3: =CB3+0.5` (`25.0852967745911 → 25.5852967745911`), `CE3: =CB3-0.5324` (`25.0852967745911 → 24.552896774591101`), `BY4: =CB4+0.5`, `CE4: =CB4-0.5324`, `BY5: =CB5+0.5`, `CE5: =CB5-0.5324`.
2. **`Fig. 2` (NEWLY DISCOVERED — Value-Level Constant-Offset Lock Across Independent Batches)**:
   - **125** hardcoded qPCR `Cq` values generating `Batch 82B S5D3` directly from `Batch 88 S5D3` by subtracting **`-1.053` exactly to 12–13 decimal places**:
     - `M->T`: **42/91** pairs (`log10P = -231.03`), e.g. `M31=23.6335535239831 → T31=22.580553523983099`, `M32=23.6116162334094 → T32=22.558616233409399`.
     - `N->U`: **41/89** pairs (`log10P = -224.69`), e.g. `N32=22.966900549769701 → U32=21.9139005497697`.
     - `O->V`: **42/69** pairs (`log10P = -231.03`), e.g. `O31=24.150556402070499 → V31=23.097556402070499`.
3. **`Fig. 3` (NEWLY DISCOVERED — Value-Level Constant-Offset Lock in Raw `Cq` Rows R177–R207)**:
   - `D->Z`: `-0.385` (**9/15**, `log10P = -44.30`), e.g. `D177=28.219739768772001 → Z177=27.834739768772`.
   - `E->AA`: `-0.445` (**9/15**, `log10P = -44.30`), e.g. `E177=31.974478052729999 → AA177=31.529478052729999`.
   - `G->AB`: `-1.024` (**7/15**, `log10P = -32.19`), e.g. `G177=24.026561765692399 → AB177=23.002561765692398`.
   - `G->AC`: `-0.834` (**10/15**, `log10P = -50.52`), e.g. `G177=24.026561765692399 → AC177=23.1925617656924`.
   - `AB->AC`: `+0.19` (6/30) and `-0.232` (6/30) to 13 decimal places.

### 4.2 `10.1038/s41467-025-59735-w` (*Nature Communications* 2025, `co_corresponding` 24/25)
File: `41467_2025_59735_MOESM14_ESM.xlsx`
- **`Figure 3e` (Seed Reproduced — Value-Level Constant-Offset Lock, dual-luciferase assay)**:
  - **10/12** replicates satisfy `EC2 (col E) == EC1 (col B) - 3.100` EXACTLY to all 3 decimal places (`log10P = -19.03`, exact binomial `P < 10^-27`):
    `B3=4.756→E3=1.656`, `B4=4.625→E4=1.525`, `B6=5.064→E6=1.964`, `B7=4.756→E7=1.656`, `B8=5.454→E8=2.354`, `B9=5.525→E9=2.425`, `B10=5.154→E10=2.054`, `B11=5.625→E11=2.525`, `B13=4.956→E13=1.856`, `B14=5.041→E14=1.941`.

## 5. Audited Clean Papers & False-Positive Eliminations (5/7 Clean)
- `10.1038/s41467-026-75663-9` (*Nat Commun* 2026, `corresponding_last`, 2 files): `Sup.Fig.1` rheology curves quantized to transducer step `q = 0.01248408 Pa`. **CLEAN**.
- `10.1038/s41467-025-67635-2` (*Nat Commun* 2025, `corresponding_last`, 10 files): Seurat scRNA-seq DEG (`p_val` vs 3-decimal `pct.1/pct.2`) and GSEA `pvalue`/`p.adjust` tables. **CLEAN**.
- `10.1038/s42255-023-00962-0` (*Nat Metab* 2024, `middle`, 16 files): Integer-fraction quantization of islet counts (`k/15`, `k/19`, `k/9`), frame timestamp offset, Voronoi area mean/SEM near zero. **CLEAN**.
- `10.1038/s41467-024-49684-1` (*Nat Commun* 2024, `middle`, 9 files): Seurat scRNA-seq DEG tables. **CLEAN**.
- `10.1038/s41467-022-31282-8` (*Nat Commun* 2022, `middle`, 3 files): Zero raw anomalies. **CLEAN**.
