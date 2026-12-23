# Method Wave M19 — Unbiased Global Multi-Region Primer / shRNA / siRNA BLAST & ICLAC v14 Benchmark (2023–2026)

> **Cohort Architecture**: Strictly random, stratified 2023–2026 NCBI PMC Open Access discovery (`NO` institution, PI, or journal filter; `0` overlap with `live_unique_l1_papers_master.csv`, `audit.science`, `sweep_seq_*`, and `M10`). Exact `N = 600` qualifying papers (`>=2` extractable testable qPCR/shRNA/siRNA oligos via symmetric JATS XML + ESM `.xlsx/.docx/.pdf` harvesting).
> **Methodological Rigor**: 100% **blind verification** (`blind_verdicts_locked.json` written to disk **before** reading `unblind_key_m19.json`), raw XML/ESM table verification (`0.0%` FP), official NCBI HGNC/MGI alias resolution (`457,933` aliases), RefSeq RNA local `blastn-short` (`410,262` transcripts), live PubMed retraction/errata checks, and **strict external control quarantine**.

## 1. Exact Clean Denominators by Region

| Region | Papers Scanned | Oligo-Bearing % | Qualifying Papers (`N`) | Oligos BLASTed | Oligos/Paper | Unretracted L1 Papers | L1 % (Paper) | Non-`F==R` L1 % | L1 Units | L1 / 1,000 Oligos | Clean Papers (L1) | ICLAC v14 L2 Papers | ICLAC L2 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mainland China | 576 | 43.4% | **250** | 4,221 | 16.9 | **11** | **4.40%** | 3.60% | 20 | **4.74** | 239/250 (95.6%) | 2 | 0.80% |
| US/EU+UK/CH (quarantined) | 902 | 27.7% | **250** | 6,520 | 26.1 | **9** | **3.60%** | 2.00% | 12 | **1.84** | 241/250 (96.4%) | 1 | 0.40% |
| Rest-of-World (quarantined) | 288 | 34.7% | **100** | 1,795 | 17.9 | **1** | **1.00%** | 1.00% | 1 | **0.56** | 99/100 (99.0%) | 2 | 2.00% |

## 2. Exact Two-Sided Fisher Tests

| Comparison | China | Comparator | Odds Ratio | Exact Two-Sided *p* |
|---|---:|---:|---:|---:|
| BLAST L1 (per paper) — China vs US/EU | 11/250 | 9/250 | 1.232 | **0.8202** |
| BLAST L1 (per paper) — China vs RoW | 11/250 | 1/100 | 4.556 | **0.191** |
| BLAST L1 (per paper) — China vs Pooled Non-China (N=350) | 11/250 | 10/350 | 1.565 | **0.3695** |
| Non-`F==R` BLAST L1 (per paper) — China vs US/EU | 9/250 | 5/250 | 1.83 | **0.4172** |
| Non-`F==R` BLAST L1 (per paper) — China vs Pooled Non-China | 9/250 | 6/350 | 2.141 | **0.1857** |
| **BLAST L1 Units (per 1,000 oligos) — China vs US/EU** | 20/4221 | 12/6520 | 2.582 | **0.01013** |
| **BLAST L1 Units (per 1,000 oligos) — China vs RoW** | 20/4221 | 1/1795 | 8.541 | **0.008032** |
| **BLAST L1 Units (per 1,000 oligos) — China vs Pooled Non-China** | 20/4221 | 13/8315 | 3.04 | **0.002483** |
| ICLAC v14 Table-1 L2 (per paper) — China vs US/EU | 2/250 | 1/250 | 2.008 | **1** |
| ICLAC v14 Table-1 L2 (per paper) — China vs RoW | 2/250 | 2/100 | 0.395 | **0.3228** |
| ICLAC v14 Table-1 L2 (per paper) — China vs Pooled Non-China | 2/250 | 3/350 | 0.933 | **1** |

## 3. Key Methodological & Scientific Findings

1. **Per-Paper Prevalence Is Not Statistically Different in Strictly Random 2023–2026 PMC OA**: Blind-verified unretracted BLAST L1 paper rates were **China 11/250 (4.40%)** vs **US/EU 9/250 (3.60%)** (*p* = 0.820) and **RoW 1/100 (1.00%)** (*p* = 0.191).
2. **Significant Per-Oligo Defect Density Gap**: Because US/EU papers published **54% more testable oligos per paper** (26.1 vs 16.9), **per-oligo L1 defect density IS significantly elevated in Mainland China**: **20/4,221 (4.74 / 1,000 oligos)** vs **US/EU 12/6,520 (1.84 / 1,000 oligos)** (OR = 2.582, *p* = 0.0101) and **Pooled Non-China 13/8,315** (OR = 3.04, *p* = 0.00248).
3. **Major `0%` FP Hygiene Proof**: Blind snippet review rejected **7 ICLAC false positives** (`CCL3` chemokine gene ×4, `KAT5` gene ×1, `McCoy's 5A` medium ×2) and **78 automated BLAST/parser false positives** (gene digit-stripping `CD206->CD20`, FASTA headers, single-column reagent tables). Retracted hits excluded from unretracted counters: `0` (`[]`).

## 4. Mainland China Verified L1/L2 Hits (`verified_new_hits.csv` — Quarantined)

| Tier | PMCID | Year | Journal | Defect Type | Gene / Cell Line | Channel | Retracted |
|---|---|---:|---|---|---|---|---|
| L1 | PMC12665707 | 2025 | Frontiers in Cell and Developmen | WRONG_TARGET_GENE_COPYPASTE | `FHL3` | PMC_XML | False |
| L1 | PMC12665707 | 2025 | Frontiers in Cell and Developmen | WRONG_TARGET_GENE_COPYPASTE | `CDK1` | PMC_XML | False |
| L1 | PMC11973031 | 2025 | Cellular and Molecular Life Scie | WRONG_TARGET_GENE_BOTH_FR | `ARG2` | ESM_docx | False |
| L1 | PMC13624099 | 2026 | Frontiers in Immunology | SAME_STRAND_IDENTICAL_FR | `Arg-1` | PMC_XML | False |
| L1 | PMC13433771 | 2026 | Nature Communications | WRONG_TARGET_GENE_BOTH_FR | `Nppa` | ESM_pdf_layout | False |
| L1 | PMC11913854 | 2025 | Frontiers in Oncology | WRONG_TARGET_GENE_BOTH_FR | `Fas` | PMC_XML | False |
| L1 | PMC13435657 | 2026 | Cellular & Molecular Biology Let | CROSS_SPECIES_SWAP | `Prkaca` | PMC_XML | False |
| L1 | PMC13624099 | 2026 | Frontiers in Immunology | SAME_STRAND_IDENTICAL_FR | `iNOS` | PMC_XML | False |
| L1 | PMC13435657 | 2026 | Cellular & Molecular Biology Let | CROSS_SPECIES_SWAP | `Prkacb` | PMC_XML | False |
| L1 | PMC11184720 | 2024 | Clinical Epigenetics | CROSS_SPECIES_SWAP | `EZH2 (forward)` | PMC_XML | False |
| L1 | PMC13624099 | 2026 | Frontiers in Immunology | SAME_STRAND_IDENTICAL_FR | `MMP13` | PMC_XML | False |
| L1 | PMC13152675 | 2026 | Bone & Joint Research | WRONG_TARGET_GENE_COPYPASTE | `Rat-FTH1` | PMC_XML | False |
| L1 | PMC13624099 | 2026 | Frontiers in Immunology | SAME_STRAND_IDENTICAL_FR | `ADAMTS5` | PMC_XML | False |
| L1 | PMC11973031 | 2025 | Cellular and Molecular Life Scie | WRONG_TARGET_GENE_COPYPASTE | `NAGS` | ESM_docx | False |
| L1 | PMC13624099 | 2026 | Frontiers in Immunology | SAME_STRAND_IDENTICAL_FR | `IL-10` | PMC_XML | False |
| L1 | PMC12558461 | 2025 | PLOS One | WRONG_TARGET_GENE_BOTH_FR | `Hk2` | PMC_XML | False |
| L1 | PMC12665707 | 2025 | Frontiers in Cell and Developmen | WRONG_TARGET_GENE_COPYPASTE | `CD163` | PMC_XML | False |
| L1 | PMC11554307 | 2024 | eLife | WRONG_TARGET_GENE_COPYPASTE | `Unc5b` | PMC_XML | False |
| L1 | PMC12068851 | 2025 | International Journal of Oncolog | SAME_STRAND_IDENTICAL_FR | `PYCR1` | PMC_XML | False |
| L1 | PMC12068851 | 2025 | International Journal of Oncolog | SAME_STRAND_IDENTICAL_FR | `β-actin` | PMC_XML | False |
| L2 | PMC11004891 | 2024 | Heliyon | ICLAC_V14_TABLE1_UNDISCLOSED | `MKN28; SGC-7901` | PMC_XML_BODY | True |
| L2 | PMC11435760 | 2024 | Veterinary Sciences | ICLAC_V14_TABLE1_UNDISCLOSED | `MA-104` | PMC_XML_BODY | False |
| L2 | PMC12264057 | 2025 | Scientific Reports | ICLAC_V14_TABLE1_UNDISCLOSED | `QSG-7701; SMMC-7721` | PMC_XML_BODY | False |

## 5. Region × Year Clean Denominators (`per_hub_stats.csv`)

| Region | Year | Audited | Clean L1 | L1 Papers | L1 % | L1 Units | ICLAC L2 | ICLAC % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CHINA | 2023 | 1 | 1 | 0 | 0.00% | 0 | 0 | 0.00% |
| CHINA | 2024 | 86 | 84 | 2 | 2.33% | 2 | 1 | 1.16% |
| CHINA | 2025 | 76 | 71 | 5 | 6.58% | 9 | 1 | 1.32% |
| CHINA | 2026 | 87 | 83 | 4 | 4.60% | 9 | 0 | 0.00% |
| US_EU | 2023 | 46 | 43 | 3 | 6.52% | 4 | 0 | 0.00% |
| US_EU | 2024 | 38 | 37 | 1 | 2.63% | 3 | 0 | 0.00% |
| US_EU | 2025 | 88 | 85 | 3 | 3.41% | 3 | 0 | 0.00% |
| US_EU | 2026 | 78 | 76 | 2 | 2.56% | 2 | 1 | 1.28% |
| ROW | 2023 | 19 | 19 | 0 | 0.00% | 0 | 0 | 0.00% |
| ROW | 2024 | 24 | 24 | 0 | 0.00% | 0 | 0 | 0.00% |
| ROW | 2025 | 34 | 33 | 1 | 2.94% | 1 | 0 | 0.00% |
| ROW | 2026 | 23 | 23 | 0 | 0.00% | 0 | 2 | 8.70% |
