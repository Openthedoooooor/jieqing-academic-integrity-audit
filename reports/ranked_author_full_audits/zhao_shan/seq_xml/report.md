# Seq / XML Forensics Audit Report: Zhao Shan (单昭)

- **Rank**: #88
- **ORCID**: `0000-0001-5064-1023`
- **OpenAlex ID**: `A5077703539`
- **Affiliation**: Center for Life Sciences, School of Life Sciences, Yunnan University (prior collaborator: UTHealth Houston / McGovern Medical School)
- **Research Profile**: Dual-track — (a) **Shared with R28 Bin Qi (`祁斌`)**: *C. elegans*, bacterial diet/peptidoglycan, gut microbiota & mammalian P62 extension; (b) **Independent of Bin Qi**: mammalian liver injury, Kupffer cells, hepatic macrophages & Chi3l1
- **Overall Verdict**: **CLEAN** — **0 L1**, **0 L2**, **1 benign technical note (`NOTE-01`)**

---

## 1. Disambiguation & OA XML Harvest

| Metric | Value |
|---|---|
| Total merged candidate records (ORCID + OpenAlex + EuropePMC + PubMed) | **89** |
| Verified career records (incl. preprints & eLife version records) | **40** |
| Purged homonyms / unverified candidates | **49** |
| Verified records with PMCID | **14** (**7** shared with R28 Bin Qi, **7** independent) |
| JATS XML files downloaded | **14/14 (100.0%)** |
| Full-body JATS XMLs (`body > 500 chars`) | **13/14 (92.9%)** |
| Meta-only XMLs | **1** (`PMC13684463` bioRxiv 2026) |
| XML parse errors | **0** |
| Supplementary links cataloged | **160** (133 non-PDF) |
| Springer/Nature ESM `.xlsx` files fetched & scanned | **16** (`PMC12462476` & `PMC13845084`) |

---

## 2. *C. elegans*-Safe Oligo Audit & Mammalian RefSeq BLAST

Valid *C. elegans* and bacterial primers were **never** flagged against human/mouse RefSeq. Mammalian RefSeq `blastn-short` (`mouse_transcripts` & `human_transcripts`, `-num_threads 4`) was executed **exclusively** on genuinely mammalian/mixed-model oligos (`PMC13845084`).

| Check | Result |
|---|---|
| Oligo entries extracted (main-text JATS XML + Springer ESM `.xlsx`) | **52** (**50** unique across **4** papers) |
| *C. elegans* / bacterial oligos (`PMC11618335`, `PMC12462476`, `PMC12494379`) | **15** (all *C. elegans*-safe; 0 broken pairs, 0 duplicates) |
| Mammalian / mixed oligos BLASTed (`PMC13845084` Table EV1 + XML) | **37** (all gene-specific oligos on-target) |
| Identical `F == R` broken pairs | **0** |
| Reverse-complement `F == rc(R)` duplicates | **0** |
| Garbage / homopolymer sequences | **0** |
| Same-paper cross-gene duplicate errors | **0** (2 benign U6 promoter backbone primer reuses: `NOTE-01`) |
| Cross-paper shared sequences | **0** |
| Verified L1 / L2 sequence integrity findings | **0 L1 / 0 L2** |

### Key Mammalian BLAST Verification Highlights (`PMC13845084`, Shared with R28 Bin Qi)

- `Nod1` qPCR F/R (`CCTGAAGCAGAACACCACACTG` / `CTTGGCTGTGATGCGATTCTGG`): **22/22 (100%) mouse `Nod1`**
- `Nod2` qPCR F/R (`CCTAGCACTGATGCTGGAGAAG` / `CGGTAGGTGATGCCATTGTTGG`): **22/22 (100%) mouse `Nod2`**
- `plko.shNod1` (`CAGGGCCAGTCTTACGAATTT`): **21/21 (100%) mouse `Nod1`**
- `sgP62` (`GCGAGATCCGCCGCTTCAGC`): **20/20 (100%) mouse `Sqstm1` (p62)**
- `Map1lc3b` (LC3) cloning primers: **22–23 nt (100%) mouse `Map1lc3b`** (with expected 5' tag/restriction overhangs)
- `Pmcherry-C1-P62-F`: **16/16 (100%) human `SQSTM1`** start-codon overhang match
- `sgCtrl` (`GCCACACCTGTCTAGCATGAC`): non-targeting control sgRNA (15-nt seed hit only, expected)
- `NOTE-01`: `AAV-U6Sh-F/R` and `AAV-shNOD1-F/R` share identical U6 promoter cassette cloning backbone primers — legitimate molecular cloning reuse.

---

## 3. ICLAC v14, Closed-Form `OR/HR/RR` Math, `statcheck` & Live Notices

| Module | Scope | Automated Flags | Verified L1 / L2 | Verdict |
|---|---|---:|---:|---|
| ICLAC Register v14 (body-only) | 608 entries (Table-1: 560, Table-2: 48), 737 patterns across 13 XMLs | 0 raw / 0 ctx | 0 / 0 | **CLEAN (100%)** |
| Closed-form `OR / HR / RR` CI math | 13 full-body XMLs (0 instances) | 0 | 0 / 0 | **CLEAN (100%)** |
| `statcheck` (`t`, `F`, `r`, `χ²`) | 13 full-body XMLs (0 instances) | 0 | 0 / 0 | **CLEAN (100%)** |
| Live CrossRef notice check | 40 verified DOIs | 0 retractions, 0 EOCs, 0 corrections | 0 / 0 | **CLEAN (100%)** |

---

## 4. Per-Paper OA XML Audit Ledger (14 Verified PMCIDs)

### A. Shared with R28 Bin Qi (7 PMCIDs; 6 full-body CLEAN, 1 meta-only)

| Year | PMCID | DOI | Journal | Model | Oligos | Verdict |
|---:|---|---|---|---|---:|---|
| 2024 | `PMC11458176` | `10.7554/elife.92994` | eLife | `mixed_mammalian_elegans` | 0 | **CLEAN** |
| 2024 | `PMC11618335` | `10.1038/s41467-024-55013-3` | Nature Communications | `c_elegans_bacterial` | 1 | **CLEAN** |
| 2025 | `PMC12462476` | `10.1038/s41467-025-63712-8` | Nature Communications | `c_elegans_bacterial` | 11 | **CLEAN** |
| 2025 | `PMC12494379` | `10.7554/elife.104028` | eLife | `c_elegans_bacterial` | 3 | **CLEAN** |
| 2026 | `PMC12956088` | `10.1371/journal.pbio.3003685` | PLoS biology | `c_elegans_bacterial` | 0 | **CLEAN** |
| 2026 | `PMC13684463` | `10.64898/2026.08.28.747948` | bioRxiv | `c_elegans_bacterial` | 0 | **META_ONLY_NO_BODY** |
| 2026 | `PMC13845084` | `10.1038/s44321-026-00548-9` | EMBO Molecular Medicine | `mixed_mammalian_elegans` | 37 | **CLEAN** |

### B. Independent of Bin Qi (7 PMCIDs; 7/7 full-body CLEAN)

| Year | PMCID | DOI | Journal | Model | Oligos | Verdict |
|---:|---|---|---|---|---:|---|
| 2020 | `PMC7180226` | `10.3389/fimmu.2020.00322` | Frontiers in immunology | `review` | 0 | **CLEAN** |
| 2021 | `PMC8233036` | `10.7554/elife.68571` | eLife | `mammalian` | 0 | **CLEAN** |
| 2023 | `PMC9847341` | `10.1093/abt/tbac027` | Antibody therapeutics | `mammalian` | 0 | **CLEAN** |
| 2023 | `PMC9895469` | `10.1186/s13619-022-00152-5` | Cell Regeneration | `review` | 0 | **CLEAN** |
| 2026 | `PMC13211875` | `10.7554/elife.109206` | eLife | `mammalian` | 0 | **CLEAN** |
| 2026 | `PMC13309125` | `10.7554/elife.107023` | eLife | `mammalian` | 0 | **CLEAN** |
| 2026 | `PMC13707374` | `10.7554/elife.108646` | eLife | `mammalian` | 0 | **CLEAN** |
