# Full-Career Legal OA Seq/BLAST & PMC JATS XML Forensics Audit — Haiming Wei (魏海明)

- **Author / Affiliation**: Haiming Wei (`魏海明`), University of Science and Technology of China (USTC), Immunology
- **ORCID**: `0000-0002-1675-6502`
- **Modality**: Legal OA Primer/siRNA/sgRNA `blastn-short` + PMC JATS XML (`ICLAC v14 Table 1` + closed-form `OR/HR/RR` table math + live FP-9 Crossref notices)
- **Bottom Line**: **`0` L1 sequence/BLAST violations**, **`0` L1 `OR/HR/RR` math violations**, **`0` retractions/EOCs**, and **`3` harmonized `L2` (`DEMOTE_TO_L2`) ICLAC v14 Table-1 cell-line papers** (`139/142 = 97.9%` CLEAN overall; `142/142 = 100.0%` CLEAN for BLAST & table math).

> **Context Separation**: This author has previously logged Source Data Excel `L1` findings in the master ledger (separate modality, not counted here). Across the **sequence / BLAST / XML / table-math** modalities audited here, **zero hard `L1` errors** were found.

---

## 1. Strict Disambiguation & Legal OA Harvest

- **Confirmed unique papers**: **302** (`2002–2026`; **221** homonyms purged)
  - `291/302 (96.4%)` exact ORCID `0000-0002-1675-6502` match
  - `6/302` verified seed DOIs (all `6/6` seed DOIs recovered)
  - `5/302` strict forename + USTC affiliation match
- **Author roles (all 302 confirmed papers)**: `53` last/corresponding, `20` corresponding, `38` last, `8` first, `183` middle.
- **Legal OA PMC JATS XML harvest**: **142 / 142 valid JATS XMLs downloaded (`100.0%`, `2004–2026`, `0` XML parse errors)**, including `4/6` seed DOIs (`PMC10983113`, `PMC8260612`, `PMC13021972`, `PMC11994419`; the two *Nature Immunology* seeds `10.1038/s41590-025-02178-8` and `10.1038/s41590-023-01462-9` have no PMC OA deposit).
  - Author roles across the 142 OA XMLs: `40` last/corresponding, `8` corresponding, `26` last, `68` middle.
  - `51` supplementary links checked (`0` supplementary oligo tables yielded extractable sequences).

---

## 2. Full-Career Oligonucleotide `blastn-short` Verification (`0%` FP)

- **Coverage**: **299 oligo entries** (**260 unique sequences**) across **30 OA papers** (`30/30 = 100.0%` CLEAN).
- **Databases searched**: local RefSeq RNA + `chrM` (`hg38_rna_chrM`, `mm39_rna_chrM`, `rat_rna_chrM`), local full genomes (`hg38_genome`, `mm39_genome`), and live **NCBI QBlast `nt`** (`44/44` queried and returned for all mismatches and unmapped non-controls).
- **Key metrics**:
  - `exact_any` local hit: `267/299` entries
  - `near_any` local hit: `284/299` entries
  - Verbatim `F == R` duplicate primer pairs: **`0`**
  - Negative-control (`siRNA-NC` / `shCtrl`) target hijacks: **`0`** (1 regex alert on `PMC1988829` `c-myc` -> `MYC` was a trivial `"myc"` substring match)
  - Flagged automated mismatch candidates: **`31`**, **ALL `31/31` acquitted under FP-7 / verbatim XML inspection**:
    - Official HGNC/gene aliases: `IL8`→`CXCL8`, `CD10`→`MME`, `E-cadherin`→`CDH1`, `LunX`→`BPIFA1`, `CK19`→`KRT19`, `bcl-xl`→`BCL2L1`, `survivin`→`BIRC5`, `B7-H6`→`NCR3LG1`
    - Parser-label / neighbor-row grabs verified verbatim in XML: `PMC13589504` (`Ptdss1` sgRNA `CATGGTCGTTTGCCGGTTTC` exact 20/20 `mm39`; `Lcn2` shRNA `GCTTTACGATGTACAGCACCA` exact 21/21 `mm39`), `PMC6333806` (`Afp` F `GTATTCCAACAGGAGGCTATG` exact 21/21 `mm39`), `PMC7819554` (`B7-H6` F `TTTTCCATTCATTGGTGGCCTA` exact 22/22 `hg38` `NCR3LG1`), plus inline housekeeping `ACTB`/`ACTG1`/`GAPDH`/`NFIL3`/`METTL3`/`BCL2` primers.
    - Non-genomic/cloning/pathogen/adapter sequences verified via NCBI `nt`: pLKO `shRNA` hairpins & `sh-ctrl` (`MN996872`), `CACCG` sgRNA overhangs (`PTEN`, `NCR3LG1`), Illumina Nextera Tn5 ATAC-seq adapter, 16S rRNA universal primer, Influenza A `M1/M2` primer, and `BamHI`/`EcoRI` `Slamf7` cloning primers.

---

## 3. Closed-Form `OR / HR / RR` Table Math Audit

- **Scanned**: `142/142` OA XML papers (`0` parse errors).
- **Automated flags**: `1` (`PMC4742128`, 2015 *Oncotarget*, `10.18632/oncotarget.5801`).
- **Verbatim acquittal (`0` true errors)**: Text reads `HR: 0.43, 0.71, 0.17, respectively; P = 0.0004, 0.049, < 0.0001; Table 2` — three separate point HRs, **not** an inverted confidence interval.
- **Result**: **`142/142 = 100.0%` CLEAN**.

---

## 4. ICLAC v14 Table-1 Body-Only Scan (`DEMOTE_TO_L2`)

- **Scanned**: `142` OA JATS XML bodies (`<ref-list>` excluded) against ICLAC v14 Table-1 (`560` entries / `567` compiled alias patterns) + a targeted hyphen-insensitive sweep (`29` high-frequency cell lines).
- **False-positive filtering**: `22` raw automated hits included **19 acronym/media FPs** (`CHB` = chronic hepatitis B ×11, `CCL3` = chemokine ×5, `McCoy` = McCoy's 5a medium ×1, `T-1` = γδT-1 cells ×1, `HEK` = `"HEK 239T"` typo for HEK293T ×1).
- **Confirmed undisclosed ICLAC v14 Table-1 `L2` papers (`3/142 = 2.1%`, all pre-2017, strictly harmonized as `DEMOTE_TO_L2`)**:

| Tier | PMCID | Year | Journal | Role | Cell Line(s) | Contaminant | ATCC Claim? | DOI |
|---|---|---:|---|---|---|---|---|---|
| `L2` | `PMC2242792` | 2008 | *BMC Cancer* | middle | `HO8910` (HO-8910) & `Hep2` (HEp-2) | HeLa | Yes (undisclosed) | `10.1186/1471-2407-8-12` |
| `L2` | `PMC4363902` | 2015 | *PLoS ONE* | last/corr | `Hep-2` (HEp-2, RSV host) | HeLa | No (undisclosed) | `10.1371/journal.pone.0121258` |
| `L2` | `PMC4749330` | 2016 | *PLoS ONE* | middle | `Hep-2` (HEp-2 xenograft, ×6) | HeLa | Yes (undisclosed) | `10.1371/journal.pone.0149075` |

---

## 5. Live FP-9 Crossref Notice Check (`144` unique DOIs)

- **Retractions**: **`0`**
- **Expressions of Concern (EOCs)**: **`0`**
- **Original papers with published Erratum / Correction**: **`4`**
  - `10.1038/ncomms13839` (`PMC5227332`, 2017, middle) — Erratum `10.1038/ncomms15265`
  - `10.1038/s41467-018-07405-5` (`PMC6242895`, 2018, middle) — Correction `10.1038/s41467-018-07854-y`
  - `10.1084/jem.20140625` (`PMC4235643`, 2014, middle) — Correction `10.1084/jem.2014062511242014c`
  - `10.1182/blood.2022015474` (`PMC10653097`, 2022, last/corr) — Erratum `10.1182/blood.2023020134`
- **Correction notice records themselves in corpus**: **`3`** (`10.1038/s41413-022-00238-5`, `10.1038/s41416-025-03220-0`, `10.1038/s41467-018-07854-y`).

---

## 6. Clean Denominators Summary

| Modality | Denominator | `L1` | `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| Primer / siRNA / sgRNA BLAST (`blastn-short`) | `30` oligo papers (`299` entries / `260` unique seqs) | `0` | `0` | **`30/30 (100.0%)`** |
| Closed-Form `OR / HR / RR` Table Math | `142` OA JATS XML papers | `0` | `0` | **`142/142 (100.0%)`** |
| ICLAC v14 Table-1 Cell Lines (`DEMOTE_TO_L2`) | `142` OA JATS XML papers | `0` | `3` | **`139/142 (97.9%)`** |
| Live FP-9 Retractions / EOCs | `144` unique DOIs | `0` | `0` | **`144/144 (100.0%)` unretracted** |
