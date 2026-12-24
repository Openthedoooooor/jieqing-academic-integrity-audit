# Modality 2 Forensic Audit — Rank 82: Yihai Cao (曹义海)

- **Institution**: Karolinska Institutet, Stockholm, Sweden
- **Identifiers**: ORCID `0000-0003-1308-0065` · OpenAlex `A5073365279`
- **Modality**: Primer/siRNA/sgRNA BLAST (`human_transcripts` + `mouse_transcripts`, `blastn-short -num_threads 4`) + ESM `.docx/.xlsx` Harvester + ICLAC v14 Table-1 (`L2`) + Closed-Form Clinical/ML Math & `statcheck`
- **Domain Guardrail**: Zebrafish-safe exclusion enabled (`21` zebrafish angiogenesis papers detected)

## 1. Corpus & Clean Denominators

| Metric | Count |
|---|---:|
| Verified unique works (EuropePMC ORCID + name+KI) | **237** |
| PMC JATS XMLs downloaded (NCBI `efetch` + EPMC) | **154 / 154 (100%)** |
| Non-errata XMLs scanned | **153** (`1` notice excluded) |
| Geography split (all 154 XMLs) | `Sweden_China_collab`: **91** · `Sweden_EU_only`: **53** · `Other_or_unknown`: **10** |
| Papers declaring `.docx/.xlsx/.csv/.zip` ESM | **37** |
| Official OA ESM files downloaded & scanned | **41 files** across **10 papers** |
| Oligo-bearing non-errata papers | **28** |
| Paper-unique oligos extracted | **436** (`398` unique blasted) |
| Same-row `F == R` broken primer pairs | **0** |
| Closed-form clinical/ML math & `statcheck` alerts | **0 / 153** |
| **Hard-Core Verified `L1` (Wrong-Target qPCR Pair)** | **1 / 28 oligo papers** (`1 / 153` XML) |
| **Harmonized `L2` (ICLAC v14 Table-1 Cell Line)** | **1 / 153** XML |
| **Clean (No `L1`/`L2` in Modality 2)** | **151 / 153 (98.7%)** |

> **Attribution Split Note**: Both verified Modality 2 anomalies (`1` `L1` + `1` `L2`) occur exclusively in **`Sweden_China_collab`** papers; **`Sweden_EU_only` has `0 / 53` verified `L1`/`L2`** in this modality. On the single `L1` (`PMC9519648`), Yihai Cao is a **middle co-author (`18/20`)**, NOT corresponding/last author.

*(Coverage note: OpenAlex's `/works` endpoint returned HTTP 429 during bulk pagination; corpus disambiguation used EuropePMC ORCID `0000-0003-1308-0065` + `AUTH:"Cao Yihai" AND AFF:"Karolinska"` and retrieved 100% of 154 PMCIDs via NCBI `efetch`.)*

## 2. Verified Hard-Core `L1` (`1` Paper — Wrong-Target Primer Pair in ESM `.docx`)

### `PMC9519648` — *Angiogenesis* (2022) · DOI `10.1007/s10456-022-09847-4` · PMID `35859222`
- **Title**: *PDGFD switches on stem cell endothelial commitment*
- **Geography**: `Sweden_China_collab` · **Author Role**: `middle` (`18/20`)
- **Live Status**: **UNRETRACTED** (no erratum/corrigendum on PubMed `esummary`)
- **Source**: ESM `.docx` (`10456_2022_9847_MOESM1_ESM.docx`, Table 4, Row 20 — invisible to main-text XML scanners!)
- **Finding**: **BOTH** primers labeled **`Pecam1`** (CD31, endothelial commitment marker) are **0-mismatch exact matches to mouse `Pex11a`** (Peroxisomal biogenesis factor 11 alpha), forming a canonical **118 bp** amplicon on `ENSMUST00000032761`:
  - Forward: `GACGCCTTCATCCGAGTCG` → `Pex11a` `119–137` (`+`, `0 mm`; **no hit to `Pecam1`**)
  - Reverse: `CGGCCTCTTTGTCAGCTTTAGA` → `Pex11a` `236–215` (`-`, `0 mm`; **no hit to `Pecam1`**)

## 3. Harmonized `L2` (`1` Paper — Undisclosed ICLAC v14 Table-1 Cell Line)

### `PMC7141822` — *Science Advances* (2020) · DOI `10.1126/sciadv.aay6825` · PMID `32284997`
- **Title**: *Eradication of tumor growth by delivering novel photothermal selenium-coated tellurium nanoheterojunctions*
- **Geography**: `Sweden_China_collab` · **Author Role**: `corresponding_last` (`22/22*`)
- **Live Status**: **UNRETRACTED** (no erratum/corrigendum on PubMed `esummary`)
- **Finding**: Uses **`SMMC-7721`** (ICLAC v14 Table 1 `"no authentic stock"`, contaminated with **`HeLa`**) as a "human HCC" model in both **in vitro biosafety/PTT assays (Fig. 3A, Fig. 5A–C)** and **in vivo subcutaneous xenograft tumor models**, with **no STR/authentication disclosure**. Harmonized strictly as **`L2`** (does not inflate `L1`).

## 4. `L3` / Pending Full-gDNA/RefSeq Verification (`8` Papers — NOT counted as `L1`/`L2`)

Because R1's local database holds Ensembl `human_transcripts` and `mouse_transcripts` (not full gDNA/intron-spanning RefSeq), single-primer partial mismatches or no-hits are conservatively held as `L3`/pending rather than elevated:
- `PMC10259668` (*Cancer Commun* 2023, `Sweden_China_collab`, `corresponding_or_last 21/21`): Human `EPO` F exact `0 mm`, R no hit (`PDE8A` 2 mm); mouse `Epo` F/R both exact `0 mm`.
- `PMC11481385` (*Adv Sci* 2024, `Sweden_China_collab`, `corresponding_last 17/17`): Mouse `Prdm16` R exact `0 mm`, F no hit (`ATF4` 2 mm).
- `PMC13655177` (*Signal Transduct Target Ther* 2026, `Sweden_China_collab`, `corresponding_last 18/18`): Mouse `Car9` R exact `0 mm`, F `17/20` (`3 mm` at 3'-end).
- `PMC4859070` (*Nat Commun* 2016, `Sweden_China_collab`, `corresponding_last 21/21`): `mIl33` F/R no hit in Ensembl transcript subset.
- `PMC5798893` (*Cell Discov* 2018, `Sweden_China_collab`, `corresponding_last 11/11`): `mFgfr1` F `2 mm`, R `1 mm`; `mFgfr2` F `16/23`, R `0 mm`.
- `PMC9519648` (*Angiogenesis* 2022, Table 4 Row 23): `Vegfa` R exact `0 mm`, F no hit in Ensembl transcript subset.
- `PMC9512663` (*Cell Rep Med* 2022, `Sweden_EU_only`, `middle 15/17`): `MET` R `17/20` exact match (`3-nt` 5' overhang).
- `PMC7865059` (*Commun Biol* 2021, `Sweden_EU_only`, `middle`): `PDH3` positive-control primers (likely ChIP/genomic).

## 5. Key Zero-FP Exclusions Logged

- **ICLAC FPs rejected (`3`)**: `PMC4640632` & `PMC5520447` (`DAPT` = γ-secretase small-molecule inhibitor, not cell line); `PMC6920357` (`McCoy’s 5a media` = culture medium, not McCoy cell line).
- **siRNA `3'-TT` overhang FPs rejected (`2` oligos)**: `PMC8564439` `human-MMP-9` & `mouse-Mmp-9` siRNAs (trimmed 19-nt cores are exact `0 mm` `MMP9`/`Mmp9`).
- **Zebrafish-safe guardrail**: `21` zebrafish papers flagged safely (`PMC7408814` `spi1`/`csf3r` morpholinos excluded from human/mouse RefSeq mismatch flags).
- **Other clean exclusions**: VEGF splice-isoform junctions (`PMC10323879`), `FGFR1 Y654F` mutagenesis (`PMC10435562`), KO genotyping/neo cassette (`PMC10460897`), aptamer PCR (`PMC13189207`), 16S rRNA (`PMC13503729`), 18S rRNA (`PMC3441416`), shRNA/BsaI cloning (`PMC9236906`).
