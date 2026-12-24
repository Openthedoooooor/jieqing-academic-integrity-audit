# Seq / XML Forensics Audit Report: Bin Qi (祁斌)

- **Rank / Batch**: Rank #28 (Batch 6)
- **ORCID**: `0000-0003-2261-1550`
- **OpenAlex ID**: `A5101737901`
- **Affiliation**: Yunnan University (prior: University of Colorado Boulder; SIBS-CAS)
- **Primary Model**: *Caenorhabditis elegans* (with early *Arabidopsis* 2010–2013 & mammalian peptidoglycan extension 2026)
- **Overall Verdict**: **CLEAN** — **0 L1**, **0 L2**, **1 minor clerical typo** (`NOTE-01`)

---

## 1. Disambiguation & OA XML Harvest

| Metric | Value |
|---|---|
| Total confirmed career records (ORCID + OpenAlex + Europe PMC) | **37** (2010–2026) |
| Unique published articles | **24** |
| Preprints (`bioRxiv`) | **7** |
| *eLife* author response / duplicate version records | **5** author responses + **1** version dup |
| Purged homonyms | **0** (`100%` exact ORCID/author-ID verified) |
| Records with PMCID | **18** |
| JATS XML files downloaded | **18/18 (100.0%)** |
| Full-body JATS XMLs (`body > 500 chars`) | **16/18 (88.9%)** |
| Meta-only / embargoed XMLs | **2** (`PMC5617289` PNAS 2017; `PMC13684463` bioRxiv 2026) |
| XML parse errors | **0** |
| Supplementary links cataloged | **176** (143 non-PDF) |

---

## 2. Oligo / Primer / sgRNA / shRNA Integrity Audit (*C. elegans*-aware)

Valid *C. elegans*, *E. coli* 16S, *Arabidopsis*, and *Mus musculus* sequences were **never** penalized against human-only RefSeq.

| Check | Result |
|---|---|
| Oligo entries extracted from JATS XML | **32** (**28** unique across **8** papers) |
| Identical `F == R` primer pairs | **0** |
| Reverse-complement `F == rc(R)` pairs | **0** |
| Same-paper cross-gene duplicate sequences | **0** |
| Cross-paper shared sequences | **4** — *all* benign preprint→publication overlap (`PMC13405403` bioRxiv → `PMC13649122` *PLOS Biology*) |
| L1 / L2 sequence integrity findings | **0 L1 / 0 L2** |
| Minor clerical notes | **1** (`nsif-1` sgRNA duplicated `3–3′` / `3-3′` prose suffix in `PMC13405403` & `PMC13649122`; core 19-nt sequence valid) |

### Targeted NCBI `nt` QBLAST Verification (RID: `JT3CFC30014`, status: `READY`)

| Query | Length | Top NCBI `nt` Hit | Accession | Identity / Aln |
|---|---:|---|---|---|
| `PMC11618335_prdx2_F` | 25 | Caenorhabditis elegans Cosmid F09E5, complete sequence | `FO081044` | 25/25 |
| `PMC11618335_act1_F` | 21 | PREDICTED: Parasteatoda tepidariorum actin 403 (LOC107443493), transcr | `XM_016057373` | 21/21 |
| `PMC12494379_nsy1_F` | 20 | Caenorhabditis elegans Cosmid F33G12, complete sequence | `FO080686` | 20/20 |
| `PMC13649122_nsif1_sgRNA` | 19 | Caenorhabditis elegans ShKT domain-containing protein (tag-293), mRNA | `NM_072476` | 19/19 |
| `PMC13649122_epic1_sgRNA` | 20 | Caenorhabditis elegans Ascaris suum EPICuticlin protein related (epic- | `NM_070715` | 20/20 |
| `PMC13845084_shNod1` | 21 | PREDICTED: Mus musculus nucleotide-binding oligomerization domain cont | `XR_377400` | 21/21 |
| `PMC13845084_p62_sgRNA` | 20 | PREDICTED: Furipterus horrens sequestosome 1 (SQSTM1), mRNA | `XM_090290443` | 20/20 |

All 7/7 targeted sequences matched their expected *C. elegans* or mammalian target genes.

---

## 3. ICLAC v14 Table-1, Closed-Form `OR/HR/RR` Math & Live Notices

| Module | Scope | Automated Flags | Verified L1 / L2 | Verdict |
|---|---|---:|---:|---|
| ICLAC Register v14 Table-1 (body-only) | 560 entries / 529 patterns across 16 full-body XMLs | 0 | 0 / 0 | **CLEAN (100%)** |
| Closed-form `OR / HR / RR` CI math | 16 full-body XMLs (0 instances) | 0 | 0 / 0 | **CLEAN (100%)** |
| Live CrossRef notice check | 37 DOIs | 0 retractions, 0 EOCs, 0 corrections | 0 / 0 | **CLEAN (100%)** |

---

## 4. Per-Paper OA XML Audit Ledger (18 PMCIDs)

| Year | PMCID | DOI | Venue | Oligos | Verdict |
|---:|---|---|---|---:|---|
| 2010 | `PMC2935865` | `10.1093/jxb/erq200` | Journal of Experimental Botany | 4 | CLEAN |
| 2011 | `PMC3228730` | `10.1186/1477-5956-9-72` | Proteome Science | 4 | CLEAN |
| 2016 | `PMC5063967` | `10.1038/ncomms13018` | Nature Communications | 0 | CLEAN |
| 2017 | `PMC5478268` | `10.7554/elife.26243` | eLife | 0 | CLEAN |
| 2017 | `PMC5617289` | `10.1073/pnas.1707937114` | Proceedings of the National Academy of Sciences | 0 | META_ONLY_NO_BODY |
| 2018 | `PMC6206405` | `10.15698/mic2018.10.653` | Microbial Cell | 0 | CLEAN |
| 2023 | `PMC9826974` | `10.1016/j.xpro.2022.101990` | STAR Protocols | 0 | CLEAN |
| 2024 | `PMC11021419` | `10.1038/s41467-024-47530-y` | Nature Communications | 0 | CLEAN |
| 2024 | `PMC11377039` | `10.7554/elife.94181.3` | eLife | 0 | CLEAN |
| 2024 | `PMC11458176` | `10.7554/elife.92994` | eLife | 3 | CLEAN |
| 2024 | `PMC11618335` | `10.1038/s41467-024-55013-3` | Nature Communications | 7 | CLEAN |
| 2025 | `PMC12462476` | `10.1038/s41467-025-63712-8` | Nature Communications | 0 | CLEAN |
| 2025 | `PMC12494379` | `10.7554/elife.104028` | eLife | 3 | CLEAN |
| 2025 | `PMC13405403` | `10.1101/2025.06.28.662087` | preprint | 4 | CLEAN |
| 2026 | `PMC12956088` | `10.1371/journal.pbio.3003685` | PLOS Biology | 0 | CLEAN |
| 2026 | `PMC13649122` | `10.1371/journal.pbio.3004016` | PLOS Biology | 4 | CLEAN |
| 2026 | `PMC13684463` | `10.64898/2026.08.28.747948` | bioRxiv (Cold Spring Harbor Laboratory) | 0 | META_ONLY_NO_BODY |
| 2026 | `PMC13845084` | `10.1038/s44321-026-00548-9` | EMBO Molecular Medicine | 3 | CLEAN |
