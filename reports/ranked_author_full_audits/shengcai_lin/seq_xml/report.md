# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit
## Sheng-Cai Lin (林圣彩) — Rank #12 (Batch 3)

- **ORCID**: `0000-0003-1993-8376`
- **Institution**: Xiamen University (State Key Laboratory of Cellular Stress Biology; prior: Hong Kong University of Science and Technology)
- **Audit Arm**: Legal OA Primer/siRNA/sgRNA BLAST + PMC JATS XML (ICLAC v14 Table-1, Closed-Form `OR/HR/RR` Table Math, Live Notice Check)
- **Audit Date**: `2026-12-24`
- **Policy**: Strict 0% false positives, fair role attribution, legal OA sources only, zero owner PII/SSH/local-path leakage, zero PDFs stored.

---

## 1. Executive Summary

| Modality | Denominator Scanned | Confirmed L1 | Harmonized L2 | L3 Info | Clean Rate |
|---|---:|---:|---:|---:|---:|
| **Primer / siRNA / sgRNA BLAST** | `18` oligo papers (`186` entries / `157` unique seqs) | **0** | **0** | **1** | **18/18 (100.0%)** |
| **ICLAC v14 Table-1 Body Scan** | `59` OA XMLs (`58` biomedical*) | **0** | **2** (`DEMOTE_TO_L2`) | **0** | **56/58 (96.6%)** bio / **57/59 (96.6%)** all |
| **Closed-Form `OR/HR/RR` Table Math** | `59` OA XMLs | **0** | **0** | **0** | **59/59 (100.0%)** |
| **Live Crossref Notices (FP-9)** | `59` DOIs | `0` retractions | `0` EOCs | `3` Errata/Corrections** | — |

*\*Post-audit metadata check flagged `1` non-biomedical chemistry paper (`PMC5699068`, `10.1073/pnas.1711972114`, Ag180 nanocage, last author `Zheng LS`) as a likely Xiamen University homonym collision; it carries zero oligos and zero ICLAC hits.*
*\*\*Includes 1 Author Correction on seed paper `10.1038/s41586-024-08329-5` (`10.1038/s41586-025-08693-w`), 1 Erratum on `10.1016/j.cmet.2019.05.018` (`10.1016/j.cmet.2025.01.003`), and 1 Correction on the flagged chemistry paper `10.1073/pnas.1711972114` (`10.1073/pnas.1719225114`).*

> **Context Note**: This `seq_xml` audit is independent of the `5` prior **Source Data Excel L1** seed papers in the master ledger (`10.1007/s11427-021-2099-7`, `10.1038/nature23275`, `10.1038/s41422-025-01195-4`, `10.1038/s41586-024-08329-5`, `10.1038/s41586-024-08348-2`). All `5/5` seed papers have valid OA JATS XMLs downloaded and were included in this audit — yielding **0** BLAST L1s, **0** ICLAC Table-1 hits, and **0** `OR/HR/RR` math errors.

---

## 2. Disambiguation & Legal OA JATS XML Harvest

- **Candidate Pool**: `330` merged records from OpenAlex (`157`), EuropePMC (`+40`), and PubMed E-utilities (`+133`).
- **Confirmed Unique Papers**: **`177`** (`1990–2026`):
  - `152` `orcid_exact` (`0000-0003-1993-8376`)
  - `20` `name_plus_xmu_hkust`
  - `5` `seed_doi_verified`
- **Purged Homonyms**: **`153`** (spot-check confirmed 0 peer-reviewed AMPK/XMU papers purged; 6 purged items were bioRxiv preprints without PMC XML).
- **Authorship Roles (All 177)**: `last/corresponding` (`66`), `corresponding` (`14`), `last` (`9`), `first` (`5`), `middle` (`83`).
- **OA PMC JATS XML Harvest**: **`59/59 (100.0%)`** PMCIDs resolved to valid, parse-error-free JATS XMLs (`2000–2026`; roles: `25` last/corresponding, `4` corresponding, `3` last, `27` middle; `91` supplementary links checked).

---

## 3. Primer / siRNA / sgRNA BLAST Verification (`0` L1)

All `186` extracted oligo entries (`157` unique sequences across `18` papers) were searched with `blastn-short` against **5 local fast reference databases**:
- `hg38_rna_chrM` (Human RefSeq RNA + chrM)
- `mm39_rna_chrM` (Mouse RefSeq RNA + chrM)
- `rat_rna_chrM` (Rat RefSeq RNA + chrM)
- `hg38_genome` (Human full genome + chrM)
- `mm39_genome` (Mouse full genome + chrM)

### Results Breakdown
- **Exact full-length match (any local DB)**: `133 / 186`
- **Near-exact (1–2 nt diff / partial overhang)**: `21 / 186`
- **Unresolved locally (non-human/mouse/rat or engineered)**: `32 / 186` — **100% inspected verbatim in full JATS XML context and acquitted as benign**:
  - *C. elegans* primers: `nduo-1` (`PMC12222012`), `sir-2.1` (`PMC12222023`), `vha-19` (`PMC8891018`)
  - *Drosophila melanogaster* primers/gRNAs: `16S rRNA` (`PMC12222012`), `ktub` (`PMC12222023`), `Tank`/`Daxin`/`Rp49` (`PMC4346149`, S2 cells)
  - Transgene/cassette/cloning oligos: `FRT`, `LacZ`, `FLPo`, `MMTV-PyVT`, `pLL3.7-Renilla` control shRNA (`GTAGCGCGGTGTATTATAC`), `BamHI`/`XhoI`/`BglII`/`XbaI`/`AscI`/`FseI` restriction-site cloning primers, `sgRNA` with `CACC` overhang (`PDZD8` in `PMC11442470`)
- **Verbatim `F == R` duplicates**: **`0`** (`19` same-paper duplicate `(pmcid, seq)` pairs in `PMC6720459` were verified to be parser double-extractions of the same single oligo line).
- **Negative-control (`siNC`/`shCtrl`) hijacks**: **`0`**.

### Single Minor Typo Noted (`L3_INFO`, Not L1)
- **`PMC5953937` (`10.1038/s41467-018-04363-w`, *Nature Communications* 2018, `last/corresponding`)** — Mouse `Cd36` reverse primer:
  - Forward `TCTTGGCTACAGCAAGGCCAGATA` matches mouse `Cd36` `NM_001159555.2` exactly at pos `2255` (`24/24` nt).
  - Printed reverse primer `AGCTATGCATGGAACATGACG` (reverse-complement `CGTCATGTTCCATGCATAGCT`) aligns to `NM_001159555.2` pos `2404–2427` (`CGTCATGTTCCATGCTGCATAGCT`) with an internal **3-nt deletion typo** (`GCA` omitted in reverse orientation), giving an expected ~173 bp amplicon. Zero off-target gene matches. Fairly classified as **`L3_INFO`**.

---

## 4. ICLAC v14 Table-1 Body-Only Scan (`2` Harmonized `L2`)

Scanned `59` JATS XMLs against **560** official ICLAC v14 Table-1 entries (`567` compiled alias patterns) plus a hyphenless variant sweep:
- Raw automated hits: `10` (`+3` hyphenless hits) → **`7` false positives acquitted** after full XML context verification:
  - `C16` in `PMC12690099` and `PMC9584815` (`d3-L-carnitine C16:0` / `C16:0 ceramides`)
  - `DAPT` in `PMC8891018` (γ-secretase inhibitor compound)
  - `McCoy` in `PMC7672079` (`McCoy's 5a` culture medium)
  - `YAP` in `PMC3855275` (gene name, `occ=106`)
  - `HEK` in `PMC3694902` and `PMC3070924` (`HEK 293` / `HEK 293T`)

### Confirmed Active Table-1 `DEMOTE_TO_L2` Papers (Both Middle-Author Collaborations)
1. **`PMC5095040`** (`PMID: 27167110`, `DOI: 10.18632/oncotarget.9191`, *Oncotarget* 2016)
   - **Role**: `middle` (last author: `Xiaotong Li`)
   - **Line**: **`SPC-A1`** (HeLa-contaminated, active culture in RPMI-1640 + 10% FBS; `occ=1`).
   - **False STR/ICLAC declaration**: None found.
2. **`PMC9054788`** (`PMID: 35487917`, `DOI: 10.1038/s41419-022-04801-0`, *Cell Death and Disease* 2022)
   - **Role**: `middle` (last author: `Hai-long Piao`)
   - **Lines**: **`SMMC-7721`** (`occ=3`, HeLa-contaminated) and **`Bel-7402`** (`occ=13`, HeLa-contaminated) — active immunoblotting/CM-internalization experiments.
   - **False STR/ICLAC declaration**: None found.

---

## 5. Closed-Form `OR/HR/RR` Table Math & Live Notices

- **Closed-Form `OR/HR/RR` Audit**: `59` XMLs scanned → **`0` flags (100.0% CLEAN)**.
- **Live Crossref Notice Check**: `59` DOIs queried → **`0` retractions**, **`0` expressions of concern**, and **`3` Errata/Corrections**:
  - `10.1016/j.cmet.2019.05.018` (*Cell Metabolism* 2019, `PMC6720459`, `last/corresponding`) → Erratum `10.1016/j.cmet.2025.01.003`
  - `10.1038/s41586-024-08329-5` (*Nature* 2024, `PMC12222012`, `last/corresponding`, **seed paper**) → Author Correction `10.1038/s41586-025-08693-w`
  - `10.1073/pnas.1711972114` (*PNAS* 2017, `PMC5699068`, `middle`, *flagged chemistry homonym*) → Correction `10.1073/pnas.1719225114`

---

## 6. Fair Attribution & Conclusion

Across **Sheng-Cai Lin's** entire legally accessible OA career (`58` biomedical JATS XMLs + `1` flagged chemistry collision; `18` oligo papers / `186` entries / `157` unique sequences):
- **`0` hard-core `seq_xml` L1 violations** (0 wrong-target primers/siRNAs/sgRNAs, 0 cross-species mismatches, 0 verbatim `F==R` duplicates, 0 NC hijacks, 0 `OR/HR/RR` table-math contradictions).
- **`1` benign minor typo (`L3_INFO`)** (`PMC5953937` mouse `Cd36` reverse primer: 3-nt `GCA` deletion typo).
- **`2` harmonized ICLAC v14 Table-1 `DEMOTE_TO_L2` papers** (`PMC5095040` `SPC-A1`, `PMC9054788` `SMMC-7721` + `Bel-7402`) — **both** are collaborations where Sheng-Cai Lin is a **middle co-author**, with **no** false STR/ICLAC declarations.
- **Note**: Any integrity prioritization for this author rests on the separate **Source Data Excel** audit arm, not on `seq_xml`.
