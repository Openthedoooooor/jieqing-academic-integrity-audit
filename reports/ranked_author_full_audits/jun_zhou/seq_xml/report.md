# Full-Career Legal OA Seq/BLAST & PMC JATS XML Forensics Audit — Jun Yu Zhou (Jun Zhou)

- **Author / Affiliation**: Jun Yu Zhou (`Jun Zhou`), Nankai University (`南开大学`, ROR `01y1kjr75`), co-affiliated with Shandong Normal University and State Key Laboratory of Medicinal Chemical Biology
- **ORCID**: `0000-0003-3131-7804` (`OpenAlex: A5060958502`)
- **Modality**: Legal OA Primer/siRNA/sgRNA `blastn-short` + PMC JATS XML (`ICLAC v14 Table 1` + closed-form `OR/HR/RR` table math + live FP-9 Crossref notices)
- **Bottom Line**: **`0` L1 sequence/BLAST violations**, **`0` L1 `OR/HR/RR` math violations**, **`0` primary-experiment ICLAC v14 Table-1 `L2` hits**, **`0` retractions/EOCs** (`159/159 = 100.0%` CLEAN across all audited seq/XML/math/cell-line modalities).

> **Context Separation**: Any prior Source Data Excel seed findings in the master ledger are a separate modality and are not counted here. Across the **sequence / BLAST / XML / table-math / ICLAC** modalities audited here, **zero `L1` and zero primary-study `L2` violations** were found.

---

## 1. Strict Disambiguation & Legal OA Harvest

- **Confirmed unique papers**: **286** (`2000–2027`; **63** homonym records purged — OpenAlex `A5060958502` contained merged homonyms from unrelated institutions such as SJTU / Shanghai Sixth People's Hospital, Toronto, Duke, Fudan, etc., which were strictly purged)
  - `170/286 (59.4%)` exact ORCID `0000-0003-3131-7804` match
  - `116/286 (40.6%)` strict `Jun Zhou` / `Jun Yu Zhou` + Nankai University / Shandong Normal University / SKLMCB affiliation match
- **Author roles (all 286 confirmed papers)**: `161` middle, `53` last, `35` corresponding, `28` last/corresponding, `9` first.
- **Legal OA PMC JATS XML harvest**: **159 / 159 valid JATS XMLs downloaded (`100.0%`, `2006–2026`, `0` XML parse errors)** via batched NCBI E-utilities `efetch`.
  - **Seed DOIs**: **`5/5` found and `5/5` with full OA JATS XML** (`PMC12219730`, `PMC12820292`, `PMC13590520`, `PMC13677747`, `PMC11637432`).
  - Author roles across the 159 OA XMLs: `90` middle, `33` last, `18` corresponding, `17` last/corresponding, `1` first.
  - `80` supplementary links scanned (`0` supplementary oligo tables yielded extractable sequences).

---

## 2. Full-Career Oligonucleotide `blastn-short` Verification (`0%` FP)

- **Coverage**: **257 oligo entries** (**237 unique sequences**) across **34 OA papers** (`34/34 = 100.0%` CLEAN).
- **Databases searched**: local RefSeq RNA + `chrM` (`human_refseq_rna`, `mouse_refseq_rna`, `hg38_rna_chrM`, `mm39_rna_chrM`, `rat_rna_chrM`) — `19,057` total HSPs, plus targeted NCBI `nt` QBLAST for residual non-mapping candidates.
- **Key metrics**:
  - `exact_any` local hit: `139/257` entries
  - `near_any` local hit: `170/257` entries
  - Verbatim `F == R` duplicate primer pairs: **`0`**
  - Negative-control (`siRNA-NC` / `shCtrl`) target hijacks: **`0`** (`2` raw alerts acquitted verbatim: `PMC4199742` `ACTB/Actb` internal-control qPCR primer; `PMC5583970` on-target `FOR20`/`CEP20` RNAi where regex grabbed `"control RNAi"` from the preceding clause)
  - Flagged automated mismatch candidates: **`88`**, **ALL `88/88` acquitted under verbatim XML & benign-exclusion rules**:
    - Parser-label / neighbor-row grabs matching exact declared targets (`MDM2`, `IFT88`, `UBE3B`, `VEGFA`, `CCND1`, `ZMYND8`, `ZEB1`, `PRMT1`, `Hes1`, `Sox13`, `Il17a`, `Il17f`, `Pax3`, `Tyr`, `DOT1L`, `Dot1l`, `OGT`, `OGA`, `GPX4`, `NCOA4`, `PINK1`, `PRKACA`, `PRKG1`, `ASK1`, `CYLD`, `SRC`, `HDAC6`, `TRIM56`, `BBS2`, `MC1R`, `CFAP100`, `Ccdc92`, etc.)
    - Official HGNC aliases / minor label typo: `CCP5`→`AGBL5`, `Mdp3`→`MAP7D3`/`Map7d3`, `TfR`→`TFRC`, `ALG-2`→`Pdcd6`, `EB1`→`MAPRE1`, `ASK1`→`MAP3K5`, `MLL2`→`KMT2D`, `ADCK3`→`COQ8A`, `FOR20`→`CEP20`, `PRL13A` (typo)→`RPL13A`
    - 3' `TT`/`TTT` siRNA overhangs verified exact on-target: `PMC13590520` `NPHP3` siRNA #1 (`NM_153240.5`, `18/18 mm=0` + `TT`), `PMC9065108` `PINK1` siRNA #2 (`NM_032409.3`, `mm=0` + `TTT`)
  - Unmapped non-control oligos: **`76`**, **ALL `76/76` acquitted**:
    - `52` plasmid/GST cloning primers with restriction overhangs (`PMC12238530`)
    - `10` HSV-1 viral / `EGFP` / `Zeo` genotyping primers & ASOs (`PMC11811133`)
    - `4` `CRISPR V2` sequencing & `GPX4`/`CARM1` promoter ChIP primers (`PMC10661451`)
    - `3` SARS-CoV-2 `N`-gene CDC primers/probe (`PMC10267556`)
    - `2` `Pdcd6 fl/fl` mouse tail genotyping primers (`PMC11584876`)
    - `1` `siControl` luciferase `GL2` (`PMC12116779`), `1` universal scramble control RNAi (`PMC5583970`), `1` `Ccdc92` CRISPR sgRNA+PAM (`PMC12802938`), `1` `ATOH1` `KpnI` cloning primer (`PMC4145961`), `1` `PINK1` siRNA #2 (`PMC9065108`, verified on `NM_032409.3`).

---

## 3. Closed-Form `OR / HR / RR` Table Math Audit

- **Scanned**: `159/159` OA XML papers (`0` parse errors).
- **Automated flags**: `3` — **ALL `3/3` acquitted as English word `"or"`**:
  - `PMC11316090`: `"24 or 48 h ... [ 23 , 24 ]"`
  - `PMC11637432`: `"entry or exit ... [ 27 , 29 ]"`
  - `PMC8490363`: `"Camsap1 - or Camsap2 -deficient mice 14 , 18"`
- **Result**: **`159/159 = 100.0%` CLEAN**.

---

## 4. ICLAC v14 Table-1 Body-Only Scan (`DEMOTE_TO_L2`)

- **Scanned**: `159` OA JATS XML bodies (`<ref-list>` excluded) against ICLAC v14 Table-1 (`560` entries / `687` compiled alias patterns) + a targeted hyphen-insensitive sweep (`17` high-frequency cell lines).
- **False-positive filtering**: `19` raw hits included **18 acronym/media/non-ICLAC FPs** (`HEK` in `HEK-293T`/`HEK-293A` ×6, `YAP` protein ×3, `ACN` acetonitrile ×2, `DAPT` inhibitor ×2, `C16` BODIPY dye ×1, `HCE` in `HCE-2` ×1, `McCoy` medium ×1, `EPC` ependymal cell ×1, `MDS` myelodysplastic syndrome ×1).
- **Hyphen-insensitive sweep & citation review (`0` primary-study `L2` hits)**:
  - `PMC4778555` (2015, *Medicinal Research Reviews*, middle, `10.1002/med.21357`): mentions `BGC823`, `MGC803`, `SGC7901` (HeLa-contaminated) — **review article** summarizing a prior published gastric cancer study, NOT primary experiments.
  - `PMC8390167` (2021, *Oxidative Medicine and Cellular Longevity*, middle, `10.1155/2021/6614574`): mentions `SGC-7901` once in the Introduction (`[23]`) of a lung cancer (A549) study — citation only, NOT cultured.
- **Result**: **`0` primary-study `L2` papers (`159/159 = 100.0%` CLEAN)**.

---

## 5. Live FP-9 Crossref Notice Check (`272` unique DOIs)

- **Checked**: `272` unique DOIs (`162` HTTP 200 responses; no retractions/EOCs detected among live records).
- **Retractions**: **`0`**
- **Expressions of Concern (EOCs)**: **`0`**
- **Correction notice records in corpus**: **`2`**
  - `10.1038/s41467-025-56837-3` — Author Correction for `10.1038/s41467-024-54377-w`
  - `10.1038/s41467-025-67758-6` — Author Correction for `10.1038/s41467-025-57823-5`

---

## 6. Clean Denominators Summary

| Modality | Denominator | `L1` | `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| Primer / siRNA / sgRNA BLAST (`blastn-short`) | `34` oligo papers (`257` entries / `237` unique seqs) | `0` | `0` | **`34/34 (100.0%)`** |
| Closed-Form `OR / HR / RR` Table Math | `159` OA JATS XML papers | `0` | `0` | **`159/159 (100.0%)`** |
| ICLAC v14 Table-1 Cell Lines (`DEMOTE_TO_L2`) | `159` OA JATS XML papers | `0` | `0` | **`159/159 (100.0%)`** |
| Live FP-9 Retractions / EOCs | `272` unique DOIs (`162` HTTP 200) | `0` | `0` | **`0` retractions / `0` EOCs** |
