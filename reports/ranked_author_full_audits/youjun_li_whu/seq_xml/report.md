# Modality 2 Audit Report — Rank 137 (`overall_rank 139`): Youjun Li (李友军, WHU)

- **Institution**: College of Life Sciences / Medical Research Institute, Wuhan University
- **ORCID**: `0000-0003-0133-1277` | **OpenAlex**: `A5079847742`
- **Seeds**: `10.1002/advs.202403629` (*Advanced Science* 2024, `PMC11578309`) & `10.1038/s41467-024-50138-x` (*Nature Communications* 2024, `PMC11239938`)
- **Overall Modality 2 Verdict**: **0 L1 Critical / 3 L2 Major Papers (2016–2018 Historical ICLAC Cell-Line Use Only) / 0 Sequence Mismatches / 0 Math Errors / 0 Retractions**

## 1. Corpus & Strict Homonym Firewall

Anchored strictly on ORCID `0000-0003-0133-1277`, EuropePMC, and PubMed EFetch XML checking both `"Li, Youjun"` and `"Li, You-Jun"` across Wuhan University plus verified prior training/long-term collaborator era (Edward V. Prochownik lab, Children's Hospital of Pittsburgh, 2005–2010).

| Metric | Count |
|---|---:|
| PubMed candidate union (EuropePMC + PubMed ESearch) | 747 |
| Rejected homonyms / non-target authors | **704** |
| **Verified clean corpus** | **44** |
| Verified with PMCID | 26 |
| OA JATS XMLs downloaded & scanned (`0` parse errors) | **17** |
| AWS S3 `pmc-oa-opendata` ESM `.xlsx`/`.docx` files scanned | **16** (48,529 rows) |
| Retractions in clean corpus | **0** |
| Published Errata in clean corpus | **1** (`10.1016/j.celrep.2025.115586`, PMID `40220289`) |

- **Era split** (`n=44`): `pre-2016`: 12, `2016-2020`: 15, `2021-2026`: 17
- **Role split**: `last_corresponding`: 16, `last`: 15, `first`: 8, `middle`: 5
- **Major rejected homonyms**: Jilin University / Norman Bethune (`Fli-1`/anatomy), Affiliated Haikou Hospital (neurosurgery `METTL3`/`IGF2BP1`), Henan University of Science and Technology (agriculture/sweet potato), Xi'an Jiaotong University (brain dynamics/rTMS), Beijing Normal University (calcium/STIM1).
- **Seed & Corpus Notices**: Both 2024 seeds have **0** updates/retractions/corrections in Crossref. One non-seed `Published Erratum` (`10.1016/j.celrep.2025.115586`, PMID `40220289`) belongs to *Cell Reports* 2024 (`10.1016/j.celrep.2024.114962`, PMID `39522165`, `last_corresponding`).

## 2. Modality 2 Screening Summary (BLASTN-short + ESM + ICLAC v14 + Math/`statcheck`)

| Check | Result |
|---|---|
| Unique assayable oligos blasted (`human_transcripts` + `mouse_transcripts`) | **5,123** |
| Auto-matched claimed gene | 4,933 |
| Post-hoc matched official HGNC/MGI gene synonym | 97 |
| ChIP-qPCR promoter/VDRE primers segregated (post-hoc + auto) | 6 |
| **Confirmed L1/L2 primer/siRNA/shRNA/sgRNA sequence mismatches** | **0** |
| Minor L3 Excel label typos (exact 100% on-target sequence) | **6** (`ATOC4/6/8` → `ACOT4/6/8` in `PMC9905075`) |
| ICLAC v14 entries screened (`ref-list` excluded) | **608** (650 regex patterns) |
| **Confirmed L2 ICLAC Table-1 contaminated cell-line papers** | **3 papers (4 events, all 2016–2018 era)** |
| ICLAC raw hits rejected as false positives | **9** |
| `statcheck` / Clinical / ML math errors (`scipy=True`) | **0** |

## 3. Confirmed L2 Findings — Historical ICLAC v14 Table-1 Cell Lines (2016–2018 Era Only)

All 3 papers pre-date the `2021-2026` era (0 ICLAC uses in `2021-2026`, including both 2024 seeds). Because `BEL-7402` and `HL7702` (`L-02`) were widely used in Chinese HCC literature during 2016–2018 prior to stricter STR-authentication mandates, these represent **L2 major misidentified-line findings** (not fabrication/fraud).

| PMCID / DOI | Year / Role | ICLAC Cell Line | Registry ID / Contaminant | Evidence Context |
|---|---|---|---|---|
| `PMC4941324` (`10.18632/oncotarget.7653`) | 2016 / `last` | **`BEL-7402`** | `ICLAC-00549` (Table 1; HeLa / HCT 8) | Cultured and used in `miR screen` alongside HepG2, HeLa, FHCC98. |
| `PMC5550856` (`10.1038/cddis.2017.309`) | 2017 / `last` | **`BEL-7402`** & **`HL7702` (`L-02`)** | `ICLAC-00549` (HeLa/HCT 8) & `ICLAC-00575` (HeLa) | Total RNA extracted from `BEL-7402` and claimed normal hepatocyte `HL7702` for RT-qPCR comparison. |
| `PMC5924753` (`10.1038/s41419-018-0523-z`) | 2018 / `last_corresponding` | **`HL7702` (`L-02`)** | `ICLAC-00575` (Table 1; HeLa) | USP21-transduced `HL7702` used for Western blot, growth curves, and anchorage-independent growth assays. |

## 4. Adjudication of Rejected Raw Candidates (`0%` FP)

- **BLASTN-short (`109` raw candidates)**:
  - `97` exact official HGNC/MGI gene synonyms (`Acpt`→`ACP4`, `Daf2`→`CD55B`, `Dgcr14`→`ESS2`, `Ept1`→`SELENOI`, `Fam21`→`WASHC2`, `Fuk`→`FCSK`, `Ikbkap`→`ELP1`, `Ppap2c`→`PLPP2`, `Prkrir`→`THAP12`, `Prosc`→`PLPBP` in `PMC11239938` `MOESM4_ESM.xlsx`; `MEK2`→`MAP2K2` in `PMC5924753`).
  - `5` ChIP-qPCR promoter/VDRE primers (`Cq-ACOX1/VDRE1,2`, `Cq-EHH/VDRE1,2`, `Cq-SCP2/VDRE2` in `PMC9905075` `MOESM8_ESM.xlsx`; genomic coordinates present).
  - `1` parser artifact (`claimed='listed'` before `ACTG1`/`ACTB` control sequence in `PMC5924753`).
  - `6` **L3 cosmetic label typos** (`ATOC4/6/8` for `ACOT4/6/8` in `PMC9905075` `MOESM8_ESM.xlsx`; all 6 oligos are exact 100% on-target matches to human `ACOT4/6/8`).
- **ICLAC v14 (`9` rejected FPs)**: `YAP` (2×, Hippo protein), `HEK` (2×, `HEK-293T`), `McCoy` (1×, `McCoy's 5A` medium), `D-17` (1×, PLOS ID `PONE-D-17-10572`), `C16` (2×, `C16:0` ceramide/fatty acid), `ACC2` (1×, protein).

## 5. Limitations & Hygiene
- OpenAlex API returned transient errors in this run; corpus discovery relied on ORCID-anchored EuropePMC + PubMed EFetch XML (`747` candidate records).
- `9` of `26` PMCIDs failed EuropePMC XML download (5× HTTP 500, 4× ReadTimeout; no anti-bot bypass attempted). `17` full-text JATS XMLs + `16` AWS S3 ESM tables/docs (including both 2024 seeds' ESM `.xlsx` files) were completely audited.
- Bulky temporary files (`xmls/`, `esm/`, `*.fa`, `*.tsv`) cleaned up on R1 after extracting compact deliverables.
