# Modality 2 Audit Report — Rank 69: Cheng Luo (罗成, SIMM, CAS)

- **ORCID**: `0000-0003-3864-8382` | **OpenAlex**: `A5024637740`
- **Affiliation Anchor**: Shanghai Institute of Materia Medica (SIMM), Chinese Academy of Sciences
- **Homonym Guardrail**: **PASSED** — strictly anchored on ORCID + SIMM/drug discovery affiliations; **0** UESTC neuroimaging `Cheng Luo` homonyms retained.
- **Known Seeds Re-Verified**: `10.1038/s41467-022-30338-z` (`PMC9085743`), `10.1038/s41467-023-41435-y` (`PMC10522591`), `10.7150/thno.30707` (`PMC6857059`).

## Clean Denominators

| Metric | Count |
|---|---:|
| Verified SIMM corpus (EuropePMC + ORCID + Seeds) | **379** (`266` strong SIMM aff, `90` ORCID, `20` SIMM query, `3` seeds) |
| Verified papers with PMCID | **145** |
| JATS XML fetched & audited (`ncbi_efetch_xml`) | **114** (`31` non-OA / no XML) |
| Papers with ESM downloaded | **13** (`18` files) |
| Papers with oligos harvested | **28** (`251` total entries: `43` ESM, `208` XML; `234` unique sequences BLASTed) |
| ICLAC v14 Table-1 entries scanned (`no_authentic_stock`) | **560** (`546` CI + `106` CS patterns) |

## Verified Findings

### 1. ICLAC v14 Table-1 Misidentified Cell Lines (**L2**: `7` papers, `8` occurrences)

| Year | PMCID | DOI | Cell Line | ICLAC ID | Contaminant | Location | Seed? |
|---:|---|---|---|---|---|---|---|
| 2024 | `PMC10859532` | `10.1016/j.jpha.2023.08.021` | **SMMC-7721** | `ICLAC-00554` | HeLa | Methods | No |
| 2024 | `PMC11039692` | `10.1038/s41392-024-01805-4` | **SGC-7901** | `ICLAC-00577` | HeLa | Results (xenograft) | No |
| 2023 | `PMC10044308` | `10.1002/mco2.245` | **OV2008** | `ICLAC-00522` | ME-180 | Methods | No |
| 2019 | `PMC6857059` | `10.7150/thno.30707` | **L02** (`L-02`) | `ICLAC-00575` | HeLa | Methods | **Yes** |
| 2018 | `PMC5822613` | `10.1186/s12943-018-0813-1` | **SMMC-7721** | `ICLAC-00554` | HeLa | Methods | No |
| 2012 | `PMC3823425` | `10.1111/j.1582-4934.2012.01541.x` | **BEL-7402** | `ICLAC-00549` | HeLa / HCT 8 | Methods | No |
| 2012 | `PMC3823425` | `10.1111/j.1582-4934.2012.01541.x` | **SMMC-7721** | `ICLAC-00554` | HeLa | Methods | No |
| 2009 | `PMC2654064` | `10.1371/journal.pone.0004881` | **SMMC7721** | `ICLAC-00554` | HeLa | Results (xenograft) | No |

All 11 other raw Methods pattern matches (`McCoy` medium, `T1` antibody/RNase/T1/2, `SH3` domain, citation `222`, `C16` ceramide, `NS3` protease) were verified false positives and excluded.

### 2. Primer / siRNA / sgRNA Local BLASTn (`0` true mismatches)

- Local `blastn` (`-task blastn-short -word_size 7 -dust no -soft_masking false -perc_identity 88 -num_threads 4`) against human (`254,065` transcripts) and mouse (`142,361` transcripts) RefSeq/Ensembl DBs with `gene_aliases.sqlite` (`464,415` keys).
- Raw verdict counts: `14` exact/1mm human, `8` exact/1mm mouse, `10` RC human, `6` RC mouse, `68` no transcript hit (intronic/promoter/plasmid/non-coding), `89` unmapped (no gene label), `9` near off-target/isoform, `47` raw `GENE_MISMATCH_CANDIDATE`, `8` raw shared-seq anomalies.
- **Adjudication**: **0 true primer/siRNA/sgRNA gene mismatches** and **0 true shared-seq anomalies**. Key XML context verifications:
  - `PMC9085743` (seed `10.1038/s41467-022-30338-z`): `GCACAGAGCCTCGCCTT` & `GTTGTCGACGACGAGCG` are explicitly labeled `ACTB` F/R primers in XML (`human:ACTB`, 0 mm, 100% cov); regex grabbed `HSPA6` from the preceding sentence.
  - `PMC10524856` (`10.1016/j.ccell.2023.04.019`): `TAACAATCGATAGCTTTCTTG` is explicitly labeled `mouse Adrb2` siRNA in XML (`mouse:ADRB2`, 0 mm, 100% cov).
  - `PMC10470253` (`10.1016/j.molmet.2023.101789`): `CCACAGAAGCGCCAATCACT` & `CCAAGTGATTGGCGCTTCTG` are explicitly `PRDX1` gRNAs (`mouse:PRDX1`, 0 mm, 100% cov).
  - `PMC4288171` (`10.1093/nar/gku1276`): `AAATAGCCGCTGCTTGTGAGA` is explicitly labeled `FTO` mRNA target sequence (`human:FTO`, 0 mm, 100% cov).
  - `PMC11601937` (`10.1172/jci181612`): `AGGTCGGTGTGAACGGATTTG` is explicitly labeled `GAPDH` forward primer (triggered by pseudogene `GAPDH-PS15` / paralogs).

### 3. Clinical/ML Math & `statcheck` (`0` true errors)

- **`statcheck`**: **0** reporting errors, **0** gross decision errors across 114 JATS XML papers.
- **Clinical/ML Math**: **0** true errors. The 2 raw `IMPOSSIBLE_AUC` flags in `PMC9186373` (`10.1080/14756366.2022.2079640`) are pharmacokinetic area-under-the-curve metrics (`AUC of 867.2 ± 15.9 h ng/mL` and `AUC of 427.2 ± 60.0 h ng/mL`), not ROC AUC.

## Seed Paper Status

1. `PMC10522591` (`10.1038/s41467-023-41435-y`, 2023): XML + `MOESM4` zip audited; `0` BLAST mismatches, `0` ICLAC v14 `L2`, `0` math/`statcheck` errors.
2. `PMC9085743` (`10.1038/s41467-022-30338-z`, 2022): XML + `MOESM4` xlsx audited; `2` `ACTB` primers verified clean (`0` mm), `0` ICLAC v14 `L2`, `0` math/`statcheck` errors.
3. `PMC6857059` (`10.7150/thno.30707`, 2019): XML audited; **1 ICLAC v14 `L2` hit (`L02` / `ICLAC-00575`, HeLa-contaminated)**, `0` BLAST mismatches, `0` math/`statcheck` errors.
