# Modality 2 Audit Report — Zhenji Gan (`甘振继`, Rank 141 / Overall 143)

- **Institution**: Model Animal Research Center, Nanjing University / Nanjing Drum Tower Hospital
- **ORCID**: `0000-0001-5940-207X` | **OpenAlex**: `A5059667799`
- **Seeds**: `10.1038/s41467-023-42690-9` (`PMC10628247`), `10.1038/s41467-025-66684-x` (`PMC12749971`)
- **Final Verdict**: **CLEAN — `0` confirmed L1/L2 findings (`0%` false positives)**

## 1. Corpus Disambiguation & Era Split

| Metric | Count |
|---|---:|
| Candidate PMIDs queried (PubMed ESearch + EuropePMC) | 92 |
| PubMed EFetch XML parsed | 92 |
| Rejected homonyms / unrelated `Gan Z*` papers | 38 |
| Kept total records | 54 |
| Kept unique non-erratum articles | 52 |
| Kept published erratum notices (separated) | 2 |
| Era split (non-erratum): **US era** / **NJU era** | **7** / **45** |
| Kept papers with PMCID | 37 |
| OA PMC JATS XMLs downloaded (AWS S3 `pmc-oa-opendata` + EuropePMC) | **24** |
| Era split (XML audited): **US era** / **NJU era** | **1** / **23** |
| ESM files downloaded / tabular & docx scanned | 52 / 46 |

> **Note on OpenAlex**: `A5059667799` profile confirmed `works_count=65` (works pagination returned HTTP 429; full discovery anchored on ORCID + PubMed EFetch XML + EuropePMC core).

## 2. Primer / siRNA / shRNA / sgRNA BLAST Audit (`blastn-short`, human & mouse RefSeq)

- **Unique `(PMCID, seq)` oligos extracted**: `255` across `17` papers (`241` unique sequences BLASTed).
- **Oligo categories**: {'sirna_shrna_sgrna': 25, 'cloning_mutagenesis_probe': 4, 'rt_qpcr_or_unspecified': 35, 'unspecified_oligo': 174, 'chip_promoter_enhancer': 5, 'genotyping_oligo': 4, 'mtdna_oligo': 8}
- **Raw BLAST summary**: {'exact_match_ok': 28, 'no_transcript_hit': 23, 'non_mrna_segregated:cloning_mutagenesis_probe': 4, 'near_match_1mm': 9, 'non_mrna_segregated:unspecified_oligo': 174, 'non_mrna_segregated:chip_promoter_enhancer': 5, 'non_mrna_segregated:genotyping_oligo': 4, 'non_mrna_segregated:mtdna_oligo': 8}
- **Candidate anomalies adjudicated**: `32` → **`0` confirmed L1/L2**, `32` L3 benign/explained:
  - `PMC10628247` (seed 1, 1 oligo): T7 promoter (`TAATACGACTCACTATAGGGAGA`) + exact 17/21 nt mouse `Fnip1` IVT sgRNA template.
  - `PMC10849678`, `PMC5048369` (2 oligos): `Fnip1` siRNA with 3′ `TT` overhang (`19/19` nt = `100%` exact human/mouse).
  - `PMC12822411` (1 oligo): `Slc40a1` siRNA with 3′ `TT` overhang (`19/19` nt = `100%` exact mouse).
  - `PMC3490865` (US era 2012, 1 oligo): Adenoviral JNK1 (`Mapk8`) shRNA target (`20/21` nt = `95.2%`, 1 mm vs mouse RefSeq).
  - `PMC4567341` (2 oligos) & `PMC5356514` (16 oligos): Collaborative *Drosophila melanogaster* papers (miR-137 stem-loop RT & *Drosophila* RT-qPCR primers — expected non-mammalian cross-species non-hits).
  - `PMC7939439` (1 oligo): Plasmid `RT IRES` vector primer (non-endogenous).
  - `PMC8031738` (8 oligos): `sgRNA-1..4` with 4-nt `TAGG`/`AAAC` cloning overhangs (`pgen.1009488.s012.docx`); `sgRNA-2/3` exact `Fnip1` matches, `sgRNA-1/4` intronic/genomic CRISPR KO guides.

## 3. ICLAC v14 Misidentified Cell-Line Screen (`608` entries, `<ref-list>` excluded)

- **Unique normalized `(name, table)` entries scanned**: `606` (from `Cross-Contaminations_v14_distribution.xlsx`, 608 total records).
- **Raw hits**: `6` → **`0` confirmed L1/L2**, `6` L3 false positives:
  - `HEK` (`PMC10075967`, `PMC10849678`, `PMC4567341`, `PMC7939439`): Substring match to `HEK293` / `HEK293T` / `HEK293FT` (NOT ICLAC-registered misidentified line `"HEK"`).
  - `DAPT` (`PMC11425867`): γ-secretase inhibitor small-molecule drug (not a cell line).
  - `183` (`PMC11851484`): Citation bracket `[183]` (not a cell line).

## 4. Clinical / ML Math, `statcheck`, & Notice Status

- **`statcheck` (case-insensitive)**: `0` formal `t/F/r/χ²` strings extracted across 24 XMLs; `0` mismatches.
- **Percentage arithmetic (`a/b (c%)`)**: `0` flags.
- **Live Crossref / PubMed Notices**: `0` retractions, `0` expressions of concern; **`2` publisher Corrections/Errata** (both benign, non-retraction):
  - *Nat Cell Biol* 2023 (`10.1038/s41556-023-01155-3`, PMID `37217599`) ← Correction `10.1038/s41556-026-02156-8` (PMID `43086422`, Nov 2026).
  - *Nat Metab* 2025 (`10.1038/s42255-024-01176-8`, PMID `39747484`) ← Correction `10.1038/s42255-025-01232-x` (PMID `39934458`, Mar 2025).

## 5. Seed Paper Verification

- **`10.1038/s41467-023-42690-9` (`PMC10628247`, 2023 *Nat Commun*)**: XML + Source Data `MOESM4_ESM.xlsx` audited — `0` L1/L2 findings, not retracted.
- **`10.1038/s41467-025-66684-x` (`PMC12749971`, 2025 *Nat Commun*)**: XML + 5 metabolomics/tracing `MOESM3..7_ESM.xlsx` audited — `0` L1/L2 findings, not retracted.
