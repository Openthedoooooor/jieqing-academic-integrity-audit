# Modality 2 Audit Report — Rank 118: Min Liu (`刘敏`, SDNU / Nankai)

- **ORCID**: `0000-0002-1626-7100` | **OpenAlex**: `A5100343883`
- **Verified Affiliations**: Shandong Normal University (`SDNU_China`) & Nankai University (`Nankai_China`) — Center for Cell Structure and Function / College of Life Sciences (cytoskeleton / microtubules / cilia / Jun Zhou lab)
- **Seed DOIs**: `10.1038/s41467-026-76995-2` (`PMC13590520`, `SDNU_China`, `shared_with_Jun_Zhou=true`, `last_corr`), `10.1371/journal.pbio.3003975` (`PMC13541193`, `SDNU_China`, `shared_with_Jun_Zhou=false`, `last_corr`)
- **Audit Date**: 2026-12-24

## 1. Extreme Homonym Firewall & Corpus Disambiguation

Because `"Min Liu"` (`刘敏`) is a massive collision name (OpenAlex `A5100343883` alone aggregates 351 works across unrelated institutions including SDU, Chengdu TCM, Lanzhou, UGA, Moffitt, and Delaware; OpenAlex bulk works API returned HTTP 429 on R1), we built the corpus via **ORCID v3.0 + EuropePMC (strict `firstName=="Min"` & `lastName=="Liu"`) + PubMed E-utilities**, merging **216** candidate records and enforcing a strict institutional + domain firewall:

- **Purged homonyms**: **71** (`other_institution`: 37, `hospital`: 13, `same_univ_no_cellbio_or_jz`: 10, `same_univ_bad_domain`: 9, `nankai_no_jz_no_cytoskel`: 1, `sdu_not_sdnu`: 1)
- **Kept total (incl. notices)**: **145** (`2` notices excluded -> **`143` non-notice papers**)
- **Era split (`n = 143`)**: `SDNU_China`: **96** | `Nankai_China`: **47**
- **Shared with Jun Zhou (`n = 143`)**: `true`: **122** | `false`: **21**
- **Authorship position (`n = 143`)**: `last`: **30** | `first`: **8** | `middle`: **105**
- **PMCID availability**: **81** non-notice papers (`63` flagged OA in EuropePMC)

## 2. Clean Audit Denominators

| Sub-Modality | Audited Denominator | Verified Findings | Clean Rate |
|---|---:|---:|---:|
| PMC JATS XMLs scanned | **80 / 81** (1 unavailable) | — | — |
| Legal OA ESM `.xlsx` scanned | **11** (71 XML links found; 60 failed CDN/non-table) | — | — |
| Oligo BLAST (`human_transcripts` & `mouse_transcripts`, `blastn-short`) | **28** papers (**210** unique oligos, **174** unique seqs) | **1 `L1`** (0 `F==R`, 0 cross-species, 0 NC hijack) | **27/28 (96.4% CLEAN)** |
| ICLAC v14 (`608` entries: `560` T1 + `48` T2) | **80** XMLs | **2 `L2`** (Table-1) + **2 `L3`** (Table-2) | **78/80 (97.5% CLEAN on T1)** |
| Biomedical `statcheck` | **80** XMLs | **0** | **80/80 (100.0% CLEAN)** |
| Clinical/ML math (`fraction_pct`, `effect_outside_ci`) | **80** XMLs | **0** | **80/80 (100.0% CLEAN)** |

> **ESM Limitation Note**: 60 of 71 supplementary links (including `PMC13590520` `MOESM7_ESM.xlsx`, `PMC13541193` `s009/s010.xlsx`, and *EMBO Reports* `MOESM` files) could not be downloaded legally due to publisher CDN timeouts/403s and EuropePMC ZIP timeouts.

## 3. Verified Hits (All Live Crossref/PubMed Checked — 0% FP Gate)

### `L1` — Priority Investigation: Wrong-Target shRNA Sequence (1 paper)

1. **`PMC11196597`** | `PMID: 38914543` | [`10.1038/s41419-024-06844-x`](https://doi.org/10.1038/s41419-024-06844-x) — *Cell Death & Disease* (2024)
   - **Title**: *VHL suppresses UBE3B-mediated breast tumor growth and metastasis.*
   - **Attribution**: `era = SDNU_China` | `shared_with_Jun_Zhou = true` | **Min Liu role: `middle` (#7/11)**
   - **Live Status**: UNRETRACTED (Crossref `updated-by: 0`, PubMed erratum/retraction refs: `0`).
   - **Verbatim Text**: `"shRNA (#2 primer: 5′- CCCACTAAATACTACCAAATA−3′) against VHL were cloned into the pLKO.1 lentiviral vector."`
   - **Local RefSeq BLAST (`blastn-short`)**:
     - `human_transcripts`: **100.000% identity, 21/21 nt, 0 mismatches, `E = 4.59e-04`** -> **`ZHX2`** (`ENSG00000178764.8`, `ENST00000314393.6`, `protein_coding`, nt 1354–1374).
     - `VHL`: **0 hits** (even at `E = 100`).
     - `mouse_transcripts`: no full-length match (max 14/21 nt).
   - **Interpretation**: `ZHX2` is a canonical VHL substrate; this 21-mer targets **`ZHX2` rather than `VHL`**, consistent with a sequence/plasmid-label mix-up requiring raw sequencing verification.

### `L2` — Undisclosed ICLAC v14 Table-1 Misidentified Cell Line (2 papers)

2. **`PMC4026418`** | `PMID: 24748116` | [`10.1007/s13238-014-0053-0`](https://doi.org/10.1007/s13238-014-0053-0) — *Protein & Cell* (2014)
   - **Title**: *End-binding protein 1 stimulates paclitaxel sensitivity in breast cancer by promoting its actions toward microtubule assembly and stability.*
   - **Attribution**: `era = Nankai_China` | `shared_with_Jun_Zhou = true` | **Min Liu role: `last` (#10/10)**
   - **Live Status**: UNRETRACTED (0 Crossref/PubMed notices).
   - **Finding**: Uses **`SW527`** (`ICLAC-00089`, Table-1 `no_authentic_stock`, contaminant: `SW-480, SW-620` colorectal adenocarcinoma — misidentified as breast cancer) in EB1 immunoblotting and paclitaxel/vinblastine IC50 assays (Fig. 2A–C) without disclosure or STR verification.

3. **`PMC4143944`** | `PMID: 25161703` | [`10.7150/thno.9727`](https://doi.org/10.7150/thno.9727) — *Theranostics* (2014)
   - **Title**: *Microtubule-associated protein Mdp3 promotes breast cancer growth and metastasis.*
   - **Attribution**: `era = Nankai_China` | `shared_with_Jun_Zhou = true` | **Min Liu role: `middle` (#8/10)**
   - **Live Status**: UNRETRACTED; existing 2020 Erratum (`PMID: 32373226`, `doi: 10.7150/thno.45566`) whose PubMed record does not report a `SW527` correction.
   - **Finding**: Uses **`SW527`** (`ICLAC-00089`, Table-1 `no_authentic_stock`, contaminant: `SW-480, SW-620`) in breast cancer cell-line expression profiling without disclosure or STR verification.

### `L3` — Informational ICLAC v14 Table-2 (`authentic_stock_known`) (2 papers)

- **`PMC7303115`** (`2020`, `SDNU_China`, `JZ=true`, `middle #9/10`, `10.1038/s41392-020-0175-1`): `Ca9-22` (`ICLAC-00437`, Table-2, contaminant `MSK-922`, Supplementary Fig. S2c).
- **`PMC8105298`** (`2021`, `SDNU_China`, `JZ=true`, `last #14/14`, `10.1016/j.jbc.2021.100644`): `Ca9-22` (`ICLAC-00437`, Table-2, contaminant `MSK-922`, Fig. 3E).

## 4. Notable Cleared False Positives

- **`PMC7957995` `GAPDH` forward primer (`TGTGTCCGTCGTGGATCTGA`)**: 0 human hits, 100% mouse `Gapdh` — **BENIGN FP**, because Methods 2.1 explicitly cultures **mouse `A20`** B-cell lymphoma cells alongside human `SU-DHL-4`, and `USP21` primers match both human & mouse `USP21` at 100%.
- **`PMC11196597` `HK2` qPCR primers (`CCAGTTCATTCACATCATCAG` / `CTTACACGAGGTCACATAGC`)**: matched `HK2-DT` lncRNA — **BENIGN FP**, because the paper explicitly quantifies **human genomic `HK2` DNA** in mouse right lungs (standard metastasis assay).
- **9/13 ICLAC raw hits cleared**: `CMP` (progenitor cell), `HCE` (`HCE-2`), `McCoy` (`McCoy's 5A` medium), `EB-3` (EB3 protein), `D-11` (exome-sequenced melanoma line `D11`), `CCO` (DOI journal abbrev), `Yamada` (reference author), `Intestine 407` (reference numeric collision on `407`).

## 5. Hygiene Confirmation

- Server home-directory path leaks: **0**
- Raw email addresses: **0**
- Bulky temporary `xml/` and `esm/` directories cleaned up on R1 after deliverable sync.
