# Modality 2 Audit Report — Rank 70: Hui Xie (谢辉)

- **Affiliation**: Xiangya Hospital, Central South University (中南大学湘雅医院)
- **ORCID**: `0000-0002-8526-2637` | **OpenAlex**: `A5100625912`
- **Scope**: Primer/siRNA/sgRNA Local `blastn` (GRCh38 human & GRCm39 mouse RefSeq, `-num_threads 4`), ESM `.docx/.xlsx/.xls` harvesting, JATS XML ICLAC v14 Table-1 scan (`L2`), and closed-form `statcheck`/math checks.
- **Homonym Guardrail**: Enforced strictly via ORCID `0000-0002-8526-2637` + CSU/Xiangya affiliation. **588 homonyms purged** from `721` EuropePMC Name+Affiliation hits (`139` verified corpus records; `71` verified OA PMCIDs).

## Clean Denominators
| Metric | Value |
| --- | ---: |
| Verified OA PMCIDs targeted | 71 |
| JATS XML harvested | **71 / 71 (100.0%)** |
| Extracted ESM `.docx/.xlsx/.xls` files | 28 (across 13 papers) |
| Papers with extracted oligos | 33 |
| Deduplicated oligo records extracted | 259 |
| Unique oligo sequences BLASTed | 258 |
| Exact `statcheck` test strings found | 0 |
| Rat RefSeq DB available | No (documented; zero rat FPs emitted) |

## Seed Re-Verification (All 3 Seeds)
1. **`10.1186/s10020-024-00900-0` (`PMC11344439`, 2024)**: Full JATS XML + 2 ESM `.docx` files harvested & scanned. **No oligo tables/sequences present** (clean on Modality 2).
2. **`10.1186/s12951-025-03948-0` (`PMC12781770`, 2026)**: Full JATS XML + 1 ESM `.docx` file harvested & scanned. **8/8 mammalian qRT-PCR primers match exact intended genes** (clean).
3. **`10.3389/fimmu.2018.02647` (`PMC6251386`, 2018)**: Full JATS XML harvested & scanned. **CONFIRMED `L1` wrong-gene primers** (`h-GAPDH` R → `ACTB`, `h-TNF-α` F/R → `TGFA`). Note: `h-IL-10` F/R also hits `IL10` at 100.0% identity and was verified **valid**.

## Verified `L1` Wrong-Gene Primer Mismatches (4 Papers, 8 Sequences)
| PMCID / DOI | Year | Source | Claimed | Role | Sequence | Actual Gene (Accession) | Alignment | Note |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| `PMC6251386` / `10.3389/fimmu.2018.02647` | 2018 | `main_xml_table` | `h-GAPDH` | R | `AAGGAAGGCTGGAAGAGTGC` | `ACTB` (`ENST00000647275.1`) | 20/20 (100%, mm=0, `-`) | Mislabeled β-actin reverse primer |
| `PMC6251386` / `10.3389/fimmu.2018.02647` | 2018 | `main_xml_table` | `h-TNF-α` | F | `TTGCTGCCACTCAGAAACAG` | `TGFA` (`ENST00000444975.5`) | 20/20 (100%, mm=0, `+`) | Classic TNF-α vs TGF-α swap |
| `PMC6251386` / `10.3389/fimmu.2018.02647` | 2018 | `main_xml_table` | `h-TNF-α` | R | `ATCTGCCACAGTCCACCTG` | `TGFA` (`ENST00000444975.5`) | 19/19 (100%, mm=0, `-`) | Paired TGFA reverse primer |
| `PMC10197897` / `10.7150/ijbs.79461` | 2023 | `main_xml_prose` | `mouse-Cebpa` | R | `ACTTGGTTTTTCATAACAGCGGA` | `Runx2` (`ENSMUST00000160672`) | 23/23 (100%, mm=0, `-`) | Exact copy-paste from preceding `mouse-Runx2` R |
| `PMC7791988` / `10.1186/s13287-020-02078-8` | 2021 | `esm_docx` | `Hoxd10` | F | `TGTACAGTGCAGAGAAGCGG` | `Hoxc10` (`ENSMUST00000001699`) | 20/20 (100%, mm=0, `+`) | Full pair targets `Hoxc10`, not `Hoxd10` |
| `PMC7791988` / `10.1186/s13287-020-02078-8` | 2021 | `esm_docx` | `Hoxd10` | R | `GTGTCTGGACTGGAGTCTGC` | `Hoxc10` (`ENSMUST00000001699`) | 20/20 (100%, mm=0, `-`) | Paired `Hoxc10` reverse primer (also overlaps `Hoxc5`) |
| `PMC5743467` / `10.7150/thno.21234` | 2017 | `main_xml_prose` | `hsa-SPRY1` | F | `CCCACTGCTGACACAAGGAG` | `RSPRY1` (`ENST00000561641.1`) | 20/20 (100%, mm=0, `+`) | Classic `SPRY1` vs `RSPRY1` confusion |
| `PMC5743467` / `10.7150/thno.21234` | 2017 | `main_xml_prose` | `hsa-SPRY1` | R | `ACACTAGCCCATCCACATTTTG` | `RSPRY1` (`ENST00000561641.1`) | 22/22 (100%, mm=0, `-`) | Paired `RSPRY1` reverse primer |

## Verified `L2` ICLAC v14 Table-1 Misidentified Cell Line Hit (1 Paper)
| PMCID / DOI | Year | Cell Line | Contaminant | Table | Methods Context |
| --- | ---: | --- | --- | --- | --- |
| `PMC8344005` / `10.7150/thno.55334` | 2021 | `L-02` (`LO2`) | `HeLa` | Table 1 (`no_authentic_stock`) | "LO2 cells were incubated in RPMI 1640 medium (Biological Industries, Beit Haemek, Israel) with 10% F..." |

## Purged False Positives (Anti-Confirmation-Bias Control)
- **BLAST (23 raw candidates purged)**: `PMC10483711` (`m-` prefix spacing), `PMC12149588` (bacterial *S. aureus* `icaD`), `PMC10197897` (exact miRNAs & universal stem-loop primer), `PMC9687324` (`Omentin-1`/`Itln1` alias), `PMC7019162` (`Adipo`/`Adipoq`), `PMC7725610` (*Akkermansia* 16S prose label), `PMC5876344` (`ITLN2` prose label), `PMC5928900` (`Pdgf-bb`/`Pdgfb` alias).
- **ICLAC (3 raw hits purged)**: `PMC11015679` (`EPC` = Endothelial Progenitor Cell EVs), `PMC7797673` (`HEK` = `HEK293T`), `PMC7415816` (`BT-B` = Blood-Testis Barrier).

## Clinical/ML Math & `statcheck`
- Across all 71 OA JATS XMLs, **0** exact inline `t(df)=`, `F(df1,df2)=`, `r(df)=`, or `chi2(df)=` strings were reported (0 anomalies).
