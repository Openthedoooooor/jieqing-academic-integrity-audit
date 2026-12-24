# R47 Xia Zhu (朱霞, USTC) — Full-Career Legal OA Seq/XML Audit

- **Author**: Xia Zhu (朱霞), Division of Life Sciences and Medicine / First Affiliated Hospital of USTC
- **ORCID**: `0000-0001-6732-9570` | **OpenAlex**: `A5021264172` (92 raw conflated works; works API HTTP 429, recalled via ORCID + EuropePMC + PubMed)
- **Audit Date (UTC)**: `2026-12-24T04:10:43Z`
- **Overall Verdict**: **CLEAN** — `0` BLAST L1, `0` ICLAC v14 L2, `0` closed-form OR/HR/RR or statcheck decision errors

## 1. Identity Disambiguation & Homonym Purge

| Metric | Count |
|---|---:|
| Raw merged candidates (ORCID + EuropePMC + PubMed) | 571 |
| **Purged homonyms / non-USTC / non-neuroscience** | **551** |
| **Verified USTC neuroscience Xia Zhu records** | **20** (18 research/preprint + 2 correction notices) |
| — `shared_with_Zhi_Zhang` | 20 (all 20 verified records) |
| — `independent_of_Zhi_Zhang` | 0 (6 initially matched USTC ChemPhys / CIAC Changchun / AHMU Pathology homonyms were manually verified and purged) |

> **Note on PubMed 2026 published version**: `PMID 41691625` (*Cell Rep* 2026, `10.1016/j.celrep.2026.117070`) is the published version of the 2024 Research Square preprint (`10.21203/rs.3.rs-4473024/v1`) already counted in the manifest (no PMC XML available).

## 2. OA XML & Supplementary Denominator

- **PMC IDs found**: `8` (`6` full JATS XMLs downloaded & audited; `2` *Acta Pharmacol Sin* PMCIDs `PMC12644522` & `PMC10310783` returned unavailable XML).
- **Real Open Access Springer Nature / *Nature* Portfolio supplements audited**: `23` files (`861,456` extracted characters across *Nat Commun*, *Nat Neurosci*, and *Nat Metab* Supplementary Information, Reporting Summaries, Statistical Tables, Source Data, and Peer Review files). Six `1,817 B` PMC `/bin/` HTML challenge stubs were detected, deleted, and **excluded** from the scanned denominator.

## 3. Forensic Results

| Check | Denominator | Hits / Errors | Verdict |
|---|---:|---:|---|
| Primer / siRNA / shRNA / sgRNA extraction & BLAST (`hg38`/`mm39`/`rat` RNA+chrM + `hg38`/`mm39` gDNA) | 6 PMC XMLs + 23 real OA supplements | 0 oligos extracted / 0 BLAST L1 (`0` shared, `0` independent) | **CLEAN** (no oligo sequences reported; systems neuro lab focused on optogenetics/chemogenetics/imaging/electrophysiology) |
| Verbatim F == R duplicate primers | 0 pairs | 0 | **CLEAN** |
| ICLAC v14 Table-1 cell line scan (body only, excl. ref-list) | 560 entries × (6 XMLs + 23 OA supplements) | 0 hits / 0 L2 | **CLEAN** |
| Closed-form OR / HR / RR 95% CI math | 6 XMLs | 0 reported / 0 alerts | **N/A (CLEAN)** |
| Statcheck (`t`, `F`, `χ²`, `r`, `z` decision errors) | 12 XML + 2 supp expressions = 14 | 0 decision errors | **CLEAN** |

## 4. Audited PMC JATS XML Papers (`N = 6`, all `shared_with_Zhi_Zhang`)

| Year | Journal | PMCID | DOI | Xia Zhu Role | Oligos | BLAST L1 | ICLAC L2 | Statcheck Err |
|---|---|---|---|---|---:|---:|---:|---:|
| 2026 | Nat Commun | `PMC12868878` | `10.1038/s41467-025-68057-w` | `corresponding_last` | 0 | 0 | 0 | 0 |
| 2025 | Nat Commun | `PMC11845469` | `10.1038/s41467-025-57050-y` | `corresponding_last` | 0 | 0 | 0 | 0 |
| 2025 | Adv Sci (Weinh) | `PMC11714174` | `10.1002/advs.202406766` | `middle` | 0 | 0 | 0 | 0 |
| 2024 | Proc Natl Acad Sci U S A | `PMC10945766` | `10.1073/pnas.2312136121` | `corresponding_last` | 0 | 0 | 0 | 0 |
| 2021 | J Biol Chem | `PMC7948800` | `10.1016/j.jbc.2021.100277` | `middle` | 0 | 0 | 0 | 0 |
| 2019 | Cell Rep | `PMC7020652` | `10.1016/j.celrep.2019.11.003` | `first` | 0 | 0 | 0 | 0 |

## 5. Additional Verified Non-XML USTC Records (for Completeness)

| Year | Journal | DOI | Role | Note |
|---|---|---|---|---|
| 2026 | Nature Metabolism | `10.1038/s42255-026-01648-z` | `co_first` | Correction notice |
| 2026 | Cell Rep | `10.1016/j.celrep.2026.117570` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2025 | Acta Pharmacol Sin | `10.1038/s41401-025-01621-8` | `middle` | PMC XML unavailable |
| 2024 | Nature Neuroscience | `10.1038/s41593-023-01561-8` | `first` | No PMCID (Nature OA supps audited where available) |
| 2024 | Anesthesiology | `10.1097/aln.0000000000004880` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2024 | Cell Rep | `10.21203/rs.3.rs-4473024/v1` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2023 | Acta Pharmacol Sin | `10.1038/s41401-022-01046-7` | `middle` | PMC XML unavailable |
| 2023 | Nature Metabolism | `10.1038/s42255-023-00866-z` | `co_first` | No PMCID (Nature OA supps audited where available) |
| 2022 | Nature Metabolism | `10.1038/s42255-022-00688-5` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2021 | Neuron | `10.1016/j.neuron.2021.06.012` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2021 | Nat Neurosci | `10.1038/s41593-021-00811-x` | `first` | No PMCID (Nature OA supps audited where available) |
| 2020 | Pain | `10.1097/j.pain.0000000000001724` | `middle` | No PMCID (Nature OA supps audited where available) |
| 2019 | Nat Neurosci | `10.1038/s41593-019-0522-0` | `middle` | Correction notice |
| 2019 | Nat Neurosci | `10.1038/s41593-019-0468-2` | `middle` | No PMCID (Nature OA supps audited where available) |
