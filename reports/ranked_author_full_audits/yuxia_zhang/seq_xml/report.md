# Modality 2 Audit Report — Rank 67: Yuxia Zhang (张玉霞)

- **Institution**: Guangzhou Women and Children's Medical Center (GWCMC) / WEHI Pediatric Immunology
- **ORCID**: `0000-0003-2715-0925`
- **OpenAlex Note**: `A5101439500` is heavily conflated in OpenAlex (350 works across Hunan Inst. Sci. Tech., Jiangnan Univ., Nanjing Agric. Univ., Mayo Clinic, FDA, MD Anderson). Corpus construction strictly anchored on **ORCID `0000-0003-2715-0925` + PubMed/EuropePMC exact `ForeName=Yuxia` + GWCMC/WEHI affiliation**, strictly excluding Fudan Zhongshan Hospital nursing homonyms and other `Y. Zhang` authors.
- **Overall Modality 2 Verdict**: **`0` Hard-Core L1 | `1` Minor Clerical L2**

## 1. Clean Denominators
| Metric | Count |
|---|---:|
| Candidate PMIDs screened (ORCID + PubMed + EuropePMC) | 581 |
| Homonyms strictly excluded | 508 |
| Verified Yuxia Zhang (GWCMC/WEHI) papers | 58 (`8` first, `12` last/corr, `38` middle; `0` retracted) |
| Verified OA PMC papers (2011–2026) | 33 (`2` first, `4` last/corr, `27` middle) |
| Full-text JATS XML audited | **32 / 33** (`6` EuropePMC, `26` NCBI efetch; `1` failed HTTP 429/timeout: `PMC11143335`) |
| ESM files downloaded | 6 files across 4 papers (incl. 3 inner `.docx` parsed via stdlib XML; `0` oligo hits) |
| Papers with extracted oligos | 3 (`PMC6281029`, `PMC12873431`, `PMC13562710`) |
| Unique oligos BLASTed (`blastn-short`, human + mouse RefSeq) | **108** (`66` exact 0 mm, `24` 1 mm, `13` 2–3 mm, `5` no-hit) |
| BLAST review candidates adjudicated | **18 / 18** (`100%` benign) |
| ICLAC v14 Table-1 patterns scanned | 681 (+ 62 Table-2) |
| Closed-form math / `statcheck` checks | 20 `k/n (pct%)` checks (`0` `t`/`F`/`r`/`chi2`/`OR-HR-RR`/ML-metric regex hits) |

## 2. Final Verdicts
- **BLAST Primer/siRNA/sgRNA L1**: **`0 / 108` (`0.00%`)**
  - `PMC12873431` (2026, middle, 5 oligos): Mouse genotyping primers (`Igf1r-Flox`, `Scgb1a1-IRES-Cre`) targeting intronic/loxP/transgene genomic DNA. Benign.
  - `PMC13562710` (2026, last/corr, 5 oligos): Standard siRNAs (`si-CGAS`, `si-IFI16`, `si-ATM`, `si-STING`) with exact `19/19` human transcript core (`mm=0, gaps=0`) plus standard `3'-TT` RNAi overhang. Benign.
  - `PMC6281029` (2018, middle, 8 oligos): 2 lentiviral cloning primers (`Lenti_blast F/R` with restriction/Kozak sites), 2 CRISPR sgRNA oligos (`Exon 2_1` with 4-nt `BsmBI` overhangs), and 4 site-directed mutagenesis primers (`p.W655A`, `p.Q657A` with intentional 2-nt codon substitutions). Benign.
- **ICLAC v14 Table-1 Misidentified Cell Lines L2**: **`0 / 32` (`0.00%`)**
  - 2 raw hits (`PMC13011034`, `PMC13562710`) were substring false positives matching `HEK 293T` to `HEK` (`ICLAC-00063`, HeLa). Both excluded.
- **Closed-Form Clinical/ML Math & `statcheck`**: **`0` L1 | `1` Minor Clerical L2**
  - **`PMC7169892`** (*Acta Pharmaceutica Sinica B*, 2020, DOI `10.1016/j.apsb.2020.04.008`, `yz_role=middle`): Table 3, *Death rate*, Control group (`n = 17`), severe cases reported as **`2/12 (8.3%)`** instead of **`16.7%`**. Total death count (`2 + 2 = 4/17 = 23.5%`) is internally consistent; `8.3%` (`1/12`) was likely copy-pasted from the *Progression rate* severe row directly above (`1/12 (8.3%)`). Classified as minor clerical reporting typo (**L2**), not fabrication.

## 3. Scope Caveats
- `PMC11143335` JATS XML could not be retrieved due to upstream EuropePMC timeout / NCBI HTTP 429 during the run.
- Several publisher-hosted ESM files were skipped by upstream download endpoints (mostly non-oligo clinical/source-data `.docx`/`.xlsx`/`.zip` files).
- No local rat RefSeq database is installed on R1; none of the 18 adjudicated review candidates required rat mapping because every single one was definitively resolved as genotyping/siRNA-TT/cloning/CRISPR-overhang/mutagenesis.
