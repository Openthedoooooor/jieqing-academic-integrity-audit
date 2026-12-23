# Cluster C216: Top 4 Regional Flagship Medical Centers (2024–2026 Zero Pre-Sub Benchmark)

- **Design**: Strictly stratified, **zero pre-subtraction**, OA Source Data Excel + PMC JATS XML benchmark (`N=20` per hospital, `80` papers total, `190` Excel files, `80/80` valid PMC XML bodies).
- **Journals**: *Nature Communications*, *Communications Biology*, *Signal Transduction and Targeted Therapy*, *Nature Medicine*.
- **Post-hoc Overlap Audit**: Checked against **223 prior cluster dirs (531 files)** after cohort lock; `31/80` papers overlap prior clusters (tagged honestly while preserving clean zero-pre-sub denominators). Crossref + PubMed check: `0/80` retracted, `0/80` errata/corrections.
- **ICLAC v14 Full Register Check**: Screened all `459` ICLAC v14 records (`462` regexes) + classic misidentified line panel across `80/80` XML bodies. Only 1 raw substring match (`WCH PMID=42864361` matched `'183'` in reagent catalog `MACS, 130-094-183`), ruled out as benign FP → **0/80 true ICLAC v14 hits**.

## Per-Hospital Clean Denominators

| Hospital | Hub | N | Distinct PIs | Excel Files | Post-hoc Overlap | Excel L1 | ICLAC L1 | ICLAC L2 | Scanned Clean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| West China Hospital, Sichuan University | `WCH` | 20 | 20 | 65 | 6 | **0** (0.0%) | 0 | 0 | 20 |
| Xiangya Hospital, Central South University | `Xiangya` | 20 | 20 | 48 | 5 | **0** (0.0%) | 0 | 0 | 20 |
| Qilu Hospital, Shandong University | `Qilu` | 20 | 20 | 35 | 5 | **1** (5.0%) | 0 | 0 | 19 |
| First Affiliated Hospital of USTC (Anhui Provincial Hospital) | `FAH-USTC` | 20 | 20 | 42 | 15 | **1** (5.0%) | 0 | 0 | 19 |

**Total**: `80` papers (`190` Excel files) → **2 L1 Excel Fabrication** (`2.5%`), **0 ICLAC v14**, **78 scanned clean**.
> Both L1 hits are honestly tagged as **post-hoc overlapping** with earlier clusters (`Qilu PMID=39179537` → `M1;M6`; `FAH-USTC PMID=41872454` → `C34;M1;M6`). **Novel zero-overlap L1 in C216 = 0.**

## Verified L1 Excel Fabrication Hits (0.0% FP)

### Qilu — PMID `39179537` / DOI `10.1038/s41467-024-51030-4` (2024, *Nat Commun*)
- **PI**: Ming-Xiang Zhang | **Post-hoc Overlap**: `M1;M6` | **Retracted/Erratum**: `False/False`
- **File**: `41467_2024_51030_MOESM7_ESM.xlsx` | **Raw OOXML `<f>` tags**: `0`
- **Sheets**: supplementary Fig2; supplementary Fig5; supplementary Fig6; supplementary Fig8; supplementary Fig9
- **Forensic Signature**: 12/12 exact 5-dp fractional tail-locks across IL-6 cols M/N/O in supplementary Fig9 (1.28501->1.58501->1.18501, 1.45267->1.74267->1.25267, 1.44497->1.94497->1.44497, 1.36342->1.86342->1.16342, 1.43242->1.75242->1.03242, 1.32453->1.82453->1.32453; clean round shifts +0.30/+0.29/+0.50/-0.10/-0.20/-0.40) + supplementary Fig2 5/5 4-dp tail-locks (1.97034->1.87034, 2.05372->1.95372, 2.17621->2.07621, 1.89324->1.99324) + extreme '2/3/4' keyboard-mashing digit bias on supplementary Fig5 (198/384=51.6%, p=1.01e-18), Fig6 (499/1096=45.5%, p=2.11e-27), Fig9 (258/476=54.2%, p=4.42e-28). Raw OOXML <f>=0.

### FAH-USTC — PMID `41872454` / DOI `10.1038/s42003-026-09903-5` (2026, *Commun Biol*)
- **PI**: Lin Liu | **Post-hoc Overlap**: `C34;M1;M6` | **Retracted/Erratum**: `False/False`
- **File**: `42003_2026_9903_MOESM4_ESM.xlsx` | **Raw OOXML `<f>` tags**: `0`
- **Sheets**: Fig.4 (Fig.4a, Fig.4b); Fig.3
- **Forensic Signature**: Verbatim 7-8 digit tail-splice cloning in Fig.4a qPCR replicates (NCBP2: 6.725076027 vs 7.25076027 vs 6.925076027 sharing exact '25076027'; LIPG: 7.97949664 vs 7.57949664 (-0.40000000) vs 8.097949664 decimal-shifted '7949664') + 4 exact symmetric midpoint triplets in Fig.4b (HCT116 EV: 0.9206385/1/1.0793615; HCT116 NCBP2: 67.11586/72.067/77.01814; SW480 EV: 0.92513/1/1.07487; SW480 NCBP2: 67.1559/71.622/76.0881) + Fig.4 '2/3/4' digit bias (401/968=41.4%, p=3.13e-14). Raw OOXML <f>=0.

## Notable Benign FP Traps Ruled Out

- FAH-USTC PMID=41430060 (live_fab_formula): dividing by each substrate's own 0 uM baseline mean (benign normalization)
- FAH-USTC PMID=41980950 (constant_offset_zero_f): -3.33333333% = 1 s discrete step on 30 s antinociception cutoff assay
- Qilu PMID=40610440 (constant_ratio_zero_f): exact 1/sqrt(3), 1/sqrt(5), 1/sqrt(7) SEM = SD/sqrt(n)
- Qilu PMID=40461504 (constant_ratio_zero_f): exact integer x30 month-to-day conversion
- WCH PMID=42230634 (constant_ratio_zero_f): DESeq2 size-factor scaling (raw vs normalized counts)
- WCH PMID=42503514 (fractional_tail_null_scored): public TCGA RNA-Seq V2 RSEM tables (2-digit suffix coincidences)
- WCH PMID=42864361 (ICLAC v14 raw match '183'): MACS reagent catalog number 130-094-183 (not a cell line)