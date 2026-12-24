# Rank 91: Xianjun Chen (陈显军) — Modality 2 Audit Report

- **Institution**: East China University of Science and Technology (ECUST)
- **ORCID**: `0000-0002-8475-332X` | **OpenAlex**: `A5089562099`
- **Seed DOIs**: `10.1038/s41467-023-37830-0` (PMC10105765, scanned, `co_corresponding`, shared with R86 Yi Yang); `10.1038/s41592-026-03061-6` (PMID 42014878, no PMCID/XML available yet, shared with R86 Yi Yang)
- **Overall Verdict**: **CLEAN** (`0` verified `L1`, `0` verified `L2`)

## 1. Corpus Disambiguation & R86 Yi Yang Overlap

| Metric | Count |
|---|---:|
| Raw unique candidates (ORCID + EuropePMC + PubMed) | 88 |
| Rejected homonyms | 28 |
| Disambiguated kept papers | **60** |
| Shared with Rank 86 (Yi Yang) — full corpus | 58 / 60 |
| Independent of Rank 86 (Yi Yang) — full corpus | 2 / 60 |
| OA PMC JATS XML eligible & scanned | **23 / 23** |
| Shared with Rank 86 (Yi Yang) — in scanned XMLs | 22 / 23 |
| Independent of Rank 86 (Yi Yang) — in scanned XMLs | 1 / 23 (`PMC11754654`, `10.1093/nar/gkae1209`, `corresponding_last`) |
| Biosensor / fluorescent RNA / optogenetics papers in XML | 20 / 23 |

**XML-refined authorship roles (23 scanned XMLs)**: `co_corresponding`: 3, `corresponding_last`: 1, `first`: 2, `middle`: 17

## 2. Clean Denominators Summary

| Sub-check | Scanned | Raw Alerts | Cleared FP | Verified Hits | Clean Rate |
|---|---:|---:|---:|---:|---:|
| Oligo / BLAST (`human_transcripts` + `mouse_transcripts`, `blastn-short`) | 23 XMLs + 13 `.xlsx` ESMs (`8` unique oligos) | 0 | 0 | **0** | **100.0%** |
| Same-row `F==R` duplicates | 1 oligo-bearing paper | 0 | 0 | **0** | **100.0%** |
| ICLAC v14 (`608` register entries loaded) | 23 XMLs | 9 (4 T1 + 5 T2) | 9 | **0** | **100.0%** |
| `statcheck` / fraction-pct / OR-HR-RR CI math | 23 XMLs | 0 | 0 | **0** | **100.0%** |

## 3. ESM Supplementary Extraction

- Office-format supplementary links found in XML: `22`
- Legal direct OA `.xlsx` files downloaded & scanned (Springer Nature CDN, 4 papers): **`13`** (`PMC10105765`: 1, `PMC11511665`: 10, `PMC12008190`: 1, `PMC7840992`: 1)
- Older NIHMS/publisher-only `.doc/.xls/.docx` files skipped (no legal direct OA copy): `9`

## 4. Oligo / BLAST Domain Classification

- Papers with sequence rows extracted: `1` (`PMC4824083`, `10.1093/nar/gkv1343`, 8 rows / 8 unique sequences)
- Classifications: `biosensor_or_aptamer`: 4, `cloning_or_vector`: 3, `biosensor_cloning_unlabeled`: 1
- Biological targeting oligos (human/mouse RT-qPCR/siRNA/shRNA/sgRNA) with wrong-gene swap, off-target defect, or `F==R` duplication: **0**

## 5. ICLAC v14 Raw-Alert Adjudication (9/9 Cleared as False Positives)

| PMCID | DOI | Tier | Matched Token | Registration ID | Verdict | Raw-Context Reason |
|---|---|---|---|---|---|---|
| `PMC11511665` | `10.1038/s41589-024-01633-1` | T1 | `McCoy` | `ICLAC-00079` | FP | FP: Author surname in bibliography (McCoy AJ, Phaser crystallographic software, Ref 42). |
| `PMC11754654` | `10.1093/nar/gkae1209` | T1 | `HBC` | `ICLAC-00024` | FP | FP: Fluorogenic chromophore dye chemical name ('HBC analogues' for SaFR/Pepper RNA aptamer). |
| `PMC7323873` | `10.1016/j.devcel.2020.02.017` | T1 | `G-11` | `ICLAC-00048` | FP | FP: Monoclonal antibody clone ID (Anti-FASN (G-11) Mouse mAb, Santa Cruz Cat# sc-48357). |
| `PMC7840992` | `10.1038/s41467-021-20913-1` | T1 | `HEK` | `ICLAC-00063` | FP | FP: Engineered HEK293 derivative abbreviation ('HEK FUR-Gluc-P2A-mINS cells'), not HeLa-contaminated ICLAC-00063 claim. |
| `PMC10560847` | `10.1016/j.cmet.2022.10.002` | T2 | `183` | `ICLAC-00436` | FP | FP: Journal volume number in bibliography ('Cell 183. 474.e17-489.e17'). |
| `PMC4427571` | `10.1016/j.cmet.2015.04.009` | T2 | `Yamada` | `ICLAC-00445` | FP | FP: Cited author surname ('Yamada et al., 2006'). |
| `PMC5333150` | `10.1038/srep43479` | T2 | `Yamada` | `ICLAC-00445` | FP | FP: Cited author surname ('Nagai T., Yamada S., ...'). |
| `PMC7840992` | `10.1038/s41467-021-20913-1` | T2 | `Yamada` | `ICLAC-00445` | FP | FP: Cited author surname ('Yamada M, Nagasaki SC, ...'). |
| `PMC9077360` | `10.1039/c7ra11347a` | T2 | `Yamada` | `ICLAC-00445` | FP | FP: Cited author surname ('Yamada K., Saito M., ...'). |

## 6. Per-Paper Audit Table (All 23 OA PMC JATS XMLs)

| PMCID | DOI | Year | Journal | Role | Shared w/ R86 | ESM `.xlsx` | Oligos | Raw ICLAC (T1/T2) | Math | Verdict |
|---|---|---:|---|---|---|---:|---:|---|---:|---|
| `PMC10029753` | `10.1021/acssynbio.2c00410` | 2023 | ACS Synth Biol | `co_corresponding` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC10105765` | `10.1038/s41467-023-37830-0` | 2023 | Nat Commun | `co_corresponding` | Yes | 1 | 0 | 0/0 | 0 | CLEAN |
| `PMC10264356` | `10.1038/s41421-023-00546-y` | 2023 | Cell Discov | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC10560847` | `10.1016/j.cmet.2022.10.002` | 2023 | Cell Metab | `middle` | Yes | 0 | 0 | 0/1 | 0 | CLEAN |
| `PMC11511665` | `10.1038/s41589-024-01633-1` | 2024 | Nat Chem Biol | `middle` | Yes | 10 | 0 | 1/0 | 0 | CLEAN |
| `PMC11754654` | `10.1093/nar/gkae1209` | 2025 | Nucleic Acids Res | `corresponding_last` | No | 0 | 0 | 1/0 | 0 | CLEAN |
| `PMC12008190` | `10.1038/s41467-025-58204-8` | 2025 | Nat Commun | `middle` | Yes | 1 | 0 | 0/0 | 0 | CLEAN |
| `PMC12019227` | `10.1093/jmcb/mjae037` | 2025 | J Mol Cell Biol | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC13570187` | `10.1002/ctm2.70828` | 2026 | Clin Transl Med | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC13841316` | `10.1016/j.synbio.2026.11.004` | 2027 | Synth Syst Biotechnol | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC4427571` | `10.1016/j.cmet.2015.04.009` | 2015 | Cell Metab | `middle` | Yes | 0 | 0 | 0/1 | 0 | CLEAN |
| `PMC4824083` | `10.1093/nar/gkv1343` | 2016 | Nucleic Acids Res | `first` | Yes | 0 | 8 | 0/0 | 0 | CLEAN |
| `PMC5129885` | `10.1038/cr.2016.74` | 2016 | Cell Res | `first` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC5333150` | `10.1038/srep43479` | 2017 | Sci Rep | `middle` | Yes | 0 | 0 | 0/1 | 0 | CLEAN |
| `PMC5555402` | `10.1038/nmeth.4306` | 2017 | Nat Methods | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC6714056` | `10.1038/s41596-018-0042-5` | 2018 | Nat Protoc | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC7102963` | `10.1093/nar/gkaa044` | 2020 | Nucleic Acids Res | `co_corresponding` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC7323873` | `10.1016/j.devcel.2020.02.017` | 2020 | Dev Cell | `middle` | Yes | 0 | 0 | 1/0 | 0 | CLEAN |
| `PMC7393259` | `10.1182/blood.2019003940` | 2020 | Blood | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC7564032` | `10.1016/j.apsb.2020.04.010` | 2020 | Acta Pharm Sin B | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
| `PMC7840992` | `10.1038/s41467-021-20913-1` | 2021 | Nat Commun | `middle` | Yes | 1 | 0 | 1/1 | 0 | CLEAN |
| `PMC9077360` | `10.1039/c7ra11347a` | 2018 | RSC Adv | `middle` | Yes | 0 | 0 | 0/1 | 0 | CLEAN |
| `PMC9574486` | `10.1002/ctm2.1078` | 2022 | Clin Transl Med | `middle` | Yes | 0 | 0 | 0/0 | 0 | CLEAN |
