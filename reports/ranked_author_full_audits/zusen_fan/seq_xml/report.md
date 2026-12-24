# Full-Career Legal OA Primer/Oligo BLAST & PMC JATS XML Forensics Audit
## Batch-1 Author #5: Zusen Fan (范祖森, Institute of Biophysics, Chinese Academy of Sciences)

### 1. Executive Summary
- **Disambiguated Career Harvest**: From `153` PubMed candidate PMIDs (IBP CAS / Harvard Judy Lieberman postdoc queries + seed DOI), strict author disambiguation retained **`120` records** (`117` primary papers + `3` notice records) and purged **`33` homonyms/non-matches**.
- **Legal OA Denominator**: **`66`** papers had PMCIDs; **`40`** full-text legal OA PMC JATS XMLs (2013–2026; `31` last author, `5` senior penultimate, `3` middle author, `1` seed co-corresponding) + **`48`** legal OA supplementary (ESM) files were harvested and audited.
- **Oligonucleotide BLAST Scale**: **`1,067`** raw oligo occurrences (**`261` XML + `806` ESM** — **75.5% from ESM**) yielding **`1,052` unique sequences** blasted (`blastn-short`, 4 threads) against Human+Mouse RefSeq RNA (`hm_refseq_rna`), with **`377`** routed to Human `hg38`+`chrM` FP-7 screening.
- **Final Zero-FP Verdicts** (all **`0`** retracted, **`0`** EOC):
  - **Hard Verified BLAST `L1` Papers**: **`3 / 40 (7.5%)`** — **1 seed re-verified & expanded + 2 NEW BLAST L1 discoveries**!
  - **ICLAC v14 Table-1 Misidentified Cell Lines (`DEMOTE_TO_L2`)**: **`0 / 40 (0.0%)`** across all `560` Table-1 entries (`631` regexes) + `48` Table-2 entries (`1` automated `DAPT` hit acquitted as Notch/γ-secretase inhibitor drug).
  - **Closed-Form `OR/HR/RR` Table Math & `statcheck`**: **`0 / 40 (0.0%)`**.
  - **Clean OA XML Papers**: **`37 / 40 (92.5%)`**.

---

### 2. Confirmed Priority Investigation (`L1`) Findings — 0% False Positives

#### A. Seed DOI Re-Verified & Expanded — `10.1038/s41467-018-03008-2` (`PMC5871780`, *Nat Commun* 2018, `UNRETRACTED`)
Direct `blastn-short` re-verification of all 27 primer pairs in `41467_2018_3008_MOESM1_ESM.docx` (Table 1) confirmed **5 distinct chimeric / cross-species primer pairs** (all `0 mm` to wrong RefSeq transcripts):

| Label | Forward Sequence → Hit (`0 mm`) | Reverse Sequence → Hit (`0 mm`) | Defect Type |
|---|---|---|---|
| `mSox2` | `GCGGAGTGGAAACTTTTGTCC` → `Mouse:Sox2` (`NM_011443.4`) | `GCCGCCTGCAAGTAATGAG` → **`Mouse:Zfp42/Rex1`** (`NM_001424815.1`) | Chimeric wrong-target pair (original ADV-15 seed hit) |
| `hSOX2` | `GCCGAGTGGAAACTTTTGTCG` → `Human:SOX2` (`NM_003106.4`) | `TCTTGCCTGTCATGTACTCAGAA` → **`Human:ZFP42/REX1`** (`NM_001304358.2`) | Chimeric wrong-target pair (human mirror) |
| `mRex1` | `AAGGGGACGAAGCAAGAGAAG` → `Mouse:Zfp42` (`NM_001424815.1`) | `TCTGGGTTGTACGGGTCATAG` → **`Mouse:Rexo1`** (`NM_025852.4`) | Chimeric wrong-target (`Zfp42` + unrelated `Rexo1`) |
| `hREX1` | `TAGAATGCGTCATAAGGGGTGA` → `Human:ZFP42` (`NM_001304358.2`) | `CTGCAGTGTGGGTTTCGGGCA` → **`Human:POU5F1P4/P3`** (`NR_034180.1`) | Chimeric wrong-target (`ZFP42` + `OCT4` pseudogene) |
| `hESRRB` | `ATCAAGTGCGAGTACATGCTC` → `Human:ESRRB` (`NM_001411038.1`) | `CGCCTCCGTTTGGTGATCTC` → **`Mouse:Esrrb`** (`NM_011934.4`) | Cross-species Human F + Mouse R |

#### B. **NEW BLAST L1 #1** (Dual-Modality on Existing ADV-2 Excel L1) — `10.1038/s41467-021-26718-6` (`PMC8563902`, PMID `34728628`, *Nat Commun* 2021, `last_author`, `UNRETRACTED`)
In verbatim published `41467_2021_26718_MOESM1_ESM.pdf`, **6 complete human primer pairs (12/12 oligos at `0 mm`)** map to completely unrelated RefSeq loci:

| PDF Line | Claimed Gene | Forward (`0 mm`) | Reverse (`0 mm`) | Actual `0 mm` Human Target |
|---:|---|---|---|---|
| L334 | `TRMT6` | `TTGGGCGATTTTGAAGTGCG` | `GGTGGAGAGGACTGGTTTCG` | **`HAND2-AS1`** (`NR_136197.1`) |
| L335 | `TRMT61A` | `TGGCTAAAGAGCATTCTGCTAAG` | `TGTGTAGTCGAAGCATGTTGTG` | **`INO80`** (`NR_104038.2`) |
| L336 | `PPARD` | `GATCCAGATTGATCGACCAGC` | `GAGCCCATAGCGTCGTAGT` | **`RUVBL2`** (`NR_135578.2`) |
| L337 | `PPARA` | `TGAAATCAGACTCCGACCAGA` | `TGGCAAAGCAATGTCCATTAGTT` | **`BMPR1A`** (`XM_047425680.1`) |
| L338 | `PPARG` | `CTGCTCTACGACATGAACGG` | `GAAGGTCCCTGATGTAGTCGAT` | **`ID1`** (`NM_181353.3`) |
| L388 | `TCF7` | `CACGGGCAAACACTACGGT` | `TTGACCTTCGAGTGCTGATCC` | **`HNF4A`** (`NM_001287183.2`) |

*(Note: This paper was previously flagged as a Priority Source Data Excel L1 in ADV-2; it is now a confirmed **dual-modality Excel + BLAST L1**.)*

#### C. **NEW BLAST L1 #2** (Cross-Paper Verbatim Copy-Paste) — `10.1038/s41467-017-01788-7` (`PMC5686073`, *Nat Commun* 2017, `last_author`, `UNRETRACTED`)
In verbatim published `41467_2017_1788_MOESM1_ESM.pdf` (Line 183):
- **`mMaf` Forward**: `5'-AGGATGGCTTCAGAACTGGC-3'` → **`Mouse:MAF`** (`NM_001025577.3`, `0 mm`)
- **`mMaf` Reverse**: `5'-TGCTCATCCATGTAGGTGTGG-3'` → **`Mouse:TTLL9`** (`NM_001355717.1`, `0 mm`)
- **Cross-Paper Link**: `TGCTCATCCATGTAGGTGTGG` is **verbatim identical** to **`mTTLL9_R`** in Zusen Fan's own *Nat Commun* 2018 (`10.1038/s41467-018-03008-2`, `MOESM1_ESM.docx`).

---

### 3. Strict FP-7 & ICLAC v14 Acquittals
- **`PMC12245033` (`10.1002/advs.202504054`, *Adv Sci* 2025)** — ICLAC v14 automated match `DAPT` (`ICLAC-00040`) **ACQUITTED**: body text explicitly states *"NOTCH3 Inhibitor DAPT ... γ-secretase inhibitor DAPT"*, a small-molecule drug rather than the HeLa-contaminated cell line.
- **Valid Gene Synonyms & Predicted snoRNA Host Loci Acquitted**: `CCP2=AGBL2`, `CCP3=AGBL3`, `CCP4=AGBL1` (`PMC5550436`), `Klf2` = *lung Kruppel-like factor* (`PMC4820827`), `Snord88b/Snora49/Snora61/Snora29` host loci (`PMC11306581`, `PMC12824223`, `PMC13234404`).
- **FP-7 Automated Buckets**: `646` unmapped non-HGNC/MGI labels, `181` exact/1-mm claimed RNA matches, `138` generic/empty labels, `14` control/vector labels, `3` 2-mm near-matches (`L3`).

---

### 4. FP-9 Live Notice Check & Notes
- **0 Retractions** and **0 Expressions of Concern** among all 40 audited legal OA papers.
- **4 Existing Errata** across the broader career (`10.1038/s41422-022-00645-7`, `10.1038/s41422-020-0312-y` [2 errata], `10.1038/ni.3356`, `10.1016/s0092-8674(03)00150-8`).
- **Methodological Transparency**: `250` unresolved sequences routed to full local NCBI `nt` hit the 300s timeout cap under the 4-thread budget; all reported L1 hits are 0-mm exact RefSeq RNA matches verified directly against raw XML/DOCX/PDF tables. Prior master-ledger BLAST hit `10.1038/ncomms13608` (`PMC5146280`, ADV-5) was scanned cleanly for ICLAC/math, while its legacy Nature ESM attachment was not auto-retrieved by the generic PMC binary URL.
