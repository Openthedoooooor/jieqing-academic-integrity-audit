# Cluster C218 鈥?Zero-Pre-Subtraction Medical Center & MedUniv Refresh Benchmark (`N=80`)

- **Generated:** `2026-12-21T01:21:37Z`
- **Design:** Zero pre-subtraction, stratified `N=20` distinct PIs per hub (`80` OA papers, `222` Source Data Excel files, `80` PMC JATS XMLs).
- **Journals:** *Nature Communications*, *Communications Biology*, *Signal Transduct Target Ther*, *Nature Medicine*.
- **Overlap Audit:** Post-hoc check against `79,972` prior DOIs / `84,738` prior PMIDs (`pre_C191_master` + all `audit_C*` manifests). Zero pre-sub denominators are preserved intact.

## Per-Hub Clean Denominators

| Hub | Years | PI Roles | Scanned Clean | Excel Files | Excel L1 | Excel L1 % | Excel L2 | ICLAC L1 (False STR) | ICLAC L2 | Prior Overlap | Fresh Unseen | Retracted | Erratum |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Anzhen_Xuanwu | 2024-2026 | last_author=2;co_senior_last3=9;co_author=9 | 20 | 40 | **0** | 0.00% | 0 | 0 | 0 | 16 | 4 | 0 | 0 |
| SMU | 2025-2026 | last_author=20 | 20 | 60 | **1** | 5.00% | 0 | 0 | 0 | 17 | 3 | 0 | 1 |
| NJMU | 2025-2026 | last_author=20 | 20 | 53 | **0** | 0.00% | 0 | 0 | 0 | 13 | 7 | 0 | 1 |
| CQMU | 2024-2026 | last_author=20 | 20 | 69 | **1** | 5.00% | 0 | 0 | 0 | 18 | 2 | 0 | 1 |
| **TOTAL** | 2024鈥?026 | 80 distinct PIs | **80** | **222** | **2** | **2.50%** | 0 | 0 | 0 | 64 | 16 | 0 | 3 |

## Verified L1 Hits (`0.0% FP`, Crossref & PubMed Verified CLEAN)

1. **SMU 鈥?`PMID=41951709` (`PMC13234175`, `10.1038/s42003-026-09983-3`, *Commun Biol* 2026, PI: `Jia-Liang Hui`)**
   - **File:** `42003_2026_9983_MOESM3_ESM.xlsx` (`<f>=0` across entire workbook).
   - **Evidence:** `9` `GAPDH_Cq` blocks across Figures 3, 4, 5, and S1 recycle identical hardcoded templates (`[20.0, 20.1, 20.2]` / `[20.0, 20.1, 19.9]`) and exact `卤0.3` / `卤0.05` symmetric triplicates spanning distinct assays (`circPBX1`, `miR-195-5p`, `YAP1`), alongside `56` repeated-digit hand-typed floats (`0.3999`, `3.78888`, `3.5999`, `0.41111`, `0.5555555`, `1.19999`, `1.132222`, `1.233333`) (`P << 1e-50`).
   - **Post-hoc Overlap & Status:** `prior_overlap=True` (`pre_C191_master`); Crossref=`CLEAN`, PubMed=`CLEAN`.

2. **CQMU 鈥?`PMID=42331829` (`PMC13478391`, `10.1038/s41467-026-74731-4`, *Nat Commun* 2026, PI: `Weixian Chen`)**
   - **File:** `41467_2026_74731_MOESM4_ESM.xlsx` (`<f>=0` across entire workbook).
   - **Evidence:** `Figure 4d` (`n=61` consecutive wavelengths) sets `55掳C = ROUND(0.95 脳 35掳C, 5)`: `60/61` exact Python matches, and the lone `1e-5` difference (`wl=191: 13.1783 脳 0.95 = 12.519385 -> 12.51939`) matches Excel round-half-up (**`61/61` exact scaled copies**; ratio mean=`0.94999414`, SD=`2.75e-05`), whereas `45掳C/35掳C` (`[-9.90, 13.20]`) and `65掳C/35掳C` (`[-0.20, 3.18]`) fluctuate naturally (`P << 1e-100`).
   - **Post-hoc Overlap & Status:** `prior_overlap=True` (`pre_C191_master`); Crossref=`CLEAN`, PubMed=`CLEAN`.

## Key Benign False Positives Explicitly Ruled Out (`0.0% FP`)

- NJMU PMID=42203771 (Fig3, Fig. S11): R TukeyHSD post-hoc tables (lwr/upr = diff +/- HSD)
- SMU PMID=42091869 (Fig5i): Kidney area normalization (average / 0.286689 mm2)
- CQMU PMID=43052282 (Fig.1): Echocardiography Teichholz formula (7*D^3/(2.4+D))
- Anzhen_Xuanwu PMID=41530147 (Figure 7): Area unit conversion (595246.519 um2 -> 1 mm2)
- SMU PMID=41986386 (Fig.2a): Control normalization (DNMT3a/beta-actin divided by control 0.859906)
- SMU PMID=42675038 (Figure3g): TF-SNP enrichment ratio (Fraction / background)
- NJMU PMID=42567929 (Fig. 4B): Paternal vs maternal regression SE ratio (shared design matrix)
- CQMU PMID=41298370 (Supplementary Fig. 5e): GO enrichment BgRatio and ExpectedCount
- ICLAC v14 raw numeric/acronym hits (7 total): 222 (ANOVA df/SD/residue), 1483 (cohort N/fraction), AKI (Acute Kidney Injury)
