# Modality 2 Audit Report — Rank 115: Keqiang Ye (`叶克强`)

- **Identifiers**: ORCID `0000-0002-7657-8154` · OpenAlex `A5073266870` · SIAT, CAS (China) & longtime Emory University School of Medicine (USA)
- **Modality**: Primer / shRNA / siRNA / sgRNA BLAST (human/mouse/rat RefSeq/GENCODE) + legal OA ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 (608 entries) & Clinical/ML Math (`statcheck`, fraction-pct, OR/HR/RR CI)
- **Coverage**: **197 / 197 (100.0%)** OA PMC JATS XMLs downloaded and scanned (from 265 unique disambiguated Europe PMC works); **17** oligo-bearing XML papers (**197** unique oligos BLASTed against human, mouse, and rat DBs); **4** legally accessible OA ESM files parsed (`1` EPMC `supplementaryFiles` + `3` Springer Nature OA ESMs; remaining PMC/publisher ESMs returned HTTP errors or non-oligo content).

---

## 1. Geography / Era & Authorship Role Denominators (197 Scanned XMLs)

| Dimension | Category | XMLs Scanned | Oligo Papers | Net-New L1 BLAST | Seed L1 BLAST | L2 ICLAC Table-1 | L2 Statcheck | L3 U-87 MG |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Geography / Era** | `Emory_US` | 132 | 9 | 0 | 0 | 3 | 1 | 10 |
| | `SIAT_CAS_China` | 34 | 5 | 0 | **1** (3 pairs) | 0 | 0 | 0 |
| | `US_China_collab` | 29 | 3 | 0 | 0 | 0 | 0 | 0 |
| | `Other_US_training` | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Role** | `corresponding_last` | 129 | 11 | 0 | **1** (3 pairs) | 1 | 1 | 10 |
| | `middle` | 66 | 6 | 0 | 0 | 2 | 0 | 0 |
| | `first` | 2 | 0 | 0 | 0 | 0 | 0 | 0 |

---

## 2. Clean Denominators (Exact)

- **Net-new BLAST (oligo-bearing papers excluding seed)**: **16 / 16 (100.0% CLEAN)**
- **All BLAST oligo-bearing papers (including seed)**: **16 / 17 (94.1% CLEAN)**
- **ICLAC v14 Table 1 (all XMLs)**: **194 / 197 (98.5% CLEAN)** — `SIAT_CAS_China`: **34 / 34 (100.0% CLEAN)**; `US_China_collab`: **29 / 29 (100.0% CLEAN)**; `Emory_US`: **129 / 132 (97.7% CLEAN)**
- **`statcheck` (decision-changing discrepancies)**: **196 / 197 (99.5% CLEAN)**
- **`fraction_pct_mismatch`**: **197 / 197 (100.0% CLEAN)**
- **`OR/HR/RR effect_outside_ci`**: **197 / 197 (100.0% CLEAN)**

---

## 3. Seed Re-Verification

1. **Seed #1 — `10.1016/j.isci.2026.117990` (`PMC13720683`, *iScience* 2026, `SIAT_CAS_China`, `corresponding_last`)** — **RE-CONFIRMED Priority Investigation (`L1`, 3 wrong-gene primer pairs)**; live Crossref `journal-article`, no erratum/retraction (`updated-by=[]`, `is-retracted=False`).
   - **`Adrb3`** (declared mouse): `CTTGCCTCTCCATTCCTGACATC` / `ATTCCGCACGACACACTTCACC` → **0/0 mm amplicon on mouse `Arfrp1`** (`ENSMUST00000048269`, 152 bp; F=23/23 `+`, R=22/22 `-`).
   - **`Glut4` (`Slc2a4`)** (declared mouse): `TTCCTGTGGAGCCTTGTCACCA` / `CTCCACCTTCTGTCTCTGCTCA` → **0/0 mm amplicon on mouse `Slc43a1`** (`ENSMUST00000111625`, 138 bp; F=22/22 `+`, R=22/22 `-`).
   - **`Adipoq`** (declared mouse): `TCTGCCTCAGTTTCTCTCGGCT` / `GTAATAGAGCCAGGGAACGAAGC` → **chimeric wrong-gene pair** (F=20/22, 2 mm on mouse `Tfeb`; R=23/23, 0 mm on mouse `Adipor1`).
   - Conservative notes: `Fh1`, `Pparg`, `Ppargc1a` (`Pgc1α`), `Ucp1`, `Dio2`, `Cdkn1a` (`p21`), `Cdkn2a` (`p16`), `Tnf` (`Tnfα`), `Il1b`, `Il6`, `Gapdh` are on-target; `Leptin` (R=23/23 `Lep`, F=17/21 `Lep`) and `Insr` (R=22/22 `Insr`, F=20/20 `Pcdhgb1` 1 mm) are kept conservative pending full genomic/primer-design inspection.
2. **Seed #2 — `10.1038/s41467-026-76209-9` (`PMC13562552`, *Nat Commun* 2026, `SIAT_CAS_China`, `corresponding_last`)** — **CLEAN on Modality 2** (7 inline sequences are mouse genomic DNA genotyping primers only; `41467_2026_76209_MOESM4_ESM.xlsx` has 0 oligo rows; seed flag is `Source Data Excel(1)` covered by Modality 1).

---

## 4. Net-New Verified `L2` Findings (0 Net-New `L1` BLAST)

### ICLAC v14 Table 1 (`no_authentic_stock`, undisclosed) — All `Emory_US`
| PMCID | DOI | Year | Journal | Era / Geo | Role | Cell Line | Actual Identity |
|---|---|---:|---|---|---|---|---|
| `PMC5871875` | `10.1021/acs.jmedchem.7b00228` | 2017 | *J Med Chem* | `Emory_US` | `corresponding_last` | `MDA-MB-435` (`CVCL_0417`) | M14 melanoma (used as "human breast cancer cell line") |
| `PMC4142084` | `10.1016/j.molcel.2014.06.020` | 2014 | *Mol Cell* | `Emory_US` | `middle` | `Tu-212` (`CVCL_4915`) | Synonymous T404/T406/Tu-138/Tu-158LN/Tu-159/Tu-182/Tu-212LN (donor unknown; Fig. S4C) |
| `PMC4628560` | `10.1038/ncb3255` | 2015 | *Nat Cell Biol* | `Emory_US` | `middle` | `Tu-212` (`CVCL_4915`) | Synonymous group (orthotopic xenograft) |

### `statcheck` Reporting Error (`L2`)
- **`PMC7814480`** (`10.1523/eneuro.0155-20.2020`, 2021, *eNeuro*, `Emory_US`, `corresponding_last`): text states `"significantly increased (ANOVA, F (3,12) = 21.86, p = 0.38)"`; exact two-sided recalculation gives **`p = 3.7e-5`** (`0.000037`). Consistent with a reporting typo (zero fabrication signal).

### Informational `L3` (ICLAC v14 Table 2 — Authentic Stock Known)
- **`U-87 MG` (`U87MG`, `CVCL_GP63`)**: 10 papers (all `Emory_US`, `corresponding_last`: `PMC1142212`, `PMC3103409`, `PMC3307261`, `PMC3733165`, `PMC4002615`, `PMC4401219`, `PMC4772155`, `PMC6286748`, `PMC7287278`, `PMC7579906`).

---

## 5. Rejected False Positives & Hygiene

- **Rejected FPs (6 categories)**: `PMC2810124` (`McCoy's 5A` medium), `PMC5871875` (`SGC7901` citation only), `PMC4401219` (`SF767` review article mention only), `PMC13720683` (`Pgc1α`/`Tnfα` Greek-letter alias normalization), `PMC13562552` (genomic genotyping primers), and benign context checks (`HEK293T`, `SH-SY5Y`, `PC12`, `DAPT`, media/gene symbols).
- **Hygiene**: Verified `0` server home-directory paths and `0` raw email addresses in all synced deliverables.

> *Calibrated forensic wording*: These findings reflect reproducible quantitative/sequence/cell-line-register anomalies and investigation priority tiers based on public open-access artifacts, not determinations of intent.
