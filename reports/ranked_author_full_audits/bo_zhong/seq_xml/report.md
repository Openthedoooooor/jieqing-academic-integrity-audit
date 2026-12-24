# Full-Career Legal OA Seq/BLAST & PMC JATS XML Forensics Audit — Bo Zhong (钟波)

- **Author / Affiliation**: Bo Zhong (`钟波`), Wuhan University (WHU), Innate Immunity
- **ORCID / OpenAlex**: `0000-0002-3832-2895` / `A5000618507`
- **Rank / Batch**: Rank #13 (Batch 3)
- **Modality**: Legal OA Primer/siRNA/sgRNA sequence mapping (`hg38`/`mm39`/`chrM` + targeted NCBI QBLAST `nt`) + PMC JATS XML (`ICLAC v14 Table 1` + closed-form `OR/HR/RR` table math + live FP-9 Crossref notices)
- **Bottom Line**: **`0` L1 sequence/BLAST violations**, **`0` L1 `OR/HR/RR` math violations**, **`0` true ICLAC v14 Table-1 `L2` papers**, **`0` retractions/EOCs**, and **`1` benign housekeeping-control label swap note** (`64/64 = 100.0%` CLEAN across all audited seq/XML modalities).

> **Context Separation**: Prior master-ledger flags for this author (`5` seed DOIs under Source Data Excel) belong to a separate modality and are not counted here. Across the **sequence / BLAST / XML / table-math** modalities audited in this report, **zero `L1` and zero `L2` violations** were found.

---

## 1. Strict Disambiguation & Legal OA Harvest

- **Confirmed unique papers**: **113** (`2006–2026`; **0** homonyms retained after strict ORCID filtering)
  - `113/113 (100.0%)` exact ORCID `0000-0002-3832-2895` match
  - `5/5` seed DOIs recovered (`3/5` with PMC OA XML: `PMC7704643`, `PMC7606512`, `PMC10901794`; `10.1038/s43018-020-0089-4` and `10.1038/s41418-026-01838-y` have no PMC OA deposit)
- **Author roles (all 113 confirmed papers)**: `22` last/corresponding, `16` corresponding, `3` last, `10` first, `62` middle.
- **Legal OA PMC JATS XML harvest**: **64 / 73 valid JATS XMLs downloaded (`87.7%`, `2007–2026`, `0` XML parse errors)** — `22` via EuropePMC REST, `42` via NCBI PMC `efetch`.
  - Author roles across the 64 OA XMLs: `13` last/corresponding, `7` corresponding, `1` last, `2` first, `41` middle.
  - `229` supplementary material links inventoried; `3` non-PDF supplementary oligo tables identified (`PMC10810452` `ppat.1011943.s008.docx`, `PMC13400768` `mmc5.xlsx`, `PMC8445485` `ppat.1009918.s011.docx`) returned HTTP `403`/`404` via automated REST and were not bypassed. No PDFs were downloaded.
  - `9` PMCIDs returned no full-text XML via EuropePMC/NCBI `efetch` (publisher/embargo restrictions):
  - `PMC2683125` (2009, `middle`, *Proceedings of the National Academy of Sciences*, `10.1073/pnas.0900818106`)
  - `PMC3477275` (2012, `first`, *Nature Immunology*, `10.1038/ni.2427`)
  - `PMC5457515` (2017, `last/corresponding`, *Nature Communications*, `10.1038/ncomms15534`)
  - `PMC2836033` (2009, `middle`, *Journal of Biological Chemistry*, `10.1074/jbc.m109.074971`)
  - `PMC5143414` (2016, `last/corresponding`, *Cell Research*, `10.1038/cr.2016.125`)
  - `PMC4568686` (2015, `last`, *Proceedings of the National Academy of Sciences*, `10.1073/pnas.1509968112`)
  - `PMC6318273` (2018, `last/corresponding`, *Cell Research*, `10.1038/s41422-018-0107-6`)
  - `PMC7201923` (2020, `last/corresponding`, *The Journal of Experimental Medicine*, `10.1084/jem.20191174`)
  - `PMC10310796` (2023, `middle`, *Cellular and Molecular Immunology*, `10.1038/s41423-023-00991-5`)

---

## 2. Full-Career Oligonucleotide Mapping & Targeted NCBI QBLAST (`0%` FP)

- **Coverage**: **248 oligo entries** (**232 unique sequences**) across **30 OA papers** (`30/30 = 100.0%` CLEAN).
- **Databases searched**:
  - Fast local reference scan (exact Aho-Corasick via `ripgrep` + `≤2 mm` half-seed verification on mRNA): `hg38_refseq_rna`, `hg38_ens_rna`, `hg38_genome_chrM`, `mm39_genome_chrM_hbv`.
  - Targeted online **NCBI QBLAST `nt`** (`blastn-short` parameters): **`49/49` unresolved oligos queried and returned** (batch 1: `25/25`, batch 2: `24/24`).
- **Key metrics**:
  - Exact local unique hits: **`164 / 232`** (`hg38_refseq_rna`: 62, `hg38_ens_rna`: 62, `hg38_genome_chrM`: +6, `mm39_genome_chrM_hbv`: +96)
  - Near-only (`≤2 mm` mRNA) unique hits: **`+19`** (`183 / 232` resolved locally)
  - Targeted NCBI QBLAST `nt` resolved: **`49 / 49`** (**`100%` of unique oligos checked**)
  - Verbatim `F == R` duplicate primer pairs: **`0`**
  - Negative-control (`siNC` / `siCon` / `shCtrl`) target hijacks: **`0`** (`TTCTCCGAACGTGTCACGTTT` verified `21/21` canonical synthetic construct NC siRNA across `PMC7606512`, `PMC9165487`, `PMC9731701`, `PMC12857359`)
- **All `49/49` QBLAST + `19` near-only oligos acquitted as benign**:
  - `3'` `TT`/`UU` RNAi overhangs on 19-nt human/mouse siRNA cores (`LSD1`, `RNF115`, `RHBDF2`, `RAB1A/1B/13`, `AKT1/2/3`, `Lrmda`)
  - JATS XML table-cell concatenation of valid paired `F+R` primers (`PMC5859251`: `Ccl5`, `Cxcl10`, `Tnfa`, `Trim29`, `Mx1`, `Ifna`, `ACTB`/`Actb`; `PMC6152223`: `IL-1β`, `Gapdh`)
  - `5'` `CACCG` U6/BsmBI sgRNA cloning overhangs (`PMC12084640` `Cd47`, `PMC6464240`)
  - Universal bacterial 16S/FISH probes (`338F`, `EUB338`)
  - Transgenic/KO genotyping primers matching *E. coli* Cre, TdTomato, Floxed reporter, and KOMP `tm1a` cassettes (`Lyz2-Cre`, `Vil-Cre`, `CD4-Cre`, `Cre-ER`, `Ai14`, `iRhom2`)
  - Immunostimulatory DNA ligands (`HSV60`: exact `60/60` Human alphaherpesvirus 1, `E = 2.9e-20`; `ISD45`: synthetic 45-mer) & EMSA probe (`NFAT`)
- **Minor clerical note (non-`L1`)**:
  - `PMC6152223` (2017, *Molecules*, `middle`, `10.3390/molecules22071213`): table row labeled `β-actin` contains valid mouse `Gapdh` primers (`TGAAGGGCATCTTGGGCTACAC` / `TGGGTGGTCCAGGGTTTCTTAC`, separated by `<break/>`). Benign housekeeping-control label swap; **not** an `L1` violation.

---

## 3. Closed-Form `OR / HR / RR` Table Math Audit

- **Scanned**: `64/64` OA JATS XML papers (`0` parse errors).
- **Automated flags**: **`0`**
- **Result**: **`64/64 = 100.0%` CLEAN**.

---

## 4. ICLAC v14 Table-1 Body-Only Scan (`DEMOTE_TO_L2`)

- **Scanned**: `64` OA JATS XML bodies (`<ref-list>` excluded) against ICLAC v14 Table-1 (`459` entries / `363` compiled patterns + hyphen-insensitive supplements).
- **Raw automated hits**: **`12`** — **ALL `12/12` acquitted as acronym/unit/number false positives**:
  - `AKI` ×1 (`PMC13586583`) = acute kidney injury
  - `183` ×3 (`PMC5763475` = JNK `T183/Y185`; `PMC7288735` = NUMB `aa 183–555`; `PMC8498882` = `183 of 188 patients`)
  - `222` ×2 (`PMC5859251` = TRIM29 `1-222`; `PMC6642205` = MAVS serine `222`)
  - `kb` ×3 (`PMC7033720` = `~30 kb` contigs; `PMC8018997` = `PDF 1034 kb`; `PMC8498869` = `±6 kb` flanking)
  - `ACN` ×3 (`PMC9165487`, `PMC9551088`, `PMC9731701`) = `90% ACN` (acetonitrile, LC-MS mobile phase)
- **Confirmed undisclosed ICLAC v14 Table-1 `L2` papers**: **`0 / 64 (100.0% CLEAN)`**.

---

## 5. Live FP-9 Crossref Notice Check (`66` unique DOIs)

- **Retractions**: **`0`**
- **Expressions of Concern (EOCs)**: **`0`**
- **Original papers with published Erratum / Correction**: **`5`**
  - `10.1016/j.cellin.2021.100001` — regulation and function of the cgas-mita/sting axis in health and disease (notice: `10.1016/j.cellin.2024.100225`, type: `erratum`)
  - `10.1016/j.cellin.2022.100047` — usp2 promotes experimental colitis and bacterial infections by inhibiting the proliferation of myelo (notice: `10.1016/j.cellin.2024.100225`, type: `erratum`)
  - `10.1016/j.cellin.2023.100100` — the deubiquitinase otud4 inhibits the expression of antimicrobial peptides in paneth cells to suppor (notice: `10.1016/j.cellin.2024.100225`, type: `erratum`)
  - `10.1016/j.ebiom.2017.10.010` — cyclic amp-responsive element-binding protein (creb) is critical in autoimmunity by promoting th17 b (notice: `10.1016/j.ebiom.2020.102874`, type: `erratum`)
  - `10.1038/s41422-020-0341-6` — usp29 maintains the stability of cgas and promotes cellular antiviral responses and autoimmunity (notice: `10.1038/s41422-020-0368-8`, type: `correction`)
- **Correction notice records themselves in corpus**: **`2`**
  - `10.1016/j.ebiom.2020.102874` (`erratum`) — corrigendum to ‘cyclic amp-responsive element-binding protein (creb) is critical in autoimmunity by 
  - `10.1038/s41422-020-0368-8` (`correction_note`) — author correction: usp29 maintains the stability of cgas and promotes cellular antiviral responses a

---

## 6. Clean Denominators Summary

| Modality | Denominator | `L1` | `L2` | Clean Rate |
|---|---:|---:|---:|---:|
| Primer / siRNA / sgRNA Mapping + NCBI QBLAST | `30` oligo papers (`248` entries / `232` unique seqs) | `0` | `0` | **`30/30 (100.0%)`** |
| Closed-Form `OR / HR / RR` Table Math | `64` OA JATS XML papers | `0` | `0` | **`64/64 (100.0%)`** |
| ICLAC v14 Table-1 Cell Lines (`DEMOTE_TO_L2`) | `64` OA JATS XML papers | `0` | `0` | **`64/64 (100.0%)`** |
| Live FP-9 Retractions / EOCs | `66` unique DOIs | `0` | `0` | **`66/66 (100.0%)` unretracted** |
