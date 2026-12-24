# Seq/XML Forensic Audit Report — Guangxun Meng (孟广勋)

## 1. Author Identity & Corpus Denominator
- **Author**: Guangxun Meng (孟广勋)
- **ORCID**: `0000-0003-4634-4661` | **OpenAlex**: `A5019495448`
- **Affiliation**: Shanghai Institute of Immunity and Infection (formerly Institut Pasteur of Shanghai), CAS
- **Identity-pinned career works**: **99** (homonyms purged via ORCID/OpenAlex/affiliation)
- **Works with PMCID**: **51**
- **Full-text PMC JATS XMLs audited**: **42 / 51** (`epmc=28, ncbi=14, unavailable=9`)
- **Oligos extracted & BLASTed**: **118** across **13** papers (plus 44 structured supplementary files indexed in XML)

## 2. Executive Verdict Summary
| Forensic Domain | Denominator | Raw Hits | Purged FPs | Confirmed Findings |
|---|---|---|---|---|
| Primer/siRNA/shRNA BLAST (`hm_refseq_rna` + `hg38` + NCBI QBLAST) | 118 oligos / 13 papers | 38 | 36 | **1 L1 pair** (`PMC5871618`, `mTNF-α` → `Adam17`) |
| ICLAC v14 Table-1 Cell Lines | 42 XMLs | 3 | 2 (`CCL3` chemokine) | **1 L2** (`PMC3819327`, `MGC-803`) |
| Closed-Form Math & Statcheck (`scipy`) | 42 XMLs | 0 | 0 | **0** |

## 3. Confirmed L1 Finding — Wrong-Gene qPCR Primer Pair (NCBI QBLAST Verified)
- **Paper**: *Antiviral effects of ferric ammonium citrate*, **Cell Discovery** (2018), DOI [`10.1038/s41421-018-0013-6`](https://doi.org/10.1038/s41421-018-0013-6), `PMC5871618`
- **Author role**: last/senior (15/15)
- **Declared table row** (*Primers used for real-time PCR*): **`mTNF-α`**
  - Forward: `GGAACACGTCGTGGGATAATG` (21 nt)
  - Reverse: `GGCAGACTTTGGATGCTTCTT` (21 nt)
- **Actual target**: **`Mus musculus Adam17`** (*TNF-α converting enzyme / TACE*, NOT `Tnf` / TNF-α), **213 bp amplicon**
  - Local `hm_refseq_rna`: F = `NM_009615.6` nt 988–1008 (**21/21, 100.0%, mm=0, E=0.001**); R = `NM_009615.6` nt 1200–1180 (**20/21, 95.2%, mm=1, E=0.33**). Zero hits to `Mus musculus Tnf`.
  - Online NCBI QBLAST (`refseq_rna`): F `RID=JT6CJUNZ014` (**21/21 = 100% `Adam17`**); R `RID=JT6F989S014` (**21/21 = 100% mammalian `ADAM17`**).
- **Fair attribution note**: Classic gene-name confusion (*TNF-α* vs. *TNF-α converting enzyme / TACE / ADAM17*). Notably, the paper's main-text mouse TNF-α quantification in lung/BALF reports ELISA kit `88-7324`, pointing to a reagent-table labeling/design error rather than fabricated ELISA measurements. Every other host primer row in the same table (`hGAPDH`, `hIFN-β`, `hIL-1β`, `hIL-6`, `mGAPDH`, `mIL-6`, `mCCL2`, `mIFN-β`, `mIFN-γ`, `mKC`) matches its declared gene 100%.

## 4. Confirmed L2 Finding — ICLAC v14 Table-1 Misidentified Cell Line
- **Paper**: *Mycoplasma hyorhinis Activates the NLRP3 Inflammasome and Promotes Migration and Invasion of Gastric Cancer Cells*, **PLoS ONE** (2013), DOI [`10.1371/journal.pone.0077955`](https://doi.org/10.1371/journal.pone.0077955), `PMC3819327`
- **Author role**: last/senior (8/8)
- **Cell line**: **`MGC-803`** (`ICLAC-00588`, *Hybrid, HeLa / unknown* — Table 1, no authentic stock known).
- **Evidence**: **31 active mentions** in Methods/Results (colony formation, migration, invasion assays); not disclosed as misidentified and no exclusion note.

## 5. False-Positive Exclusions (0% FP Discipline)
- **ICLAC FPs purged (2)**: `PMC5548739` and `PMC7295916` matched `CCL3`, which is the chemokine **MIP-1α/CCL3**, not the ICLAC cell line `CCL3`.
- **BLAST FPs purged (36)**: Bacterial 16S rRNA (`Uni331F/Uni797R`, `PMC10052834`), viral primers (`PR8`, `HIV-1`, `Zika virus`, `EV71`, `PMC5871618`), mycoplasma detection primers (`PMC3819327`), standard negative-control siRNA/shRNA (`UUCUCCGAACGUGUCACGUTT`, `GAAGCAGCACGACTTCTTC`), HGNC/MGI alias or Greek-letter prefix mismatches (`iNOS`/`Nos2`, `mKC`/`Cxcl1`, `hIFN-β`/`IFNB1`, `hIL-1β`/`IL1B`), and body-text label extraction noise where the sequence matches its true declared target 100%.
