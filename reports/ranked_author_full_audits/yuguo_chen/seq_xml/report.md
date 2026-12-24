# Full-Career Legal OA Primer/Oligo BLAST & PMC JATS XML Forensics Audit
## Yuguo Chen (陈玉国) — Qilu Hospital of Shandong University (山东大学齐鲁医院)

- **Audit Date**: 2026-12-24
- **Audit Scope**: Full-career legal Open Access PubMed/Europe PMC disambiguation, PMC JATS XML + ESM supplementary oligo BLAST (`hm_refseq_rna` + `hg38 chrM`), Cellosaurus/ICLAC misidentified cell line scan, closed-form clinical `OR/HR/RR` vs 95% CI & `n/N (%)` audit, and live FP-9 PubMed/Crossref notice verification.
- **Compliance**: 100% legal OA sources; zero owner PII, zero internal server hostnames/ports/usernames, zero PDFs stored locally.

---

## 1. Executive Summary & Clean Denominators

| Audit Dimension | Screened / Checked | Confirmed Flagged | Clean Denominator | Notes |
|---|---:|---:|---:|---|
| **Career Disambiguation** | `338` candidate PMIDs | `9` homonyms purged | `329` verified papers | `166` legal OA PMCIDs (`166/166` XML downloaded, `0` failures) |
| **ESM Magic-Byte Harvest** | `175` raw + `55` MOESM | `173` HTML stubs purged | `56` valid ESM files | `54` Springer/Nature/BMC MOESM + `2` non-Springer valid files; `19` `.docx` checked |
| **Primer/Oligo BLAST** | `8` table-oligo papers (`156` rows, `204` unique oligos) | **`2` L1 papers (`3` units)** | `6/8` table papers clean | Both previously known (`PMC13342642` seed, `PMC7494909` companion) 100% re-verified; `0` new L1 BLAST papers in `.docx`/`.xlsx`/XML tables |
| **ICLAC v14 / Cellosaurus Scan** | `166` OA XMLs (`2,143` terms) | **`0` confirmed L2** | **`166/166` (100.0% clean)** | `13/13` raw hits acquitted (`12` `"2008"` year in refs via `OV2008`; `1` `L132` citation-only) |
| **Clinical `OR/HR/RR` vs 95% CI** | `166` OA XMLs (`244` tables, `438` strict ratios) | **`3` NEW papers (`10` violations)** | **`163/166` (98.2% clean)** | **`2` L1 last-author papers** (`PMC8457649`, `PMC5629992`) + **`1` L2 middle-author paper** (`PMC5085110`) |
| **Clinical `n/N (%)` Arithmetic** | `47` inline expressions | **`0` anomalies** | **`47/47` (100.0% clean)** | Strict rounding-interval tolerance |
| **Live FP-9 Career Notices** | `329` verified PMIDs | `1` Retracted, `1` EOC, `7` Errata | `320` unflagged | All `5` flagged papers below are **100% UNRETRACTED** |

> [!NOTE]
> **Fair Attribution & Calibrated Interpretation**: Of the `5` flagged unretracted papers (`4 L1 + 1 L2`) out of `166` legal OA XMLs (`161/166 = 97.0%` clean in this stream), Yuguo Chen is **last/senior or co-corresponding author on `3` L1 papers** (`PMC13342642`, `PMC8457649`, `PMC5629992`) and a **middle co-author on `1` L1 + `1` L2** (`PMC7494909`, `PMC5085110`). Without raw laboratory notebooks, primary regression outputs, and author responses, these findings represent **reproducible quantitative/sequence anomalies warranting verification and investigation**, not determinations of intent.

---

## 2. Re-Verified Primer / Oligo BLAST Findings (`2` L1 Papers, `3` Units)

### 2.1 Seed Paper — `PMC13342642` (`10.1038/s41419-026-08809-8`, *Cell Death & Disease* 2026)
- **Title**: *RNA-binding protein RCAN1.1L modulates ATF2 mRNA stability to promote mitochondrial fission in acute ischemic stroke.*
- **Author Role**: Yuguo Chen **pos `13/15` (co-corresponding)**; last author: Xiulian Sun.
- **FP-9 Status**: **UNRETRACTED** (PubMed `notice_refs=[]`; Crossref `updated_by=[]`).
- **Source**: `41419_2026_8809_MOESM1_ESM.docx` Table 2 (`R05–R08`).
- **Finding (`COPY_PASTE_WRONG_GENE_PAIR`, L1)**:
  - `Human ANT1` (`SLC25A4`, nuclear-encoded mitochondrial carrier): `F: ACGGGCTACTACAACCCTTC` / `R: ATGGTAGATGTGGCGGGTTT`
  - `Human mtND1` (`MT-ND1`, mitochondrial genome `chrM`): `F: ACGGGCTACTACAACCCTTC` / `R: ATGGTAGATGTGGCGGGTTT` — **100% verbatim copy-paste of adjacent row**.
  - **Direct `hg38` (`MT`/`chrM`, `16,569 bp`) Verification**: `F` binds **`+` strand `chrM:3434–3453` (`0 mm`)**; `R` binds **`-` strand `chrM:3490–3509` (`0 mm`)**; exact **`76 bp` amplicon in `MT-ND1`**.
  - **`hm_refseq_rna` Verification**: **`0` hits `<= 2 mm`** (does not target nuclear `SLC25A4`).

### 2.2 Companion Paper — `PMC7494909` (`10.1038/s41467-020-18379-8`, *Nature Communications* 2020)
- **Title**: *Intercalated disc protein Xinβ is required for Hippo-YAP signaling in the heart.*
- **Author Role**: Yuguo Chen **pos `17/19` (middle co-author)**; last author: Da-Zhi Wang.
- **FP-9 Status**: **UNRETRACTED** (PubMed `notice_refs=[]`; Crossref `updated_by=[]`).
- **Source**: `41467_2020_18379_MOESM4_ESM.docx` Table 4.
- **Finding 1 (`WRONG_GENE_PAIR`, L1)**:
  - Declared **`mCyclinA1` (`Ccna1`)** (`R30`): `F: GCCTTCACCATTCATGTGGAT` / `R: TTGCTCCGGGTAAAGAGACAG`
  - **RefSeq RNA Verification**: **`1` exact hit each on `Mus musculus` cyclin A2 (`Ccna2`), `ref|NM_009828.3|` (`0 mm / 0 mm`, `118 bp` amplicon)**. Zero hits on `Ccna1`.
- **Finding 2 (`CHIMERIC_COPY_PASTE_PAIR`, L1)**:
  - Declared **`mNppa`** (`R15`): `F: GGGTCTTCAGGAGGATCTGA` / `R: CCTCATCTTCTACCGGCATC`
  - `F` is a **100% verbatim copy-paste of adjacent `mAXL` Reverse primer (`R26`)**, hitting **`Mus musculus Axl` (`ref|NM_001190974.1|`, minus strand, `0 mm`)**.
  - `R` hits **`Mus musculus Nppa` (`ref|NM_008725.3|`, minus strand, `0 mm`)**. Both primers lie on the **minus strand of two different genes** — physically incapable of amplifying `Nppa`.
- **FP-7 Acquittals**: Other rows in the same table (`hXinβ→XIRP2`, `m/hYAP1→YAP1`, `mcTnT→TNNT2`, `mN-cadherin→CDH2`) and in `PMC9365697` (`Glut4→SLC2A4`, `Glut7→SLC2A7`, `Pgam2→PGAM2`, `Actin→ACTB`) were properly resolved as benign official aliases and acquitted.

---

## 3. Newly Discovered Closed-Form Clinical `OR/HR/RR` vs 95% CI Anomalies (`3` Papers, `10` Violations)

### 3.1 `PMC8457649` (`10.2147/idr.s322803`, *Infection and Drug Resistance* 2021) — **L1, Last/Senior Author (`14/14`)**
- **Title**: *High-Dose versus Standard-Dose Tigecycline Treatment of Secondary Bloodstream Infections Caused by Extensively Drug-Resistant Acinetobacter baumannii: An Observational Cohort Study.*
- **FP-9 Status**: **UNRETRACTED** (`notice_refs=[]`; Crossref `updated_by=[]`).
- **4 Impossible / Severely Asymmetric `HR (95% CI)` Values**:
  1. **Table 3 (`Age`)**: `HR = 1.10 (0.99–1.03), P = 0.067` → point estimate **`1.10` strictly outside `[0.99, 1.03]`**.
  2. **Table 3 (`Catheter-related`)**: `HR = 0.45 (1.11–1.82), P = 0.259` → point estimate **`0.45` strictly outside `[1.11, 1.82]`**.
  3. **Table 5 (`APACHE II score`, Multivariate)**: `HR = 1.12 (1.15–1.20), P = 0.001` → point estimate **`1.12` strictly outside `[1.15, 1.20]`**.
  4. **Table 5 (`Tigecycline MIC 1–2 mg/mL`, Univariate)**: `HR = 1.20 (0.86–4.64), P = 0.107` → severe log-CI asymmetry (`ln(1.20/0.86) = 0.333` vs `ln(4.64/1.20) = 1.352`; `min_gap_after_rounding = 1.004`, **`sym_ratio = 4.06×`**).

### 3.2 `PMC5629992` (`10.12659/msm.905206`, *Medical Science Monitor* 2017) — **L1, Last/Senior Author (`6/6`)**
- **Title**: *Aldehyde Dehydrogenase 2 (ALDH2) Glu504Lys Polymorphism Affects Collateral Circulation and Short-Term Prognosis of Acute Cerebral Infarction Patients.*
- **FP-9 Status**: **UNRETRACTED** on PubMed (`notice_refs=[]`; Crossref returned HTTP 429).
- **1 Impossible `OR (95% CI)` Value**:
  - Body text citing **Table 4** (`90-day mRS scores`): **`OR = 1.672, 95% CI = 0.501–0.600, P = 0.013`** → point estimate **`1.672` strictly above upper CI bound `0.600`**.

### 3.3 `PMC5085110` (`10.18632/oncotarget.9358`, *Oncotarget* 2016) — **L2, Middle Co-Author (`17/25`)**
- **Title**: *NPR-C gene polymorphism is associated with increased susceptibility to coronary artery disease in Chinese Han population: a multicenter study.*
- **Author Role**: Middle co-author (`17/25`); last author: Yun Zhang.
- **FP-9 Status**: **UNRETRACTED** (`notice_refs=[]`; Crossref `updated_by=[]`).
- **5 Severe Log-Scale `OR (95% CI)` Asymmetries in Table 2** (plus adjacent missing decimal `1.23 (1.10–152)`):
  - `rs700926` (`Re-Sichuan`): `1.40 (1.08–1.51)`, `sym_ratio = 3.43×`, `gap = 0.169`
  - `rs2270915` (`Rep-Sichuan`): `1.51 (1.10–1.73)`, `sym_ratio = 2.33×`, `gap = 0.167`
  - `rs3792758` (`Re-Sichuan`): `1.61 (1.10–1.82)`, `sym_ratio = 3.11×`, `gap = 0.245`
  - `rs7715279` (`Re-Shandong`): `1.20 (0.93–1.30)`, `sym_ratio = 3.18×`, `gap = 0.157`
  - `rs976576` (`Re-Sichuan`): `1.02 (0.79–1.10)`, `sym_ratio = 3.38×`, `gap = 0.159`

---

## 4. Prior Full-Career PubMed Notices (FP-9 Context, `329` Verified Papers)
- **`1` Retracted Publication**: `PMID 34527170` (*Oxid Med Cell Longev.* 2021; retracted Jan 2024, `doi:10.1155/2024/9869057`).
- **`1` Expression of Concern**: `PMID 26807981` (*PLoS One*; EOC Jul 2026, `doi:10.1371/journal.pone.0353814`).
- **`7` Original Articles with Published Errata**: `PMID 39931165`, `38439054`, `35354308`, `34381822`, `29981795`, `25384847`, `21958412`.

---

## 5. Coverage Note
- `12` OA XMLs contained inline `5'-...-3'` sequences in body text (`1–10` sequences per paper); non-table inline oligos outside `PMC13342642` were inventoried for completeness.
- All deliverables in this directory contain strictly compact summary JSONs and Markdown (`<25 KB` total), with zero raw PDFs, zero owner PII, and zero server credentials/hostnames.
