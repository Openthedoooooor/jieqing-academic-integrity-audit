# Modality 2 Audit Report — Rank 130: Weidong Han (PLA 301 Hospital / Nankai University)

- **ORCID**: `0000-0003-3207-3899`
- **OpenAlex**: `A5067287490` (HTTP 429 shared IP quota note; anchored strictly on EuropePMC ORCID + PubMed EFetch XML)
- **Seed DOIs**: `10.1038/s41467-020-20696-x` (`PMC7814040`) — **CLEAN**; `10.1038/s41467-024-51495-3` (`PMC11322526`) — **CLEAN**
- **Notices**: `0` retractions; `7` published errata/corrections in the clean PLA 301 corpus.

## 1. Homonym Firewall & Clean Denominators

| Metric | Count |
|---|---:|
| Merged candidate records (EuropePMC ORCID + PLA 301 affiliation) | 416 |
| Rejected Zhejiang Univ / SRRSH homonyms | 5 |
| Rejected other non-PLA institutions | 90 |
| Rejected non-oncology PLA 301 dept homonyms (Orthopedics/Radiology) | 3 |
| **Clean accepted PLA 301 papers** | **318** |
| Clean papers with PMCID | 184 |
| **OA JATS XMLs scanned (EuropePMC + AWS S3)** | **159** |
| **ESM `.docx/.xlsx/.csv/.tsv` files scanned (AWS S3)** | **91** |
| Springer CDN fallback skips (HTTP 503) | 1 |

## 2. Modality 2 Summary (0% FP)

| Check | Raw Alerts | Confirmed L1 | Confirmed L2 | Notes |
|---|---:|---:|---:|---|
| Primer / siRNA / shRNA / sgRNA BLAST (`535` unique oligos) | 265 | 0 | **2** | Exact RefSeq mismatches confirmed |
| ICLAC v14 (`608` register entries, `696` normalized names) | 15 | 0 | **3 papers** | 7 regex FPs excluded |
| `statcheck` (t / F / r / chi2) | 0 | 0 | 0 | Clean |
| OR / HR / RR 95% CI consistency | 0 | 0 | 0 | Clean |
| Table `n (%)` arithmetic | 79 | 0 | 0 | Column-header/evaluable-subset shifts only |

## 3. Confirmed L2 Primer Mismatches (NCBI RefSeq Verified)

1. **`PMC4440823` (`10.1371/journal.pone.0126715`, 2015)** — Claimed **rat `Mmp-9`**:
   - Forward primer `TGACATCTATGCAATGGGCTTAGTAT` (26 nt): **NO match** to rat `Mmp9` (`NM_031055.2`); **26/26 (100%) exact match** to **rat `Tgfbr1` (`NM_012775.3`, pos 1232)** (also human `TGFBR1` 26/26, mouse `Tgfbr1` 24/24).
   - Reverse primer `CTTGGTGGATTVVGCCAAT`: contains invalid/degenerate **`VV`** typo.
   - *Context*: Co-authored diabetic rat angiogenesis paper; primary table entry error.

2. **`PMC5350397` (`10.1155/2017/3738071`, 2017)** — Claimed **human `K6` (`KRT6A/B/C`)**:
   - Forward `ACGGAAACTACTACGGCGAC` (20 nt) & Reverse `GGCCTTCGTATCCACAGCAC` (20 nt): **NO match** to `KRT6A` (`NM_005554.4`), `KRT6B` (`NM_005555.4`), or `KRT6C` (`NM_173086.5`).
   - Both match **`KRTAP6-2`** (keratin-associated protein 6-2, chr21q22.11) at **20/20 (100%, 0 mm)** (`51 bp` amplicon).
   - *Context*: Classic gene-name conflation (`K6` keratin vs `KRTAP6-2`).

## 4. Confirmed L2 ICLAC v14 Table-1 Primary Lab Use (3 Papers)

1. **`PMC6160382` (`10.1007/s13238-017-0384-8`, 2018)** — HER2-directed CAR-T gastric cancer study (Bio-therapeutic Dept, PLA 301): uses **`MGC-803`** (`MGC803`), **`BGC-823`** (`BGC823`), and mentions `7901` (`SGC-7901`) — all ICLAC Table 1 (`no_authentic_stock`, HeLa-contaminated / hybrid).
2. **`PMC5788625` (`10.18632/oncotarget.23249`, 2018)** — Gastric cancer miR-125b study (has 2020 Published Erratum `10.18632/oncotarget.27405`): uses **`MGC-803`**, **`SGC-7901`**, and **`BGC-823`** (all ICLAC Table 1).
3. **`PMC3798955` (`10.1038/bjc.2013.548`, 2013)** — Esophageal cancer HOTAIR study: uses **`BIC-1`** (`BIC1`, SW-480/SW-620), **`TE-3`** (`TE3`), and **`TE-7`** (`TE7`) — all ICLAC Table 1.

## 5. Key Zero-FP Controls Verified

- **`PMC8977349` (`10.1038/s41392-022-00915-1`)**: `sgNOXA-1` matches `PMAIP1` (`NM_021127.3`, pos 188 rc). `sgNOXA-2` is from the CRISPR Brunello library targeting `NOXA` (not called an error).
- **`PMC2654660` (`10.1186/1471-2407-9-75`)**: `NM_002166` confirmed as `ID2` via NCBI; `SLK` partial hit was on the universal negative control siRNA.
- **`PMC11322526` (`10.1038/s41467-024-51495-3`, Seed 2)**: Table 2 AE percentages `3(16.67%)` and `1(5.56%)` are exact for the `n=18` cohort.
