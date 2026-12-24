# Modality 2 Audit Report: Rank 83 — Rong-Rong He (何蓉蓉)

- **Affiliation**: College of Pharmacy, Jinan University (Guangzhou)
- **ORCID**: `0000-0001-5505-5672` | **OpenAlex**: `A5040189982`
- **Scope**: Primer/siRNA/sgRNA BLAST (`blastn-short`, `-num_threads 4`) + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 (Table 1 harmonized strictly as `L2`) + closed-form clinical/ML math & `statcheck`

## 1. Clean Denominators

| Metric | Count |
|---|---:|
| Union corpus (ORCID + EuropePMC + PubMed) | 423 |
| Verified corpus (excl. 127 namesakes) | 296 |
| Verified records with PMCID | 94 |
| JATS XML fetched & scanned (NCBI) | 85 (9 unavailable; 1 erratum) |
| ESM table/doc refs found / downloaded & parsed | 37 / 17 (7 `.docx`, 10 `.xlsx`, 7 papers) |
| Papers with oligos (XML / ESM / Union) | 27 / 4 / 30 |
| Oligos extracted (raw / deduplicated) | 11755 / 10234 |
| Unique mammalian-candidate oligos BLASTed (human + mouse RefSeq) | 10142 |
| Same-row F==R primer duplicates | 0 |
| ICLAC v14 Table 1 raw hits -> **confirmed `L2`** | 8 -> **1** |
| ICLAC v14 Table 2 confirmed | **0** |
| `statcheck` / %–fraction / OR·HR·RR CI math flags | **0 / 0 / 0** |

*(Note: Local R1 RefSeq BLAST DB covers human and mouse transcriptomes; rat RefSeq is not locally indexed on R1. Author roles in the 85 XMLs: 30 `corresponding_last`, 19 `co_corresponding`, 32 `middle`, 2 `first`, 2 `unknown`. OpenAlex API returned HTTP 429 during harvest; corpus was built from ORCID [174 works] + EuropePMC [103 ORCID / 208 Jinan aff / 334 fullname] + PubMed [176 Jinan PMIDs, 0 missing from union].)*

## 2. Verified Findings (0% False Positives)

| ID | Level | PMCID | Year | Role | Finding |
|---|---|---|---|---|---|
| `RRH-M2-01` | **`L2`** | `PMC11544174` | 2024 | `middle` | Uses **ICLAC v14 Table 1** misidentified cell line **`HEp-2`** (`ICLAC-00007`, `CVCL_1906`, HeLa-contaminated, no authentic stock) in RSV antiviral phosphorylation assays. |
| `RRH-M2-02` | **`L1`** | `PMC12248380` | 2025 | `middle` | Two wrong-target qPCR primer pairs: (a) **`GAPDH` reverse primer `GCAGCAGAACTTCCACTCGGT`** matches **`FOXC1`/`Foxc1` at 21/21 (0 mm)** (forward `GATCGAATTAAACCTTATCGTCGT`: 0 hits); (b) **`MMP2` F/R primers (`TGACTTTCTTGGATCGGGTCG` / `AAGCACCACATCAGATGACTG`) BOTH match `IMMP2L` at 21/21 (0 mm)** rather than `MMP2` (`BAP1`/`UFL1`/`VHL` shRNAs and `VHL` primers all match correctly at 0 mm). |
| `RRH-M2-03` | **`L1`** | `PMC11873647` | 2025 | `co_corresponding` | Standard **human U6 promoter forward sequencing primer (`GACTATCATATGCTTACCGT`)** is reported as the mouse `Ppp2ca` shRNA target sequence (0 hits in human/mouse RefSeq transcripts). |
| `RRH-M2-04` | `L0_review` | `PMC7415815` | 2020 | `corresponding_last` | `h-RNATES` (typo for `h-RANTES`/`CCL5`) forward primer `GGCACGCCTCGCTGTCATCCTCA` has 0 hits (<=4 mm) in human/mouse RefSeq transcripts; paired reverse primer `CTTGATGTGGGCACGGGGCAGTG` matches human `CCL5` at 23/23 (0 mm). |

## 3. Ruled-Out Candidates (Anti-Confirmation-Bias Controls)

- **`PMC7695705` (7,624 `no_hit_human_mouse` oligos)**: Non-mammalian **rice (*Oryza sativa*) phasiRNA** paper (*"Reproductive phasiRNAs regulate reprogramming of gene expression and meiotic progression in rice"*, `role=unknown`). All 9,876 ESM `.xlsx` sequences ruled out as plant/non-mammalian.
- **Remaining 16 non-mammalian / viral / genomic `no_hit_human_mouse` oligos**:
  - Chicken (*Gallus gallus*): `PMC10000874` (4), `PMC9444464` (4), `PMC4555138` (1) → SAFE.
  - Tea plant (*Camellia sinensis*): `PMC7081346` (2) → SAFE.
  - Viral (Influenza A NP / HSV-1 UL54): `PMC3511833` (2), `PMC10186316` (1) → SAFE.
  - Genomic ChIP-qPCR (`ESR2` promoter): `PMC11742680` (2) → SAFE.
- **Reversed 3'→5' DsiRNA orientation (`PMC8152680`, 3 oligos)**: When reversed to 5'→3', `hs.Ri.LPCAT3.13.1` and `.13.2` hit human `LPCAT3` at **27/27 (0 mm, minus strand)** and `mm.Ri.LPCAT3.13.1` hits mouse `Lpcat3` at **27/27 (0 mm, minus strand)** → SAFE.
- **ICLAC v14 false positives (7/8 raw hits ruled out)**: `HEK` inside `HEK 293T` (`PMC12119132`, `PMC12248380`); `McCoy` inside `McCoy's 5A` medium (`PMC12248380`, `PMC12254817`, `PMC13418051`, `PMC6604176`); `AKI` disease acronym (`PMC7596334`).

## 4. Attribution Summary

- **Core corresponding/co-corresponding findings**: **1 × `L1`** (`PMC11873647`, U6-F primer reported as `Ppp2ca` shRNA target) + 1 × `L0_review` (`PMC7415815`, `h-RNATES`/`CCL5` forward primer mismatch while reverse is 0 mm `CCL5`). **0 × `L2`** as corresponding author.
- **Middle-author findings**: **1 × `L2`** (`PMC11544174`, `HEp-2`) and **1 × `L1`** (`PMC12248380`, `GAPDH` reverse primer = `FOXC1`/`Foxc1` 0 mm).
- **Overall Modality 2 signal**: Very low / clean corresponding-author record across 85 JATS XMLs (49 corresponding/co-corresponding), with no `statcheck` or clinical/ML math anomalies.
