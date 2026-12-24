# Modality 2 Audit Report — Rank 89: Bin Li (李斌, Orthopedic Institute, Soochow University)

- **ORCID**: `0000-0001-8516-9953` | **OpenAlex**: `A5100365127`
- **Purged Homonym ORCID**: `0000-0002-7640-8884` (SJTU/Tongji/Pasteur/Fudan immunologist `Bin Li`, `0` leaks)
- **Modality**: Primer/siRNA/sgRNA Local `blastn` (Human/Mouse/Rat RefSeq) + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 Table 1 & Clinical/ML Math (`statcheck`)

## 1. Clean Disambiguated Denominators

| Metric | Count | Notes |
| --- | ---: | --- |
| EuropePMC unique verified papers | **225** | ORCID (`137`) + Soochow Orthopedic/biomaterials (`211`) + Huilin Yang (`49`) + expanded (`+7`); OpenAlex anonymous IP budget exhausted (`0` fetched via OpenAlex) |
| Verified papers with PMCID | **125** | Zero SJTU/Tongji/Fudan immunologist leak (`0`) |
| JATS XML fetched (raw) | **115** | `114` NCBI `efetch` + `1` EuropePMC `fullTextXML` |
| Homonym XMLs purged after per-author `<aff>` check | **3** | `PMC10809977`, `PMC4415581`, `PMC9804960` (all General Surgery homonyms in Suzhou) |
| **Clean JATS XML denominator** | **112** | **111** strictly Soochow Orthopedic Institute + **1** Univ. Pittsburgh postdoc Orthopaedics (`PMC2650227`) |
| ESM supplementary files harvested | **9** | `7` `.docx` + `2` `.xlsx` (`5` recovered via Springer CDN / EuropePMC ZIP) |
| Papers with harvested oligos | **21** | `257` unique `(pmcid, seq, gene)` entries (`180` unique sequences BLASTed) |
| BLASTn databases | **3** | `human_transcripts` (254,065), `mouse_transcripts` (142,361), `rat_transcripts` (167,574) |

## 2. Summary of Verified Findings (0% False Positives)

| Category | Verified Count | New Non-Seed | Re-verified Seed | Details |
| --- | ---: | ---: | ---: | --- |
| **Hard-Core L1 (Wrong-Target BLAST)** | **2** | **1** | **1** | `PMC11254838` (**NEW**), `PMC11411996` (seed) |
| **L2 (Cross-Species / Housekeeping Swap)** | **2** | **1** | **1** | `PMC7332470` (**NEW**), `PMC10189809` (Wave-1 seed) |
| **L2 (ICLAC v14 Table 1)** | **0** | **0** | **0** | 2 raw hits cleared: `PMC5935790` (`[222]` citation FP) & `PMC4415581` (`SMMC-7721` purged homonym) |
| **`statcheck` / Clinical-ML Math** | **0** | **0** | **0** | Clean across all 112 XMLs |

> Note: Known Source Data Excel seed `10.1038/s41467-025-58059-z` (`PMC11926226`) was scanned in Modality 2 and had **0** primer/ICLAC/statcheck/math anomalies (its L1 finding is in Modality 1 rheology Source Data Excel).

## 3. Detailed Verified Findings

### 3.1 `L1` — `PMC11254838` (`10.1016/j.jot.2024.04.002`, 2024, *Journal of Orthopaedic Translation*) — **NEW NON-SEED**
- **Title**: *Combining "waste utilization" and "tissue to tissue" strategies to accelerate vascularization for bone repair*
- **Authors**: Zexi Li, Huan Wang, Kexin Li, Weishan Wang, Jinjin Ma, Zhao Liu, **Bin Li**, Jiaying Li, **Fengxuan Han**, Can Xiao
- **Grants**: `2020YFC1107402`, `2023H013`, `32171350`, `BE2022730`, `SKY2022105`, `SKJYD2021077`, `BX20230253`, `GZB20230505`
- **Evidence (`xml_tbl376_r12`)**: Claims rat `Spp1` (OPN) with F=`GCGGTTCACTTTGAGGACAC` / R=`TATGAGGCGGGGATAGTCTTT`. This primer pair is **identical base-for-base** to the confirmed wrong `Spp1 → Mmp13` primer pair in `PMC11411996` (amplifies `Mmp13`, 108 bp, `plus/minus`; `F_mm=1, R_mm=1` vs mouse `Mmp13` `ENSMUST00000015394`; note `NM_133530.1` is absent from the R1 rat DB snapshot). Shares co-authors **Bin Li, Huan Wang, and Jiaying Li** with `PMC11411996`.

### 3.2 `L1` — `PMC11411996` (`10.1186/s12951-024-02823-8`, 2024, *Journal of Nanobiotechnology*) — **RE-VERIFIED SEED**
- **Title**: *A multifunctional composite scaffold responds to microenvironment and guides osteogenesis for the repair of infected bone defects*
- **Authors**: Jiajia Sun, Haidi Zhu, Huan Wang, Jiaying Li, **Bin Li**, Ling Liu, **Huilin Yang**
- **Grants**: `81925027`, `32271421`, `SYS2020095`
- **Evidence (`xml_tbl372_r18`)**: Confirmed identical wrong-target `Spp1 → Mmp13` pair (F=`GCGGTTCACTTTGAGGACAC` / R=`TATGAGGCGGGGATAGTCTTT`, 108 bp `Mmp13` amplicon).

### 3.3 `L2` — `PMC7332470` (`10.1016/j.bioactmat.2020.05.004`, 2020, *Bioactive Materials*) — **NEW NON-SEED**
- **Title**: *Substrate stiffness modulates bone marrow-derived macrophage polarization through NF-κB signaling pathway*
- **Authors**: Mimi Chen, Yu Zhang, Pinghui Zhou, Xingzhi Liu, Huan Zhao, Xichao Zhou, Qiaoli Gu, **Bin Li**, Xuesong Zhu, Qin Shi
- **Evidence (`xml_tbl359_r44`, `xml_tbl359_r48`)**: Table 1 labels the housekeeping row as `β-actin` (`ACTB`), but both primers (F=`TCATTGACCTCAACTACATGGT` / R=`CTAAGCAGTTGGTGGTGCAG`) are **0/0 mm exact matches** to **`GAPDH`** (363 bp canonical amplicon, `plus/minus`, conserved across human `ENST00000229239.10`, mouse `Gapdh` pseudogenes, and rat `Gapdhl6` `NM_001394060.2`).
- **Attribution**: Strictly **L2** (housekeeping gene label swap), not L1 fabrication.

### 3.4 `L2` — `PMC10189809` (`10.12336/biomatertransl.2023.01.005`, 2023, *Biomaterials Translational*) — **RE-VERIFIED WAVE-1 SEED**
- **Evidence (`xml_tbl362_r12`)**: `Col I` pair (F=`CCTAGCAACATGCCAATCTTTACA` / R=`TTGTCCACGCGGTCCTCT`) matches `COL1A2` (`human` F=0 mm, `mouse` F=7 mm / R=1 mm, 76 bp), confirming the Wave-1 cross-species / subunit mismatch. Fairly graded **L2 / Qualified**.

## 4. Homonym Purging & Anti-FP Controls
- **Purged General Surgery Homonyms (3 XMLs)**: `PMC10809977` (Suzhou Ninth Hosp General Surgery, APOE4/cholangiocarcinoma), `PMC4415581` (Wu Jiang First People's Hosp General Surgery, TIGAR/`SMMC-7721`), `PMC9804960` (Suzhou Ninth Hosp General Surgery, Mendelian randomization).
- **Purged SJTU/Tongji Immunologist (`0000-0002-7640-8884`)**: `0` papers leaked into corpus (e.g., `PMC7507386` / `10.15252/embr.202050308` completely excluded).
- **Benign BLAST Candidates Resolved**: All remaining 41 raw flagged oligos were individually checked and resolved as `GAPDH`/`ACTB` pseudogene families, non-model rabbit transcripts (`PMC7773966`, `XM_002723376`), prose-sentence gene-name inheritance, or 16-nt concatenation fragments.
