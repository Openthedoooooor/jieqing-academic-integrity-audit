# Methodology Wave M25 Report — High-Yield ESM `.docx/.xlsx/.pdf` BLAST Wave-9 & CAMS/PUMC `Yan Wang` Ring-1 Escalation

## Executive Summary
- **Zero-Overlap Shield**: Excluded `10,191` DOIs, `4,065` PMIDs, and `9,842` PMCIDs (`live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, M10, M19, M20, all `sweep_seq_*`, and `Yan Wang` seeds `PMC13247160` / `PMC13713549`). Verified **`0/0/0` overlap** for Arm 1, Arm 2, and Arm 1 vs Arm 2.
- **Arm 1 (High-Impact Chinese OA Journals, Wave-9)**: **`556`** fresh papers scanned → **`137`** testable seq-papers (`2,768` qPCR/shRNA/siRNA units; `92.0%` hidden inside ESM `.docx/.xlsx/.pdf`) → **`9` unique unretracted L1 papers (`10` distinct L1 defects, `6.57%` seq-paper yield)**.
- **Arm 2 (`Yan Wang` / State Key Lab of Molecular Oncology, CHCAMS, CAMS & PUMC)**: **`131`** verified non-seed 2018–2026 OA papers (`68` corresponding/last author, `52` homonyms purged) → **`2` new unretracted L1 papers** (`PMC10183566` *Front Oncol* 2023 `corresponding/last author` `GAPDH F==R`; `PMC9448807` *STTT* 2022 `coauthor` Mouse `siNC -> Spp1 0-mm`). Excel OOXML scan across `16` `.xlsx` workbooks yielded `944` raw flags in `3` coauthor papers, all cleanly rejected (`0.0%` FP gate).
- **Combined M25 Totals**: **`11` unique unretracted, zero-errata L1 papers (`12` distinct L1 defects)** across **`147` testable seq-papers** (`7.48%` overall yield; **0.0% FP** after raw-artifact & live PubMed verification).

## Per-Hub Denominators & Yields
| Hub | Years | Scanned | Any Oligo | Testable Seq-Papers | Testable Units | L1 Unique Papers | L1 Defects | L1 Yield (% Seq) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Adv Sci | 2026 | 60 | 3 | 3 | 41 | 0 | 0 | 0.00% |
| Cancer Commun | 2023-2026 | 80 | 0 | 0 | 0 | 0 | 0 | 0.00% |
| Cancer Lett | 2024 | 1 | 0 | 0 | 0 | 0 | 0 | 0.00% |
| Cell Death Dis | 2024 | 120 | 73 | 69 | 1493 | 5 | 5 | 7.25% |
| JHO | 2021-2024 | 80 | 25 | 25 | 527 | 1 | 1 | 4.00% |
| Mol Ther | 2025-2026 | 50 | 4 | 4 | 31 | 0 | 0 | 0.00% |
| STTT | 2025-2026 | 100 | 33 | 31 | 633 | 1 | 2 | 3.23% |
| Theranostics | 2026 | 65 | 5 | 5 | 43 | 2 | 2 | 40.00% |
| Arm2_YanWang | 2018-2026 | 131 | 10 | 10 | 264 | 2 | 2 | 20.00% |

## Standout Verified L1 Hits (100% Unretracted, 0 Errata, Raw-Artifact Verified)
| Arm | Journal | Year | PMCID / PMID | Role | Defect Type | Source | Declared -> Actual Target |
|---|---|---|---|---|---|---|---|
| Arm1 | Cell Death Dis | 2024 | PMC11655884 / 39695094 | corresponding/last author | `WRONG_TARGET_GENE_RNAI` | `PMC_XML_TEXT (Methods inline)` | si-G3BP1 (mouse) -> mouse Becn1 (NM_001359819, 0 mm) |
| Arm1 | Cell Death Dis | 2024 | PMC11564727 / 39543094 | corresponding/last author | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM1 Table 1 R1-R2)` | Human GAPDH -> human HSPA6 (NM_002155, 0/0 mm) |
| Arm1 | Cell Death Dis | 2024 | PMC11568276 / 39548064 | corresponding/last author | `SAME_STRAND_IDENTICAL_FR` | `PMC_XML (main-text table)` | BRCA2 (human) -> Unamplifiable verbatim F == R identical 22-nt pair |
| Arm1 | Cell Death Dis | 2024 | PMC11668853 / 39719444 | corresponding/last author | `WRONG_TARGET_GENE_RNAI` | `ESM_pdf_layout (MOESM1 L363)` | siTRIB3-2 (human) -> human VIM (NM_003380, 0 mm) |
| Arm1 | Cell Death Dis | 2024 | PMC11549220 / 39516471 | corresponding/last author | `SAME_STRAND_IDENTICAL_FR` | `ESM_pdf_layout (MOESM1 L79)` | TFBS3 -> Unamplifiable verbatim F == R identical 20-nt pair (copies TFBS2 rev-comp) |
| Arm1 | Theranostics | 2026 | PMC13081163 / 41993611 | corresponding/last author | `WRONG_TARGET_GENE_RNAI` | `PMC_XML_TEXT (Methods inline)` | AAV-shNrf2 (mouse) -> mouse Znrf2 (NM_199143, 0 mm) |
| Arm1 | Theranostics | 2026 | PMC12775673 / 41510168 | corresponding/last author | `WRONG_TARGET_GENE_BOTH_FR` | `PMC_XML (Table 1)` | HeyL (mouse) -> mouse Hes5 (NM_001370755, 0/0 mm) |
| Arm1 | JHO | 2022 | PMC9756499 / 36527118 | corresponding/last author | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (MOESM3 Table 4 R17)` | CD206 (human) -> human TGFB1 (NM_000660, 0/0 mm; copy-paste of R21 TGF-beta) |
| Arm1 | STTT | 2026 | PMC13503898 / 42637722 | corresponding/last author | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_pdf_layout (MOESM1 L1137)` | Fatp3 (mouse Slc27a3) -> mouse Acsl3 (NM_001409079, 0/0 mm) |
| Arm1 | STTT | 2026 | PMC13503898 / 42637722 | corresponding/last author | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_pdf_layout (MOESM1 L1143)` | Fatp6 (mouse Slc27a6) -> mouse Acsl6 (NM_001033597, 0/0 mm) |
| Arm2_YanWang | Front Oncol | 2023 | PMC10183566 / 37197420 | corresponding/last author | `SAME_STRAND_IDENTICAL_FR` | `PMC_XML (Table 1)` | GAPDH (housekeeping) -> Unamplifiable verbatim F == R identical 20-nt pair |
| Arm2_YanWang | STTT | 2022 | PMC9448807 / 36068203 | coauthor | `NC_SCRAMBLE_HIJACK` | `ESM_docx (MOESM1 Table 3 R13-R14)` | siNC (Mouse negative control) -> mouse Spp1 (NM_001204201, 0 mm) |

## 0.0% False-Positive Gate Audit Trail (Notable Rejections)
- **Arm 1 (`44` raw → `10` verified L1 defects across `9` unique papers)**: Rejected `18` HGNC/MGI alias/exact matches (`m-H2Ab1`, `ALDH`, `cirRIN3`, `Human/Mouse-Mcl-1`, `H-APN`, `Me`), `1` mtDNA gene (`ATP6`), `1` low-complexity `CTG` repeat (`E-cad`), `1` PDF parser state bleed (`PMC11608370`: `si-GEFT-R` -> adjacent `si-GSDME` row), and `3` table-level species context mismatches (`PMC12972303`, `PMC11603294`).
- **Arm 2 `Yan Wang` BLAST (`24` raw → `2` verified L1 hits)**: Rejected `2` alias/exact matches, `PMC9613664` `Table 2 R37` typo (`CAPS7` -> `CASP7`), `PMC9613664` `Table 3 R4` genomic **ChIP Assays** primer table, and `18` human primers in tables with explicit separate `Human`/`Mouse` sub-headers.
- **Arm 2 `Yan Wang` Excel (`944` raw flags across `3` coauthor papers → `0` verified L1)**: Rejected as bioinformatics `p.adjust`/`qvalue` rounding, ctDNA genomic coordinate offsets, and repeated cohort `PFS_investigator` sheets.
