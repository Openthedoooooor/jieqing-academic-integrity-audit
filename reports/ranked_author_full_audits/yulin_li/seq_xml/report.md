# Modality 2 Audit Report: Rank 87 — Yulin Li (李玉林)

- **ORCID**: `0000-0001-7909-0763`
- **OpenAlex**: `A5100413223` (note: OpenAlex API returned HTTP 429 during harvest; corpus anchored via ORCID + EuropePMC + PubMed)
- **Anchored Institution**: Beijing Anzhen Hospital, Capital Medical University / Beijing Institute of Heart, Lung and Blood Vessel Diseases (cardiovascular remodeling, Jie Du group)
- **Homonym Guardrail**: Strictly excluded Jilin University pathologist `Yulin Li` and ECUST biomaterials `Yulin Li` (`excluded_homonyms = 8`). Post-download XML affiliation audit confirmed **57/57 (100%)** scanned papers belong to Beijing Anzhen Hospital / Capital Medical University (`0` homonyms in XML).

## 1. Corpus & Clean Denominators

| Metric | Count |
|---|---|
| Raw unique records (ORCID + EuropePMC + PubMed) | 123 |
| Excluded homonyms / unanchored | 8 |
| Verified corpus total | 115 |
| Verified with PMCID | 61 |
| JATS XML downloaded & scanned | 57 (unavailable: 4, errata: 0) |
| ESM tabular/docx refs found | 57 |
| ESM files downloaded & scanned | 35 (30 `.xlsx`, 5 `.docx` across 9 papers; with oligos: 1) |
| Oligo sequences extracted & local `blastn` (`-num_threads 4`) | 66 total / 66 unique |
| Same-row `F == R` duplicates | 0 |
| ICLAC v14 Register loaded | 608 entries (Table 1: 560, Table 2: 48) |
| Confirmed **L1** (wrong-target primer) | **1** (`PMC3344835`) |
| Confirmed **L2** (ICLAC v14 Table-1 cell line) | **0** (1 raw token collision dismissed) |
| Confirmed **L3** (closed-form clinical math / CI error) | **1** (`PMC8185077`) |

## 2. Verified Findings

### 2.1 `YL-SEQ-01` — L1 Wrong-Target Primer (`PMC3344835`, *PLoS One*, 2012)
- **DOI**: `10.1371/journal.pone.0035144`
- **Title**: *Macrophage-Stimulated Cardiac Fibroblast Production of IL-6 Is Essential for TGF β/Smad Activation and Cardiac Fibrosis Induced by Angiotensin II*
- **Author Role**: Yulin Li, **author 2/8** (non-corresponding), Beijing An Zhen Hospital, Affiliated to Capital Medical University, Beijing Institute of Heart, Lung, and Blood Vessel Diseases.
- **Location**: Main text **Table 1** (*Primer sequence for Real time-PCR and RT-PCR*), row labeled **`GAPDH`**:
  - Forward: `5′-CCTGGAGAAACCTGCCAAGTATGA-3′` → 24/24 (0 mm) match to mouse `Gm6967`/`Gapdh` pseudogene (`ENSMUST00000182599`, plus strand).
  - **Reverse**: `5′-AAGCAGGAATGAGAAGAGGCTGAG-3′` → **24/24 (0 mm, 100.0%, minus strand) exact hit on mouse `Tnf` (`ENSMUST00000167924`)** — **NOT `Gapdh`**.
- **Assessment**: Confirmed wrong-gene primer error (isoforms, paralogs, and RC conventions ruled out). Likely a copy-paste/row-swap error pasting the `Tnf` reverse primer into the `GAPDH` row.

### 2.2 `YL-MATH-01` — L3 Closed-Form Clinical Math / Impossible 95% CI (`PMC8185077`, *Nature Communications*, 2021)
- **DOI**: `10.1038/s41467-021-23787-5`
- **Title**: *OPG/TRAIL ratio as a predictive biomarker of mortality in patients with type A acute aortic dissection*
- **Author Role**: Yulin Li, **corresponding author (14/14)**, Beijing Anzhen Hospital of Capital Medical University and Beijing Institute of Heart Lung and Blood Vessel Diseases.
- **Reported Quote (Results)**:
  > *"was an independent predictor of overall mortality (adjusted HR 3.23 [95% CI 2.12–4.91]), 30-day mortality (**adjusted HR 1.84 [95% CI 2.82–4.37]**), and post-30-day mortality (adjusted HR 8.27 [95% CI 2.19–31.27]; Fig. 3)."*
- **Assessment**: Point estimate **`1.84`** lies strictly below its own 95% CI **`[2.82–4.37]`**. Note that `sqrt(1.84 × 4.37) = 2.8357 ≈ 2.84`, which is strongly consistent with a typographical transposition of `1.84` and `2.82` (i.e., true value likely `HR 2.82 [95% CI 1.84–4.37]`). Flagged as **L3** pending author verification against Fig. 3 source data.

## 3. Dismissed Raw Alerts (Anti-False-Positive Controls)

- **`PMC12765950` (*Cell Reports Medicine*, 2025, `10.1016/j.xcrm.2025.102507`)** — ICLAC v14 raw alert `C16` (`ICLAC-00296`, HeLa): **Dismissed**. Context reads `LCAC C16 (0, 50, 100, and 150 μM)` — long-chain acylcarnitine C16 lipid metabolite, not a cell line.
- **`PMC3344835` (*PLoS One*, 2012)** — 6 gene-alias alerts (`α-SMA` → `Acta2` 0 mm; `collagen I` → `Col1a1` 0 mm; `18S` → `RN18S-RS5`): **Dismissed**.
- **`PMC11358155` (*Nature Cardiovascular Research*, 2024, `10.1038/s44161-023-00392-x`)** — `Supplementary Table 7` side-by-side layout caused `Fos` header to carry over onto `Apaf1`; 5 sequences without spliced mRNA hits (`Ifih1`, `Ifnb1`, `Apaf1`) are genomic/promoter ChIP-qPCR primers absent from RefSeq cDNA: **Dismissed**.

## 4. Limitations

- OpenAlex API returned HTTP 429 rate-limit during harvest; corpus was reliably built from ORCID (`17`), EuropePMC (`26` ORCID + `200` aff), and PubMed (`101` affiliation-anchored PMIDs).
- 4 of 61 verified PMCIDs had unavailable JATS XML; 22 of 57 ESM links (non-Springer publisher CDNs returning HTML) were not directly downloadable.
- Local BLAST databases cover human and mouse spliced RefSeq transcripts (`human_transcripts`, `mouse_transcripts`); ChIP/genomic promoter primers are not represented in cDNA libraries.
