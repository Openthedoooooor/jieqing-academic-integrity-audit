# Modality 2 Forensics Audit: Primer/Oligo BLAST, ICLAC v14 & Clinical/ML Math
## Rank 74: Yun Zhang (张运) — Qilu Hospital of Shandong University (山东大学齐鲁医院)

- **ORCID**: `0000-0003-4432-6144` | **OpenAlex**: `A5100356854`
- **Audit Date**: 2026-12-24
- **Audit Scope**: Full-career legal OA PubMed/PMC disambiguation anchored strictly on ORCID + Qilu Hospital of Shandong University (Cardiology / Cardiovascular Remodeling), JATS XML + ESM `.docx/.xlsx` oligo BLAST (`human` + `mouse` + `rat` transcripts), ICLAC v14 Table 1 (`no_authentic_stock`, `560` entries), closed-form clinical `OR/HR/RR` vs 95% CI, `n/N (%)`, and `statcheck` checks.
- **Compliance**: 100% legal OA sources; zero internal server paths/hostnames/credentials; emails redacted (`[REDACTED_EMAIL]`).

---

## 1. Executive Summary & Clean Denominators

| Audit Dimension | Screened / Checked | Confirmed Flagged | Clean Denominator | Shared vs Independent of R6 Yuguo Chen |
|---|---:|---:|---:|---|
| **Career Disambiguation** | `697` candidate PMIDs | `391` homonyms purged | **`306` verified papers** | `19` shared / `287` independent |
| **Legal OA PMC JATS XML** | `168` OA PMCIDs | `0` download failures | **`168/168` XMLs** | `10` shared / `158` independent |
| **ESM Magic-Byte Harvest** | `88` candidates | `35` HTML stubs purged | **`26` valid ESM files** | `13 .docx` + `13 .xlsx` (Springer/Nature/BMC MOESM) |
| **Primer/Oligo BLAST** | `11` table-oligo papers (`232` rows, `231` unique oligos) | **`2` L1 papers (`3` units)** | **`9/11` table papers clean** | **`2/2` Independent of Yuguo Chen** |
| **ICLAC v14 Table 1 Scan** | `168` OA XMLs (`588` terms / `560` entries) | **`0` confirmed L2** | **`168/168` (100.0% clean)** | `4/4` raw alerts acquitted |
| **Clinical `OR/HR/RR` vs 95% CI** | `168` OA XMLs (`232` tables, `489` ratios) | **`3` papers (`2` L1 + `1` L2, `11` violations)** | **`165/168` (98.2% clean)** | **`2` Independent** (`PMC5843928`, `PMC12846773`) + **`1` Shared** (`PMC5085110`) |
| **Clinical `n/N (%)` & `statcheck`** | `6` fractions / `0` inline `t/F/chi2/r` | **`0` anomalies** | **`6/6` (100.0% clean)** | — |
| **FP-9 PubMed Notices** | `306` verified PMIDs | `1` Retracted, `0` EOC, `18` Errata | `287` unflagged | `PMID 27620491` retracted (Indep); `PMID 25384847` erratum (Shared) |

> [!NOTE]
> **Total Unique Flagged Papers (This Stream)**: **`5`** (`4` L1 + `1` L2) out of **`168`** legal OA XMLs (**`163/168 = 97.0%` clean**).
> - **Independent of R6 Yuguo Chen (`4` papers)**: `PMC10409771` (L1, seed), `PMC4814049` (L1, NEW), `PMC5843928` (L1, NEW), `PMC12846773` (L2 typo, NEW).
> - **Shared with R6 Yuguo Chen (`1` paper)**: `PMC5085110` (L1, Yun Zhang last/senior author `25/25`, Yuguo Chen middle co-author `17/25`).
> - **Other two known seeds (`PMC11166998` / `10.1038/s41467-024-49315-9` and `PMC11344041` / `10.1038/s41467-024-51030-4`, both shared with Yuguo Chen)**: **0 anomalies** detected in Modality 2.

---

## 2. Confirmed Primer / Oligo BLAST Findings (`2` L1 Papers — Both Independent of Yuguo Chen)

### 2.1 Re-Verified Seed Paper — `PMC10409771` (`10.1038/s41392-023-01560-y`, *Signal Transduct Target Ther* 2023)
- **Author Role**: Yun Zhang pos `14/15` (`ORCID 0000-0003-4432-6144` exact); **Independent of Yuguo Chen**.
- **FP-9 Status**: **UNRETRACTED** (Erratum `PMID 37666826`, `10.1038/s41392-023-01599-x`).
- **Source**: `41392_2023_1560_MOESM1_ESM.docx` Table 2 (`R15–R16`).
- **Finding (`WRONG_GENE_PAIR`, L1)**:
  - Declared **`mouse vcam1` (`Vcam1`)**: `F: GTGGCGGTTATGACTTCA` / `R: CTGCGGATGTTCTCAATCT`.
  - **Mouse Transcriptome BLAST (`-max_target_seqs 200`)**: **`0` hits** on `Vcam1`; **both primers bind `Mus musculus Col1a1` (`ENSMUST00000001547`, `0 mm / 0 mm`, exact `163 bp` amplicon, F=`plus`, R=`minus`)**.

### 2.2 NEW Discovery — `PMC4814049` (`10.1371/journal.pone.0152599`, *PLoS One* 2016)
- **Author Role**: Yun Zhang pos `16/18` (middle co-author); **Independent of Yuguo Chen**.
- **FP-9 Status**: **UNRETRACTED**.
- **Source**: Main-text JATS XML **Table 2** (`R01` & `R10`).
- **Finding (`RECIPROCAL_SWAPPED_PRIMER_ROWS`, L1)**:
  - **Row 1 declared `GAPDH`**: `F: CCGATGCCTTTCATCACCACC` / `R: CACCTTGAGGCAGTGAGCTTC` → hits human **`LGALS9` (Galectin-9, `ENST00000486774.1`, `0 mm / 0 mm`, exact `439 bp` amplicon)**.
  - **Row 10 declared `Galectin-9`**: `F: GGTGGTCTCCTCTGACTTCAACAG` / `R: GTTGCTGTAGCCAAATTCGTTGT` → hits human **`GAPDH` (`ENST00000619601.1`, `0 mm / 0 mm`, exact `127 bp` amplicon)**.

### 2.3 Verified BLAST Acquittals (`0%` False Positives)
- `PMC9729135` (`10.1007/s00018-022-04602-w`) `Homo-CCND2-176F/R`: Confirmed exact `0 mm` hits on `CCND2` (`ENST00000261254.8+` / `ENST00000675468.1-`) at `-max_target_seqs 200` (initial `CCND1`-only flag was a paralog truncation artifact at `-max_target_seqs 40`).
- `PMC4695004` (`10.18632/oncotarget.4748`) `GAPDH (mus)`: Confirmed exact `0 mm` hits on mouse `Gapdh` at `-max_target_seqs 200` (mouse Gapdh pseudogene truncation artifact).
- `PMC11880400` (`10.1038/s41467-025-57404-6`) `Lyz2-iCre-tF1/tF2`: Standard 3-primer Cre genotyping assay sharing one common forward primer (`AGTGCTGAAGTCCATAGATCGG`).

---

## 3. ICLAC v14 Table 1 Audit (`0` Confirmed L2 — `168/168` Clean)
All `4` raw alerts against `588` Table-1 terms (`560` `no_authentic_stock` entries) were manually inspected and **acquitted**:
- `PMC4351969`: `HEK 293` (authentic line) matched 3-letter alias `HEK`.
- `PMC5432350`: `Han Chinese in Beijing, CHB` (1000 Genomes population code) matched `CHB`.
- `PMC5503635`: `acute kidney injury (AKI)` (clinical syndrome) matched `AKI`.
- `PMC8040467`: `Human YAP` (gene symbol) matched `YAP`.

---

## 4. Confirmed Clinical `OR/HR/RR` vs 95% CI Findings (`3` Papers, `11` Violations)

### 4.1 NEW Discovery — `PMC5843928` (`10.1177/1470320316655037`, *JRAAS* 2016) — **L1, Independent of Yuguo Chen**
- **Author Role**: Yun Zhang pos `7/8` (middle co-author); **Unretracted**.
- **Body text & Table 4 (`ACE DD&KLK1 GG`)**: Reports **`OR = 4.93 (95% CI: 5.93–64.28)`** — point estimate **`4.93` is strictly below the lower 95% CI bound `5.93` (`gap = 1.00`)**.

### 4.2 Shared with R6 Yuguo Chen — `PMC5085110` (`10.18632/oncotarget.9358`, *Oncotarget* 2016) — **L1, Last/Senior Author (`25/25`)**
- **Author Role**: Yun Zhang **last/senior author (`25/25`)**; Yuguo Chen middle co-author (`17/25`); **Unretracted**.
- **Table 2**: **`9` severe log-scale `OR (95% CI)` asymmetries** (plus adjacent missing decimal `1.23 (1.10–152)`):
  - Extreme (`>= 3.5×`): `rs6450922` `1.18 (0.95–1.20)` (`12.90×`), `rs10941022` `1.01 (0.98–1.28)` (`7.86×`), `rs1833529` `1.38 (1.01–1.45)` (`6.31×`).
  - Severe (`2.2–3.5×`): `rs700926` `1.40 (1.08–1.51)` (`3.43×`), `rs976576` `1.02 (0.79–1.10)` (`3.38×`), `rs7715279` `1.20 (0.93–1.30)` (`3.18×`) & `1.23 (0.95–1.37)` (`2.40×`), `rs3792758` `1.61 (1.10–1.82)` (`3.11×`), `rs2270915` `1.51 (1.10–1.73)` (`2.33×`).

### 4.3 NEW Discovery — `PMC12846773` (`10.7150/thno.125363`, *Theranostics* 2026) — **L2 Typo, Last/Senior Author (`17/17`), Independent of Yuguo Chen**
- **Author Role**: Yun Zhang **last/senior author (`17/17`)**; **Unretracted**.
- **Table 3 (`LDL-C`)**: Reports `β = 0.114, SE = 0.077, Wald χ² = 2.205, P = 0.138, OR = 1.212 (0.964~1.304)`.
- **Closed-form check**: `exp(0.114) = 1.121`, `95% CI = [0.964, 1.303]` → benign **digit transposition typo (`1.121` → `1.212`)**, classified fairly as **`L2`**.

### 4.4 Clinical CI Acquittals (`3` Papers)
- `PMC10126338` Table 1: `median (IQR)`, not OR/HR/RR.
- `PMC12932843` Table 2: `median (Q1, Q3)`, not OR/HR/RR.
- `PMC11013112` Tables 3 & 5: linear regression `β (95% CI)`, symmetric on linear scale.

---

## 5. Prior Full-Career PubMed Notices (FP-9 Context)
- **`1` Retracted Publication**: `PMID 27620491` (*Biochem Biophys Res Commun.* 2016; `10.1016/j.bbrc.2016.08.167`, middle `9/11`, Independent of Yuguo Chen).
- **`0` Expressions of Concern**.
- **`18` Errata** (including BLAST seed `PMID 37553374` → Erratum `PMID 37666826` and R6-shared review `PMID 25384847`).
- **Coverage note**: `27` OA XMLs contained inline `5'-...-3'` sequences in body text (outside table-oligo counts).
