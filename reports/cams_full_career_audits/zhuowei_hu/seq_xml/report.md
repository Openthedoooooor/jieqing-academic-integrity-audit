# CAMS-HU-2 Audit Report: Zhuo-Wei Hu (CAMS Institute of Materia Medica)

**Scope:** Full-career (2000–2026 EuropePMC check; disambiguated CAMS IMM hits span 2008–2025) Primer/siRNA/shRNA/sgRNA BLAST (`human_transcripts` + `mouse_transcripts` + `hg38` gDNA/`chrM`), ICLAC v14 Table-1/2 cell-line scan, and Closed-Form XML Table Math audit executed on remote compute node R1 (4 threads). Legal OA sources only; independent re-BLAST of previously extracted `10.1016/j.immuni.2019.06.014` (`TGFB1`) primers included.

## 1. Clean Denominators & Author Roles

| Metric | Count | Breakdown |
|---|---|---|
| Disambiguated CAMS IMM career papers | **113** | 78 last, 10 second-last, 5 first, 20 middle |
| Legal OA PMC records (`extra_oa_found = 0`) | **49** | 48 non-notice + 1 retraction notice (`PMC12504444`) |
| Full-text OA scanned | **36** | 29 JATS XMLs + 7 extra full-text OA PDFs (`hu_img/pdfs`) |
| Publisher-restricted PMC stubs (no `<body>`, no PDF) | **12** | Excluded from full-text denominator |
| Role breakdown (36 full-text OA scanned) | **36** | **27 last**, **5 second-last**, **4 middle** |
| OA supplementary files scanned | **18** | `.xlsx`/`.docx`/`.pdf` (18/28 XML links directly accessible) |
| Sequence-bearing OA papers scanned | **10** | 8 XML/supp + 2 extra PDFs |
| Oligos extracted / unique BLASTed | **180 / 169** | 169 XML+supp + 11 reconstructed PDF oligos |
| XML `<table-wrap>` tables math-checked | **6** | 0 anomalies |
| **Clean full-text OA papers** | **34 / 36** | 0 new OA gene swaps, 0 `F==R`, 0 `chrM`, 0 table-math errors |

## 2. Verified Findings

### A. `CONFIRMED_PRIORITY_L1` — `10.1016/j.immuni.2019.06.014` (`PMID 31471107`, *Immunity* 2019, **Last Author**)
- **Source:** Non-OA Key Resources Table / Table S2 (`mmc1_2.pdf`, p.17; independently re-BLASTed exact reported primer sequences on R1).
- **Claimed:** `Human TGFB1`
  - F: `ACGCCGCCTACTACTGTGAGGG` (22 nt)
  - R: `AGGACGGAGATGGCATTGAGCTGCG` (25 nt)
- **Independent R1 BLAST Result:**
  - **F** → **`Homo sapiens BMP7`** (`ENST00000395863.8` / `BMP7-201`, nt `1580..1601`, **22/22 = 100.000%, 0 mm, `e=1.39e-04`, plus strand**; `chr20:57173285-57173264`, minus strand).
  - **R** → **`Homo sapiens BMP7`** (`ENST00000395863.8` / `BMP7-201`, nt `1739..1715`, **25/25 = 100.000%, 0 mm, `e=3.39e-06`, minus strand**; `chr20:57171035-57171059`, plus strand).
  - **Amplicon:** **160 bp** exon-spanning mature mRNA amplicon (`2,251 bp` in hg38 gDNA). **0 hits on `TGFB1`**.
  - **FP-7 ruled out:** Distinct chromosome (`BMP7` chr20q13.31 vs `TGFB1` chr19q13.2), antagonistic biology in fibrosis, full-length 0-mm exact match, exon-spanning mRNA target.
- **Ledger Corrections Identified:**
  1. Prior `adv5_verdicts.csv` listed a wrong DOI (`10.1016/j.immuni.2019.09.006`); the verified DOI is **`10.1016/j.immuni.2019.06.014` (`PMID 31471107`)**.
  2. Prior dossier text listed wrong PMID `31315035`; verified PMID is **`31471107`**.
  3. Prior BH9 summary listed partial lengths (`19/19 of 22 + 20/20 of 25`); fresh R1 BLAST confirms **full-length `22/22 + 25/25` (0 mm)**.

### B. `DEMOTE_TO_L2` — ICLAC v14 Table-1 Cell Lines (Methods/Results Wet-Lab Use)
- **`PMC7374170`** (`10.1038/s41467-020-17385-0`, *Nature Communications* 2020, **Last Author**) — **`NCI-H157`** (`ICLAC-00412`, Table 1 `no_authentic_stock`, synonymous with `NCI-H1264`, donor origin unknown; same-tissue NSCLC). **Undisclosed**; used in Fig. 1a EGFR stability comparison, half-life (3.7 h), CCK-8 proliferation, and invasion assays.
- **`PMC6915745`** (`10.1038/s41467-019-13700-6`, *Nature Communications* 2019, **Last Author**) — **`MDA-MB-435S`** (`ICLAC-00565`, Table 1 `no_authentic_stock`; claimed breast carcinoma, actually M14 melanoma). **Explicitly disclosed in Methods** as the sole ICLAC line, used only for TRIB3 expression detection in Fig. 1c.

### C. False-Positive Controls Acquitted (`0.0% FP`)
- **3 `HEK` vs `HEK 293T` regex hits acquitted (`RETRACT_CLAIM_FP`):** `PMC7725785`, `PMC7374170`, `PMC5436221` (authentic `HEK 293T`/`HEK-293T`, not historical HeLa-contaminated `HEK` `CVCL_M624`).
- **0** ICLAC Table-2 hits.
- **Extra OA PDFs verified `CLEAN`:** `PMC4897183` (*Cell Research* 2016, 3/3 human dynein siRNAs match `DYNC1H1` at `19/19 0-mm`) and `PMC4011158` (*Acta Pharmacol Sin* 2012, 4 reconstructed rat primer pairs).
