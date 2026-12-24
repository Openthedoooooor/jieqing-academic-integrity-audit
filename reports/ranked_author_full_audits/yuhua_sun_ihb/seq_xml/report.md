# Modality 2 Audit Report: Yuhua Sun (IHB CAS)

- **Rank**: `139` (`overall_rank 141`)
- **Author**: Yuhua Sun (Institute of Hydrobiology, Chinese Academy of Sciences, Wuhan)
- **ORCID**: `0000-0001-7902-9022` | **OpenAlex**: `A5056919239`
- **Seeds**: `10.1038/s41467-020-16799-0` (`PMC7293280`, *Nat Commun* 2020) & `10.7554/elife.108272` (`PMC13549621`, *eLife* 2026)
- **Audit Scope**: Zebrafish-safe oligo forensics + ESM `.docx/.xlsx` harvesting + PMC JATS XML ICLAC v14 (608 entries) + statcheck + live Crossref notice status.

## 1. Corpus Disambiguation & Denominators

| Metric | Count |
|---|---:|
| Raw candidates (EuropePMC + PubMed EFetch XML) | 222 |
| Rejected homonyms (initial affiliation/identity filter) | 167 |
| Rejected homonyms (post-hoc Dalian purge: `PMC11789776`, `PMC12728169`) | 2 |
| **Clean accepted corpus** | **53** |
| Clean papers with PMCID | 27 |
| **PMC JATS XMLs downloaded & audited** (excl. 2 purged homonyms) | **26** |
| ESM `.xlsx/.docx` files harvested (clean corpus) | 3 |

*Note*: OpenAlex `works` endpoint returned HTTP 429; corpus discovery relied on EuropePMC ORCID/IHB queries + PubMed ESearch/EFetch XML (`"Sun, Yuhua"` and `"Sun, Yu-Hua"`). `PMC13549621` (*eLife* seed) JATS v1.4 XML and its 3 ESM files were retrieved directly from eLife CDN; `PMC13574143` failed automated OA XML retrieval.

## 2. Seed Status & Crossref Notice Check

- `10.1038/s41467-020-16799-0` (`PMC7293280`, PMID `32533114`): XML audited, **no Crossref notices**.
- `10.7554/elife.108272` (`PMC13549621`, PMID `42704655`): XML + 3 ESM files audited, **no Crossref notices**.
- Across all DOIs checked via Crossref API: **43/51 OK, 0 notices** (0 retractions, 0 EoCs, 0 corrections).

## 3. Zebrafish-Safe Oligo Forensics (Strict `0%` FP Guardrail)

- **Total oligos extracted (clean corpus)**: **294**
  - **Zebrafish (*Danio rerio*) oligos**: **82** (`PMC13411676`: 30, `PMC6172302`: 14, `PMC9180834`: 38) — **0** BLAST runs against human/mouse DBs.
  - **Ricefield eel (*Monopterus albus*) oligos**: **46** (`PMC13549621` ESMs) — **0** BLAST runs against human/mouse DBs.
  - **Human PSC oligos**: **114** (`PMC8421482`, *Commun Biol* 2021) — blasted against `human_transcripts` -> **0 verified errors**.
  - **Mouse ESC oligos**: **52** (`PMC7341970`, *Front Cell Dev Biol* 2020) — blasted against `mouse_transcripts` -> **1 verified `F == R` typo**.
- **Species-agnostic checks (all zebrafish + mammalian oligos)**:
  - Same-row `F == R` duplicates: **1 verified error** (`PMC7341970`, see below).
  - Cross-row duplicates across distinct labels: `5` raw hits -> **0 verified errors** (all 5 are benign tag/truncation variants of the same gene: `Bs69`, `Bmpr1a`, `Mga`, `Adnp`).
  - Homopolymer / garbage sequence checks: **0 errors**.

## 4. Verified Finding (`L2`: 1; `L1`: 0)

### `YSUN-SEQ-001` — Identical Forward & Reverse Primer Reported for Mouse *Nestin* (`L2_REAGENT_REPORTING_DEFECT`)
- **Paper**: `PMC7341970` / `10.3389/fcell.2020.00553` (*Frontiers in Cell and Developmental Biology*, 2020)
- **Title**: *ADNP Controls Gene Expression Through Local Chromatin Architecture by Association With BRG1 and CHD4.*
- **Role**: Yuhua Sun is senior / co-corresponding author (Institute of Hydrobiology, CAS, Wuhan).
- **Location**: Materials & Methods RT-qPCR Primer Table (`xml_table_307`, row 5)
- **Reported entry**: `Nestin` | Forward (`5′-3′`): `CCCTGAAGTCGAGGAGCTG` | Reverse (`5′-3′`): `CCCTGAAGTCGAGGAGCTG`
- **Verification**: Exact `19/19` (`100%`) **plus-strand** BLAST match to mouse *Nes* (`ENSMUSG00000004891`: `ENSMUST00000090973` nt `629–647`, `ENSMUST00000160694` nt `593–611`). Because the Reverse primer is an identical plus-strand copy of the Forward primer, the published pair cannot amplify *Nestin* cDNA.
- **Fair attribution**: Classic copy-paste table typo impairing reproducibility from the published primer table; no evidence of intentional fabrication. No Crossref correction/notice found.

## 5. ICLAC v14 & Statcheck

- **ICLAC v14** (`608` entries, `616` safe regexes, `<ref-list>` / `<ack>` / `<funding-group>` / `<aff>` excluded):
  - **Verified authentic cell-line contaminations: `0`**.
  - All `6` raw `L2` hits (`PMC11718004`, `PMC12859677`, `PMC6172302`, `PMC7293280`, `PMC8583368`, `PMC9475114`) are `"WISH"` = *whole-mount in situ hybridization* (standard zebrafish assay, NOT HeLa-contaminated `WISH` `ICLAC-00013`).
  - All `3` raw `L3` hits are false positives (`WISH`, `Grey` color description, `DAPT` Notch signaling inhibitor).
- **Statcheck**: `0` APA-formatted `t/F/r/chi2` test-stat strings found; `0` gross reporting inconsistencies detected.
