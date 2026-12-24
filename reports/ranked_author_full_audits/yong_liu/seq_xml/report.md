# Batch 9 #1 — R41 Yong Liu (刘勇) Full-Career OA Primer/Oligo BLAST & PMC JATS XML Audit

## 1. Identity Disambiguation & Homonym Guardrail
- **Author**: Yong Liu (刘勇) | **ORCID**: `0000-0001-7771-4181` | **OpenAlex**: `A5100371096`
- **Affiliations**: College of Life Sciences / Frontier Science Center for Immunology and Metabolism, Wuhan University (2015–present); earlier Institute for Nutritional Sciences, SIBS CAS Shanghai (2003–2015).
- **OpenAlex Homonym Warning Confirmed**: `A5100371096` merges unrelated institutions (406 total works, e.g., BGI Group, Hebei Univ. of Engineering, Macau Univ. of Sci. & Tech., UNC, Tulane, Jiangsu Univ., Tongji Univ., etc.). Every non-ORCID record was strictly gated by WHU Life Sciences/Immunology-Metabolism or SIBS/INS affiliation **AND** ER-stress/IRE1α/XBP1/metabolic-homeostasis topic anchor.
- **Identity-Pinned Corpus**: **186 papers** (126 ORCID works; 125 EPMC ORCID hits).
- **Purged Homonyms Logged**: **699** (`115` from OpenAlex `A5100371096`, `584` from EuropePMC queries).
- **OA JATS XML Denominator**: **92 / 102 (90.2%)** valid JATS XMLs parsed (0 parse errors; years `1996-2026`).

## 2. Verdict Summary
| Forensic Axis | Denominator | Raw Automated Flags | Acquitted FP | Confirmed L1 | Confirmed L2 |
|---|---:|---:|---:|---:|---:|
| Primer/siRNA/shRNA/sgRNA BLAST | 138 oligos (136 unique, 16 papers) | 63 non-exact + 1 dup | 64 | **0** | **0** |
| ICLAC v14 Table-1 Cell Lines | 92 JATS XMLs (560 entries, 585 patterns) | 10 | 9 | **0** | **1** |
| Closed-Form Math (OR/HR/RR CI + statcheck) | 92 JATS XMLs | 0 | 0 | **0** | **0** |

## 3. Primer/Oligo BLAST Forensics (0 Confirmed L1)
- Ran local `blastn -task blastn-short` against `hg38_rna_chrM`, `mm39_rna_chrM`, `rat_rna_chrM`, `hg38_db`, and `mm39_db` (never `blastn -db nt` locally), followed by targeted online NCBI QBLAST (`nt`).
- **Exact local RefSeq/genomic hits**: **75 / 138**.
- **All 63 non-exact candidates fully triaged & acquitted (0% FP)**:
  - *Drosophila melanogaster* model primers (`PMC6805898`, *Cell Death & Disease* 2019): **49** (spot-checked `Atf6` via QBLAST `JT6TABDZ016`: **25/25** exact fly *Atf6* `NM_136315`).
  - Cloning primers with 5′ KpnI/XbaI tags (`PMC8333185`): **2** (stripped cores QBLAST `JT6NCR35014` & `JT6NY5CB014`: **20/20** exact fly *Xbp1* `NM_079983`).
  - ChREBP (`Mlxipl`) shRNA hairpin cloning oligos (`PMC5364431`): **2** (19-nt arm QBLAST `JT6R7VW5014`: **19/19** exact *Mlxipl*).
  - `IRE1α`/`ERN1` CRISPR sgRNA (`PMC12895024`): **1** (QBLAST `JT6M0GSR014`: **19/19** exact *ERN1* + 5′ `G` U6 transcription nucleotide).
  - Mouse **`Xbp1s` splice-junction primer** (`PMC9144033`, `CTGAGTCCGAATCAGGTGCAG`): **1** (spans IRE1α-excised 26-nt intron; correctly acquitted).
  - Synthetic Neo-cassette / T7 promoter primers (`PMC9144033` QBLAST `JT6MKY82014`: **21/21** exact vector; `PMC12895024`): **2**.
  - Universal Mycoplasma 16S rRNA primers (`PMC10449837`): **2**.
  - Non-targeting scrambled controls (`PMC2940714`, `PMC5860190`): **2**.
  - QuikChange site-directed mutagenesis complementary pair (`PMC3490865`, also triggers within-paper `REVCOMP_DUP`): **2**.
- **OA Supplementary Note**: 47 non-PDF supplementary links checked; 17 PMC `/bin/` endpoints returned PMC's `Preparing to download ...` interstitial HTML page and were not bypassed.

## 4. ICLAC v14 Table-1 Cell Line Audit
### Confirmed L2: `PMC10449837` — `MGC-803` (`ICLAC-00588`, HeLa hybrid)
- **Paper**: *Cancer-cell-secreted miR-204-5p induces leptin signalling pathway in white adipose tissue to promote cancer-associated cachexia* (*Nature Communications*, 2023, DOI: `10.1038/s41467-023-40571-9`).
- **Yong Liu Author Position**: `11/13` (corresponding=False).
- **Experimental Use**: Used in **Results / Fig. 8e** to measure miR-204-5p abundance in `MGC-803` gastric cancer cells and derived sEVs (`n = 3`), obtained from a collaborator at Wuhan University.
- **STR Authentication Claim**: *"All cells used herein were tested to be free of mycoplasma contamination and authenticated by using the short tandem repeat profiling method."* — directly conflicts with `MGC-803`'s status as a known ICLAC v14 Table-1 misidentified/contaminated cell line (**Hybrid, HeLa / unknown**).

### Acquitted ICLAC False Positives (9/10 raw hits)
- `PMC3956668` (`BGC-823`): Literature citation in Discussion only (`refs [20], [25]`), not experimentally used.
- `PMC11684806` (`CCL3`, `ND-1`), `PMC5364431` (`ACC2`, `BT-B`), `PMC12442641` (`SH-3`), `PMC3900537` (`SH-2`), `PMC12517170` (`T-1`): Gene symbols, protein domains, or MRI sequence (`T1 Dixon`).
- `PMC9446657` (`KAT7`): Reference list title.

## 5. Closed-Form Clinical & Statcheck Math Audit
- All **92** JATS XMLs screened for OR/HR/RR 95% CI log-scale symmetry, bounds violations, and `t`/`F`/`r`/`χ²` statcheck consistency: **0 flags, 0 L1, 0 L2**.
