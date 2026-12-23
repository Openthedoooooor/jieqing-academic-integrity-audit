# Extra CAMS Full-Career BLAST & OA Image Forensics (`CAMS-EXTRA-1`)

- **Date (UTC):** `2026-12-23`
- **Protocol:** `REDTEAM_PROTOCOL.md` (0% FP, FP-1..FP-12 actively tested, 100% legal OA only, zero personal info/hostnames)
- **Scope:** Full disambiguated careers of **Pingping Li** (CAMS IMM), **Fang Hua** (CAMS IMM), **Ye Zhang** (CAMS IBMS), and **Yao Ma** (CAMS IMM).

## 1. Disambiguated Career & Screening Denominators

| PI (CAMS Institute) | Disambiguated Articles | Years | Last | PMCIDs | OA Papers Image-Screened (Figs) | Papers w/ Oligos BLASTed | Retractions / Errata |
|---|---:|---|---:|---:|---:|---:|---:|
| **Pingping Li** (IMM) | **68** | 2006–2026 | 11 | 39 | 32 (189) | 10 | 0 / 6 |
| **Fang Hua** (IMM) | **66** | 2008–2026 | 8 | 32 | 21 (139) | 6 | 1 (`19654875`) / 4 |
| **Ye Zhang** (IBMS, `0000-0002-3494-7206`) | **60** | 2004–2026 | 11 | 19 | 18 (79) | 5 | 0 / 0 |
| **Yao Ma** (IMM, `0000-0001-8752-0970`) | **18** | 2011–2026 | 1 | 4 | 4 (20) | 1 | 0 / 1 (`28075581`) |
| **Unique Union** | — | — | — | **88** | **69 (385)** | **19** | — |

## 2. Primer / siRNA / shRNA / sgRNA BLAST Verification (0% FP)

- **Extracted & BLASTed:** `2,844` unique `(PMCID, sequence)` pairs (`2,829` unique sequences) from all **88** harvested PMC JATS XMLs + OA supplementary tables (`xlsx`, `docx`, `pdf`, `csv/tsv/txt`) against local `hm_refseq_rna` + `hg38`/`chrM`/`HBV` (`blastn-short`, 4 threads).
- **Clean / FP-7 Resolved:** **`2,841 / 2,844` (99.89%)**:
  - `1,342` exact full-length RefSeq RNA matches (`EXACT_REFSEQ_RNA_MATCH`)
  - `47` near-exact 1–2 nt mismatch/isoform/overhang matches (`FP-7`)
  - `28` hg38 genomic/intronic/ChIP/genotyping matches (`FP-7`: 20 ChIP/geno + 8 gDNA)
  - `1,382` `PMC12145428` (`MOESM3` Ye Zhang 2025) BbsI sgRNA cloning oligos (`5'-CACCG/AAAC` overhangs) + 2 BamHI/SalI cloning primers (`FP-7`)
  - `12` `PMC8887470` (Ye Zhang) BbsI PRMT1 sgRNA cloning oligos + `control1/2` (`FP-7`)
  - `15` `PMC3276442` (Ye Zhang) mouse `nanog`/`oct3/4` ChIP promoter primers (`FP-7`)
  - `11` `PMC10289017` (Pingping Li) **rat** (`Rattus norvegicus`, 57 rat mentions) primers (`FP-7`)
  - `2` `PMC5925395` (Fang Hua, Pingping Li) **rat** `Irs-1`/`Il-6` primers (80 rat mentions, `FP-7`)
  - `2` `PMC10859387` (Pingping Li) universal scramble siRNA NC pair (`TTCTCCGAACGTGTCACGTTT` / `ACGTGACACGTTCGGAGAATT`, `FP-7`)
- **Qualified Pending `mm39` Check (Not L1):** Only **3** mouse primers (2 in `PMC6915745` Fang Hua `Trib3`; 1 in `PMC10957989` Pingping Li `Serca2 all`) lacked an exact human/mouse RefSeq RNA or `hg38` hit and are held for mouse `mm39` isoform/gDNA verification.
- **Confirmed L1 BLAST Defects:** **`0`**.

## 3. OA Image Forensics (69 Papers, 385 Legal OA Figures)

- Harvested **390** high-resolution OA figures across **69/88** unique PMCIDs via AWS S3 `pmc-oa-opendata` (385 passed size/dimension filter for ORB+RANSAC+NCC CV screening).
- **30** raw pairs passed `NCC >= 0.78`; **all top 20 plates** were rendered with Inferno `|diff| x3` maps to [plates/](file:///d:/coding/论文审查/reports/cams_full_career_audits/extra_cams_blast_img/plates/) and **visually inspected via `read_file`**:
  - **20 / 20 acquitted as benign FP-8** (online-color vs print-BW duplicates, shared schematic/chemical icons, repeated x-axis/DAPI/LC3/MALDI headers, distinct bar charts, distinct Western blots).
  - **Key Caption Verification — `plate_10_PMC4000217_cross_figure.jpg` (`10.1371/journal.pone.0095684`, Pingping Li middle 6/10):** Identical MARS-depleted control serum 2-DE gel (`NCC=0.8923`, 72 inliers) appears in **Fig. 1B** (demonstrating MARS serum depletion vs whole serum) and **Fig. 2A** (representative MARS-depleted control serum gel). Legitimate same-sample reference reuse — **acquitted (`FP-8`)**.
- **Confirmed L1 Image Duplications:** **`0`**.

## 4. Bottom Line
The strong L1 integrity signals in **Pingping Li**, **Fang Hua**, **Ye Zhang**, and **Yao Ma** remain driven by the **previously verified Source Data Excel anomalies** (`CAMS-PL-1` & `CAMS-YZ-1`), NOT by primer/RNAi BLAST fabrication or undisclosed OA image duplication. Zero new false positives were introduced.
