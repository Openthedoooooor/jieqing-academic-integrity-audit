# Modality 1 Audit Report — Rank 85: Wei Xiong (熊伟, USTC)

- **ORCID**: `0000-0002-1585-3749` (USTC School of Life Sciences, 2013–present; NIH/NIAAA, 2006–2013)
- **OpenAlex**: `A5079895756` (note: OpenAlex works API returned HTTP 429 during harvest; full career anchored via ORCID Public API + EuropePMC + PubMed E-utilities + Crossref)
- **Seeds**: `10.1038/s41589-023-01528-7`, `10.1038/s41589-025-01984-3`

## 1. Career Disambiguation & Homonym Purge

| Metric | Count |
|---|---:|
| Total merged candidates (ORCID + EuropePMC + PubMed) | **113** |
| **Purged homonyms from candidate pool** | **51** |
| External EuropePMC homonym landscape — Tsinghua (`熊巍`) | 150 |
| External EuropePMC homonym landscape — CSU/Xiangya (`熊炜`) | 646 |
| **Clean verified total records** | **62** |
| Clean verified **primary articles** | **59** |
| Clean verified notice records in pool | 3 |

**Primary article roles (`n = 59`)**:
- `last/corresponding`: **18**
- `co-corresponding`: **18**
- `middle`: **18**
- `first`: **4**
- `unknown`: **1** (`10.2139/ssrn.6732483`, SSRN preprint from ORCID record)

**Purged homonym breakdown (`n = 51`)**: 43 manual strict non-bio/other-institution/other-`W. Xiong` purges (including USTC chemistry/physics/catalysis, Sun Yat-sen, Sichuan, HUST, SCUT), 2 USTC non-bio engineering, 1 USTC chemistry dept, 1 non-bio topic, 2 no-affiliation unverified, 1 Tsinghua (`熊巍`), 1 CSU (`熊炜`).

## 2. Official Notices Audit (Crossref + PubMed)

**4 affected primary papers** (1 Retraction, 0 Expressions of Concern, 4 Corrections/Errata):

| Type | Target DOI (Year) | Wei Xiong Role | Notice DOI / PMID | Summary |
|---|---|---|---|---|
| **Retraction** | `10.1016/j.bja.2019.06.024` (2019) | `middle` (7/9) | `10.1016/j.bja.2026.08.003` (PMID `42629136`) | *British Journal of Anaesthesia* retraction notice (2026 Sep). Verified USTC School of Life Sciences affiliation. |
| Author Correction | `10.1038/s41589-023-01528-7` (2024, seed) | `co-corresponding` (31/34) | `10.1038/s41589-024-01566-9` (PMID `38316917`) | NSFC grant number `32230046` amended in Acknowledgements. |
| Author Correction | `10.1038/s41589-023-01528-7` (2024, seed) | `co-corresponding` (31/34) | `10.1038/s41589-026-02146-9` (PMID `41588196`) | 2026 Sep: PAS staining image duplication in Fig. 6g (10×) with Extended Fig. 8a / Fig. 5a and Supplementary Fig. 7a (20×). Corrected. |
| Author Correction | `10.1038/s42255-022-00633-6` (2022) | `last/corresponding` (14/14) | `10.1038/s42255-026-01602-z` (PMID `42698003`) | 2026 Sep: Copy-paste errors in Fig. 4e, 4g, 5d, 8j Source Data & Fig. 4e panel; rounding in Fig. 2a/4e; AM630 → Trani label in Fig. 3e. Corrected. |
| Erratum | `10.1523/jneurosci.6347-11.2012` (2012) | `first` (1/7) | PubMed `ErratumIn` | NIAAA period erratum. |

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP)

- **Primary papers scanned**: **59**
- **Papers with legal OA Excel Source Data**: **9** (all Nature Portfolio)
- **Unique valid workbooks inspected**: **157** (`161` raw entries minus `4` duplicate failed PMC redirect stubs)
- **OOXML metadata / formula sweep**: **33** formulas (`0` anomalies), **0** comments (`0` suspicious), **0** hidden sheets, **0** constant-shift/ratio duplicates
- **Raw exact-duplicate hits**: **40** → **11 benign dismissed** + **2 verified uncorrected hit papers**

### Verified Uncorrected Hits (`n = 2` papers)

1. **`10.1038/s41589-025-01984-3`** (*Nature Chemical Biology*, 2026; PMID `40770448`; seed DOI; **`co-corresponding` 13/13**; live correction banner: **False**)
   - **`41589_2025_1984_MOESM4_ESM.xlsx` — `Fig.2h` (within-group duplicate replicate)**: Column `H2:H62` (Ctrl replicate #7) is an exact `60/60` non-zero (`61/61` rows incl. blank at `t=0`, `max_abs_diff = 0.0`) duplicate of column `B2:B62` (Ctrl replicate #1) to 15 significant digits (e.g., `69.9958282501043`, `96.8989875775253`, `91.1850477203738`, …, `127.8495`, `108.565`). Both columns sit under `R1: B="Ctrl"` (`B:J`).
   - **`41589_2025_1984_MOESM6_ESM.xlsx` — `Fig.4j` (cross-group duplicate cumulative distributions)**: `W2:W32` (`GABA intra-pipette`) == `AR2:AR32` (`LTP`) and `AD2:AD32` (`GABA intra-pipette`) == `AY2:AY32` (`LTP`), each `30/30` non-zero (`31/31` rows, `max_abs_diff = 0.0`). Additional same/cross-group mIPSC cumulative-probability duplicates appear in `MOESM6` (`Fig.4c`/`4d`), `MOESM12` (`ED Fig.5e`/`5g`), and `MOESM13` (`ED Fig.6b`/`6c`/`6e`).

2. **`10.1038/s42255-022-00688-5`** (*Nature Metabolism*, 2022; **`middle` author** — fair attribution; live correction banner: **False**)
   - **`42255_2022_688_MOESM7_ESM.xlsx` — `Fig. 2b` (cross-group duplicate spike-rate vector)**: `E4:E17` (under `Saline`, `C:H`) == `Q4:Q17` (under `CFA`, `J:R`), exact `14/14` non-zero match (`max_abs_diff = 0.0`): `[7.613333, 9.283333, 16.86333, 4.21, 3.703333, 8.93, 14.21, 4.716667, 3.96, 14.93, 4, 10.46667, 9.036667, 1.223333]`.

### Benign / Dismissed Raw Signals (`0% FP` Control)
- `10.1038/s41589-023-01528-7` (6 raw hits): serial dilution concentration X-axes (`RSL3`, `PAF`, `Erastin2` μM).
- `10.1038/s42255-021-00357-z` (1 raw hit): shared `GABA` X-axis variable across sheets `3l`, `3m`, `3n`.
- `10.1038/s41467-021-26723-9` (2 raw hits): `Fig.4c` RtTg dataset replotted in `Suppl.Fig.16c`.
- `10.1038/s41467-020-20624-z` (1 raw hit): WT positive control reused between `Fig.5a,b` and `Suppl.Fig.6`.
- `10.1038/s41589-025-01984-3` `MOESM8` (1 raw hit): `Fig.6i` `shALDH2` == `Fig.6j` `shALDH2` (same condition reused; conservatively dismissed).
