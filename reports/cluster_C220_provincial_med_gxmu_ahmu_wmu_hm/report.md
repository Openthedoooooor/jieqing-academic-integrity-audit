# Cluster C220 鈥?4 Provincial Medical Universities Fresh Benchmark (N=80, Zero Pre-Sub)

- **Generated**: `2026-12-21T01:37:22Z`
- **Design**: Zero pre-subtraction, strictly stratified `N=20` distinct last-author PIs per campus (`80` papers total, `80` distinct PIs, `292` Source Data Excel files, `80` PMC JATS XMLs).
- **Post-Hoc Checks**: Prior-cluster DOI/PMID overlap = **`0/80`**; Crossref/PubMed retractions = **`0/80`**; errata = **`0/80`**.
- **Headline Result**: **`1/80 (1.25%)`** verified Hard-Core **Excel L1** (`0.0%` FP), **`0/80 (0.00%)`** true **ICLAC v14** misidentified cell lines, **`3/80`** conservatively graded **L2** (undisclosed shared-control/duplicate supplementary sheet hygiene), **`76/80`** `scanned_clean`.

## Per-Campus Denominators

| Hub | University | Papers | Distinct PIs | Excel Files | Excel L1 (%) | ICLAC L1 | ICLAC L2 | Total L2 | Scanned Clean | Prior Overlap | Retracted |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `GXMU` | Guangxi Medical University | 20 | 20 | 47 | 0 (0.00%) | 0 | 0 | 0 | 20 | 0 | 0 |
| `AHMU` | Anhui Medical University | 20 | 20 | 107 | 0 (0.00%) | 0 | 0 | 2 | 18 | 0 | 0 |
| `WMU` | Wenzhou Medical University | 20 | 20 | 95 | 0 (0.00%) | 0 | 0 | 0 | 20 | 0 | 0 |
| `HMU` | Harbin Medical University (Fresh 2024-2026 Cohort) | 20 | 20 | 43 | 1 (5.00%) | 0 | 0 | 1 | 18 | 0 | 0 |
| **TOTAL** | **4 Provincial Med Univs** | **80** | **80** | **292** | **1 (1.25%)** | **0** | **0** | **3** | **76** | **0** | **0** |

## Verified L1 Finding (0.0% FP)

- **`HMU` 鈥?`PMID=39341821` | `DOI: 10.1038/s41467-024-52739-y` | *Nature Communications* (2024) | Last Author: `Yanjie Lu` (Harbin Medical University)**
  - **File**: `41467_2024_52739_MOESM4_ESM.xlsx` (`<f> = 0` across all 61 sheets; zero reuse/shared-control disclosure in PMC XML).
  - **Evidence 1 (`Figure 1c` vs `Figure 4h`, Col1 mRNA)**: `Ctl` vs `TGF-尾1` (n=6 each) and `NC` vs `oe-ASPP1` (n=6 each) are **12/12 values identical to 8 decimal places** (`0.9681707, 1.06683224, 0.8312379, 0.85460717, 1.44726924, 0.94169602` and `3.14559587, 4.44854434, 5.00487256, 4.57360995, 5.43896949, 5.82934316`; $P < 10^{-50}$) across two completely different experimental perturbations.
  - **Evidence 2 (`Supplementary figure 3c` vs `Supplementary figure 3e`)**: `TGF-尾1+si-ASPP1+si-p53` vs `oe-ASPP1` share **16/17 identical values to 5鈥? decimal places** (with a single inserted row `8.208955` in SFig 3e).
  - **Status**: Unretracted, no erratum found.

## Conservatively Graded L2 Findings (Data Hygiene / Undisclosed Control Reuse)

1. **`HMU` 鈥?`PMID=42014700`** (*Nat Commun* 2026, `Benzhi Cai`): Same-label `Saline`/`MI` control cohorts reused across `Figure4B` and `supplementary Figure3D` without explicit disclosure.
2. **`AHMU` 鈥?`PMID=40148319`** (*Nat Commun* 2025, `Jun Xie`): Partial overlap of same-label control columns across `Figure_S6k`, `Figure_5h`, and `Figure_5d`.
3. **`AHMU` 鈥?`PMID=42893998`** (*Nat Commun* 2026, `Xuesheng Liu`): Identical sub-panel data (`d`, `Open arm time %`) on both `Figure S3` and `Figure S14`.

## False Positives Ruled Out (0.0% FP Discipline)

- **ICLAC v14 numeric FPs (3/3 rejected)**: `GXMU 41521241` (`222 (10.4%)` table count), `GXMU 35501403` (`1.222` MR CI), `WMU 41916969` (`inductor 222, CD43` SMD part code).
- **Excel benign math/unit FPs ruled out**: qPCR `螖CT/螖螖CT/鈭捨斘擟T` (`AHMU 42477078`), `m6A` fraction vs `%` & KEGG `Count` vs `%` (`GXMU 41559043`), `ln` vs `log2` FC (`GXMU 41957356`), distance vs speed over 300s (`AHMU 41484145`), raw counts vs normalized fraction (`WMU 43069274`), KEGG `RichFactor` vs `FoldEnrichment` (`WMU 42988808`, `HMU 41771848`), metabolomics `m/z` (`AHMU 42711296`), genomic `Start/End` (`WMU 41345408`), and 2-fold ELISA standard curve (`HMU 41577987`).
