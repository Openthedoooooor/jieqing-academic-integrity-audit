# Huafeng Zhang (张华凤) — Full-Career Legal OA Primer/siRNA/shRNA/sgRNA BLAST & PMC JATS XML Forensics Audit

- **Target Author**: Huafeng Zhang (张华凤), University of Science and Technology of China (USTC; earlier Johns Hopkins postdoc)
- **ORCID**: `0000-0001-9923-7531` | **OpenAlex**: `A5100603592`
- **Access Hygiene**: 100% legal Open Access (PMC JATS XML + EuropePMC + Springer Nature ESM CDN); **0 PDFs stored**; **0 PII / infrastructure details**.

---

## 1. Executive Summary

| Modality | Denominator | Verified Findings | Ping Gao Overlap |
|---|---|---|---:|
| **Disambiguated Corpus** | `226` merged unique (`123` homonyms purged) | **`103`** verified primary papers (2007-2025) | `45` shared / `58` independent |
| **PMC JATS XML + ESM Harvest** | `31 / 51` legal OA XMLs (`20` non-OA skipped) + `41` ESM tables (`10` papers) | **`14`** oligo-bearing papers, **`554`** rows, **`398`** unique seqs | — |
| **Primer/siRNA/shRNA/sgRNA BLAST** | Fresh `blastn-short` vs `hg38`/`mm39`/`rat` RefSeq RNA+`chrM` & `hg38`/`mm39` genomic DBs | **`2 L1` papers** (`10` broken pairs / `20` oligos): **1 seed re-verified + 1 NEW** | `1` shared / **`1` independent** |
| **ICLAC v14 Table-1 Body Scan** | `560` Table-1 entries (`659` patterns) over `31` XML bodies | **`2 L2` papers** (`5` misidentified cell-line instances; no STR auth) | `0` shared / **`2` independent** |
| **Closed-Form Math / Statcheck** | `31` XML bodies (`OR/HR/RR` + `t(df),p`) | **`0` alerts** (`0` clinical regression OR/HR/RR or t-test entries in body) | `31/31 (100.0% CLEAN)` |

---

## 2. Homonym Disambiguation (0% FP Guardrail)

- Raw harvest yielded `151` OpenAlex (`A5100603592` / ORCID) + `163` EuropePMC records = **`226`** merged unique works.
- **`123`** homonyms/unverified works were purged (`36` wrong topic, `12` wrong affiliation, `50` unverified missing affil, `25` ORCID-only homonyms manually confirmed from Zhengzhou Univ First Affiliated Hospital, Tianjin Medical Univ, Shaanxi Normal Univ, Qingzhou City People's Hospital, Ningbo No. 2 Hospital, Wuhan Union Hospital, etc.).
- **Clean verified corpus**: **`103`** papers (`45` `shared_with_Ping_Gao`, `58` `independent_of_Ping_Gao`).

---

## 3. Confirmed BLAST `L1` Findings (`2` Papers — `10` Broken Pairs / `20` Oligos)

### 3.1 Seed Re-Verified — `PMC10864387` (`10.1038/s41467-024-45712-2`, *Nature Communications*, 2024)
- **Overlap**: `shared_with_Ping_Gao = True` | **Role**: `co_corresponding` | **Notice**: CLEAN
- **All `8/8` broken primer pairs (`16` oligos)** independently re-verified via `blastn-short` (`0/0 mm` exact wrong-gene hits):
  - Human `CD40` → `CD40LG` (`NM_000074.3`, 119 bp)
  - Human `MUC1` → `MUC12` (`NM_001164462.2`, 141 bp)
  - Mouse `Pdcd1lg2` → `Cd274` (`XM_030251021.2`, 238 bp)
  - Mouse `Cd276` → `Lgals9` (`NM_010708.2`, 105 bp) [row-shift #1/4]
  - Mouse `Vtcn1` → `Cd276` (`NM_133983.5`, 216 bp) [row-shift #2/4]
  - Mouse `Cd133`/`Prom1` → `Vtcn1` (`NM_178594.4`, 186 bp) [row-shift #3/4]
  - Mouse `Gpc3` → `Prom1` (`XR_004942456.1`, 117 bp) [row-shift #4/4]
  - Mouse `Muc1` → `Muc15` (`NM_172979.3`, 133 bp)

### 3.2 **NEW `L1` Discovery** — `PMC10681900` (`10.1038/s41590-023-01662-3`, *Nature Immunology*, 2023)
- **Overlap**: **`independent_of_Ping_Gao`** (Bo Huang lab, CAMS IBMS / PUMC) | **Role**: `middle` | **Source**: `esm_xlsx:41590_2023_1662_MOESM2_ESM.xlsx::supp table9`
- **Live Notice**: `Erratum in: Nat Immunol. 2023 Dec;24(12):2165` (`10.1038/s41590-023-01699-4`, PMID `37935894`)
- **`2` trans-chromosomal chimeric F/R primer pairs (`4` oligos)**:
  1. **Mouse `Fli1` (RT-qPCR)**: Forward `ATGGACGGGACTATTAAGGAGG` matches Mouse `Fli1` (`NM_008026.6`, `190–211 (+)`, `0 mm`, chr9), **but Reverse `GCAACTTGTGGCGGATTTGTA` matches Mouse `Runx1` (`NM_009821.3`, `2055–2035 (−)`, `0 mm`, `chr16:92,465,649–92,465,669`)** — physically incapable of amplifying `Fli1`.
  2. **Mouse `Itgb2b` (ChIP-qPCR; likely typo for `Itga2b`/CD41)**: Forward `CATGGCTTCATGGTAGAGCA` matches `mm39 chr11:102,362,050–102,362,031 (−)` (`0 mm`, `Itga2b` locus), **but Reverse `GTGTGTATGAAGACAGCTACAG` has NO `chr11` hit** — exact `0 mm` hits only on **`chrX`** (`chrX:8,699,929`, `74,828,226`, `138,377,057`) and `Gm14502` (`XR_003953038.2`) — physically incapable of amplifying `Itga2b`/`Itgb2b`.

### 3.3 Notable FP Acquittals (0% FP Discipline)
- `PMC10681900`: `Pat4-siRNA1/2` (`SLC36A4` official alias); `Klf1` ChIP F/R (`mm39 chr8:85,628,107–85,628,371`, 265 bp exact genomic amplicon); human `SLC7A8` ChIP F/R (`hg38 chr14:23,184,306–23,184,577`, 272 bp exact genomic amplicon).
- `PMC8422755`: `HIF2α→EPAS1`, `MFSD4A-AS1→SLC60A1-AS1`, `LINC00634→SMIM45`, `LINC00461→MIR9-2HG` (HGNC aliases/renames); `Primer1/3`, `ChIRP-Probe-*`, `FISH-probe-*` (on-target `LINC00887`).
- `PMC6901483`: `PINK1-1738-Forward (ChIP)` (repetitive promoter ChIP locus).

---

## 4. Confirmed ICLAC v14 Table-1 `L2` Cell-Line Hits (`2` Papers — Both `independent_of_Ping_Gao`)

Out of `66` raw hits across `31` XML bodies (`659` non-numeric alias patterns from `560` Table-1 entries), **`61` short-acronym noise hits** (`MS`, `FL`, `CO`, `SC`, `OE`, `ACN`, `CMP`, `HEK`, `DAPT`, `HES`, `KAT5`, `MDS`, `R1`, `T1`, author initials, etc.) were FP-acquitted. **`2` papers (`5` cell-line instances)** used unauthenticated misidentified lines (no STR authentication mentioned, no notices):

| PMCID / DOI | Year | Journal | Role | Ping Gao | Misidentified Line(s) → Actual |
|---|---:|---|---|---|---|
| `PMC3437551` (`10.1007/s00109-011-0855-y`) | 2012 | *J Mol Med* | `middle` | `independent` | **`MDA-MB-435`** → `M14` melanoma |
| `PMC4823105` (`10.18632/oncotarget.6572`) | 2015 | *Oncotarget* | `middle` | `independent` | **`BEL-7404`**, **`QGY-7701`**, **`QGY-7703`**, **`SMMC-7721`** → `HeLa` |

---

## 5. Closed-Form Math / Statcheck Audit

- Scanned all `31` JATS XML bodies (`abstract` + `body`) for `OR/HR/RR` (strict & broad regex) + 95% CI bounds/log-symmetry + `t(df)=..., p=...`.
- Result: **`0` alerts** (`31/31 CLEAN`; none of the 31 basic-science papers reported clinical regression `OR/HR/RR` + 95% CI pairs in body text).

---

## 6. Seed Corpus Cross-Check

- `10.1038/s41467-024-45712-2` (`PMC10864387`): BLAST seed **re-verified** (`shared_with_Ping_Gao=True`, `co_corresponding`).
- `10.1038/s41589-024-01776-1`: `no_pmcid` (paywalled/non-OA XML; `shared_with_Ping_Gao=True`, `last_corresponding`) — covered by Excel audit stream.
- `10.1038/s43018-021-00299-1`: `no_pmcid` (paywalled/non-OA XML; `shared_with_Ping_Gao=True`, `last_corresponding`) — covered by Excel audit stream.
- `10.1038/s41556-024-01503-x`: `no_pmcid` (`independent_of_Ping_Gao`, `first`) — covered by Excel audit stream.
- `10.1038/s41590-023-01662-3` (`PMC10681900`): **NEW BLAST `L1`** (`independent_of_Ping_Gao`, `middle`; also Excel API seed).
