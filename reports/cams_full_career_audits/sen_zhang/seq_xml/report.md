# CAMS-SZ-2: Full-Career Sequence BLAST & PMC JATS XML Audit — Sen Zhang (CAMS Institute of Materia Medica)

**Audit Date:** 2026-12-23 | **Protocol:** 0% False Positive, Legal OA Only, No Personal Contact Info / SSH Hostnames

## 1. Strict Disambiguation & Clean Denominators
- **Candidate union queried (PubMed + EuropePMC):** 183 PMIDs
- **Excluded non-exact author names (`ForeName != "Sen"`):** 88 PMIDs
- **Excluded non-IMM homonyms:** 5 PMIDs (`22572936`, `37311353` UIC, `39483465`/`PMC11524850` Hematology Lab, `41837153`/`PMC12983367` Fuzhou 2nd Hosp, `42101162` Ruijin/SJTU)
- **Strictly disambiguated CAMS IMM corpus:** **90 PMIDs** (**85 primary/review articles** + **5 Published Errata**; **0 retractions**)
  - Author positions (all 90): **First = 11**, **Middle = 64**, **Last = 15**
  - Legally OA PMCIDs: **50** (First = 8, Middle = 36, Last = 6)
  - Full-text `<body>` JATS XML audited: **36 / 50** (14 are publisher/erratum stubs without `<body>`)

## 2. Verdict Summary (5 Flagged Papers, 0 Retractions, 0 Errata on Flagged Papers)
| PMCID | PMID | Year | Journal | Role | Domain | Verdict | Key Finding |
|---|---|---|---|---|---|---|---|
| `PMC5735979` | 29311915 | 2017 | *Front Pharmacol* | **First** | Primer BLAST | `CONFIRMED_PRIORITY_L1` | **Caspase 9 F & R** both match **`Mus musculus Casp12` (100.0%, 0 mm)** in full NCBI `nt` (exact amplicon-forming pair). |
| `PMC11135856` | 38796830 | 2024 | *Organogenesis* | Middle (5/6) | Primer BLAST | `CONFIRMED_PRIORITY_L1` | **TGF-β (`TGF-`) F & R** both match **`Rattus norvegicus CYP3A1` (`Cyp3a23-3a1`, 100.0%, 0 mm)** in full NCBI `nt` (all other rat primers clean). |
| `PMC9937007` | 36794657 | 2023 | *Ren Fail* | Middle (7/8) | Primer BLAST | `QUALIFIED_L1_ALT_POSSIBLE` | Table 1 copy-paste / row shift: **`DUSP6` R** duplicates **`COL4A2` R** (100.0% `human:COL4A2`); **`β-actin` F** is actually **`human:DUSP6` R** (100.0% `human:DUSP6`). |
| `PMC10138966` | 37108312 | 2023 | *Int J Mol Sci* | Middle (6/9) | ICLAC v14 | `DEMOTE_TO_L2` | Undisclosed wet-lab use of **`MGC-803`** (`ICLAC-00588`, 7 mentions, Methods+Results) & **`SGC-7901`** (`ICLAC-00577`, 19 mentions, Methods+Results). All 9 `SHMT2`/`HIF1A`/`VEGFA` oligos verified **100% on-target**. |
| `PMC10478442` | 37667329 | 2023 | *J Exp Clin Cancer Res* | Middle (5/11) | ICLAC v14 | `DEMOTE_TO_L2` | Undisclosed wet-lab use of **`MDA-MB-435`** (`ICLAC-00235`, M14 melanoma origin, 2 mentions in Methods as a "BC cell line" purchased from ATCC). |

## 3. Clean Arms & FP Trap Controls
- **Primer/shRNA BLAST (`8` XML papers, `98` occurrences / `96` unique oligos):** `5 / 8` clean (`PMC10138966`, `PMC12171013`, `PMC12613079`, `PMC7732279`, `PMC9528181`); `3 / 8` verified wrong-gene / shifted primers.
  - Full NCBI `nt` verification ruled out **5 rat-vs-mouse species FPs** in `PMC11135856` (`Vegfa`, `Fn1`, `Nphs1`, `Il12b` all 100% *Rattus norvegicus*).
  - Minor benign notes excluded from L1: `PMC5735979` `IL-1β R` matches rat *Il1b* 100% (cross-species primer) and `TNF-α F` matches mouse *Tnf* 17/22 (minor mismatch); `PMC9937007` `miR-145-5p` is a mature miRNA primer (FP-7).
- **ICLAC v14 Table-1 (`36` full-body XMLs):** **2 / 36** flagged (**3** unique cell lines, **0** disclosed).
- **Closed-Form Clinical/ML Table Math (`36` full-body XMLs):** **0** strict discrepancies (>1% percentage mismatch or log-CI asymmetry >1.5×).

## 4. Scope & Limitations
- 40 / 90 strict CAMS IMM papers lack an OA PMCID (paywalled or non-PMC); 14 / 50 PMCIDs are stub XMLs without `<body>`.
- 17 XML papers link **79** supplementary files (52 tabular/document/PDF candidates), which were inventoried but not parsed in this XML-first pass.
- Notice attribution: **`PMC5735979` is a First-Author paper**; the other 4 flagged papers are **Middle-Author** collaborations (`Middle 5/6`, `7/8`, `6/9`, `5/11`).
