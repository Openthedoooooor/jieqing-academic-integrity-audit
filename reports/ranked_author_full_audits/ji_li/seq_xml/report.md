# Batch 8 #3 鈥?R38 Ji Li (鏉庡悏) Full-Career Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Audit

- **Author**: Ji Li (鏉庡悏)
- **ORCID**: `0000-0003-0931-5562` | **OpenAlex**: `A5089118003`
- **Anchor**: Department of Dermatology / Hunan Key Laboratory of Aging Biology, Xiangya Hospital, Central South University (Changsha, China)
- **Master Ledger Seeds (3 L1)**: `10.1002/ctm2.1660` (BLAST), `10.1038/s41467-024-50970-1` (Excel), `10.1038/s41467-026-70153-4` (Excel)

## Summary Metrics

| Metric | Value |
|---|---:|
| Verified career corpus (pre-XML API manifest) | `470` |
| Purged homonyms (API `417` + XML non-`Ji Li` `94` + post-hoc plant `2`) | **`513`** |
| **Verified Ji Li PMC JATS XML denominator** | **`147`** |
| Springer/Nature/BMC direct ESM files downloaded | **`94/97`** |
| Oligo instances / unique sequences audited (`blastn-short`) | **`706` / `543`** |
| **Confirmed BLAST L1 papers** | **`2` (`1` seed + `1` NET-NEW)** |
| **ICLAC Table 1 L2 papers (unauthenticated)** | **`1`** (co-authored) |
| **Closed-form log-CI math anomaly papers** | **`1`** (last author) |
| Statcheck `t`/`F`/`chi2` reporting errors | `0` |

## 1. Confirmed BLAST L1 Findings

### 1A. NET-NEW BLAST L1 鈥?`10.1038/s41467-023-39761-2` (`PMC10319783`, *Nature Communications* 2023)
- **Title**: *Whole genome sequencing identifies genetic variants associated with neurogenic inflammation in rosacea*
- **Attribution**: **Ji Li is last/senior author** (`ORCID 0000-0003-0931-5562`, Xiangya Hospital, CSU). This is the **3rd distinct *Nature Communications* paper** of Ji Li with a primary-data integrity defect (alongside Excel seeds `10.1038/s41467-024-50970-1` and `10.1038/s41467-026-70153-4`).
- **Source**: `41467_2023_39761_MOESM8_ESM.xlsx` (*Supplementary Data 5. qPCR primers*)
- **Exact duplicate copy-paste wrong-gene pair**:
  - `R32: Human-NGF-F` = `CTGAGCCCCATCTGAAGCC` (19 nt) 鈥?**identical** to `R34: Human-ADM2-F`
  - `R33: Human-NGF-R` = `CAGCACTGCGTGTAGACCAG` (20 nt) 鈥?**identical** to `R35: Human-ADM2-R`
- **Local `blastn-short` vs RefSeq `hg38_rna_chrM`**:
  - `CTGAGCCCCATCTGAAGCC`: **`19/19 (0 mm)`** 鈫?`Homo sapiens ADM2` (`NM_001369882.1:818-836`, `NM_001253845.2:745-763`); **`0` hits to `NGF`**.
  - `CAGCACTGCGTGTAGACCAG`: **`20/20 (0 mm)`** 鈫?`Homo sapiens ADM2` (`NM_001369882.1:929-910`, `NM_001253845.2:856-837`); **`0` hits to `NGF`**.
- **Paper claim**: Main text explicitly lists **both** `NGF` and `ADM2` as distinct neuropeptides measured in the same qPCR panel.

### 1B. Master Ledger Seed Retained 鈥?`10.1002/ctm2.1660` (`PMC11103130`, *Clin Transl Med* 2024)
- Master ledger (`sweep_seq_2021_2024_gapfill`) confirmed `IL1A` F/R 鈫?`23/23 (0 mm)` exact match to human `IL6` (zero match to `IL1A`) and mouse `Ccnd1` R inside Intron 4 (`0` spliced mRNA match).
- Fresh re-download of `CTM2-14-e1660-s001.docx` from `pmc.ncbi.nlm.nih.gov` was gated by reCAPTCHA (strictly **not** bypassed; stub deleted).

## 2. ICLAC v14 Table 1 Cell Line Audit (L2)

- **`10.1038/s42003-021-02906-4` (`PMC8668973`, *Communications Biology* 2021)** 鈥?*A small-molecule compound D6 overcomes EGFR-T790M-mediated resistance in non-small cell lung cancer*
  - Uses **`LO2`** (orthographic variant of `L-02` / `HL-7702`, **ICLAC Table 1 HeLa-contaminated, no authentic stock known**) experimentally as a supposed *"noncancerous"* toxicity control, claimed obtained from ATCC, with **no STR authentication** reported.
  - **Fair attribution**: Co-authored collaboration (Ji Li, Dept. of Dermatology, Xiangya Hospital, CSU, late co-author; senior/corresponding lab Baohua Liu, Shenzhen University).

## 3. Closed-Form Clinical Math Audit

- **`10.1007/s13555-021-00605-w` (`PMC8611165`, *Dermatology and Therapy* 2021)** 鈥?*Clinical Features and Risk Factors for Nasal Rosacea: A Hospital-Based Retrospective Study* (**Ji Li last/senior author**)
  - In Table *"Odds ratios of non-nasal, intermediate and nasal rosacea compared with controls"* (and verbatim in Results text):
    - `Overweight or obese (nasal)`: **`aOR = 3.19 (95% CI 1.86, 11.79)`** 鈫?geometric mean `4.683`, log-distance ratio **`2.42脳`**
    - `Alcohol use (nasal)`: **`aOR = 1.58 (95% CI 1.22, 5.40)`** 鈫?geometric mean `2.567`, log-distance ratio **`4.75脳`**
    - `Overweight or obese (intermediate)`: `aOR = 1.39 (95% CI 0.89, 1.77)` 鈫?geometric mean `1.255`, ratio `1.84脳`
  - Sibling rows in the exact same table are symmetric Wald log-CIs to `卤0.01` (e.g., `Male nasal: 2.39 [1.14, 4.99]`, ratio `1.01脳`; `Male non-nasal: 0.47 [0.35, 0.63]`, ratio `1.01脳`; `Male intermediate: 0.27 [0.18, 0.41]`, ratio `1.03脳`). Flagged as `L2_MATH_ANOMALY` pending raw regression output (cannot exclude typo or profile-likelihood CI without source data).
- Statcheck `t`/`F`/`chi2` errors across `147` XMLs: **`0`**.

## 4. Anti-False-Positive & Hygiene Verification

- All `20` XML wrong-gene candidates cleared as valid gene aliases/Unicode symbols (`ASK-1`鈫抈MAP3K5`, `B7-H4`鈫抈VTCN1`, `hENT1`鈫抈SLC29A1`, `GSK3伪`鈫抈GSK3A`, `hBCL-XL`鈫抈BCL2L1`, `hSurvivin`鈫抈BIRC5`, `SPCA1`鈫抈ATP2C1`, `MHC I`鈫抈H2-K1`, `Caspase1`鈫抈CASP1`).
- ESM aliases cleared including `hKGF`鈫抈FGF7` (`PMC13062005` `MOESM21`), `hNCAM`鈫抈NCAM1`, `hECAD`鈫抈CDH1`, `hPACAP`鈫抈ADCYAP1`, `hCGRP伪/尾`鈫抈CALCA/CALCB`.
- `pmc.ncbi.nlm.nih.gov/articles/instance/.../bin/` reCAPTCHA stubs deleted (no bypass attempted).
- Compact deliverables only; zero raw XMLs/PDFs synced locally; zero PII included.
