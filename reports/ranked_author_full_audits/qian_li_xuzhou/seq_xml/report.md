# Modality 2 Audit Report: Rank 119 — Qian Li (李骞)

## 1. Verified Identity & Homonym Firewall
- **Official Name**: **Qian Li (李骞)** *(verified via official lab site `qianlilab.org`; NOT 李谦 / 李倩 / 李茜)*
- **ORCID**: `0000-0003-1300-3377` | **OpenAlex**: `A5100340653`
- **Primary Institution**: **Shanghai Jiao Tong University School of Medicine** (Dept. of Anatomy and Physiology, PI 2016–present; Harvard Medical School postdoc 2011–2016; IBCB CAS Ph.D. 2004–2009; USTC B.S. 2000–2004)
- **Verified Secondary/Joint Affiliation**: **Xuzhou Medical University** (Jiangsu Key Laboratory of Brain Disease and Bioinformation, Research Center for Biochemistry and Molecular Biology — joint affiliation on `10.1038/s41467-025-66051-w` [2025] and `10.1007/164_2026_820` [2026])
- **Seed Papers**:
  - `10.1038/s41467-021-23823-4` (*Nature Communications*, 2021, `PMID: 34145235`, `PMC8213717`, senior/last author)
  - `10.1038/s41467-025-66051-w` (*Nature Communications*, 2025, `PMID: 41387398`, `PMC12700886`, senior/last author)
- **Homonym Firewall Results**:
  - Raw EuropePMC hits: `Qian Li` + `Xuzhou Medical` = `47`; `Qian Li` + `Shanghai Jiao Tong` (raw) = `376`; `Qian Li` + `SJTU Anatomy & Physiology` = `32`.
  - Non-ORCID unique candidates screened via PubMed EFetch XML: **`51`**.
  - **Rejected Homonyms**: **`48`** (`45` from Xuzhou Medical — nursing, hypertension, autism, gestational weight gain, etc.; `3` from SJTU Anatomy & Physiology).
  - **Accepted Extra (Verified Institutional Affiliation)**: **`3`** (`10.1007/164_2026_820`, `10.1007/978-1-0716-4466-9_14`, `10.1016/j.cell.2025.12.018`).

## 2. Corpus Denominators, Era/Role Split & Live Status
- **Total Verified Papers**: **`41`** (`3` reviews, `38` primary/chapters)
- **Roles**: `first` = `5` | `senior_last` = `10` | `middle` = `24` | `unknown` = `2`
- **Eras**: `2008–2015` (early/PhD/postdoc) = `9` | `2016–2020` (early PI) = `6` | `2021–2026` (senior PI) = `26`
- **Live Crossref / PubMed Status**: **`0` retractions**, **`0` expressions of concern**, **`0` Crossref `updated-by` alerts**, **`1` routine erratum** (`10.1093/molbev/msac006`, `PMID: 35021231` → `ErratumIn PMID: 35640652`, *Mol Biol Evol* 2022;39(5):msac072).

## 3. Legal OA Harvest Coverage
- **PMC JATS XMLs**: **`18 / 20`** harvested (`15` via AWS S3 `pmc-oa-opendata`, `3` via EuropePMC `fullTextXML`). Unavailable (`2/20`): `PMC11449014` (2020 review) and `PMC2963385` (2010 JBC paper) — HTTP 500 on EuropePMC / HTTP 404 on S3.
- **OA ESM `.docx/.xlsx` Supplements**: **`37 / 37` (100%)** harvested via AWS S3 `pmc-oa-opendata` (note: `static-content.springer.com` returned HTTP 503 and EuropePMC `/bin/` returned HTTP 403).

## 4. Modality 2 Audit Summary (**0 L1 / 0 L2 / 1 L3 Info-Only**)

### A. Primer / siRNA / sgRNA BLAST (`blastn -task blastn-short -num_threads 4`)
- Extracted **`129` unique oligos** across `8` papers (`63` from JATS XML text + `66` from ESM `.docx/.xlsx`), BLASTed against local Ensembl `human_transcripts` and `mouse_transcripts` databases.
- **Confirmed L1/L2 targeting errors: `0`**.
  - **`PMC8760697`** (*J Exp Clin Cancer Res* 2022, `38` oligos): ALL `11` human qPCR primer pairs (`ACTR10`, `FAM32A`, `KCTD10`, `PCMT1`, `PSMD14`, `RBM8A`, `RIF1`, `TCEB1/ELOC`, `LAMB3`, `ITGB1`, `GAPDH`), ALL `7` targeting siRNAs (`PCMT1-1/2`, `KCTD10`, `ACTR10`, `LAMB3-1/2`, `FAK/PTK2`), and `sgRNA-PCMT1` are **100.0% exact full-length on-target matches**.
  - **`PMC12916324`** (*Mol Psychiatry* 2026, `5` oligos): `Phf6` qPCR F/R (`100.0%` exact mouse `Phf6`), `Phf6` gRNA (`19/23 = 100.0%`), `Gapdh` qPCR F/R (`100.0%` exact mouse `Gapdh`/pseudogenes).
  - **`PMC12700886`** (*Nature Commun* 2025, **Seed #2**, `6` oligos): `Olfr1507` sgRNA (`20/20 = 100.0%` exact mouse `Olfr1507`); `4` `Trim66` exon 2–10 KO sgRNAs target genomic exon/intron junctions; `1` reported 22 bp de novo insertion allele.
  - **`PMC8213717`** (*Nature Commun* 2021, **Seed #1**, `15` oligos): Genomic enhancer-targeting CRISPR sgRNAs (`TAAR enhancer 1 & 2`) and enhancer cloning primers with restriction overhangs (segregated).
  - **`PMC3800207`** (*Nature* 2013, `16` oligos): All RT-PCR/riboprobe primers (`Esp22`, `Esp15`, `Esp16`, `Esp6`, `Scgb2b27`, `Scgb2b7`, `Rab3d`) are **100.0% exact mouse on-target**.
  - **`PMC4704490`** (*Mol Syst Biol* 2015, `6` oligos): `Omp`/`Gap43` riboprobe primers are **100.0% exact mouse on-target**; `Taar7c-ps` targets a genomic pseudogene locus.
  - **`PMC6499762`** (*Brain Struct Funct* 2019, `8` oligos): Transgenic mouse genotyping primers (segregated).
  - **`PMC8051947`** (*eLife* 2021, `35` oligos): Non-mammalian (*C. elegans*) primers (segregated).

### B. ICLAC v14 Register (`608` entries, `617` normalized keys, `<ref-list>` excluded)
- Scanned **`25` documents** (`18` JATS XMLs + `7` `.docx` ESMs).
- **`21` raw hits → `0` confirmed L2/L3 hits** (`21/21` verified false positives: `ESP1` mouse pheromone, `HEK` substring of `HEK-293`, `Grey` color/anatomy word, `ACN` anterior cortical nucleus, `CaVe` author surname, `C13` ascaroside chain length, `McCoy` McCoy's 5A medium, `207` sample size `N=207`).

### C. Clinical/ML Math & `statcheck`
- **Inline `statcheck`**: `0` parseable inline test-statistic triples across `25` documents (`0` inconsistencies / `0` decision errors).
- **Clinical Cohort Table Math (`PMC11971419`, *Transl Psychiatry* 2025, ESM Tables S1 & S3)**: `36` `count (%)` cells audited against `N=207/1174` (S1) and `N=44/44` (S3). Complete variables (`Male`, `Stroke`, `Diabetes`, `Hypertension`) match exact header denominators to `0.1%`. Variables with partial missingness (`Illiterate`, `Married`, `Smoker`, `Drinker`, `MCI`) report systematically higher percentages consistent with valid-percent denominators (**L3 info-only minor reporting note**: missing-data denominators are not explicitly footnoted; no fabrication signal).

## 5. Overall Modality 2 Verdict
**CLEAN** — **`0` L1, `0` L2, `1` L3 info-only reporting note** across `41` homonym-firewalled papers (`18` OA JATS XMLs, `37` OA ESM `.docx/.xlsx` files, `129` BLASTed oligos, `608`-entry ICLAC v14 scan, and clinical table checks).
