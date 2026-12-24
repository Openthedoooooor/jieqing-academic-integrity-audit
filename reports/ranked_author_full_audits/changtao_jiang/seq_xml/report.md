# Modality 2 Forensic Audit Report — Changtao Jiang (姜长涛, Rank 56)

- **ORCID**: `0000-0002-5206-2372` | **OpenAlex**: `A5004463159`
- **Primary Affiliation**: Peking University Health Science Center (School of Basic Medical Sciences)
- **Domain Guardrail**: Bacterial 16S / gut-microbial gene primers explicitly excluded from mammalian mismatch flagging.
- **Database**: Local `blastn-short` (`-num_threads 4`) vs `human_transcripts` (254,065 tx) & `mouse_transcripts` (142,361 tx), plus `iclac_register.sqlite` (608 rows, 629 patterns) & `scipy.stats` closed-form verification.

## 1. Clean Corpus Denominators

| Metric | Count |
| --- | ---: |
| Raw merged candidates (OpenAlex + EuropePMC ORCID + EuropePMC name/aff) | 167 |
| Verified career works (2007–2026) | 162 |
| Excluded homonyms / unverified | 5 |
| Verified works with PMCID | 95 |
| JATS XML fetched & audited | **95 / 95 (100.0%)** |
| XML roles (`corresponding_last` / `co_corresponding` / `first` / `middle`) | 17 / 12 / 5 / 61 |
| ESM papers / files downloaded (`.docx/.xlsx/.csv/.tsv/.txt`) | 22 / 47 |
| Papers with extracted oligos | 12 |
| Unique `(paper, seq)` oligos extracted | 259 |
| Excluded bacterial / microbial / non-mammalian context | 9 |
| Broken `F == R` identical primer pairs | 0 |
| **Confirmed L1 wrong-target oligo papers** | **2** (`1 co_corresponding`, `1 middle`) |
| **Confirmed L2 ICLAC v14 Table-1 papers** | **0** (1 stage-1 hit ruled out as medium FP) |
| **Statcheck / OR-HR-RR CI inconsistent papers** | **0 / 0** |

## 2. Confirmed L1 Findings

### L1-1. `PMC11070703` (2024, *Molecular Metabolism*) — **Co-corresponding author (#11/12)**
- **Title**: *Microbial metabolite deoxycholic acid-mediated ferroptosis exacerbates high-fat diet-induced colonic inflammation*
- **DOI**: `10.1016/j.molmet.2024.101944` | **PMID**: `38642891`
- **Role**: Co-corresponding author (#11/12; alongside #9 Tianyu Liu, #10 Weilong Zhong, #12 Hailong Cao).
- **Source**: Main-text **Table 1 (`tbl1`)**, *Human primers*.
- **Erratum status**: None found via EuropePMC DOI query.
- **Confirmed Defect**:
  - Declared **`ACSL4` Forward**: `CGATACGCTGAGTGTGGTTTGC` (22 nt) → **22/22 (100.0%, 0 mm)** match to **human `GPX4`** (`ENST00000354171.13:315–336+`). **0 hits to `ACSL4`.**
  - Declared **`ACSL4` Reverse**: `CATTTCCCAGGATGCCCTTG` (20 nt) → **20/20 (100.0%, 0 mm)** match to **human `GPX4`** (`ENST00000354171.13:528–509−`). **0 hits to `ACSL4`.**
  - Both primers map to **7 shared human `GPX4` transcripts** with a canonical **214 bp amplicon**.
  - **Adjacent row anomaly**: Immediately above, the Human **`GPX4`** row lists `F: AGCTGCAAGGGCATCCTGGGAAA` (23 nt; `19/23` plus) and `R: GATCTTTCCCAGGATGCCCTTGC` (23 nt; `21/23` minus) — **overlapping, nearly reverse-complementary oligos** at the same `GPX4` locus, consistent with a copy-paste/table-shift error involving a `GPX4` oligo/siRNA duplex that displaced the real `GPX4` primer pair into the `ACSL4` row.
  - **Note on impact**: In ferroptosis qPCR, `GPX4` is anti-ferroptotic while `ACSL4` is pro-ferroptotic.

### L1-2. `PMC5708799` (2017, *PLoS ONE*) — Middle author (#4/10)
- **Title**: *Hepatic Aryl hydrocarbon Receptor Nuclear Translocator (ARNT) regulates metabolism in mice*
- **DOI**: `10.1371/journal.pone.0186543` | **PMID**: `29190746`
- **Role**: Middle author (#4/10; corresponding author #10 Jenny E. Gunton).
- **Source**: Main-text **Table 1 (`pone.0186543.t001`)**.
- **Erratum status**: None found via EuropePMC DOI query.
- **Confirmed Defect**:
  - Declared **`Chrebp` (`Mlxipl`) Forward**: `GCATCCTCATCCGACCTTTA` (20 nt) → **20/20 (100.0%, 0 mm)** match to **mouse `Mlxipl` (`Chrebp`)** (`ENSMUST00000123370:406–425+`).
  - Declared **`Chrebp` (`Mlxipl`) Reverse**: `CAAGAACAGCAACGAGTACCG` (21 nt) → **21/21 (100.0%, 0 mm)** match to **mouse `Cebpa`** (`ENSMUST00000042985:956–976+`) and **human `CEBPA`** (`ENST00000498907.3:957–977+`). **0 hits to `Mlxipl`/`Chrebp`.**
  - The published `Chrebp` primer pair is **chimeric across two unrelated genes** (`Mlxipl` + `Cebpa`).

## 3. Ruled-Out Stage-1 False Positives (0% FP Control)

- **ICLAC v14 (`1 → 0 confirmed L2`)**: `PMC4164778` matched `McCoy` inside *"McCoy’s 5A medium (GIBCO)"* — culture medium, not the McCoy cell line.
- **Oligo mismatches (`22 → 3 confirmed wrong-target oligos`)**: 19 ruled out as legacy gene abbreviations (`Occludin`→`OCLN`, `F16bp`→`FBP1`, `Hmgs`→`HMGCS1`, `Hmgr`→`HMGCR`, `Srebp1-c`→`SREBF1`, `Cpt-1`→`CPT1A`), parser column shift (`Human`/`Mouse`→`ACTB`), or ChIP-qPCR promoter/enhancer genomic primers (`PMC8850333`).
- **No-hit oligos (`28`)**: Plasmid cloning primers with RE overhangs (`PMC7298042`, 11), *C. elegans*/*D. melanogaster*/gDNA primers (`PMC12222012`/`PMC12216831`, 8), non-targeting `si-NC` (`PMC5427523`, 2), ChIP enhancer (`PMC8850333`, 1), adjacent `PMC11070703` overlapping `GPX4` oligos (2), and short/exon-junction mouse primers (`PMC5708799`, 4; not flagged).
