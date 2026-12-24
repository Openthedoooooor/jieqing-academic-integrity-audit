# Full-Career Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit — Weiguo Zou (邹卫国)

- **Author**: Weiguo Zou (`邹卫国`)
- **Affiliation**: CAS Center for Excellence in Molecular Cell Science (CEMCS) / Shanghai Institute of Biochemistry and Cell Biology (SIBCB), Chinese Academy of Sciences (ROR `034t30j35`)
- **ORCID**: `0000-0003-2516-0302` | **OpenAlex**: `A5022404028`
- **Audit Date**: `2026-12-24`
- **Overall Ranking Ledger Position**: Row 17 (`author_ranking_batches_of_5.csv`, Batch 4)
- **Compute Verification Method**: Local `blastn-short` (NCBI BLAST+ `2.17.0+`) against `human_refseq_rna`, `mouse_refseq_rna`, `hg38` (incl. `chrM`), and `mm39` (incl. `chrM`). Zero bulk `blastn -db nt` queries executed.

---

## 1. Executive Summary

| Metric | Value |
|---|---:|
| OpenAlex Works (`A5022404028`) | 100 |
| Unique PubMed Candidates Screened | 129 |
| Strictly Included Career Papers (`2001–2026`) | **106** |
| Purged Homonyms / Non-Matches | **23** (`14` no match, `8` homonym other, `1` unverified initial-only) |
| Papers with PMCID | 74 |
| Valid Legal OA PMC JATS XML Full Texts Harvested | **46** (`45` initial + `1` PLoS API seed `PMC6629148`) |
| Seed DOIs Covered with OA XML | **4 / 4** (`100%`) |
| Deduplicated `(pmcid, seq)` Oligos Extracted | **159** (`152` unique sequences) |
| Review Candidates Manually Audited (0% FP Gate) | **48** |
| **Re-Verified Seed `L1` Papers** | **1** (`PMC8185073`, *Bone Res* 2021 — **Half-Patched Erratum**, last/corr author) |
| **Net-New `L1` Papers** | **1** (`PMC11484961`, *Bone Res* 2024 — cross-species primer swap, co-author `11/12`) |
| ICLAC v14 Table-1 Entries Scanned | 452 (`0` raw hits, `0` `DEMOTE_TO_L2`) |
| Closed-Form `OR/HR/RR` Table Math Errors | **`0`** (`0` review flags) |
| FP9 Live Crossref Retractions / EOCs | **`0` / `0`** (`46` DOIs checked; `1` Correction notice `PMC8313643`, `1` PLoS version notice) |

---

## 2. Verified `L1` Sequence Findings

### 2.1 `[WZ-SEQ-001]` Re-Verified Seed `L1` (Half-Patched Erratum — Unresolved Primer Error)
- **Paper**: *Bone Research* (2021) — *"H3K36 methyltransferase NSD1 regulates chondrocyte differentiation for skeletal development and fracture repair"*
- **Identifiers**: DOI `10.1038/s41413-021-00148-y` | PMID `34099628` | `PMC8185073`
- **Authorship Role**: **Last author (`9/9`) and corresponding author**.
- **Claimed Target**: Mouse **`Setd2`** (H3K36me3 histone methyltransferase).
- **Actual RefSeq Target**: Mouse **`Setd3`** (`NM_001364266.1`, actin histidine methyltransferase):
  - Claimed `Setd2` sense (`5′-AAATCAGGTACTGGGGCTACA-3′`, 21 nt) → **`NM_001364266.1` (`Setd3`) pos `250..270` (`+`), `21/21` (`100.0%`, `0 mm`)**. Also exact match to transcript variants `4–6` (`NM_001364268/269/270.1`, pos `127..147`). **Zero** alignment to `Setd2`.
  - Claimed `Setd2` anti-sense (`5′-GGCCCATTTCATTAGATCAGGGA-3′`, 23 nt) → **`NM_001364266.1` (`Setd3`) pos `477..455` (`−`), `23/23` (`100.0%`, `0 mm`)**. Also exact match to transcript variant `2` (`NM_028262.3`, pos `397..375`). **Zero** alignment to `Setd2`.
  - **Predicted Amplicon**: **`228 bp`** exact amplicon on mouse `Setd3`.
- **Live Correction Status (`Half-Patched`)**: Crossref reports Correction DOI `10.1038/s41413-021-00160-2` (`PMC8313643`, PMID `34312364`, published `2021-07-26`). Full-text inspection confirms this Correction **only fixed the title label of Fig. 3k** (*"It should be Nsd1f/f;Col2-Cre"*) and did **not** address or correct the wrong-target `Setd2`/`Setd3` primer pair.

### 2.2 `[WZ-SEQ-002]` Net-New `L1` (Cross-Species Primer Mislabeling / Wrong Pair)
- **Paper**: *Bone Research* (2024) — *"A monoallelic variant in CCN2 causes an autosomal dominant spondyloepimetaphyseal dysplasia"*
- **Identifiers**: DOI `10.1038/s41413-024-00364-2` | PMID `39414788` | `PMC11484961`
- **Authorship Role**: **Co-author (`11/12`, NOT first or last author)** — reported with fair attribution.
- **Claimed Target**: Mouse **`Ccn2`** (`mCcn2-qF` / `mCcn2-qR`).
- **Actual RefSeq Target**: **Human `CCN2` (`NM_001901.4`)**:

| Label in Paper | Sequence (`5′→3′`) | Human `CCN2` (`NM_001901.4`) | Mouse `Ccn2` (`NM_010217.2`) |
|---|---|---|---|
| `hCCN2-qF` | `AAGGGCAAAAAGTGCATCCG` (20 nt) | pos `954..973` (`+`), `20/20`, `0 mm` | pos `1035..1054` (`+`), `20/20`, `0 mm` |
| `hCCN2-qR` | `TCTTCTTCATGACCTCGCCG` (20 nt) | pos `1146..1127` (`−`), `20/20`, `0 mm` | *No match* (best unrelated `Dnah2`, 15/20) |
| **`mCcn2-qF`** | **`CTGCAGGCTAGAGAAGCAGAG` (21 nt)** | **pos `881..901` (`+`), `21/21`, `0 mm`** | ***No match!*** *(unrelated `4930439A04Rik` 17/21; `Ensa` 19/20, 1 mm)* |
| **`mCcn2-qR`** | **`GATGCACTTTTTGCCCTTCT` (20 nt)** | **pos `971..952` (`−`), `20/20`, `0 mm`** | pos `1052..1033` (`−`), `20/20`, `0 mm` |

- **Predicted Amplicon**: **`91 bp`** exact amplicon on **human `CCN2`** (`NM_001901.4: 881..971`). Because `mCcn2-qF` has **zero alignment to mouse `Ccn2`**, the reported `mCcn2` pair **cannot amplify mouse `Ccn2`**. Notably, `mCcn2-qR` sits on the complementary strand overlapping `hCCN2-qF` (`954..973`).
- **Live Correction Status**: `updated-by: None` (uncorrected as of `2026-12-24`).

---

## 3. Benign Exclusions Applied (0% FP Discipline)

All remaining review flags among the `48` candidates were verified benign and excluded:
- **`PMC4860961` (`shCdh1-A`, `shCdh1-B`)**: Exact `19/19` match to human **`FZR1`** (official HGNC symbol for APC/C activator protein CDH1, not E-cadherin `CDH1`).
- **`PMC3754873` (`Dcamkl1-5'`)**: Exact `22/22` match to mouse **`Dclk1`** (official MGI symbol for `Dcamkl1`).
- **`PMC6962448` (`mBglap-qF/R`)**: Exact match to mouse osteocalcin paralogs **`Bglap2`/`Bglap3`**.
- **`PMC7714394` (`IL-17A`, `IL-4`, `IFN-γ`, `IL-21`, `IL-10`, `MMP-3`, `Cstk`)**: All match exact mouse targets (`Cstk` is a minor transposition typo for `Ctsk`).
- **`PMC11484961` (`ef1α`)**: Exact `23/23` match to mouse **`Eef1a1`**.
- **`PMC3059716`, `PMC3754873`, `PMC5321737`, `PMC8185073`**: Cloning/in-vitro-transcription primers bearing valid 5′ restriction-site or T7 overhangs (`KpnI`, `XhoI`, `MluI`, `BglII`, `HindIII`, T7).
- **`PMC10966575`**: Bisulfite-converted methylation-specific PCR (MSP) primers targeting the `RANKL` promoter.

---

## 4. Seed Source-Data Excel Papers (Tracked Outside `seq_xml` Modality)
The other 3 seed DOIs (`10.1038/s41467-025-64361-7` / `PMC12546853`, `10.1038/s41467-022-32138-x` / `PMC9372040`, and `10.1371/journal.pbio.3000350` / `PMC6629148`) are Source Data Excel `L1` findings audited in the dedicated Excel workflow; `PMC6629148` contained `0` DNA-like primer strings in its JATS XML body.
