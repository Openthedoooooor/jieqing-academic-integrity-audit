# Full-Career Legal OA Primer/siRNA/sgRNA BLAST & PMC JATS XML Forensics Audit
## Rank #22 (Batch 5) — Lili Chen (陈莉莉)

- **ORCID**: `0000-0002-9965-8990` (`OpenAlex: A5100349900`)
- **Primary Affiliation**: Union Hospital, Tongji Medical College, Huazhong University of Science and Technology (Wuhan); moved 2025–2026 to Hospital of Stomatology, Guanghua School of Stomatology, Sun Yat-sen University (Guangzhou)
- **Audit Date**: `2026-12-24`
- **Protocol**: Strict 0% false positives; local fast `blastn-short` against `human_refseq_rna`, `mouse_refseq_rna`, `hg38` (incl. `chrM`), and `mm39` (incl. `chrM`) — zero bulk `nt` DB queries; full ICLAC v14 Table-1 body scan; closed-form `OR/HR/RR` table math audit; live Crossref/Europe PMC notice verification.

---

## 1. Executive Summary

| Metric | Count |
|---|---:|
| OpenAlex + PubMed merged unique candidates | 223 |
| Disambiguated career corpus (included / purged homonyms) | 219 / 4 |
| Papers with PMCID / valid legal OA PMC JATS XML downloaded | 96 / 85 |
| Raw oligo instances → unique sequences BLASTed | 135 → 129 |
| Review candidates manually adjudicated | 47 |
| **Confirmed Sequence-Target L1 Papers** | **3** (1 re-verified seed + **2 net-new**) |
| — Last / Senior author | **2** (`PMC13634475`, `PMC5645460`) |
| — Middle co-author | **1** (`PMC8844834`) |
| ICLAC v14 Table-1 entries scanned / true hits (`DEMOTE_TO_L2`) | 457 / **0** (7 raw numeric citation FPs ruled out) |
| Closed-form `OR/HR/RR` hard math errors / review flags | **0** / **0** |
| Live Crossref notices (85 OA DOIs) | 0 retractions, 0 EOCs, **5 corrections/errata** (+1 *Cancer Res* Editor's Note) |

**Disambiguation finding**: Lili Chen (`0000-0002-9965-8990`) transitioned in 2025–2026 from Wuhan Union Hospital (HUST) to Guanghua School of Stomatology, Sun Yat-sen University (Guangzhou), maintaining the same ORCID and core BMAL1/Osr2/orthodontics program. Two unrelated homonym collisions (`PMC12344173` Tengzhou oncology; `10.1118/1.4735917` radiation oncology abstract) plus two affiliation-less entries were purged.

---

## 2. Confirmed L1 Sequence-Target Findings (0% FP)

### 2.1 `[REVERIFIED SEED L1]` `10.1002/advs.77447` (`PMC13634475`, PMID `42829923`, *Advanced Science* 2026)
- **Authorship**: **Lili Chen = last author (12/12)**.
- **Claimed target**: Human **`IL12B`** (`p40` subunit; qRT-PCR reported alongside `IL1B` and `IL23` in macrophages).
- **Verified RefSeq alignment**:
  - Sense `GAGCCTTCTCTGCTCCCTGATA` (22 nt) → **22/22 (100%)** match to human **`IL23A`** (`NM_016584.3`, `p19` subunit, pos `495–516 +`).
  - Antisense `GACTGAGGCTTGGAATCTGCTG` (22 nt) → **22/22 (100%)** match to human **`IL23A`** (`NM_016584.3`, `p19` subunit, pos `615–594 −`).
  - **Actual amplicon**: **`121 bp` human `IL23A`** (`chr12`); zero hits to `IL12B` (`chr5`).
- **Live notice status**: `CLEAN`.

### 2.2 `[NET-NEW L1]` `10.1038/s41598-017-12919-x` (`PMC5645460`, PMID `29042658`, *Scientific Reports* 2017)
- **Authorship**: **Lili Chen = last author (9/9)**.
- **Claimed target**: Human **`α-SMA`** (alpha-smooth muscle actin, **`ACTA2`**, explicitly defined in text as *"alpha-smooth muscle actin (α-SMA) ... a known marker of myofibroblasts"* and quantified via qRT-PCR in dermal fibroblasts, Fig. 4A).
- **Verified RefSeq alignment**:
  - Forward `GCTACTCCTTCGTGACCACAG` (21 nt) → **21/21 (100%)** match to human **`ACTA1`** (`NM_001100.4`, skeletal muscle alpha-actin, pos `699–719 +`); `20/21` (95.2%) match to mouse `Acta1`.
  - Reverse `GCCGTCGCCATCTCGTTCT` (19 nt) → **19/19 (100%)** match to human **`ACTA1`** (`NM_001100.4`, skeletal muscle alpha-actin, pos `798–780 −`).
  - **Actual amplicon**: **`100 bp` human `ACTA1`** (skeletal muscle alpha-actin, `chr1`); **zero RefSeq hits** to `ACTA2` (`NM_001613.4`, `chr10`).
- **Live notice status**: **UNPATCHED** — Neither the 2018 Author Correction (`10.1038/s41598-018-24991-y` / `PMC5931573`, affiliation wording only) nor the 2021 Author Correction (`10.1038/s41598-021-82225-0` / `PMC7851382`, Fig. 3B/3D images) mentions or fixes the `α-SMA` primers.

### 2.3 `[NET-NEW L1 | CO-AUTHOR]` `10.1016/j.bioactmat.2021.10.042` (`PMC8844834`, *Bioactive Materials* 2021)
- **Authorship**: Lili Chen = middle co-author (**5/20**; attribution strictly noted — not first or corresponding author).
- **Claimed target**: **Mouse `TNF-α`** (`Tnf`).
- **Verified RefSeq alignment**:
  - Forward `CATCCTTGCGAGTGTCAGTGA` (21 nt) → **21/21 (100%)** match to mouse **`Eef2`** (`NM_007907.3`, eukaryotic translation elongation factor 2, pos `268–248 −`, `chr10`). Zero hits to `Tnf`.
  - Reverse `CCCTCACACTCAGATCATCTTCT` (23 nt) → **23/23 (100%)** match to mouse **`Tnf`** (`NM_013693.3`, pos `397–419 +`, same sense orientation as transcript, `chr17`).
  - **Actual amplicon**: **None** — physically incapable of amplifying mouse `Tnf`.
- **Live notice status**: `CLEAN`.

---

## 3. Benign Exclusions (42 of 47 Review Candidates Ruled Out)

- **On-target gene aliases**: `ELASTIN→ELN`, `N-Cadherin→CDH2`, `Cyclin-D1→CCND1`, `FSP-1→S100A4`, `VE-cad→CDH5`, `PD-L1→CD274`, `MCSF→CSF1`, `TRAP→ACP5`, `TGF-β1/β3→TGFB1/TGFB3`, `PCNA`, `Cola1→Col1a1` (1-character table typo), `Gzmb`.
- **Non-human / bacterial 16S rRNA/rDNA & FISH probes**: `PMC7525050` (*S. oralis*), `PMC9900488` (*F. nucleatum*), `PMC12098900` (bacterial FISH probe).
- **Viral TaqMan probe**: `PMC7645955` (SARS-CoV-2 `nCoV` ORF1ab/RdRp FAM–BHQ1 probe).
- **Cloning & shRNA constructs**: `PMC4509822` (PPRE deletion cloning primers with restriction-site tails), `PMC11107107` (57-nt shRNA hairpin containing exact 21/21 human `HTRA3` stem).

---

## 4. ICLAC v14, Closed-Form Math & Live Notice Record

- **ICLAC v14 Table-1 body scan**: 457 Table-1 entries scanned across all 85 OA XML bodies → 7 raw hits, **0 confirmed true hits** (all 7 were numeric bibliography/page numbers `222` and `183` matching cell-line synonyms).
- **Closed-form `OR/HR/RR` table math audit**: **0 hard math errors**, **0 review flags**.
- **Live notices (noteworthy cross-modal context)**:
  - `10.1038/s41598-017-12919-x` (`PMC5645460`): 2 Author Corrections (`10.1038/s41598-018-24991-y` affiliation; `10.1038/s41598-021-82225-0` Fig. 3B/3D images).
  - `10.1111/cpr.13474` (`PMC10542986`, prior Image Seed L1): Correction `10.1111/cpr.70084` (2025-06-20, Fig. 6H Vehicle/BX471 images).
  - `10.1111/cpr.12727` (`PMC6985652`): Correction `10.1111/cpr.70111` (2025-08-05, Fig. 6A/6G/S6C IHC images).
  - `10.1016/j.stemcr.2017.11.017` (`PMC5768965`): linked 2025 erratum/notice `10.1016/j.stemcr.2025.102541`.
  - `10.1158/0008-5472.can-25-3899` (*Cancer Research* 2025): Editor's Note flagged in full-career metadata (subscription paper, no OA XML).
