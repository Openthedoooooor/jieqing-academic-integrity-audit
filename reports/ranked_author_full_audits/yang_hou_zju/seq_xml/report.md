# Modality 2 Audit Report: Yang Hou (侯阳, Zhejiang University)

- **Rank**: 136 (`overall_rank 138`)
- **Affiliation**: College of Chemical and Biological Engineering, Zhejiang University (ZJU)
- **ORCID**: `0000-0001-9795-8503`
- **OpenAlex**: `A5074169832` (549 works reported in profile)
- **Seeds**: `10.1038/s41467-025-62290-z` (`PMC12307728`), `10.1038/s41467-026-73899-z` (`PMC13396357`)
- **Overall Verdict**: **CLEAN** (0 retractions, 0 EoCs, 0 verified ICLAC v14 hits, 0 oligo defects, 0 statcheck issues, 0 FE math anomalies; 1 minor historical erratum from 2020)

## 1. Strict Homonym Firewall & Denominators

Because **Yang Hou (`侯阳`)** shares an exact name with a prolific **radiology/medical imaging PI at Shengjing Hospital / China Medical University (125 PubMed / 125 EuropePMC papers)** as well as a **psychology/NF1 researcher at Florida State University**, a strict ORCID + exact full name + ZJU/era affiliation + chemistry/electrocatalysis topic firewall was enforced using PubMed EFetch XML author-level affiliations.

| Metric | Count |
|---|---|
| EuropePMC `AUTHORID:"0000-0001-9795-8503"` | 100 |
| EuropePMC `Yang Hou` + ZJU/DUT/Dresden/UWM | 185 |
| Merged unique candidate pool (incl. seeds) | 191 |
| **Verified Clean ZJU Corpus** | **167** (98 exact ORCID XML + 2 seeds + 67 exact ZJU/era chem) |
| Rejected inside merged pool | 24 (17 Shengjing/CMU radiology + 5 unverified/FSU + 2 non-chem clinical/FSU) |
| Separate Shengjing/CMU radiology homonym pool purged | **125** (EuropePMC) / **125** (PubMed) |
| Clean corpus papers with PMCID | 44 |
| OA PMC JATS XMLs downloaded & parsed | **36/44** (incl. **both** seeds) |
| Live Crossref notice checks completed | 41 |

> **Homonym Firewall Verification**: `10.1016/j.jcmg.2019.06.018` (*JACC Cardiovasc Imaging*, "CT FFR for Ischemia-Specific CAD...", which carries a 2022 Erratum) was **correctly REJECTED** as `shengjing_cmu_radiology_homonym` and excluded from Yang Hou (ZJU).

## 2. Notice & Retraction Status (Clean Corpus + Seeds)

- **Retractions**: **0**
- **Expressions of Concern (EoC)**: **0**
- **PubMed Errata (clean corpus)**: **1**
  - `10.1007/s40820-020-00443-z` (*Nano-Micro Letters*, 2020, PMID `34138102`): *ErratumIn* `10.1007/s40820-020-00463-9` (*Nanomicro Lett.* 2020 Jun 24;12(1):134, PMID `34138124`). Minor historical correction, not a retraction or EoC.
- **Seed 1** (`10.1038/s41467-025-62290-z`, `PMC12307728`): Parsed (`118,983` bytes), Crossref `update_to=None`, `retracted=False`, 0 issues.
- **Seed 2** (`10.1038/s41467-026-73899-z`, `PMC13396357`): Parsed (`111,458` bytes), Crossref `update_to=None`, `retracted=False`, 0 issues.

## 3. Materials/Electrocatalysis-Safe Modality 2 Forensic Scan (36 OA PMC XMLs)

| Check | Screened | Verified Anomalies | Notes |
|---|---|---|---|
| ICLAC v14 Misidentified Cell Lines (strict mammalian cell-culture ctx) | 563 identifiers (from 608 DB rows) | **0** | 0 raw token matches; 1/36 paper (`PMC13586381`, biohybrid) mentioned cell keyword without ICLAC hits |
| Biomedical Nucleic-Acid Oligos / Primers | 36 XMLs | **0** | 0 genuine primers/shRNAs/sgRNAs; `blastn-short` not required |
| `statcheck` (`t`, `F`, `chi2`) | 36 XMLs (0 formal APA stats) | **0** | Expected for electrocatalysis/materials corpus |
| Faraday Efficiency (`FE`) Table Math (`sum > 105%` or `|rep - sum| > 5%`) | 2 tables | **0** | 0 anomalous rows |
| Faraday Efficiency (`FE`) Prose (`FE > 102%`) | 36 XMLs | **0** | 0 impossible single-product FE claims |

## 4. Unavailable OA XMLs (8/44)

Eight clean PMCIDs timed out or returned HTTP 500 from both `pmc-oa-opendata` S3 prefixes and EuropePMC `fullTextXML` (`PMC13452494`, `PMC13452563`, `PMC9579180`, `PMC12381035`, `PMC8152678`, `PMC8863947`, `PMC11538659`, `PMC7787988`). No anti-bot bypass was attempted.

## 5. Hygiene Confirmation

- Bulky temporary `xmls/` and `esm/` directories deleted on R1 after generating compact deliverables.
- Programmatically verified **0 absolute server-home path leaks** and **0 raw email leaks** in `summary.json`, `seq_xml_verdicts.json`, and `report.md`.
