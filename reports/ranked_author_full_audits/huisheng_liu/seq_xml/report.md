# R44 Huisheng Liu (刘会生) — Career Legal OA BLAST & PMC JATS XML Audit

- **Author**: Huisheng Liu (刘会生)
- **ORCID**: `0000-0001-5371-7943` | **OpenAlex**: `A5101467551`
- **Affiliations**: Guangzhou National Laboratory / Bioland Laboratory / Guangzhou Medical University / SCUT / formerly IBP CAS
- **Audit Date**: `2026-12-24`

## Summary Denominators

| Metric | Value |
|---|---|
| Disambiguated works harvested (EuropePMC, 2021–2026) | **42** (`OpenAlex works_count=92`; `/works` API rate-limited) |
| PMCIDs / Full-body PMC JATS XMLs audited | **27 / 27 (100%)** |
| OA supplementary files downloaded & parsed | **35** (incl. *STTT* 2024 `MOESM1_ESM.docx` via Springer CDN) |
| Total oligos audited (XML + supp + *STTT* 2024 docx) | **692** (59 XML + 569 non-motif supp + 64 *STTT* 2024) |
| Primer pairs audited (`supp` + *STTT* 2024) | **142** |
| **Confirmed BLAST L1 papers** | **3** (**2 seeds re-verified + 1 NET-NEW L1**) |
| **ICLAC v14 Table-1 L2 papers** | **0** (1 candidate `CCL3` rejected as chemokine gene collision) |
| **Closed-form math / statcheck L1 papers** | **0** |

## Confirmed BLAST L1 Papers (Live NCBI RefSeq Verified)

### 1. [NET-NEW L1] `PMC12830896` — *Nature Communications* (2025)
- **DOI**: `10.1038/s41467-025-67635-2`
- **Title**: *Restoration of PKM1 improves functional maturation of human stem-cell derived-β cells*
- **Role**: `last_corresponding`
- **Source**: `41467_2025_67635_MOESM9_ESM.xlsx` (`Sheet1`, rows 3–10)
- **Finding**: **5 physically unamplifiable qPCR primer pairs** — byte-for-byte copy (including identical mixed curly/straight quote characters `5‘-...-3'` and `5’-...-3’`!) of ALL 4 unamplifiable pairs from `PMC11283558` (*Nat Commun* 2024), **plus a 5th net-new `MAFB` same-strand pair**:
  1. `PDX1` (`NM_000209.4`): `plus/plus` (0 mm) — `F=CGTCCAGCTGCCTTTCCCAT` (481–500), `R=CGGAACTTTCTATTTAGGATGTGG` (2186–2209)
  2. `NKX6.1` (`NM_006168.3`): `F == R` (0 mm) — `GGGCTCGTTTGGCCTATTCGTT` (1861–1882)
  3. `NGN3` (`NM_020999.4`): `F == R` (0 mm) — `GGCTGTGGGTGCTAAGGGTAAG` (879–900)
  4. `INS` (`NM_000207.3`): `plus/plus` (0 mm) — `F=AGGCCATCAAGCAGATCACT` (29–48), `R=GCAGCCTTTGTGAACCAACAC` (126–146) — **3-paper exact copy**
  5. `MAFB` (`NM_005461.5`): `plus/plus` (0 mm, F also 1.6 kb downstream of R!) — `F=CATAGAGAACGTGGCAGCAA` (2200–2219; live NCBI QBLAST `NM_005461` 20/20 `plus`), `R=CCCGACCGAACAGAAGACA` (608–626)

### 2. [SEED RE-VERIFIED] `PMC11283558` — *Nature Communications* (2024)
- **DOI**: `10.1038/s41467-024-50611-7` | **Role**: `last_corresponding`
- **Source**: `41467_2024_50611_MOESM7_ESM.xlsx` (`Sheet1`, 122 oligos)
- **Confirmed**: All 4 unamplifiable pairs (`PDX1`, `NKX6.1`, `NGN3`, `INS`) reproduced identically to live NCBI RefSeq.

### 3. [SEED RE-VERIFIED] `PMC11039711` — *Signal Transduction and Targeted Therapy* (2024)
- **DOI**: `10.1038/s41392-024-01790-8` | **Role**: `last`
- **Source**: `41392_2024_1790_MOESM1_ESM.docx` (`Table 3`, 64 oligos / 32 pairs)
- **Confirmed**: `h-INS` `SAME_STRAND_PAIR` (`NM_000207.3`, `plus/plus` 0 mm, 29–48 & 126–146) reproduced identically.

## 0% False Positive Exclusions

- **`PMC13718019` (`ICLAC-00381` / `CCL3`)**: Chemokine gene `CCL3` RNA-seq expression, NOT cell line `CCL3`.
- **`PMC12402336` (*EMBO J* 2025, `Human ARHGEF10` -> `ARHGAP10`)**: Benign 2-letter table label typo; `ARHGAP10` appears 6× in Results/Figures right next to `Mouse ARHGAP10`. Middle author (11/20).
- **`PMC9240020` (`LSM7_F`)**: Cloning primer with `HindIII` site (`GCGCAAGCTT...`) self-grouped by parser.
- **`PMC12085581` (`MOESM4` / `MOESM10`)**: HOCOMOCO TF motifs (`ZN740`, `ZN281`, etc.) and valid HGNC aliases (`OCT4=POU5F1`, `P75=NGFR`, `AP2α=TFAP2A`).
- **`PMC13349068` (`β-actin`)**: Valid `ACTB`/`ACTG1` isoform homology.
