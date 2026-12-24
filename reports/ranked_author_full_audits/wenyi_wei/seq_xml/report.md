# Modality 2 Audit Report — Rank 64: Wenyi Wei (魏文毅)

- **Institution**: Beth Israel Deaconess Medical Center, Harvard Medical School
- **Identifiers**: ORCID `0000-0003-0512-3811` | OpenAlex `A5005394879`
- **Modality**: Primer / siRNA / sgRNA BLAST (`blastn-short`, `-num_threads 4`) + ESM `.docx/.xlsx/.csv` + JATS XML ICLAC v14 Table-1 (`L2`) + `statcheck` & Closed-Form Ratio/CI Math
- **Audit Date**: 2026-12-24
- **Overall Result**: **`0` Verified L1** | **`4` Verified ICLAC v14 Table-1 `L2` (experimental use)** | **`0` `statcheck` / Ratio-CI Errors**

## 1. Clean Denominators & Disambiguation

| Metric | Count |
|---|---:|
| Verified disambiguated works (ORCID + EuropePMC + BIDMC/Harvard) | `256` |
| Works with PMCID | `251` |
| Open Access in EuropePMC (`in_epmc_oa`) | `101` |
| Full-text JATS XMLs fetched & audited | `175` |
| ESM table/doc attachments found / downloaded & scanned | `113` / `73` (`34` papers) |
| Papers with extracted oligo sequences | `55` |
| Unique `(paper, oligo)` sequences BLASTed (human + mouse RefSeq) | `447` |
| ICLAC v14 Table-1 strict patterns scanned | `501` |

*Disambiguation note*: OpenAlex author record confirmed (`works_count=364`); OpenAlex `/works` returned HTTP 429, so the disambiguated OA/PMC corpus was assembled via EuropePMC ORCID (`0000-0003-0512-3811`) plus strict `Wenyi Wei` / `BIDMC` affiliation queries with zero homonym contamination.

### Audited XML Corpus Attribution Breakdown (`N = 175`)
- **Collaboration scope**: `US_only`: **`88`** (`50.3%`) | `US_China_collab`: **`82`** (`46.9%`) | `other_or_unknown`: `3` | `China_only`: `2`
- **Wenyi Wei author role (refined from JATS XML `<contrib-group>`)**: `last_corresponding`: **`60`** | `last`: **`40`** | `co_corresponding`: **`20`** | `middle`: **`54`** | `first`: **`1`**

## 2. BLAST Sequence Forensics (`447` Oligos → **`0` L1**)

- Exact gene / official symbol / alias / ortholog / isoform matches: **`136`**
- Controls skipped (`GAPDH`, `ACTB`, `shScr`, `sgNT`, tags, etc.): `92`
- Mutagenesis / cloning / ChIP / sequencing skipped: `69`
- Unlabeled sequences skipped: `58`
- Non-RefSeq / intronic / genomic-only (`no_hit_oligos`): `29`
- Automated mismatch candidates manually verified: **`54`** → **`0` true mismatches (`100%` benign)**

All 54 raw candidates were manually audited and confirmed benign (context-parser artifacts matching the claimed RefSeq gene/symbol at `mm=0`, site-directed mutagenesis primers, or intronic/loxP genotyping primers). Notable confirmed clean checks include `CD274`/`PD-L1` (`PMC10954589`), `PRKAB1`/`AMPKβ1` (`PMC12107614`), `BTRC`/`β-TRCP1+2` (`PMC2923652`, `PMC3839583`, `PMC4682171`, `PMC6360357`), `CCNA2` (`PMC4076493`), `CUL1/2/4A/4B/5/7` (`PMC6220269`, `PMC8184998`), `RPTOR` (`PMC7076906`), `PTEN` (`PMC6726527`), `CRBN` (`PMC8409242`), `WWP1/2`/`NEDD4/4L`/`ITCH`/`SMURF1`/`HECW1/2` (`PMC7987752`), and `RAF1` mutagenesis (`PMC8602260`).

## 3. ICLAC v14 Table-1 Misidentified Cell Line Scan (**`4` Verified `L2`**)

Of **`12`** raw hits, **`7`** were purged as false positives (`KAT5`, `KAT7`, `ACC2` ×2, `DAPT` inhibitor, `McCoy` medium ×2) and **`1`** review-article table citation (`PMC13018652`, *STTT* 2026, `SMMC-7721`, `US_only`, `middle 7/8`) was excluded from experimental-use counts.

| PMCID | DOI | Year | Journal | Scope | Wei Role (Pos) | Cell Line | Contaminant (Actual Species) | ICLAC ID | Severity |
|---|---|---:|---|---|---|---|---|---|---|
| `PMC4255362` | `10.1016/j.molcel.2014.09.023` | 2014 | *Molecular Cell* | **`US_only`** | `middle` (`4/6`) | `MDA-MB-435` | `M14` (Human) | `ICLAC-00235` | **`L2`** |
| `PMC5777296` | `10.1016/j.molcel.2017.12.024` | 2018 | *Molecular Cell* | **`US_China_collab`** | `last` (`27/27`) | `MDA-MB-435` | `M14` (Human) | `ICLAC-00235` | **`L2`** |
| `PMC5902813` | `10.1126/scisignal.aao3810` | 2018 | *Science Signaling* | **`US_only`** | `middle` (`4/5`) | `MDA-MB-435` | `M14` (Human) | `ICLAC-00235` | **`L2`** |
| `PMC9381130` | `10.1158/1541-7786.mcr-21-0441` | 2022 | *Molecular Cancer Research* | **`US_China_collab`** | `middle` (`8/13`) | `MKN28` | `MKN74` (Human) | `ICLAC-00328` | **`L2`** |

- **`L2` by collaboration scope**: `US_only`: **`2 / 88` (`2.27%`)** | `US_China_collab`: **`2 / 82` (`2.44%`)**
- **`L2` by Wenyi Wei author role**: `last`: **`1`** (`PMC5777296`) | `middle`: **`3`** (`PMC4255362`, `PMC5902813`, `PMC9381130`)
- All 4 hits are strictly harmonized as **`L2`** (standard/historical misidentified cell lines; `MDA-MB-435` in 2014–2018 papers and `MKN28` sourced from Fudan University Gastric Cancer Center in 2022).

## 4. Clinical/ML Math & `statcheck`

- **`statcheck` inconsistencies (`t`, `F`, `χ²`, `r`)**: **`0 / 175`**
- **Closed-form ratio / 95% CI errors (`OR`, `HR`, `RR`, `aOR`, `aHR`, `aRR`)**: **`0 / 175`**

## 5. Hygiene & Verification
- Zero absolute server home paths and zero unredacted email addresses appear in deliverable outputs.
- Temporary XML, ESM, FASTA, and raw BLAST TSV artifacts on R1 were cleaned up after verification.
