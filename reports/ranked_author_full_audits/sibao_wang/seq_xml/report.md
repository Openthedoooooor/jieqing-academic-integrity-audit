# Sibao Wang (王四宝) — Full-Career Legal OA Oligo & PMC JATS XML Audit

- **Author**: Sibao Wang (王四宝)
- **ORCID**: `0000-0002-5880-0815`
- **OpenAlex**: `A5012376501`
- **Canonical Affiliation**: CAS Key Laboratory of Insect Developmental and Evolutionary Biology, CEMPS / SIPPE, Chinese Academy of Sciences, Shanghai (earlier Johns Hopkins Malaria Research Institute)
- **Non-Mammalian Guardrail**: Strictly enforced. Mosquito (*Anopheles*, *Aedes*, *Culex*), *Plasmodium*, bacterial (16S / *Serratia* / *Chromobacterium*), and fungal (*Beauveria* / *Metarhizium*) oligos were **never** flagged against human/mouse RefSeq.

## 1. Denominator Summary

| Metric | Count |
|---|---:|
| Identity-pinned career corpus (ORCID + OpenAlex + EuropePMC) | **92** |
| Homonyms purged | 16 |
| Papers with PMCID | 37 |
| Full-body PMC JATS XMLs audited | **30** |
| Metadata-only stubs excluded | 7 |
| Springer Nature OA supplementary Excel files fetched | **12 / 12** |
| Oligo sequences audited (`15–60 nt`) | **142** (39 XML + 103 supp Excel) |
| Targeted NCBI QBLAST (`core_nt`) completed | **6 / 7** (1 timeout) |
| ICLAC v14 Table-1 patterns screened (insect/noise excluded) | **521** |
| Confirmed L1 oligo anomalies | **0** (2 raw candidates adjudicated clean) |
| Confirmed L2 ICLAC v14 Table-1 hits | **1** (`PMC13714836`, `BGC-823`) |
| Statcheck / OR-HR-RR CI issues | **0** (0 APA-style / 0 clinical CI reported in body) |

## 2. Oligo Forensics (0 Confirmed L1)

All **142** extracted sequences were screened for `F == R`, `F == rc(R)`, cross-gene verbatim duplicates, and `dsGFP` negative-control hijacking. Two raw candidates flagged in `PMC6754459` (*Nature Communications* 2019, `10.1038/s41467-019-12323-1`) were manually inspected in the source Excel file and **adjudicated clean (0% FP)**:

1. **`F_EQUALS_RC_R` — `DLR-Spz4-mut-F` / `DLR-Spz4-mut-R`**: Site-directed mutagenesis primer pair (`CAGAAAGAACCCGGTCAGGTTAATGGTC` / `GACCATTAACCTGACCGGGTTCTTTCTG`); exact reverse complementarity is required by QuikChange-style mutagenesis design.
2. **`CROSS_GENE_DUPLICATE_SAME_PAPER` — `milR1-p2` / `qmilR1-F` / inline `strand`** (`TGACTGGCTGTTAATTGACTGG`): All three labels refer to the **same** fungal microRNA-like RNA (`milR1`), not different genes.

Targeted online NCBI QBLAST (`core_nt`) completed for **6/7** spot-checked oligos (including bacterial 16S universal `341F`/`338F` `ACTCCTACGGGAGGCAGCAG`, T7 promoter `TAATACGACTCACTATAGGG` / `TGTGGTCTCCCTATAGTGAGTCG`, and insect gene sequence), confirming expected non-mammalian/vector identities with **zero** off-target hijacks.

## 3. ICLAC v14 Table-1 Cell Line Audit (1 Confirmed L2)

Screening all **30** full-body PMC JATS XMLs against all **521** filtered cell lines from `iclac_v14.xlsx` (`Version 14 Table 1`, insect cell lines and abbreviation noise excluded) identified **1 confirmed L2 hit**:

- **`PMC13714836`** — *JACS Au* (2026), DOI `10.1021/jacsau.6c00996`
  - **Title**: *N-Acyl Hemiperaminals: From Bioactive Skeleton Editing of Artemisinin to Programmable Handles for α-Amido Functionalization and Bioactive Peroxides*
  - **Matched Cell Line**: **`BGC-823`** (**`ICLAC-00570`**, contaminated by **HeLa / `CVCL_0030`**, no authentic stock known)
  - **Evidence**: *"...exhibited remarkable antiproliferative activities against a broad panel of cancer cells, including stomach cancer cells **BGC-823**, esophageal cancer cells SKGT4 and Kyse450, melanoma cells A375 and B16, pancreatic cancer cells Mia-Paca2, leukemia cells K562..."*
  - **Fair Attribution**: Multi-institution **Xiamen University + CEMPS CAS** collaboration; Sibao Wang is a **co-corresponding author** (CEMPS CAS Shanghai) alongside Ting Lin*, Xianming Deng*, and Xiao Zheng* (Xiamen University). The cancer-cell antiproliferation panel was part of the medicinal-chemistry evaluation of artemisinin-derived compounds.

## 4. Closed-Form Math / Statcheck

- Inline APA-style `t(df)`/`F(df1,df2)`/`χ²(df)`/`r(df)` tests matched: **0** (issues: **0**).
- Clinical `OR`/`HR`/`RR` + `95% CI` tuples matched: **0** (issues: **0**).

## 5. Overall Verdict

- **Oligos / Primers**: **CLEAN (`0` confirmed L1)** across 142 audited sequences and 6/7 completed NCBI QBLAST `core_nt` spot-checks.
- **ICLAC v14 Table 1**: **1 collaborative `L2`** (`PMC13714836`, `JACS Au` 2026, `BGC-823` / `ICLAC-00570` / HeLa `CVCL_0030`).
- **Closed-Form Math**: **0 issues**.
