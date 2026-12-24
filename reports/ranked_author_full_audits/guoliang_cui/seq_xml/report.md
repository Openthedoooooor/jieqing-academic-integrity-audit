# Modality 2 Audit Report — Rank 104: Guoliang Cui (`崔国梁`)

- **ORCID**: `0000-0001-5559-7957` | **OpenAlex**: `A5037980406` | **Audit Date**: `2026-12-24`
- **Seed DOIs**: `10.1038/s41467-024-50341-w`, `10.1038/s42255-026-01462-7`
- **Overall Verdict**: **CLEAN** — **0 `L1`**, **0 `L2`** across **18/18** scanned OA PMC JATS XMLs (`100.0% CLEAN`) and **4** OA ESM CSV files (with **1 `L3`** informational note for DSMZ-sourced `BJAB`, ICLAC Table 2).

## 1. Exact Clean Denominators

| Metric | Count / Result |
|---|---:|
| Disambiguated career papers (after homonym purge) | 34 |
| Papers with PMCID | 20 |
| Full-text OA PMC JATS XMLs downloaded & scanned | 18 / 20 PMCIDs |
| Papers with downloaded OA ESM files | 1 (4 CSVs) |
| Table oligonucleotides extracted & BLASTed | 22 entries (9 unique seqs) — **9/9 exact 0-mm on-target** |
| Prose oligonucleotides extracted & BLASTed | 21 unique seqs — **14/14 targeting/control clean** + 7 cloning/ChIP/EMSA |
| Broken `F==R` primer pairs | **0** |
| ICLAC v14 register entries loaded | **608** (Table 1: 560, Table 2: 48) |
| Confirmed `L1` / `L2` violations | **0 / 0** |
| `statcheck` / fraction-% / OR-HR-RR CI mismatches | **0 / 0 / 0** |

## 2. Geography / Era & Authorship Role Split

| Era | Total Disambiguated | XML Scanned | L1 | L2 | L3 |
|---|---:|---:|---:|---:|---:|
| `USTC_China` | 5 | 3 | 0 | 0 | 0 |
| `Germany_China_collab` | 4 | 1 | 0 | 0 | 0 |
| `DKFZ_Germany` | 17 | 9 | 0 | 0 | 1 |
| `US_training` | 4 | 4 | 0 | 0 | 0 |
| `CAS_Shanghai_training` | 4 | 1 | 0 | 0 | 0 |

| Authorship Role | Total Disambiguated | XML Scanned | L1 | L2 | L3 |
|---|---:|---:|---:|---:|---:|
| `last_or_corresponding` | 20 | 8 | 0 | 0 | 0 |
| `second_last` | 1 | 1 | 0 | 0 | 0 |
| `first_author` | 4 | 1 | 0 | 0 | 0 |
| `middle_coauthor` | 9 | 8 | 0 | 0 | 1 |

## 3. Zero-FP Verification of Automated Alerts

### 3.1 Oligonucleotide BLAST (`blastn-short` vs R1 Human & Mouse RefSeq)
- **Table oligos (18 raw alerts -> 0 verified hits)**: All 18 raw alerts came from `PMC11113010` (*Cancer Cell* 2023 Key Resources Table, 9 unique sequences appearing in duplicate XML table wrappers). The vendor column (`Sigma` / `This study`) was parsed as the gene label. Direct BLAST inspection confirmed **9/9 unique sequences (100.0%)** are exact 0-mismatch on-target hits (`GAPDH`, `CD58`, `CMTM6`, `CD274`/PD-L1).
- **Prose oligos (21 unique seqs across 6 XMLs -> 0 verified hits)**:
  - `PMC10602850` (*Nat Immunol* 2023): 3/3 exact 0-mm human `GOT1` crRNAs.
  - `PMC11113010` (*Cancer Cell* 2023): 5/5 exact 0-mm (`CMTM6`, `CD58`, `CD274`); `gNT` non-targeting control `GTATTACTGATATTGGTGGG` has **0** human/mouse hits.
  - `PMC11258287` (*Nat Commun* 2024, seed): 2/2 exact 0-mm mouse `Myd88`; 1/1 XhoI cloning overhang primer.
  - `PMC3492795` (*IJBS* 2012): 2/2 exact 0-mm `mt-Nd2` (mtDNA), 2/2 exact 0-mm `Pecam1` (nDNA), 1/1 synthetic `DR-4` EMSA probe.
  - `PMC4270830` (*Immunity* 2014): 2/2 ChIP negative-control intergenic `X-region` primers (expected 0 transcript hits).
  - `PMC9273026` (*Immunity* 2021): 1/1 exact 0-mm mouse `Gpx4` 3' UTR, 1/1 NotI 5' cloning overhang primer.
- **Local RefSeq coverage note**: R1 holds local human (508,130 transcripts) and mouse (142,361 transcripts) RefSeq DBs; no local rat RefSeq DB is installed, and no rat oligonucleotides were present in the scanned corpus.

### 3.2 ICLAC v14 Scan (608 Entries -> 12 FPs Cleared, 1 `L3` Informational Note)
- **Cleared non-cell-line / citation FPs (12/13)**:
  - `183` (`ICLAC-00436`, 4 hits), `207` (`ICLAC-00162`, 2 hits): bibliography page/reference numbers.
  - `Parks` (`ICLAC-00444`, 2 hits), `Yamada` (`ICLAC-00445`, 1 hit): author surnames in references.
  - `C16` (`ICLAC-00296`, 2 hits): Bodipy C16 / C16 fatty acid lipid uptake probe (`PMC13493952`, `PMC9273026`).
  - `BEL-7402` (`ICLAC-00549`, 1 hit): cited in reference list only (`PMC3492795` Ref. 27), not used experimentally.
- **`L3` Informational Note (1/13)**:
  - `PMC11113010` (`10.1016/j.ccell.2023.08.008`, *Cancer Cell* 2023, `DKFZ_Germany`, `middle_coauthor`): Used `BJAB` (`ICLAC-00031`, **Table 2 — `authentic_stock_known`**), explicitly sourced directly from **DSMZ** (authentic German cell bank). **Not a misidentification defect (`L3` informational note only).**

### 3.3 Live Crossref Status Checks
- `10.1016/j.ccell.2023.08.008`: unretracted, `update-to=0`, `updated-by=0`.
- `10.1038/s41467-024-50341-w` (seed): unretracted, `update-to=0`, `updated-by=0`.
- `10.1038/s42255-026-01462-7` (seed): unretracted, `update-to=0`, `updated-by=0`.

## 4. Coverage Limitations & Calibrated Conclusion
- OpenAlex works endpoint returned `HTTP 429` during collection; corpus was anchored via EuropePMC ORCID (`0000-0001-5559-7957`) + name/topic disambiguation + PubMed E-utilities (34 disambiguated papers, 20 PMCIDs, 18 full-text XMLs scanned). Two older PMCIDs (`PMC3026720`, `PMC2788891`) returned metadata-only XML without full `<body>` text.
- Springer Nature landing pages returned `HTTP 502/503` during supplementary `.docx/.xlsx` discovery for 5 papers (`s41467-024-50341-w`, `s41423-024-01148-8`, `s41590-023-01636-5`, `s42255-026-01462-7`, `s41590-026-02755-5`); no anti-bot bypass was attempted. Therefore, supplementary `.xlsx/.docx` tables hosted solely on publisher servers outside EuropePMC/PMC remain outside this Modality 2 XML scan.
- **Conclusion**: Within all legally accessible OA PMC JATS XMLs and EuropePMC ESM files, **zero reproducible Modality 2 integrity anomalies (`0 L1`, `0 L2`)** were observed for Guoliang Cui.
