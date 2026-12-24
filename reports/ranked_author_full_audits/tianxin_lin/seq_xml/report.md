# Full-Career Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Audit — R33 Tianxin Lin (林天歆)

- **Author**: Tianxin Lin (林天歆), Department of Urology, Sun Yat-sen Memorial Hospital, Sun Yat-sen University
- **ORCID / OpenAlex**: `0000-0003-3180-8697` / `A5003905939`
- **Batch**: Batch 7 #3 (Rank #33)
- **NCBI `nt` QBLAST Verification**: `RID=JT4TN96H014` (`Status=READY`, 45s)

## 1. Corpus & OA XML Denominator
- **Disambiguated Career Corpus**: **201 papers** (200 from base ledger 2005–2026 + **1** extra ORCID-pinned EuropePMC OA paper; **5** additional PMCIDs backfilled from EuropePMC).
  - Base role breakdown (`n=200`): `corresponding_last` 80, `co_corresponding` 56, `middle` 50, `last_non_corr_flag` 9, `first` 5.
- **PMC JATS XML Harvest**: **128/128 (100.0%)** downloaded (`europepmc`: 82, `ncbi_efetch`: 46; **0 failed**, **0 parse errors**).
  - **113** full-body XMLs (`> 500` chars), **15** meta-only XMLs (`<= 500` chars).
- **Supplementary Files**: **198** links identified, **125** attempted, **45** downloaded (plus `PMC12381121` 20 MB `MOESM1_ESM.pdf` directly fetched and scanned).

## 2. Oligo & BLAST Forensics Summary
- **Oligos Extracted**: **853 total** (`143` from JATS XML + `710` from supplementary `.xlsx`/`.docx`/`.pdf` tables); **770 unique sequences** (**877** FASTA queries including overhang-trimmed and hairpin stems) across **30 papers**.
- **Local `blastn-short` Screening**: Completed against `hg38_rna_chrM`, `mm39_rna_chrM`, and `rat_rna_chrM`, followed by targeted **NCBI `nt` QBLAST (`RID=JT4TN96H014`)**.
- **Confirmed L1 Papers**: **5 total** (**all 3 prior seeds re-verified** + **2 net-new L1s**), **0% false positives** (`2` `corresponding_last`, `3` `co_corresponding`).

### A. Re-Verified Seed L1s (3/3)
1. **`10.1002/advs.202405997`** (`PMC11558147`, *Adv Sci* 2024, `co_corresponding`) — **Seed #1**
   - `Si-DUSP2` (`CGAACUCGAAAUAACAACATT`, core `CGAACTCGAAATAACAACA`) → **19/19 (100%, 0 mm)** match to **`DNMT3B`** (confirmed via NCBI `nt` QBLAST `XM_025398944` 19/19), vs 7 mm mismatch to `DUSP2`. Prior ledger also notes `SEMA3E` qPCR primers matching `SEMA3A` (0 mm/0 mm, 249 bp). *(Note: Wiley binary `ADVS-11-2405997-s001.docx` was gated by PMC HTML challenge / S3 404.)*
2. **`10.1038/s41467-025-63377-3`** (`PMC12381121`, *Nat Commun* 2025, `co_corresponding`) — **Seed #2 (Expanded)**
   - In `MOESM3_ESM.xlsx` (`Supplementary Data 4`):
     - **`GFP` F/R** (`CAGAAGGUCUGCCAACACCAAC` / `UUGAGCACACGGUCGCUGUUAC`) → **22/22 (0 mm)** match to human **`RB1`** (`NM_001407165.1` / `NM_001407168.1`; QBLAST `XM_077973612` / `XM_086711981`).
     - **`MAX` F/R** (`CCTGAAGTTCATCTGCACCAC` / `CAACGAGAAGCGCGATCACAT`) → **21/21 (0 mm)** canonical **`EGFP`** primers (QBLAST `PZ661502` synthetic CaHV-BAC construct), zero match to `MAX`.
     - **`siRNA(MUC1)`** (`AAGAGCCTAAGGGGGTGGGGUTT`) → no human `MUC1` match (`16/21` human `DDR1`; QBLAST `AC153971` mouse BAC 20/21).
   - Co-occurs with prior L1 **Source Data Excel** fabrication in `MOESM6_ESM.zip` (100-cell constant-offset + 3dp tail-lock, Fig. 4l vs Fig. 6g).
3. **`10.1186/s12943-019-1037-8`** (`PMC6585145`, *Mol Cancer* 2019, `corresponding_last`) — **Seed #3**
   - **6 consecutive rows (R2–R7)** of `Table S3` (`MOESM3_ESM.docx`: ISH/FISH/ChIRP probes) were copy-pasted verbatim in exact order into `Table S10` (`MOESM14_ESM.docx`: *"oligos used for FRET"*):
     - `Scramble` (`GTGTAACACGTCTATACGCCCA`) → `AR-1`
     - `beta-actin` (`CTCATTGTAGAAGGTGTGGTGCCA`, 24/24 `ACTB`) → `LBCS-2`
     - `U6` (`CACGAATTTGCGTGTCATCCTT`, 22/22 `RNU6-2`) → `AR-2`
     - `LBCS` FISH (`ATTTATGCTATCCACCAGGA`, 20/20 `LNC-LBCS`) → `LBCS-3`
     - `U6` FISH (`CACGAATTTGCGTGTCATCCTT`, 22/22 `RNU6-2`) → `AR-3`
     - `LBCS-even-1` (`AGCGCAAGCAAGCGAGTGAG`, 20/20 `LNC-LBCS`) → `LBCS-mut-1`

### B. Net-New L1s Discovered (2)
4. **`10.7150/ijbs.26826`** (`PMC6367558`, *Int J Biol Sci* 2019, `corresponding_last`)
   - XML Table 1 **`ELP3` F/R** (`CAGTGAGGGCCTTGATTCCA` / `TGAGCTTCATTCAACGGAGC`) → **20/20 (100%, 0 mm)** exact match to human **`POPDC1` (`BVES`)** (`NM_147147.4` / QBLAST `NM_007073` & `XM_054491840`). Completely unrelated to `ELP3`.
5. **`10.1186/s13046-021-01989-5`** (`PMC8215817`, *J Exp Clin Cancer Res* 2021, `co_corresponding`)
   - Supplementary `.docx` table: **`PLK1 Forward`** (`GGATGATTCAGTGCCATTTTGCC`) is a **verbatim copy-paste** of the immediately preceding **`CDK1 Reverse`** cell (**23/23, 0 mm `CDK1`**, QBLAST `XM_090346953`), paired with genuine `PLK1 Reverse` (`ACCTTGGTGGAATGGTCAGGC`, 21/21 `PLK1` `KJ891824`).

### C. Key Benign Exclusions (0% False-Positive Discipline)
- `PMC6998850` (*Mol Cancer* 2020, `10.1186/s12943-019-1129-5`): `circRIP2` (`hsa_circ_0005777`) primers hit **`ARHGEF28`** (`RGNEF` / `RIP2`, 20/20, 0 mm) — legitimate host gene/alias.
- `PMC6245936` (`circFNDC3B` → `FNDC3B`), `PMC13201667` (`IFN-γ` → `IFNG` & explicit CRISPR `-OT#` off-target primers), `PMC10394821` (`MIR486`/`MIR516A`), `PMC10403854` (`GPADH` typo → `GAPDH`), `PMC3585861` (`MIR143`), `PMC6721182` (`p21` → `CDKN1A`).
- `mm39_rna_chrM` mouse check: **0** additional 0-mm gene-swap candidates.

## 3. ICLAC v14 Table-1 Cell Line Audit
- **560** register entries (**547** compiled patterns) scanned across **113/113** full-body XMLs (excluding references/funding/affiliations).
- **12** raw context hits, **ALL 12 manually excluded** → **`0` true Table-1 L2s (113/113 = 100.0% clean)**:
  - `McCoy` (5 papers): McCoy's 5A culture medium.
  - `HEK` (4 papers): authentic HEK-293T.
  - `YAP` (2 papers): YAP signaling pathway / inhibitor.
  - `Hut` (1 paper): authentic Hut 78.

## 4. Closed-Form Clinical / Statcheck Math Audit
- **166** OR/HR/RR/CI effect estimates scanned across **113/113** full-body XMLs.
- **18** automated alerts, **ALL 18 manually excluded** → **`0` closed-form mathematical impossibilities (113/113 = 100.0% clean)**:
  - `PMC11015342` (1): binomial exact diagnostic proportions (Clopper-Pearson CI).
  - `PMC4133270` (11): meta-analysis heterogeneity `p_het` column misalignment.
  - `PMC8760711` (3): regression beta column misalignment.
  - `PMC9263750` (3): Kaplan-Meier median PFS months (asymmetric CI).
