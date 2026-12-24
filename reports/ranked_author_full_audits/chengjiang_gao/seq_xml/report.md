# Modality 2 Audit Report — Chengjiang Gao (高成江, Rank 79)

- **Affiliation**: School of Basic Medical Sciences, Shandong University
- **ORCID**: `0000-0002-9365-4497`
- **OpenAlex**: `A5042563957` (author endpoint `works_count=184`; OpenAlex works pagination returned 0 due to API filter/rate limit; EuropePMC ORCID + Shandong Univ + domain queries retrieved 284 raw / 195 verified records)
- **Domain**: Innate immunity, antiviral immunity, cGAS-STING, NLRP3 inflammasome, ubiquitination
- **Overall Result**: **0 verified hits** across all Modality 2 checks (`CLEAN_ZERO_VERIFIED_HITS`)

## 1. Clean Denominators

| Metric | Count |
|---|---:|
| Raw EuropePMC/OpenAlex records | 284 |
| Verified Chengjiang Gao corpus (after homonym purge) | **195** |
| Purged homonym / insufficient affiliation records | 89 (10 excluded homonym, 79 insufficient SDU/homonym) |
| Verified papers with PMCID | **108** |
| JATS XML fetched & audited (NCBI efetch) | **77** |
| PMC papers with no downloadable XML | 31 |
| Papers with ESM files downloaded | **14** (**28** files) |
| Papers with harvested oligo sequences | **35 / 77** |
| Total oligo entries harvested | **358** (76 from ESM `.docx`, 282 from XML) |
| Unique oligo sequences blasted (`blastn-short`, `-num_threads 4`) | **280** |
| `n/N (%)` checked | 0 |
| `OR/RR/HR` CI triples checked | 0 |

> **Database note**: Human (`human_transcripts`, 254,065 entries) and mouse (`mouse_transcripts`, 142,361 entries) RefSeq transcript BLAST databases were used on R1. Rat RefSeq transcript DB is not pre-indexed on R1; any rat-context oligos were evaluated against human/mouse RefSeq.

## 2. Verification & Adjudication Breakdown

### A. Oligo / Primer / siRNA / sgRNA BLAST (`blastn-short`)

Raw automated verdict counts across 358 harvested oligo entries:
- `VIRAL_OR_REPORTER_OLIGO_EXCLUDED`: **110** (e.g., VSV, SeV, HSV-1, reporter tags, housekeeping U6/18S)
- `UNMAPPED_NO_GENE_LABEL`: **80**
- `NO_TRANSCRIPT_HIT`: **36**
- `VERIFIED_EXACT_OR_1MM_MOUSE`: **34**
- `VERIFIED_EXACT_OR_1MM_HUMAN`: **22**
- `VERIFIED_RC_CONVENTION_MOUSE`: **15**
- `VERIFIED_RC_CONVENTION_HUMAN`: **7**
- `GENE_MISMATCH_CANDIDATE` (raw): **52** → **0 confirmed true mismatches** after manual adjudication
- `NEAR_OFFTARGET_OR_ISOFORM_REVIEW` (raw): **2** → **0 confirmed true errors** after manual adjudication

Manual adjudication of all **52** raw mismatch candidates:
- **2** ESM candidates (`PMC11880400`, `mouse Sra1` F/R → `mouse:MSR1`): **benign alias/acronym** (`SR-A1` = Macrophage Scavenger Receptor 1, official symbol `Msr1`, not steroid receptor RNA activator `SRA1`).
- **6** non-gene token collisions: `PRISM` (`ABI Prism 7000`, `PMC4227538`), `POLYMERASE` (`Taq polymerase`, `PMC10388288`).
- **1** ChIP target vs antibody collision (`PMC4227538`, `C-JUN` antibody vs mouse `SPP1` promoter primer).
- **43** multi-primer prose-paragraph or flattened XML table collisions (`GAPDH`, `TNF`, `ACTB`, `IL6`, `IL1B`, `IFNB1`, `SPP1`, `MX2`, `CCL5`, `B2M`, `TRAIP`, `USP18`).

Manual adjudication of the **2** raw near-offtarget items:
- `PMC8137702` (`2021`): `GCTGCTCAACTCTACCTTATT` is explicitly labeled `mouse Usp18` siRNA in the same prose sentence as `human TRIM31`.
- `PMC4227538` (`2011`): `AGGCAGCAAGCCGTCCA` is a 3C assay genomic primer (`PROTEINASE` captured from `proteinase K`).

Manual adjudication of **12** raw `shared_seq_different_gene` groups:
- **1** universal commercial negative-control siRNA (`TTCTCCGAACGTGTCACGT` = `siNC`).
- **11** prose/table-flattening collisions across validated housekeeping/cytokine/knockout genotyping primers (`ACTB`, `TNF`, `IL6`, `IFNB1`, `TRIM31`).

**Confirmed oligo/primer/siRNA/sgRNA errors: 0.**

### B. ICLAC v14 Table-1 Misidentified Cell Line Scan (`L2`)

Raw automated regex hits (against 519 compiled ICLAC v14 Table-1 patterns): **5** → **0 confirmed `L2` experimental-use hits**.

| PMCID | Year | DOI | Raw Match | Adjudication | Reason |
|---|---:|---|---|---|---|
| `PMC13539248` | 2026 | `10.1016/j.jare.2025.12.050` | `McCoy` | `FALSE_POSITIVE_CULTURE_MEDIUM` | "McCoy's 5A medium" |
| `PMC13539248` | 2026 | `10.1016/j.jare.2025.12.050` | `T-1` | `FALSE_POSITIVE_PLASMID_VECTOR` | "pGEX-4 T-1 vector" |
| `PMC11957533` | 2025 | `10.1016/j.redox.2025.103581` | `McCoy` | `FALSE_POSITIVE_CULTURE_MEDIUM` | "McCoy's 5A (VivaCell)" |
| `PMC11800637` | 2025 | `10.1186/s13046-025-03282-1` | `McCoy` | `FALSE_POSITIVE_CULTURE_MEDIUM` | "McCoy's 5A medium (Macgene)" |
| `PMC12473031` | 2025 | `10.3390/molecules30183688` | `SGC-7901` | `EXCLUDED_REVIEW_LITERATURE_CITATION` | Review article citing Jing et al. [99], not experimental use by Chengjiang Gao |

**Confirmed ICLAC v14 Table-1 `L2` hits: 0.**

### C. `statcheck` & Closed-Form Clinical/ML Math

- `statcheck` errors: **0** (0 gross decision errors)
- Clinical/ML math (`n/N (%)`, `OR/RR/HR` vs 95% CI, `AUC/AUROC`, `sensitivity/specificity`): **0** issues (basic-science innate immunity corpus; 0 `n/N (%)` and 0 `OR/RR/HR` CI expressions matched in JATS XML body text).
