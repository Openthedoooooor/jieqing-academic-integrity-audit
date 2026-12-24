# Xiaoping Miao (缪小平) — Full-Career Legal OA Primer/siRNA/sgRNA, ICLAC v14 & EpiMath XML Forensics Report

- **Target Investigator**: Xiaoping Miao (缪小平), Wuhan University School of Public Health / Taikang Center for Life and Medical Sciences; formerly Huazhong University of Science and Technology (HUST) Tongji School of Public Health; formerly Chinese Academy of Medical Sciences (CAMS) Cancer Institute & Hospital.
- **Audit Date**: 2026-12-24
- **Lane**: Legal OA Primer/siRNA/shRNA/sgRNA Alignment + 560-entry ICLAC v14 Table-1 Scan + Closed-Form `OR/HR/RR` vs 95% CI Table Math Audit + Live FP-9 Notice Check.
- **Compute Hygiene**: All harvesting, reference alignment, and live API checks executed remotely; zero PDFs downloaded or saved; zero owner PII or server credentials included.

---

## 1. Executive Summary

| Modality | Denominator Scanned | Raw Alerts | Acquitted (FP-7 / Context) | Unretracted Findings | Verdict |
|---|---:|---:|---:|---:|---|
| **Career Disambiguation** | 627 candidate PMIDs | — | 326 purged (homonyms/non-target) | — | **301 kept (2002–2026)**; **118 legal OA PMC JATS XMLs** |
| **ESM Oligo Tables** | 50 XMLs declaring ESM | — | — | — | **112 legal OA `.docx`/`.xlsx` files** fetched across 12 papers |
| **Primer / siRNA / shRNA / sgRNA** | **144 unique oligos** (154 rows, **13 papers**) | 21 non-0mm RefSeq | **21 / 21 acquitted** | **0 `L1`** | **13/13 seq-papers CLEAN (0% faulty oligos)** |
| **ICLAC v14 Table-1 Body Scan** | **560 entries × 118 XMLs** | 1 (`ECC-1`) | **1 / 1 acquitted** (secondary ChIP-seq data reuse) | **0 `L2`** | **118/118 OA papers CLEAN** (wet-lab use) |
| **EpiMath `OR/HR/RR` vs 95% CI** | **742 CI pairs** + 67 frac-% (65 tabled XMLs) | 4 | **1 / 4 acquitted** (linear-scale `SI` CI) | **3 `L2`** | **3 unretracted table reporting errors** (typographic scale) |
| **Live FP-9 Notice Check** | **118/118 OA papers** (PubMed + Crossref) | 5 OA / 12 career | Segregated as existing notices | — | **1 non-OA retraction** (`Nat Cancer` 2025, `PMID 40854986`) + **4 OA/career corrections** |

---

## 2. Oligonucleotide Verification (144 Unique Oligos, 0 `L1` Violations)

Local reference alignment across human RefSeq RNA (`hg38_refGeneWithVerMrna.fa`, 86,394 transcripts), `GRCh38` primary assembly (including `chrM`), and `GRCm39` (`mm39`), plus **live NCBI `nt` `blastn-short` QBLAST** for remaining unmatched non-control/non-genomic sequences:

- `refseq_exact` (0 mm): **62** unique oligos (**0** declared-vs-matched gene mismatches).
- `hg38_genomic_exact` (0 mm, promoters/enhancers/introns/GWAS loci): **61** unique oligos.
- `refseq_1mm` / `refseq_2mm`: **8** unique oligos — **all FP-7 acquitted**:
  - **6** are GWAS indel allele strings in `PMC11470718` Table S7 (not primers/siRNAs).
  - **1** is an allele-specific genotyping primer (`rs12794623-A`, `PMC9983269`).
  - **2** are transgenic mouse genotyping primers (`PMC11424096`).
- `unmatched_needs_ncbi_nt`: **13** unique oligos — **all FP-7 acquitted**:
  - `TTCTCCGAACGTGTCACGTTT` (`PMC13087138`, Table S8 `siControl`): live NCBI `nt` QBLAST **RID `JSVWUXXJ016`** → **21/21 exact match** to **`PX023795`** (*Synthetic construct short hairpin RNA RBX1-NC siRNA*), plus its reverse-complement duplex partner `ACGTGACACGTTCGGAGAATT`.
  - `shPRC1` hairpin (`PMC5945625`, `GCATATCCGTCTGTCAGAAGAAGACTTCTGACAGACGGATATGCCTTTTTG`): live NCBI `nt` QBLAST **RID `JSVXBXTB016`** confirmed the unsplit hairpin matches only random bacterial segments (24/51) due to the synthetic 7-nt `GAAGACT` loop and Pol III terminator `CTTTTTG`; splitting the hairpin yields the exact **19-nt stem `GCATATCCGTCTGTCAGAA`**, which matches **19/19 (0 mm)** to human **`PRC1`** (`NM_003981.4`, `NM_199413.3`).
  - **8** are transgenic/knockout mouse genotyping primers (`Ctnnb1Δi.enh`, `APCMin/+`, `BAT-Gal`, `H11i.enh`, `H11hi.enh`) in `PMC11424096` (*eLife* 2024, middle author, existing Erratum `PMID 42873657`).
  - **2** are GWAS indel allele strings in `PMC11470718` Table S7.

**Clean Denominator**: `13/13` seq-papers (`144/144` unique oligos) **CLEAN** (0% `L1` sequence errors).

---

## 3. ICLAC v14 Table-1 Body Scan (560 Entries × 118 XMLs)

- **1 raw hit**: `PMC4157870` (*PLoS One* 2014, `PMID 25198130`, `10.1371/journal.pone.0107246`, last author) — **`ECC-1`** (`ICLAC-00460`, contaminated by Ishikawa).
- **Acquitted (`NOT_WET_LAB_USE`)**: Verbatim Methods text states: *"genome-wide TFBSs of ERα were extracted from ECC-1 and T47-D cell lines due to lacking of ERα ChIP-seq data of HepG2 cell line."* This is secondary computational reuse of public ChIP-seq data, **not** wet-lab culturing of ECC-1.
- **Clean Denominator**: `118/118` OA papers **CLEAN** for undisclosed wet-lab ICLAC v14 Table-1 use.

---

## 4. Closed-Form `OR/HR/RR` vs 95% CI Epidemiological Table Math Audit

Scanned **742** ratio-CI pairs and **67** fraction-percentage pairs across **65** tabled XMLs (strict rounding tolerance, same-cell check preventing crude-vs-adjusted cross-column false positives).

### Verified Unretracted `L2` Table Reporting Errors (3)

1. **`PMC3620466` (`PLoS One` 2013, `PMID 23593308`, `10.1371/journal.pone.0060777`, role: penultimate 11/12, NO notice)**
   - Table 2, Row `LEPR rs6690625 × family history of cancer / GT × without family history of cancer`, Combined study `OR(95%CI)a`: **`0.76(0.59–0.72)`**, `P = 0.03`.
   - **Violation**: Point estimate `0.76` is strictly above upper 95% CI bound `0.72` (Stage 1 = `0.59 [0.41–0.83]`, Stage 2 = `1.05 [0.73–1.52]`). Likely upper-bound typo (`0.72` for `~0.97–0.98`).
2. **`PMC4060503` (`Sci Rep` 2014, `PMID 24936955`, `10.1038/srep05313`, role: last 11/11, NO notice)**
   - Table 2, `Number of cases >100` (`n=11` reports), `RR (95%CI)`: **`0.81 (0.84–0.99)`**, `P = 0.03`.
   - **Violation**: Point estimate `0.81` is strictly below lower 95% CI bound `0.84`. Note $\sqrt{0.84 \times 0.99} = 0.912$ (likely typo `0.81` for `0.91`, or lower bound `0.84` for `~0.66–0.67`). Minor footnote typo also labels `RR` table as `OR, odds ratio`.
3. **`PMC5482636` (`Oncotarget` 2017, `PMID 28415599`, `10.18632/oncotarget.16422`, role: last 15/15, NO notice)**
   - Table 3, `Metastatic disease (N = 198)`, `AG` vs `AA`, `HR (95% CI)†`: **`1.25 (1.92–1.71)`**, `P = 0.1534`.
   - **Violation**: **Inverted 95% CI** (`1.92 > 1.71`) **and** point estimate strictly outside both bounds (`1.25 < 1.71`). Note $1.25^2 / 1.71 = 0.914$, strongly indicating a single-digit typo printing `0.92` as `1.92` ($\sqrt{0.92 \times 1.71} = 1.254$).

### Acquitted Candidate (1)
- **`PMC4741962` (`Oncotarget` 2015, `PMID 26498691`, `10.18632/oncotarget.5647`)** — `2.44(1.06–3.81)*` in Table 4: due to a rowspan shift, the true column is **`SI (95%CI)`** (Synergy Index), computed on the **linear** (additive) scale ($3.81 - 2.44 = 1.37$ vs $2.44 - 1.06 = 1.38$ — symmetric). **Acquitted.**

*(All 3 unretracted anomalies are calibrated conservatively as `L2` typographic/reporting errors, NOT evidence of data fabrication.)*

---

## 5. Live FP-9 Notice Summary (Existing Journal Notices)

- **OA Cohort (5/118 papers flagged via PubMed + Crossref)**:
  - `PMC6134090` (*Nat Commun* 2018, `10.1038/s41467-018-06136-x`, **last**) ↔ Erratum `PMC11992044` (`PMID 40216770`, `10.1038/s41467-025-58613-9`).
  - `PMC11424096` (*eLife* 2024, `10.7554/elife.98238`, middle) → Erratum `PMID 42873657` (`10.7554/elife.113472`).
  - `PMC7454316` (*Clin Infect Dis* 2021, `10.1093/cid/ciaa1022`, middle) → Erratum `PMID 36585366` (`10.1093/cid/ciac576`).
  - `PMC4829846` (*Sci Rep* 2016, `10.1038/srep24353`, middle) → Erratum `PMID 28561804` (`10.1038/srep45949`).
- **Notable Non-OA Career Notices (PubMed only, segregated)**:
  - `PMID 40854986` (*Nat Cancer* 2025, `10.1038/s43018-025-01031-z`, **last**) — **Retracted** 2026-12-08 (`PMID 43155190`, `10.1038/s43018-026-01317-w`).
  - `PMID 39223350` (*Nat Immunol* 2024, `10.1038/s41590-024-01945-3`, **last**) — Author Correction `PMID 42409950` (2026-08).
