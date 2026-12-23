# Method Wave M10 — 2025–2026 High-Impact Chinese OA Primer / shRNA / siRNA BLAST + ESM Sweep (Wave-7)

- **Generated (UTC)**: `2026-12-20T12:47:43Z`
- **Compute**: R1 (`6` threads, local `blastn-short` against **410,262** official Human+Mouse RefSeq RNA transcripts + **457,933** official NCBI HGNC/MGI gene aliases)
- **Zero-Overlap Shield**: `doi_overlap = 0`, `pmid_overlap = 0`, `pmcid_overlap = 0` (excluded **7,281** DOIs, **1,168** PMIDs, **1,113** PMCIDs from `live_unique_l1_papers_master.csv`, `findings_all_dedup.csv`, and all prior `sweep_seq_*` waves)
- **Zero-FP Raw Verification**: All **59** raw BLAST candidates manually inspected against original XML/DOCX/XLSX/PDF rows + Methods species context + live PubMed `esummary` status (**0/7** retracted, **0/7** errata)

## 1. Exact Clean Denominators

| Metric | Count | Rate / Share |
|---|---:|---:|
| Fresh 2025–2026 Chinese OA papers scanned | **483** | 100.0% |
| Papers with extractable oligos (XML + ESM `.xlsx/.docx/.pdf`) | **171** | 35.4% |
| Total oligo units extracted | **5,860** | **95.1%** from ESM SI |
| Total individual oligos extracted | **6,994** | — |
| Testable qPCR/shRNA/siRNA units BLASTed (`358` ChIP/bisulfite/cloning/sgRNA/miRNA skipped) | **5,502** | — |
| Unique oligos BLASTed (`6,549` total oligo instances) | **6,259** | — |
| **CLEAN seq-papers** (no verified L1 defect) | **164 / 171** | **95.91% CLEAN** |
| **Verified L1 papers (0% FP, all unretracted)** | **7 / 171** | **4.09%** of seq-papers (1.45% of scanned) |
| **Verified L1 defect units** | **8** | **100.0% (`8/8`) from ESM `.docx`/`.pdf`!** |
| **Verified L2 secondary units** | **1** | `PMC13870263` non-binding `IL-6` + RNA `U` in `SelK` DNA primer |

### Source Channel Yield (Proving ESM Dominance)

| Source Channel | Units Extracted | Share | Verified L1 Units |
|---|---:|---:|---:|
| `ESM_xlsx` | 2,705 | 46.2% | 0 |
| `ESM_pdf_layout` | 1,534 | 26.2% | 3 |
| `ESM_docx` | 1,270 | 21.7% | 5 |
| `PMC_XML` | 255 | 4.4% | 0 |
| `ESM_pdf` | 65 | 1.1% | 0 |
| `PMC_XML_TEXT` | 31 | 0.5% | 0 |

## 2. Clean Denominators by Journal

| Journal | Scanned | Seq-Papers | Oligos Extracted | Oligos BLASTed | Clean Seq-Papers | L1 Papers | L1 Units | L1 Rate / Seq-Paper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Adv Sci** | 55 | 2 | 38 | 36 | 2/2 (100.0%) | **0** | 0 | 0.00% |
| **Cell Death Dis** | 55 | 34 | 1,034 | 950 | 30/34 (88.2%) | **4** | 4 | 11.76% |
| **Commun Biol** | 55 | 40 | 1,030 | 962 | 39/40 (97.5%) | **1** | 1 | 2.50% |
| **J Hematol Oncol** | 43 | 5 | 90 | 81 | 5/5 (100.0%) | **0** | 0 | 0.00% |
| **JECCR** | 55 | 32 | 986 | 868 | 31/32 (96.9%) | **1** | 2 | 3.12% |
| **Mol Cancer** | 55 | 12 | 426 | 359 | 11/12 (91.7%) | **1** | 1 | 8.33% |
| **Nat Commun** | 55 | 28 | 2,901 | 2,824 | 28/28 (100.0%) | **0** | 0 | 0.00% |
| **STTT** | 55 | 14 | 427 | 407 | 14/14 (100.0%) | **0** | 0 | 0.00% |
| **Theranostics** | 55 | 4 | 62 | 62 | 4/4 (100.0%) | **0** | 0 | 0.00% |

## 3. Verified New Findings (0.0% FP, All Live-Checked Unretracted)

| Tier | PMCID / PMID | Journal (Year) | Defect Type | Channel | Declared Gene | Actual Target (BLAST) | Summary |
|---|---|---|---|---|---|---|---|
| **L1** | `PMC13848868` / `43155078` | *Cell Death Dis* (2026) | `WRONG_TARGET_GENE_RNAI` | `ESM_docx (Table S5)` | si-Zbp1#3 (mouse) | mouse Il1b (NM_008361, 0/0 mm; verbatim copy-paste of Table S4 Il1b qPCR primers!) | Table S5 si-Zbp1#3 Forward/Reverse sequences are verbatim copy-paste of Table S4 Il1b DNA qPCR primers (0 mm to mouse Il1b NM_008361, >=5 mm/no-hit to Zbp1). |
| **L1** | `PMC13371181` / `41578299` | *Mol Cancer* (2026) | `WRONG_TARGET_GENE_AND_SPECIES` | `ESM_docx (Supplementary Table 1)` | CTNNB1 (human) | mouse Actb (NM_007393, 0/0 mm; housekeeping beta-actin & wrong species!) | Supplementary Table 1 declares human CTNNB1 (beta-catenin), but BOTH F & R primers are 0-mm exact matches to mouse Actb (beta-actin, NM_007393). |
| **L1** | `PMC13360484` / `42157323` | *JECCR* (2026) | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (Supplementary Table S4)` | MED8 (human, HEADLINE GENE) | human ITGB2 (NM_001303238, 0/0 mm) | Headline gene MED8 qPCR pair in Supplementary Table S4 matches human ITGB2 (NM_001303238) 0/0 mm with >=5 mm/no-hit to MED8. |
| **L1** | `PMC13360484` / `42157323` | *JECCR* (2026) | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (Supplementary Table S4)` | RAP1B (human) | human TERF2IP/RAP1 (NM_018975, 0/0 mm; gene-name confusion) | RAP1B (Ras-related GTPase) qPCR pair in Supplementary Table S4 matches human TERF2IP (alias RAP1, telomeric repeat-binding factor 2-interacting protein, NM_018975) 0/0 mm. |
| **L1** | `PMC13796835` / `43078899` | *Commun Biol* (2026) | `SAME_STRAND_IDENTICAL_FR` | `ESM_pdf (Table S2, p46)` | Csf1(h) (human) | Unamplifiable verbatim F == R identical 22-nt primer pair | Table S2 p46 lists identical 22-nt sequence for both Forward and Reverse Csf1(h) qPCR primers (physically incapable of exponential PCR amplification). |
| **L1** | `PMC13771036` / `43035458` | *Cell Death Dis* (2026) | `CROSS_SPECIES_SWAP` | `ESM_pdf (Table S2, p2)` | SCD (explicitly labeled Human) | mouse Scd1 (NM_009127, 0/0 mm; >=5 mm to human SCD) | Table S2 p2 explicitly labels Human SCD-FORWARD and SCD-REVERSE, but BOTH primers are 0-mm exact matches to mouse Scd1 (NM_009127). |
| **L1** | `PMC13816967` / `43108161` | *Cell Death Dis* (2026) | `CROSS_SPECIES_SWAP` | `ESM_pdf (Supplementary Table 5, p44)` | PI3K (explicitly labeled Mouse) | human PIK3R1 (NM_181524, 0/0 mm; >=5 mm to mouse Pik3r1) | Supplementary Table 5 p44 explicitly labels Mouse PI3K in a mouse cardiomyocyte study (143 mouse vs 5 human mentions), yet BOTH primers are 0-mm exact matches to human PIK3R1 (NM_181524). |
| **L1** | `PMC13870263` / `43187555` | *Cell Death Dis* (2026) | `WRONG_TARGET_GENE_BOTH_FR` | `ESM_docx (Table S2)` | IκBα (Nfkbia, mouse) | mouse Nfkbib (IκBβ, NM_010908, 0/0 mm; paralog swap!) | Table S2 declares mouse IκBα (Nfkbia), but BOTH F & R primers are 0-mm exact matches to mouse Nfkbib (IκBβ, NM_010908). Same table also contains non-binding IL-6 primers and an RNA 'U' base in SelK DNA primer. |
| **L2** | `PMC13870263` / `43187555` | *Cell Death Dis* (2026) | `NON_BINDING_AND_RNA_BASE_TYPO` | `ESM_docx (Table S2)` | IL-6 / SelK (mouse) | No Human/Mouse RefSeq RNA match within <=4 mm (IL-6); RNA 'U' base in SelK DNA qPCR primer | Table S2 IL-6 primers fail to align to any human/mouse RefSeq RNA within <=4 mm (conservative L2 pending genomic check), and SelK forward qPCR primer contains an illegal RNA uracil ('U') base. |

## 4. Zero-FP Verification Gate Summary

- **59** raw BLAST triage candidates were individually verified against original XML/DOCX/XLSX/PDF rows and Methods species context.
- **50** candidates were cleanly rejected as benign/artifacts (trailing-digit gene-name clipping, dual-species papers with correct species-specific primers, PDF line-wrap row shifts in `PMC13812456` & `PMC13796835 p47`, viral SARS-CoV-2 N1 primer `NP`, mitochondrial genes `Cox1`/`mt-Nd1`, barcode primer `bc1-6`).
- **100%** of the **8 verified `L1` units (7 unique 2026 papers)** and **1 `L2` unit** were **unretracted with zero errata** on live PubMed `esummary`.
- **100% (`8/8`) of verified `L1` units resided in publisher ESM `.docx`/`.pdf` supplementary files**, completely invisible to main-text PMC XML scanners!
