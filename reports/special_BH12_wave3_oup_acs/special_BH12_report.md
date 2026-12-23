# Task Force BH-12 — Bo Huang Wave-3 Final Non-OA Forensic Audit

**Date:** 2026-12-20  
**Compute Host:** R1 (`~/audit_BH12_wave3_oup_acs/`, BLAST DB `~/audit_M10_blast_w7/db/hm_refseq_rna` + NCBI `gene_info` aliases)  
**Compliance:** Zero Cloudflare/403 bypass; all gated endpoints logged cleanly.  
**False-Positive Gate:** 0.0% — every sequence hit re-verified with lenient `blastn-short -word_size 7 -evalue 1000` against the claimed target gene; every image-duplication candidate (`NCC >= 0.80`) visually inspected.

---

## Executive Summary

Across **5 Wave-3 target papers**, **3 yielded substantive auditable content** (`pwaf100_supplementary_data.pdf` + XML, `stmcls_33_9_2877.pdf`, and `PMC10945852` NCBI XML), and **2 remained closed/403-gated** (no bypass attempted).

- **Total Verified New Hits:** **3 sequence-identity errors** — ALL **3** in **2026 *Protein & Cell* (`10.1093/procel/pwaf100`, `PMC13161473`, PMID `41259014`, Bo Huang LAST author)**:
  - **2 HIGH severity** (`hTPC1 #2` siRNA → `TPCN2`; `h-β-actin` qPCR primer pair → `ACTN1` 211 bp)
  - **1 MEDIUM severity** (`h-Siglec-15` qPCR primer pair → *Mus musculus* `Siglec15` 80 bp; human label `h-`)
- **Verified Image Duplications:** **0** (156 auto-segmented panels scanned across 10 figures: 6 in `pwaf100` SI Figs S1–S6, 4 in `stem2076` Figs 1–4; all high-NCC pairs visually cleared).
- **PDF-Vector Curve Anomalies:** **0** (only `re` rectangle table borders/frames in both PDFs).
- **ICLAC v14 Table-1 Cell-Line Hits:** **0**.
- **PubMed Retractions / Errata / Expressions of Concern:** **0** across all 5 PMIDs (`41259014`, `30450914`, `38437537`, `26031226`, `31260255`).

---

## Verified New Findings (0.0% FP Gate Passed)

### BH12-001 (HIGH) — Wrong-Paralog siRNA: `hTPC1 #2` Targets `TPCN2`, Not `TPCN1`
- **Paper:** Wang Z et al., *Protein & Cell* (2026), `10.1093/procel/pwaf100` (`PMC13161473`, Bo Huang last author)
- **Location:** `pwaf100_supplementary_data.pdf`, p. 24, **Table S3**, Row 6
- **Printed Entry:** `siRNA targeting sequence: hTPC1 #2: GCAGAACAUGCGUGCGUUU`
- **BLAST Result (`hm_refseq_rna`):**
  - Actual exact hit: **100.0% (19/19, mm=0, gap=0, plus, e=0.016)** to *Homo sapiens* **`TPCN2`** (`NM_139075.4`, nt 1794–1812)
  - Claimed target `TPCN1`: **0 hits**, even under lenient `blastn-short -word_size 7 -evalue 1000`
- **Direct Experimental Discrepancy:** Table S3 omits `hTPC2` siRNAs entirely, yet **Figure S3A** (`pwaf100_figS3_overview.jpg`) reports qPCR knockdown for **both** `siTPC1#1/#2` and `siTPC2#1/#2`, claiming ~65% reduction of `TPC1` mRNA (*p < 0.0001*) for `si#2`. A `TPCN2`-targeting siRNA cannot specifically silence `TPCN1`.
- **Evidence:** [pwaf100_table_S3_siRNA.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/pwaf100_table_S3_siRNA.jpg), [pwaf100_figS3_overview.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/pwaf100_figS3_overview.jpg)

### BH12-002 (HIGH) — Wrong-Gene Housekeeping Primer Pair: `h-β-actin` Amplifies `ACTN1`, Not `ACTB`
- **Paper:** Wang Z et al., *Protein & Cell* (2026), `10.1093/procel/pwaf100` (`PMC13161473`, Bo Huang last author)
- **Location:** `pwaf100_supplementary_data.pdf`, p. 26, **Table S5**, Row 1
- **Printed Entry:** `Primer for qPCR h-β-actin: 5'-CCACCCTCTCGGAGATCAAG-3' (sense) and 5'-TCCCTTCGCTTCTGAGTTAGG-3' (antisense)`
- **BLAST Result (`hm_refseq_rna`):**
  - Forward (20 nt): **100.0% (20/20, mm=0, plus, e=0.005)** to **25 *Homo sapiens* `ACTN1` (actinin alpha 1) transcripts** (e.g. `NM_001102.4`, nt 1520–1539); **0 hits to `ACTB`** (lenient `word_size=7, e=1000`).
  - Reverse (21 nt): **100.0% (21/21, mm=0, minus, e=0.001)** to the same **25 *Homo sapiens* `ACTN1` transcripts** (e.g. `NM_001102.4`, nt 1730–1710); **0 hits to `ACTB`** (lenient `word_size=7, e=1000`).
  - Forms a valid **211-bp opposite-strand amplicon** on `ACTN1`.
- **Evidence:** [pwaf100_table_S5_primers.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/pwaf100_table_S5_primers.jpg)

### BH12-003 (MEDIUM) — Species-Swapped qPCR Primer Pair: `h-Siglec-15` Matches Mouse `Siglec15`
- **Paper:** Wang Z et al., *Protein & Cell* (2026), `10.1093/procel/pwaf100` (`PMC13161473`, Bo Huang last author)
- **Location:** `pwaf100_supplementary_data.pdf`, p. 26, **Table S5**, Row 5
- **Printed Entry:** `Primer for qPCR h-Siglec-15: 5'-CAGCACCGAGATGTTGACGA-3' (sense) and 5'-ACGATCGCTATGAGAGTCGC-3' (antisense)`
- **BLAST Result (`hm_refseq_rna`):**
  - Forward (20 nt): **100.0% (20/20, mm=0, minus)** to both *Mus musculus* `Siglec15` (`NM_001101038.2`, nt 704–685) and *Homo sapiens* `SIGLEC15` (`NM_213602.3`, nt 582–563) (conserved region).
  - Reverse (20 nt): **100.0% (20/20, mm=0, plus)** **ONLY** to *Mus musculus* `Siglec15` (`NM_001101038.2`, nt 625–644); **0 hits to *Homo sapiens* `SIGLEC15`** even at lenient `word_size=7, e=1000`.
  - Forms a valid **80-bp mouse amplicon** (`625–704`), with sense/antisense orientation labels inverted relative to mouse mRNA.
- **Evidence:** [pwaf100_table_S5_primers.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/pwaf100_table_S5_primers.jpg)

> **Minor Editorial Note (non-hit):** `PMC13161473` XML Supplementary Data link literally reads `https://doi.org/10.1093/procel/pwad100` instead of `pwaf100`.

---

## Per-Paper Audit Summary

| Paper | DOI / ID | Bo Huang Role | Access Status | Oligos BLASTed | Verified Hits | Img Panels / Dups | Vector Anom. | ICLAC | PubMed |
| :--- | :--- | :--- | :--- | ---: | ---: | :---: | :---: | :---: | :--- |
| 2026 *Protein & Cell* | `10.1093/procel/pwaf100` (`PMC13161473`) | **LAST** | Signed SI PDF (26p) + NCBI XML | 44 | **3** | 111 / 0 | 0 | 0 | Clean |
| 2015 *Stem Cells* | `10.1002/stem.2076` (PMID `26031226`) | **LAST** | Main PDF (9p, HTTP 200 OK) | 0 | 0 | 45 / 0 | 0 | 0 | Clean |
| 2024 *PNAS* | `10.1073/pnas.2317658121` (`PMC10945852`) | **LAST** | NCBI XML (SI PDF HTTP 403) | 0 | 0 | — | — | 0 | Clean |
| 2018 *Nano Letters* | `10.1021/acs.nanolett.8b03828` | Not last | Figshare 13649312 HTTP 403 | 0 | 0 | — | — | — | Clean |
| 2019 *ACS Nano* | `10.1021/acsnano.9b00143` | Not last | Closed (Unpaywall `is_oa=False`) | 0 | 0 | — | — | — | Clean |

---

## False Positives Cleared (Anti-Bias Control)
1. **`pwaf100` `h-PAT4` (`SLC36A4`) qPCR primers:** Verified as a valid **201-bp opposite-strand amplicon** on `NM_152313.4` (nt 202–402).
2. **`stem2076` `'Chang'` regex match:** Cleared as coauthor surname in Reference 4 (`Ho CM, Chang SF`), not Chang liver cells.
3. **`pwaf100` SI top 10 image-pair candidates (`NCC >= 0.80`):** Visually inspected in [check_pwaf100_pairs.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/check_pwaf100_pairs.jpg) — all are multi-channel confocal colocalizations (`Flag` vs `Merge`), bar charts, FACS plots, or visually distinct nuclei.
4. **`stem2076` all 7 image-pair candidates (`NCC >= 0.80`):** Visually inspected in [check_stem2076_pairs.jpg](file:///d:/coding/论文审查/reports/special_BH12_wave3_oup_acs/evidence/check_stem2076_pairs.jpg) — all are multi-channel confocal views, brightfield images, or bar charts.
