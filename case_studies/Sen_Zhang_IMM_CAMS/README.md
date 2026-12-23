**[简体中文](../../具体案例/张森_中国医学科学院药物研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Full-Career Publication Ledger and *Communications Biology* (2023) Source Data Forensics: Sen Zhang (IMM, CAMS & PUMC)

> **Institution**: Institute of Materia Medica, Chinese Academy of Medical Sciences & Peking Union Medical College (Beijing, China)  
> **Verified Identifiers**: ORCID `0000-0003-1409-5795` · OpenAlex `A5100378899`  
> **Disambiguated Corpus**: **93 unique articles** (2009–2026; **98 total records** including 5 paired correction notices)  
> **Official Notices Census**: **0** retractions · **0** expressions of concern · **5** corrections/corrigenda (5.38% of 93 articles)  
> **Headline Findings**: (1) **Source Data Excel Forensics**: Three distinct anomalies coexist inside a single supplementary workbook—`MOESM4_ESM.xlsx` for *Communications Biology* (2023, `10.1038/s42003-023-05581-9`, last/corresponding author)—including **6/6 live shared Excel formulas** and **10/10 exact `×1.250000` pasted values**, contrasted against a clean same-paper companion workbook (`MOESM5_ESM.xlsx`) and two other clean open-access (OA) Excel controls. (2) **Full-Career Primer BLAST & Full-Text XML Audit (36/50 full-body OA XMLs)**: Across **8 XML papers (96 unique oligos)**, **2 papers** carry confirmed wrong-gene amplicon-forming primer pairs (**1 first-author**: *Front Pharmacol* 2017 `PMC5735979`, `Caspase 9` primers 100.0% matching mouse `Casp12`; **1 middle-author**: *Organogenesis* 2024 `PMC11135856`, `TGF-β` primers 100.0% matching rat `CYP3A1`), **1 paper** shows a Table 1 clerical row-shift (*Ren Fail* 2023 `PMC9937007`), and **5/8 papers are completely on-target**. Two middle-author papers (**2/36**) report undisclosed ICLAC v14 misidentified cell lines (`MGC-803`, `SGC-7901`, and `MDA-MB-435`), while **34/36 XMLs are ICLAC-clean** and **0/36 contain closed-form table math errors**. (3) **Open-Access Image Forensics (34 papers / 246 figures)**: **31/34 OA papers—including every inspected Sen Zhang first- or corresponding-author OA paper—show 0 confirmed image duplications**; however, **2 undisclosed cross-paper reuse groups** (6/6 mouse wound photos and 3-way Masson histology) link three 2025 middle-author collaborations (positions 4/11, 8/10, and 4/9) led by the same PUMCH team, conservatively held at **Qualified / Needs Primary-Record Verification**.

![Career publication overview and Communications Biology 2023 MOESM4 triple-defect forensics](figures/fig1_career_and_moesm4_forensics_en.png)

*Supporting machine-readable tables: [career_ledger_93.csv](../../具体案例/张森_中国医学科学院药物研究所/tables/career_ledger_93.csv) · [official_notices_5.csv](../../具体案例/张森_中国医学科学院药物研究所/tables/official_notices_5.csv) · [commun_biol_2023_moesm4_defects.csv](../../具体案例/张森_中国医学科学院药物研究所/tables/commun_biol_2023_moesm4_defects.csv)*

---

## 1. Executive Summary and Career Denominator

In biomedical forensics, homonym contamination is the fastest route to a false accusation. “Sen Zhang” and “S. Zhang” belong to thousands of unrelated investigators. Before counting anomalies or publishing percentages, an audit must establish a defensible denominator.

Candidate records were compiled from PubMed (XML metadata), OpenAlex (full paginated harvest under `A5100378899` and ORCID `0000-0003-1409-5795`), and EuropePMC, deduplicated by DOI/PMID/PMCID, and disambiguated strictly using three rules: (1) exact ORCID match (`0000-0003-1409-5795`); (2) exact given name `Sen` paired with CAMS Institute of Materia Medica (IMM) affiliation (explicitly excluding CACMS *Institute of Chinese Materia Medica* and all other institutions); and (3) overlap with verified IMM co-author clusters.

| Metric | Count | Notes |
|---|---:|---|
| Unique candidate records screened | **787** | Cross-queried across PubMed, OpenAlex, and EuropePMC |
| **Homonyms purged** | **689** | Non-`Sen` given names 483; `Sen Zhang`, non-IMM affiliation 121; OpenAlex-only non-IMM 48; no IMM link 20; initial-only `S. Zhang` with weak link 15; conflicting ORCID (`0000-0003-3849-6817`) 2 |
| **Verified career corpus** | **98** | 2009–2026 (includes 5 paired official correction notice records) |
| **Unique research & review articles** | **93** | **11** first author · **15** last author · **67** middle author |
| Corresponding-author entries (all 98 records) | **29** | Includes last/corresponding records |
| PMCID / OA status entries (all 98 records) | **50 / 61** | Eligible pool scanned for legal OA Excel supplements |
| **Retractions** | **0** | Checked against PubMed (`90/90`) and Crossref API (`96/96` HTTP 200) |
| **Expressions of Concern (EOC)** | **0** | Checked across PubMed, Crossref, and OpenAlex |
| **Published Corrections / Corrigenda** | **5** | **5.38%** of 93 unique articles; all 5 occur on middle-author papers |

### Official Corrections Ledger (5 notices; 0 retractions, 0 EOCs)

| # | Year & Journal | Original DOI / PMID | Role | Notice Type (Year) | Notice DOI / PMID |
|---:|---|---|---|---|---|
| 1 | 2021 *Acta Pharmacol Sin* | `10.1038/s41401-020-00568-2` / `33303991` | middle | Author Correction (2021) | `10.1038/s41401-020-00607-y` / `33514856` |
| 2 | 2022 *Acta Pharmacol Sin* | `10.1038/s41401-021-00752-y` / `34433903` | middle | Author Correction (2023) | `10.1038/s41401-022-00971-x` / `35970923` |
| 3 | 2022 *Pharmacol Res* | `10.1016/j.phrs.2022.106376` / `35914680` | middle | Corrigendum (2024) | `10.1016/j.phrs.2024.107248` / `38876906` |
| 4 | 2023 *Front Pharmacol* | `10.3389/fphar.2023.1108518` / `36778026` | middle | Corrigendum (2023) | `10.3389/fphar.2023.1155574` / `36865916` |
| 5 | 2024 *Cancer Cell Int* | `10.1186/s12935-023-03191-3` / `38341584` | middle | Correction (2024) | `10.1186/s12935-024-03473-4` / `39153985` |

Full notice metadata is archived in [official_notices_5.csv](../../具体案例/张森_中国医学科学院药物研究所/tables/official_notices_5.csv). Notably, the paper at the center of this dossier—*Communications Biology* (2023, `10.1038/s42003-023-05581-9`)—currently carries **no retraction, no expression of concern, and no correction**.

---

## 2. Triple-Defect Forensics in *Communications Biology* (2023), `MOESM4_ESM.xlsx`

Across 62 OA or PMCID-linked career candidates legally checked for supplementary spreadsheets, **three papers (four Excel workbooks)** were downloaded and inspected at the raw OOXML level. Two additional spreadsheets were linked from publisher pages that blocked automated retrieval or timed out; they were not bypassed and are explicitly excluded from scoring.

One of the three auditable papers contains severe, reproducible Source Data defects:

- **Title**: *Hydrangea paniculata coumarins attenuate experimental membranous nephritis by bidirectional interactions with the gut microbiota*
- **Identifiers**: DOI `10.1038/s42003-023-05581-9` · PMID `37993541` · PMCID `PMC10665342`
- **Role**: Last and corresponding author (position 10 of 10)
- **Workbook**: `42003_2023_5581_MOESM4_ESM.xlsx` (1,169,589 bytes, 14 worksheets)
- **OOXML Metadata (`docProps/core.xml`)**: `creator='治玲 小'` · **`lastModifiedBy='Sen Zhang'`** · `created='2023-10-08T07:51:44Z'` · `modified='2023-10-20T13:52:00Z'`

Across all 14 worksheets, the workbook contains exactly **six formula tags**—and every one of them lives in a single positive-control drug column. Two additional anomalies appear as pasted values elsewhere in the same file.

### Defect 1 (`SZ-E1`): Fig. 1b (`IL-18`) — 6/6 Live Shared Formulas Multiplying Vehicle by `0.571617`

In worksheet `figure1`, all six biological replicates for the positive-control drug group `MN+MMF` (mycophenolate mofetil, `AB15:AB20`) are live OOXML formulas multiplying the disease-model group `MN+vehicle` (`AA15:AA20`) by the arbitrary six-decimal constant **`0.571617`**. No other formulas exist anywhere in the 14-sheet workbook.

Raw XML shows two explicit formula definitions followed by four drag-filled shared-formula slave cells (`si="0"`). The ratio across the group is constant at `0.571617` (`CV = 1.94 × 10⁻¹⁶`, IEEE-754 floating-point precision).

| Record | Source Cell (`MN+vehicle`) | Source Value | Target Cell (`MN+MMF`) | Cached Target Value | Verbatim OOXML `<f>` Tag | Ratio (`AB/AA`) |
|---|---|---:|---|---:|---|---:|
| `SZ-E1.1` | `figure1!AA15` | `3.783501` | `figure1!AB15` | `2.1627137678167836` | `<f>AA15*0.571617</f>` | `0.571617` |
| `SZ-E1.2` | `figure1!AA16` | `3.337458` | `figure1!AB16` | `1.9077476599870575` | `<f t="shared" ref="AB16:AB20" si="0">AA16*0.571617</f>` | `0.571617` |
| `SZ-E1.3` | `figure1!AA17` | —* | `figure1!AB17` | —* | `<f t="shared" si="0" />` (inherits `=AA17*0.571617`) | `0.571617` |
| `SZ-E1.4` | `figure1!AA18` | —* | `figure1!AB18` | —* | `<f t="shared" si="0" />` (inherits `=AA18*0.571617`) | `0.571617` |
| `SZ-E1.5` | `figure1!AA19` | —* | `figure1!AB19` | —* | `<f t="shared" si="0" />` (inherits `=AA19*0.571617`) | `0.571617` |
| `SZ-E1.6` | `figure1!AA20` | —* | `figure1!AB20` | —* | `<f t="shared" si="0" />` (inherits `=AA20*0.571617`) | `0.571617` |

*\*Note: In [commun_biol_2023_moesm4_defects.csv](../../具体案例/张森_中国医学科学院药物研究所/tables/commun_biol_2023_moesm4_defects.csv), rows `SZ-E1.3`–`SZ-E1.6` record the shared-slave XML tag without repeating individual cached values; the inherited formula `=AA*0.571617` and group ratio `0.571617` (`CV = 1.94e-16`) were verified directly in the OOXML payload.*

No benign laboratory workflow—neither unit conversion, dilution factor, normalization, nor shared control—produces an arbitrary six-decimal live multiplier linking an independent drug-treated group to an untreated disease model.

---

### Defect 2 (`SZ-E2`): Fig. 2h (`Acetic acid`, misspelled `Acefic acid`) — 10/10 Exact `×1.250000` Pasted Values

In worksheet `figure2`, all ten biological replicates of the high-dose experimental drug group `MN+HP(30mg/kg)` (`FE3:FE12`) are stored as plain six-decimal values (zero formulas in `figure2`). Yet every single value equals the disease-model column `MN+vehicle` (`FC3:FC12`) multiplied by **exactly `1.250000`** (+25%) and rounded to six decimals.

Across all ten pairs, the mean ratio is **`1.250000110`** with **`CV = 3.16 × 10⁻⁷`**. Adjacent columns `Sham` (`FB`) and positive control `MN+MMF(20mg/kg)` (`FD`) vary independently, ruling out sheet-wide scaling or normalization.

| Record | Source Cell (`MN+vehicle`) | Source Value | Target Cell (`MN+HP(30mg/kg)`) | Target Value | Formula Status | Ratio (`FE/FC`) |
|---|---|---:|---|---:|---|---:|
| `SZ-E2.1` | `figure2!FC3` | `0.836844` | `figure2!FE3` | `1.046055` | None (pasted 6-dec value) | `1.250000000` |
| `SZ-E2.2` | `figure2!FC4` | `0.839079` | `figure2!FE4` | `1.048849` | None (pasted 6-dec value) | `1.250000298` |
| `SZ-E2.3` | `figure2!FC5` | `0.795808` | `figure2!FE5` | `0.994760` | None (pasted 6-dec value) | `1.250000000` |
| `SZ-E2.4` | `figure2!FC6` | `0.810810` | `figure2!FE6` | `1.013512` | None (pasted 6-dec value) | `1.249999383` |
| `SZ-E2.5` | `figure2!FC7` | `0.883092` | `figure2!FE7` | `1.103865` | None (pasted 6-dec value) | `1.250000000` |
| `SZ-E2.6` | `figure2!FC8` | `0.922405` | `figure2!FE8` | `1.153007` | None (pasted 6-dec value) | `1.250000813` |
| `SZ-E2.7` | `figure2!FC9` | `0.838857` | `figure2!FE9` | `1.048571` | None (pasted 6-dec value) | `1.249999702` |
| `SZ-E2.8` | `figure2!FC10` | `0.817206` | `figure2!FE10` | `1.021508` | None (pasted 6-dec value) | `1.250000612` |
| `SZ-E2.9` | `figure2!FC11` | `0.867319` | `figure2!FE11` | `1.084149` | None (pasted 6-dec value) | `1.250000288` |
| `SZ-E2.10` | `figure2!FC12` | `0.783516` | `figure2!FE12` | `0.979395` | None (pasted 6-dec value) | `1.250000000` |

---

### Defect 3 (`SZ-E3`): Supplementary Fig. S10 (`5-Hydroxyindoleacetaldehyde`) — 6/6 Bit-Identical Cross-Group Clone (Qualified)

In worksheet `Supplementary figureS10`, all six multi-decimal replicates of untreated `MN+Vehicle` (`AM3:AM8`) are bit-identical in exact row order to the high-dose experimental group `MN+HP30mg/kg` (`AO3:AO8`), while `Sham` (`AL3:AL8`) and `MN+MMF20mg/kg` (`AN3:AN8`) are completely distinct.

| Record | Source Cell (`MN+Vehicle`) | Source Value | Target Cell (`MN+HP30mg/kg`) | Target Value | Formula Status | Ratio (`AO/AM`) |
|---|---|---:|---|---:|---|---:|
| `SZ-E3.1` | `Supplementary figureS10!AM3` | `222.383` | `Supplementary figureS10!AO3` | `222.383` | None (bit-identical copy) | `1.000000` |
| `SZ-E3.2` | `Supplementary figureS10!AM4` | `147.2` | `Supplementary figureS10!AO4` | `147.2` | None (bit-identical copy) | `1.000000` |
| `SZ-E3.3` | `Supplementary figureS10!AM5` | `208.149` | `Supplementary figureS10!AO5` | `208.149` | None (bit-identical copy) | `1.000000` |
| `SZ-E3.4` | `Supplementary figureS10!AM6` | `183.04` | `Supplementary figureS10!AO6` | `183.04` | None (bit-identical copy) | `1.000000` |
| `SZ-E3.5` | `Supplementary figureS10!AM7` | `155.419` | `Supplementary figureS10!AO7` | `155.419` | None (bit-identical copy) | `1.000000` |
| `SZ-E3.6` | `Supplementary figureS10!AM8` | `126.68` | `Supplementary figureS10!AO8` | `126.68` | None (bit-identical copy) | `1.000000` |

> **Calibrated caveat**: In isolation, an identical six-row column copy could theoretically result from an inadvertent paste during table assembly. Appearing inside the same `MOESM4_ESM.xlsx` file alongside `SZ-E1` (live shared formulas) and `SZ-E2` (exact `×1.250000` scaling), however, it materially reinforces a pattern of compromised Source Data integrity.

*Secondary context (not standalone evidence)*: Strictly two-decimal measurements across `MOESM4_ESM.xlsx` end in ascending adjacent digit pairs (`{.12, .23, .34, .45, .56, .67, .78, .89}`) in `129/1167` entries (**11.05%** vs. an 8.00% uniform null; binomial `p = 1.486 × 10⁻⁴`). This metric is logged strictly as background context, not as an independent defect.

---

### Same-Paper and Career-Wide Clean Controls (Plus Unscored Blocked Workbooks)

To guard against confirmation bias, every other retrievable Excel supplement from both the same paper and Sen Zhang’s broader career underwent identical checks:

| Category | DOI / PMCID | Workbook | Formulas | Audit Outcome |
|---|---|---|---:|---|
| **Affected workbook** | `10.1038/s42003-023-05581-9` / `PMC10665342` | `42003_2023_5581_MOESM4_ESM.xlsx` | **6** | **Confirmed Priority (L1)**: defects `SZ-E1`, `SZ-E2`, `SZ-E3` |
| **Same-paper clean control** | `10.1038/s42003-023-05581-9` / `PMC10665342` | `42003_2023_5581_MOESM5_ESM.xlsx` | 0 | **Clean**: `lastModifiedBy='Sen Zhang'`; ascending 2-dec endings `74/1141` (6.49% vs. 8.00% null); no duplicate or ratio anomalies |
| **Clean OA control 1** | `10.1038/s41401-021-00752-y` / `PMC8724275` | `41401_2021_752_MOESM5_ESM.xlsx` | 0 | **Clean Excel**: 10×5 compound inhibition summary; separate Author Correction exists on this paper |
| **Clean OA control 2** | `10.1186/s12935-021-02068-7` / `PMC8276423` | `12935_2021_2068_MOESM4_ESM.xlsx` | 0 | **Clean Excel**: `lastModifiedBy='Zhang Sen'`; 3-sheet GO enrichment gene lists, no numeric replicates |
| **Blocked / unscored** | `10.3389/fphar.2023.1108518` / `PMC9914184` | `Table1.xlsx` | — | **Unverifiable**: PMC interstitial and EuropePMC timeout; not bypassed |
| **Blocked / unscored** | `10.3390/ijms24087150` / `PMC10138966` | `ijms-24-07150-s001.zip` | — | **Unverifiable**: MDPI HTML challenge page; not bypassed |

---

## 2B. Full-Career Primer BLAST and PMC JATS XML Audit

If auditing an Excel workbook is like inspecting a laboratory’s ledger, BLASTing published primers and scanning full-text XML is like checking whether the molecular tools actually measure what the paper claims. Across the strictly disambiguated IMM corpus queried from PubMed and EuropePMC (183 candidate PMIDs; 88 non-`Sen` names and 5 non-IMM homonyms removed; **90 strict IMM records**, comprising 85 primary/review articles and 5 published errata, **0 retractions**), **50 papers carried legal open-access PMCIDs**. Of those, **36 full-body JATS XML articles** underwent automated and manual forensic screening (14 PMCIDs were publisher or erratum stubs lacking a `<body>`; 40 IMM papers had no OA PMCID).

- **Primer / Oligo BLAST (against full NCBI `nt` and RefSeq)**: **8 XML papers** yielded **98 oligo occurrences (96 unique sequences)**. **5/8 papers are completely on-target**, **2 papers** contain confirmed wrong-gene amplicon-forming primer pairs, and **1 paper** shows a classic Table 1 copy-paste / row-shift defect.
- **ICLAC v14 Misidentified Cell Lines (36 full-body XMLs)**: **2/36 papers** flagged (3 unique cell lines, 0 disclosed); **34/36 clean**.
- **Closed-Form Table Math Checks (36 full-body XMLs)**: **0/36** strict discrepancies (>1% percentage mismatch or >1.5× log-CI asymmetry).

### Summary of Flagged XML Papers (5 papers; 0 retractions, 0 errata on flagged papers)

| PMCID / PMID | Year & Journal | Role | Domain | Classification | Key Finding |
|---|---|---|---|---|---|
| `PMC5735979` / `29311915` | 2017 *Front Pharmacol* | **First** | Primer BLAST | **Priority Verification** | Both `Caspase 9` forward and reverse primers form an exact amplicon matching **`Mus musculus Casp12` (100.0%, 0 mismatches)**, not `Casp9`. |
| `PMC11135856` / `38796830` | 2024 *Organogenesis* | Middle (5/6) | Primer BLAST | **Priority Verification** | Both `TGF-β` (printed `TGF-`) primers match **`Rattus norvegicus CYP3A1` (`Cyp3a23-3a1`, 100.0%, 0 mismatches)**; 5 other rat primers in the same table are 100% on-target. |
| `PMC9937007` / `36794657` | 2023 *Ren Fail* | Middle (7/8) | Primer BLAST | **Qualified (Row-Shift)** | Table 1 copy-paste / row shift: `DUSP6` R duplicates `COL4A2` R (100.0% human `COL4A2`); `β-actin` F is `DUSP6` R (100.0% human `DUSP6`). |
| `PMC10138966` / `37108312` | 2023 *Int J Mol Sci* | Middle (6/9) | ICLAC v14 | **Tier-2 Caveat** | Undisclosed wet-lab use of **`MGC-803`** (7 mentions) and **`SGC-7901`** (19 mentions) in Methods and Results. **All 9 `SHMT2`/`HIF1A`/`VEGFA` oligos verified 100% on-target.** |
| `PMC10478442` / `37667329` | 2023 *J Exp Clin Cancer Res* | Middle (5/11) | ICLAC v14 | **Tier-2 Caveat** | Undisclosed wet-lab inclusion of **`MDA-MB-435`** (`ICLAC-00235`, M14 melanoma origin), described in Methods (2 mentions) as a breast cancer cell line purchased from ATCC. |

### 1. Priority Primer Mismatch 1 (First Author): *Front Pharmacol* (2017, `PMC5735979`)

In *Total Coumarins from Hydrangea paniculata Show Renal Protective Effects in Lipopolysaccharide-Induced Acute Kidney Injury via Anti-inflammatory and Antioxidant Activities* (DOI `10.3389/fphar.2017.00872`, PMID `29311915`), where Sen Zhang is **first author**, neither primer listed in Table 1 for mouse `Caspase 9` hits `Casp9` among the top 50 RefSeq RNA alignments:

- **Forward primer** `AGGAGGGACGAACACGTCT` (19 nt) → **100.0% match to `Mus musculus Casp12`** (`NM_009808.5`, 19/19, 0 mismatches, plus strand);
- **Reverse primer** `CAAAGAAGGTTGCCCCAATCT` (21 nt) → **100.0% match to `Mus musculus Casp12`** (chr9 `Casp12` locus, 21/21, 0 mismatches, minus strand).

Because both primers independently align perfectly to **Caspase-12** rather than **Caspase-9** and form an amplicon-compatible pair, single-nucleotide typos and species confusion are ruled out. Two minor secondary notes in the same table are excluded from priority findings: `IL-1β` reverse (`GTCGTTGCTTGTCTCTCCTTGTA`, 23 nt) matches rat *Il1b* at 100.0% (and mouse *Il1b* at 91.3%, 2 mismatches, suggesting a cross-species primer choice), and `TNF-α` forward (`CCCAGACCCTCACACTCCAGAT`, 22 nt) matches mouse *Tnf* across its 17-nt core (0 mismatches).

### 2. Priority Primer Mismatch 2 (Middle Author 5/6): *Organogenesis* (2024, `PMC11135856`)

In *Human Adipose Tissue-Derived Stromal Cells Ameliorate Adriamycin-Induced Nephropathy by Promoting Angiogenesis* (DOI `10.1080/15476278.2024.2356339`, PMID `38796830`; Sen Zhang middle author 5/6), the Table 1 primer pair labeled `TGF-β` (printed `TGF-`) matches an unrelated metabolic enzyme in full NCBI `nt`:

- **Forward primer** `TCTAAGGATGAGGAGTGGAAGA` (22 nt) → **100.0% match to `Rattus norvegicus CYP3A1` (`Cyp3a23-3a1`, 22/22, 0 mismatches, plus strand)**;
- **Reverse primer** `CTCCATACTGTTCGATGACAGG` (22 nt) → **100.0% match to `Rattus norvegicus CYP3A1` (`Cyp3a23-3a1`, 22/22, 0 mismatches, minus strand)**.

This study explicitly uses Sprague-Dawley rats (32 mentions), and every other rat primer in Table 1 verified against full NCBI `nt`—`Vegfa` F/R, `Fn1` F, `Nphs1` R, and `Il12b` R—matches its labeled rat gene at **100.0% identity**, cleanly eliminating rat-versus-mouse species artifacts.

### 3. Qualified Clerical Row-Shift (Middle Author 7/8): *Ren Fail* (2023, `PMC9937007`)

In *LncTUG1 ameliorates renal tubular fibrosis in experimental diabetic nephropathy through the miR-145-5p/dual-specificity phosphatase 6 axis* (DOI `10.1080/0886022X.2023.2173950`, PMID `36794657`; Sen Zhang middle author 7/8), Table 1 displays a three-row copy-paste / shift pattern:

- **`DUSP6` (human) R** `CTTTGCCACCAGGCAGTCCAAT` (22 nt) **duplicates `COL4A2` R** immediately above it (100.0% human `COL4A2`, `NM_001846.4`, 0 mismatches);
- **`β-actin` F** `GTCACAGTGACTGAGCGGCTAA` (22 nt) is actually **`DUSP6` R** (100.0% human `DUSP6`, `NM_001946.4`, minus strand, 0 mismatches);
- **`β-actin` R** `CAACTAAGTCTAGTCCGCCTAGA` (23 nt) aligns to human `ACTB` (`NM_001101.5`, 95.8%, 1-nt gap).

Because this signature points naturally to a table-assembly row shift rather than necessarily to fabricated measurements, it is transparently classified as a **qualified clerical/shift error** rather than a standalone priority defect (`miR-145-5p` primers are excluded as benign mature miRNA primers).

### 4. Undisclosed Misidentified Cell Lines (ICLAC v14, Tier-2 Caveat, Middle Author)

Screening all **36 full-body XMLs** against ICLAC v14 Table 1 identified **two middle-author papers** with undisclosed wet-lab use of misidentified or cross-contaminated cell lines:

- **`PMC10138966`** (*Int J Mol Sci* 2023, DOI `10.3390/ijms24087150`, PMID `37108312`, middle author 6/9): uses **`MGC-803`** (`ICLAC-00588`, hybrid HeLa/unknown, 7 mentions) and **`SGC-7901`** (`ICLAC-00577`, HeLa contaminant, 19 mentions) in both Methods and Results with no authentication disclosure. Notably, **all 9 extracted `SHMT2`/`HIF1A`/`VEGFA` shRNA and qPCR oligos in the same paper verified 100.0% on-target**.
- **`PMC10478442`** (*J Exp Clin Cancer Res* 2023, DOI `10.1186/s13046-023-02806-x`, PMID `37667329`, middle author 5/11): lists **`MDA-MB-435`** (`ICLAC-00235`, M14 melanoma origin, 2 mentions) in Materials and Methods as a breast cancer cell line purchased from ATCC, with no disclosure.

### 5. Clean Denominator and Scope Boundaries

To keep findings proportionate and free of selection bias:

- **Clean Primer BLAST papers (5/8)**: `PMC10138966`, `PMC12171013`, `PMC12613079`, `PMC7732279`, and `PMC9528181` passed full oligo verification with all sequences on-target.
- **ICLAC-clean XMLs (34/36)** and **closed-form table math clean XMLs (36/36; 0 strict discrepancies)**.
- **Transparent scope limits**: 40 of the 90 strict IMM papers lack an OA PMCID; 14 of 50 PMCIDs are stub XMLs lacking `<body>`; and 17 XML papers link 79 supplementary files (52 tabular/document candidates) not parsed in this XML-first pass. Role attribution matters: **`PMC5735979` is a first-author paper**, whereas the other four flagged XML papers are **middle-author collaborations** (positions 5/6, 7/8, 6/9, and 5/11).

---

## 2C. Full-Career Open-Access Image Forensics (34 Papers / 246 Figures)

Where Excel and primer audits test ledgers and molecular tools, image forensics puts published photographs and histology side by side under a loupe. Relying strictly on legal open-access **PMC Open Data S3** archives and PubMed E-utilities metadata, strict author-level disambiguation (271 candidate records; 127 non-`Sen Zhang` and 57 non-IMM homonyms removed; **87** verified IMM records, comprising **82** clean research/review articles and 5 linked correction notices; 46 with PMCID) yielded **34 legal OA papers** (33 high-resolution S3 figure packages + 1 S3 PDF). A total of **246 original figures** (1 below size/variance threshold) underwent automated geometric screening (`RootSIFT + RANSAC + NCC`), producing 447 raw candidates, 40 rendered comparison plates, and **19 key plates visually inspected** at high resolution (17 pairwise diffmap plates + 2 dedicated three-way triad plates).

- **Clean Majority (91.2%)**: **31/34 OA papers—including all inspected Sen Zhang first- and corresponding-author OA papers—show 0 confirmed image duplications.** Every other top-scoring automated candidate was ruled benign on visual review: online-color (`_OC`) vs. print-grayscale (`_PB`) archive duplicates in `PMC11135856`, a legitimate graphical-abstract mirror of Fig. 7 in `PMC13464069`, shared BioRender icons, flowchart/Venn/UpSet/Kaplan-Meier plot templates, generic text labels, and distinct Western blot panels in `PMC10859026` (which separately carries published Correction `PMC11329994`).
- **Flagged Cluster (3-paper 2025 DFU/ADSCs collaboration)**: Two visually confirmed **undisclosed cross-paper reuse groups** link three 2025 papers studying adipose-derived stem cells (ADSCs) in diabetic foot ulcer (DFU) mouse models. Crucially, **Sen Zhang is a middle co-author on all three papers (`pos 4/11`, `8/10`, and `4/9`)**—neither first nor corresponding author—and all three share the same lead/corresponding team at PUMCH. Because unannotated reuse of a shared experimental cohort is plausible, both findings are conservatively classified as **Qualified / Needs Primary-Record Verification** rather than ironclad fabrication.

### Summary of Visually Confirmed Cross-Paper Image Reuse

| Finding ID | Linked Papers (PMCID / Journal / Date) | Sen Zhang Role | Figures & Panels | Classification | Disclosure / Notice Status |
|---|---|---|---|---|---|
| `SZ-IMG-001` | `PMC12171013` (*J Inflamm Res*, Jun 2025) ↔ `PMC12635780` (*World J Diabetes*, Nov 2025) | Middle (**4/11**, **4/9**) | Fig. 8B (6/6 wound photos) ↔ Fig. 2B (Control/Model/Low, Day 0 & Day 7) | Qualified / Needs Primary-Record Verification | Zero cross-citation or disclosure; no retraction/erratum |
| `SZ-IMG-002` | `PMC12171013` (*J Inflamm Res*, Jun 2025) ↔ `PMC12613079` (*J Cell Mol Med*, Nov 2025) ↔ `PMC12635780` (*World J Diabetes*, Nov 2025) | Middle (**4/11**, **8/10**, **4/9**) | Fig. 8D (Masson) ↔ Fig. 8E (Masson) ↔ Fig. 6A (Masson) | Qualified / Needs Primary-Record Verification | Zero cross-citation or disclosure; no retraction/erratum |

### 1. `SZ-IMG-001`: 6/6 Mouse Wound Photographs Reused Across Two 2025 Papers

Automated matching (`inliers=71/146`, `NCC=0.783`, rotation `89.5°`, scale `0.596`) and high-resolution visual inspection confirm that six mouse wound photographs are identical across two independently published papers containing zero cross-citations or reuse disclosures:

- **`PMC12171013`** (PMID `40529896`, DOI `10.2147/JIR.S519713`, *J Inflamm Res*, 2025-06-12) **Fig. 8B**: **Control (Day 0 & Day 7)**, **Model (Day 0 & Day 7)**, **ADSCs (Day 0 & Day 7)**;
- **`PMC12635780`** (PMID `41278441`, DOI `10.4239/wjd.v16.i11.109859`, *World J Diabetes*, 2025-11-15) **Fig. 2B (Subcutaneous injection)**: **Control (Day 0 & Day 7)**, **Model (Day 0 & Day 7)**, **Low (Day 0 & Day 7)**.

*Control check*: Wound photographs in the third 2025 paper, `PMC12613079` (*J Cell Mol Med*, 2025-11-13) **Fig. 8C**, are **distinct** and not reused.

![Three-way comparison plate of mouse wound photographs across PMC12171013, PMC12613079, and PMC12635780](../../具体案例/张森_中国医学科学院药物研究所/figures/fig2_wound_photo_reuse_triad.jpg)

### 2. `SZ-IMG-002`: Three-Way Masson Trichrome Histology Reuse

Pairwise geometric matching, Inferno `|A-B|` difference maps, and side-by-side triad inspection confirm undisclosed three-way reuse of Masson trichrome skin histology micrographs across all three 2025 papers:

- **`PMC12171013` Fig. 8D (Control)** ↔ **`PMC12613079` Fig. 8E (Control)** (`inliers=48/274`, `NCC=0.570`; identical follicles and dermis with different green thickness arrows);
- **`PMC12171013` Fig. 8D (Model)** ↔ **`PMC12613079` Fig. 8E (Model)** (near-pitch-black aligned diffmap—near-pixel-identical);
- **`PMC12613079` Fig. 8E (ADSCs)** ↔ **`PMC12635780` Fig. 6A (Low)** (`inliers=24/53`, `NCC=0.546`; identical tissue section and identical green thickness measurement arrow).

*Control check*: The **ADSCs** Masson panel in `PMC12171013` Fig. 8D is **distinct** from `PMC12613079` Fig. 8E **ADSCs**.

![Three-way comparison plate of Masson trichrome histology across PMC12171013, PMC12613079, and PMC12635780](../../具体案例/张森_中国医学科学院药物研究所/figures/fig3_masson_histology_reuse_triad.jpg)

*Fair attribution note*: Live PubMed XML checks confirm **no retraction or correction notices** on any of the three 2025 papers. Because both `SZ-IMG-001` and `SZ-IMG-002` occur on middle-author collaborations (positions 4/11, 8/10, and 4/9) led by the same PUMCH team, the appropriate next step is for the corresponding authors and journals to verify original laboratory records and, if a shared cohort was reused, issue transparent cross-citation and disclosure notices.

---

## 3. Fair Attribution and Verification Recommendations

Credible investigative reporting separates what a file proves from what only an institutional inquiry can establish:

1. **What the public record proves**: In `42003_2023_5581_MOESM4_ESM.xlsx`, publicly deposited with *Communications Biology* (2023, `10.1038/s42003-023-05581-9`), three separate experimental comparisons display exact arithmetic or duplication signatures inconsistent with independent biological measurement (`6/6` live shared formulas `=AA*0.571617`, `10/10` exact `×1.250000` pasted values, and `6/6` bit-identical cross-group replicates). The file’s OOXML metadata lists `creator='治玲 小'` and `lastModifiedBy='Sen Zhang'`.
2. **Limits of attribution**: The `lastModifiedBy` tag indicates only which account last saved the spreadsheet before submission; it **does not by itself prove who originally entered the formulas or copied the values**. No inference is drawn regarding Sen Zhang’s other 90 publications lacking accessible numeric Source Data, and clean controls (`MOESM5_ESM.xlsx` and two additional OA workbooks) are reported transparently alongside the positive findings.
3. **Recommended next steps**:
   - **Journal action**: The editors of *Communications Biology* should request unaltered, instrument-native raw exports and timestamped laboratory notebooks covering `figure1!AB15:AB20` (Fig. 1b IL-18), `figure2!FE3:FE12` (Fig. 2h acetic acid), and `Supplementary figureS10!AO3:AO8` (5-hydroxyindoleacetaldehyde).
   - **Institutional action**: Because `10.1038/s42003-023-05581-9` carries Sen Zhang as last and corresponding author and remains unaddressed by any correction or retraction, IMM/CAMS research-integrity officers should evaluate the raw data under due process and consider auditing other corresponding-author studies from the same group that report quantitative raw spreadsheets.

---

*Compiled solely from legal open-access bibliographic databases, publisher-hosted supplementary files, and public XML metadata. Zero personal contact details, private addresses, internal hostnames, or copyrighted PDFs are included.*
