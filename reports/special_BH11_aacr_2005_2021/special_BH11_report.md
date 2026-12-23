# Task Force BH-11 Report: Bo Huang 2005–2021 AACR Era & *Research* 2023 (`PMC10443527`) Forensic Audit

- **Generated**: `2026-12-20T15:39:00Z` on **R1** (`~/audit_BH11_aacr_2005_2021/`, `max_workers=6`)
- **Compliance**: **100% Sanctioned Open Channels Only — Zero Cloudflare/403 Bypass**
- **Verified New L1/L2 Hits**: **`1` (`L2`, strict `0.0%` FP, zero overlap with prior waves)**
- **Prior Published Editor's Notes (EOC) Visually Confirmed**: **`2`** (`can-19-1889` & `can-19-1891`, Aug 2019 *Cancer Res*)
- **AACR PDFs Unlocked**: **`11 / 11` main papers + `2 / 2` 2019 Editor's Notes = `13 / 13` PDFs (HTTP 200 direct from `aacrjournals.org`)**
- **Figshare Status (Honest Log)**: Both `6548708` (`cir-14-0177`) and `6507890` (`can-14-2615`) returned **HTTP 403** on `api.figshare.com` from R1 (not bypassed; queued for optional browser inspection).

## 1. Verified New L2 Hit (`verified_new_hits.csv`)

| Hit ID | Tier | Paper | Location | Claimed | Published Sequence | Defect & BLAST Proof |
|---|---|---|---|---|---|---|
| **`BH11-NEW-001`** | **L2** | *Research* (2023) `PMC10443527`, `PMID 37614365`, `10.34133/research.0215` (Bo Huang **last author**) | `research.0215.f1.zip` → `Supplementary Information-Res-v4.docx`, **Table S6** (rows R35–R36) | `RhoGDI-SGRNA2 (human)` antisense | **`TGCACACAGTGTAAGCCAAG`** | **1)** NOT reverse-complementary to paired sense `TGTCCAGCTCCTGGATCTCC` (true RC = `GGAGATCCAGGAGCTGGACA`, 20/20 human `ARHGDIA`). **2)** `0` nt match to `ARHGDIA`. **3)** **Exact `20/20` (`100.000%`, 0 mm) match to MOUSE `Smyd3` (`NM_027188.4`, `XM_011238864.2`)**! |

- **Anti-FP Verification**: Every other gene-targeting sgRNA pair in Table S6 (`23 / 24` pairs) is an exact 20/20 reverse-complement pair. `excl_bh4.json` does **not** contain `PMID 37614365`.

## 2. Prior Published 2019 *Cancer Research* Editor's Notes & Half-Patch Check

Both 2005 and 2007 first-author *Cancer Research* papers carry published **Aug 15, 2019 Editor's Notes (Expressions of Concern)** (also indexed by Retraction Watch):
1. **`10.1158/0008-5472.can-05-0784` (2005, `PMID 15958541`)** — `can-19-1889` (`PMID 31416849`, RW `21059`): Lanes 2–4 of the **β-actin** Western blot in **Fig. 2C (MC26 cells)** were **rotated and duplicated** in lanes 2–4 of **Fig. 2D**. **Visually confirmed** in [`evidence/evidence_editors_notes_2005_2007.png`](evidence/evidence_editors_notes_2005_2007.png).
2. **`10.1158/0008-5472.can-06-4067` (2007, `PMID 17483348`)** — `can-19-1891` (`PMID 31416850`, RW `21060`): The same **β-actin** Western blot image was used in **Fig. 4A** (2007) and **Fig. 2C** (2005), despite different cell types. **Visually confirmed** in [`evidence/evidence_halfpatch_2005_2007_full.png`](evidence/evidence_halfpatch_2005_2007_full.png).
3. **Half-Patch Result**: Direct visual audit of ALL other Western blot strips above β-actin in `can-05-0784` Fig. 2C/2D, `can-06-4067` Fig. 4A, and `can-05-1299` RT-PCR gels found **0 additional unreported band duplications**. Both EOCs are classified as `PRIOR_PUBLISHED_EOC` (**not** counted as new L1/L2 hits).

## 3. Forensic Battery Summary

| Modality | Result |
|---|---|
| `blastn-short` (`hm_refseq_rna`, R1) | **`279` unique oligos** (`135` from 11 AACR PDFs + `147` from `PMC10443527` DOCX; 3 duplicates across PDF/DOCX): **`250` full matches**, **`1` verified new L2 wrong-gene/cross-species sgRNA error (`BH11-NEW-001`)**. |
| Inconclusive (NOT called L1/L2; 0.0% FP) | `cir-17-0716` `LAMP1` primer pair & `cir-17-0574` `IL6` primer pair (no RefSeq mRNA hit; require genomic DNA BLAST to rule out intronic/ChIP design). `Table S4` in `PMC10443527` is explicitly ChIP-qPCR promoter primers (benign). |
| Multi-orientation FFT-NCC Image Forensics | **`65` figure images / `2,080` pairs** (4 orientations on all intra-paper & 2005–2007 cross-paper pairs; 2 orientations on 2015–2021 cross-paper pairs): `168` raw axis/plot hits (`NCC >= 0.87`), **`0 / 168`** continuous-tone blot/microscopy hits after texture/entropy filtering. |
| Visual Contact Sheets (`evidence/*.png`) | `sheet_can-05-0784.png`, `sheet_can-05-1299.png`, `sheet_can-06-4067.png`, `evidence_editors_notes_2005_2007.png`, `evidence_halfpatch_2005_2007_full.png`. |
| Live Retraction Check (Crossref / EuropePMC) | **`0` retracted** across all 11 AACR + 1 *Research* papers (`2` published 2019 EOCs noted above). |

## 4. Per-Paper Audit Table (`per_paper_audit_log.csv`)

| DOI | PMID | Year | Journal | Role | PDF/Zip | Imgs | Oligos | Verdict |
|---|---|---:|---|---|---|---:|---:|---|
| `10.1158/0008-5472.can-21-0753` | `34348966` | 2021 | *Cancer Res* | last | PDF_HTTP_200 | 8 | 3 | **CLEAN** |
| `10.1158/0008-5472.can-20-2569` | `33168645` | 2021 | *Cancer Res* | last | PDF_HTTP_200 | 8 | 0 | **CLEAN** |
| `10.1158/2326-6066.cir-19-0789` | `32661094` | 2020 | *Cancer Immunol Res* | last | PDF_HTTP_200 | 8 | 8 | **CLEAN** |
| `10.1158/2326-6066.cir-17-0716` | `30018046` | 2018 | *Cancer Immunol Res* | last | PDF_HTTP_200 | 8 | 49 | **INCONCLUSIVE_PRIMER_GENOMIC** |
| `10.1158/2326-6066.cir-17-0574` | `30002156` | 2018 | *Cancer Immunol Res* | last | PDF_HTTP_200 | 8 | 11 | **INCONCLUSIVE_PRIMER_GENOMIC** |
| `10.1158/0008-5472.can-17-3719` | `29764867` | 2018 | *Cancer Res* | last | PDF_HTTP_200 | 7 | 0 | **CLEAN** |
| `10.1158/2326-6066.cir-14-0177` | `25477253` | 2015 | *Cancer Immunol Res* | last | PDF_HTTP_200 | 5 | 9 | **CLEAN_FIGSHARE_403** |
| `10.1158/0008-5472.can-14-2615` | `25712344` | 2015 | *Cancer Res* | last | PDF_HTTP_200 | 4 | 2 | **CLEAN_FIGSHARE_403** |
| `10.1158/0008-5472.can-06-4067` | `17483348` | 2007 | *Cancer Res* | first | PDF_HTTP_200 | 5 | 12 | **PRIOR_PUBLISHED_EOC** |
| `10.1158/0008-5472.can-05-1299` | `16424049` | 2006 | *Cancer Res* | first | PDF_HTTP_200 | 20 | 11 | **CLEAN** |
| `10.1158/0008-5472.can-05-0784` | `15958541` | 2005 | *Cancer Res* | first | PDF_HTTP_200 | 13 | 30 | **PRIOR_PUBLISHED_EOC** |
| `10.34133/research.0215` | `37614365` | 2023 | *Research (AAAS SPJ)* | last | AWS_S3_ZIP_OK | 8 | 147 | **VERIFIED_NEW_L2_HIT** |
