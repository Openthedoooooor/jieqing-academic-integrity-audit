# Full-Career Integrity & Legal OA Source Data Excel Audit: Jihui Hao (郝继辉)

- **ORCID**: `0000-0002-1607-1730`
- **OpenAlex IDs (merged, same identity)**: `A5079537374` (primary), `A5121069028`, `A5140394560`, `A5157896379`
- **Institution**: Tianjin Medical University Cancer Institute and Hospital (`ROR: 0152hn881`)
- **Ranking Reference**: `overall_rank=18`, `batch_number=3` in [author_ranking_batches_of_5.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/author_ranking_batches_of_5.csv) (dispatched as Rank #17 / Batch 4)
- **Protocol**: Strict Zero-Homonym Disambiguation, 100% PubMed + Crossref Official Notice Census, Legal OA Source Data Excel OOXML Forensics (0% False Positives; zero PDFs)

---

## 1. Full-Career Disambiguation & Author Role Breakdown

| Metric | Value |
| :--- | ---: |
| Raw merged candidates (PubMed + OpenAlex cursor & page top-up) | **303** |
| Homonyms purged (non-TMUCIH / no ORCID / unverified) | **13** |
| **True disambiguated career corpus (`2003–2026`)** | **290** |
| Jihui Hao first author | 10 |
| Jihui Hao last author | 166 |
| Jihui Hao corresponding author | 130 |
| Confirmed L1 seed DOIs recovered | **4/4** (`3` Source Data Excel + `1` Image Forensics) |

> [!NOTE]
> OpenAlex cursor pagination initially capped `A5079537374` at 200 of 277 reported works. A page-based top-up recovered **60 additional valid papers** (0 homonyms purged), including the 2015 *Medical Oncology* retraction note (`10.1007/s12032-014-0436-3`).

---

## 2. Official Notice Census (Retractions / EOC / Corrections)

Across all **290** disambiguated career papers (218 Crossref DOI checks + full PubMed XML census), **17** records carried official-notice metadata flags, resolving to:

- **3 distinct RETRACTED papers** (all 3 with Jihui Hao as **last author**):
  1. **`10.1038/s41392-023-01478-5`** (*Signal Transduct Target Ther*, 2023, PMID `37443111`, PMC10344882, last author `17/17`) — Corrected `2024-01-05` (`10.1038/s41392-023-01721-z`), then **Retracted `2026-01-02`** (`10.1038/s41392-025-02561-9`, PMID `41484065`, PMC12764464).
  2. **`10.1016/j.canlet.2019.03.036`** (*Cancer Lett*, 2019, PMID `30922919`, last author) — **Retracted `2023-02-21`** (`10.1016/j.canlet.2023.216059`, PMID `36813650`).
  3. **`10.1007/s12032-014-0436-3`** (*Medical Oncology*, 2015, PMID `25572808`, last & corresponding author) — Retraction Note (*HIF-1 / microRNA185*).
- **5 distinct Erratum / Corrigendum pairs** (non-retracted):
  - `10.1021/acs.jmedchem.4c02116` / `5c01059` (*J Med Chem*, 2025, last & corr)
  - `10.1016/j.drup.2025.101252` / `101268` (*Drug Resist Updat*, 2025, last & corr)
  - `10.1021/acsnano.8b08823` / `0c00042` (*ACS Nano*, 2019/2020)
  - `10.1016/j.biomaterials.2014.12.028` / `2021.121296` (*Biomaterials*, 2015/2022, last & corr)
  - `10.18632/oncotarget.2948` / `27205` (*Oncotarget*, 2015/2019, last author)
- **0** Expressions of Concern (EOC).
- **1 benign preprint link excluded (0% FP)**: `10.1038/s41467-025-68099-0` carried `PM_CC:UpdateOf:39763887`, which PubMed `esummary` confirmed is its **bioRxiv preprint** (`2024 Dec 17`), NOT a correction/retraction.

---

## 3. Legal OA Source Data Excel Forensics (20 Papers, 67 `.xlsx` + 2 `.xls`)

### 3.1 Seed L1 Workbooks — All 3/3 Re-Verified Verbatim from Raw `xl/worksheets/*.xml`

| Paper DOI (Year, Journal) | Jihui Hao Role | Workbook / Sheet / Range | Verbatim XML Anomaly | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| `10.1038/s41467-025-67197-3` (2025, *Nat Commun*) | **Last & Corr** (`25/25`) | `41467_2025_67197_MOESM6_ESM.xlsx` · `Extended Fig.18` (`xl/worksheets/sheet23.xml`) · `C3:S6` | Massive clustered sequential keyboard-mash digits (`H3=5.6788999999999999E-2`, `R3=4.5678000000000003E-2`, `I4=0.62344999999999995`, `P4=0.57654000000000005`, `R4=0.54320999999999997`, `H5=1.9876499999999999`, `I5=1.6234500000000001`, `J5=1.8765400000000001`, `P5=1.3456699999999999`, `Q5=1.6789000000000001`, `R5=1.2345600000000001`, `H6=9.01234`, `I6=8.4567800000000002`, `J6=9.6789000000000005`, `P6=5.8765400000000003`, `R6=6.90123`) plus exact linear arithmetic progressions (`K4:N4` step `-0.0207`; `K5:N5` step `+0.0093`); **0 formulas**. | **CONFIRMED L1** |
| `10.1038/s41467-025-68099-0` (2025, *Nat Commun*) | **Co-Corr** (`25/26`; last: Shengyu Yang) | `41467_2025_68099_MOESM4_ESM.xlsx` · `Figure S4` (`xl/worksheets/sheet11.xml`) · `K54:Q57` | Exact bit-for-bit clone of **5 consecutive 8–9dp floats** between two distinct genes (`G6PD` `L56:Q56` == `PGLS` `L57:Q57`: `1`, `1.23849235`, `0.93823778400000002`, `1.2938291319999999`, `1.173823949`, `1.3982739230000001`); **0 formulas**. | **CONFIRMED L1** |
| `10.1038/s42003-026-09770-0` (2026, *Commun Biol*) | **Co-Corr** (`12/13`; last: Chao Yang) | `42003_2026_9770_MOESM4_ESM.xlsx` · `Figure S10` (`xl/worksheets/sheet17.xml`) `B29:L33` & `Figure S4` (`xl/worksheets/sheet11.xml`) `B47:P48` | Wall-to-wall 8–15-digit sequential keyboard-mash digits (`Figure S10` `r29`: `B29=0.912345678`, `C29=0.865432109`, `D29=0.987654321`, `F29=1.045678901`, `G29=1.198765432`, `H29=0.923456789`, `I29=0.854321098`; `Figure S4` `r47–r48`: `B47=0.0218765432987654`, `C47=0.0823456789012345`, `D47=0.00567890123456789`, `H47=0.132890123456789`); **0 formulas**. | **CONFIRMED L1** |

*(Note: The 4th confirmed seed L1, `10.1038/s41392-026-02641-4`, is an Image Forensics finding with 0 Excel workbooks.)*

### 3.2 New Non-Seed Findings & Clean Controls

- **New L1 Excel fabrication papers**: **0/16** unretracted non-seed OA Excel papers (and `0/1` retracted non-seed `10.1038/s41392-023-01478-5`, which contains only a public TCGA PAAD expression matrix).
- **New L2 Source Data Copy-Paste Column-Shift Error (1 paper; NOT intentional L1 fabrication)**:
  - **`10.1038/s41467-025-60495-w`** (*Nature Communications*, 2025, **Jihui Hao last & corresponding `17/17`**)
  - `41467_2025_60495_MOESM9_ESM.xlsx` · `S1` (`xl/worksheets/sheet7.xml`), `B40:B45` vs `J40:J45` (`Supple Figure 1J`):
    - `GAPDH-1#`..`GAPDH-6#` replicate 1 (`0.074932`, `0.110763`, `0.044776`, `0.244383`, `0.251556`, `0.024355`) is verbatim duplicated into `J40:J45` (`FOXA1-1#`..`FOXA1-6#` first column, shifted right by 1 column before the 3 genuine `FOXA1` replicates in `K40:M45`).
    - Fair attribution: **data-packaging / copy-paste misalignment error (L2)**, not intentional fabrication.
- **Benign false positives rigorously dismissed (0% FP)**:
  - `10.1038/s42003-026-09770-0` `Figure S9` `G69:G73` vs `Figure 6` `H3:H7`: legitimately the same `MYC-1 CC11A` (`A3A` & `he-A3F`) measurements plotted in both the heatmap and summary plot.
  - `10.1038/s41467-025-60495-w` `Figure 4B` `M-TR` vs `Figure 4C` `erPE7max`: same construct reused as baseline across two panels.
  - `10.1038/s41467-026-68409-0` `Figure 2A/2B` vs `Figure 3A/3B`: same clinical trial patient cohort used for KM curves and subgroup analysis.
  - `10.1038/s41467-025-67197-3` `Supplementary_Data_10.xlsx` (`SRRM2_MOUSE$$S875/S876/S882`): multi-phosphorylated peptide sharing one MS intensity.
- **Clean non-seed unretracted Excel controls**: **15/16** strictly clean (**16/16** free of L1 Excel fabrication).

---

## 4. Deliverables

- [career_ledger.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jihui_hao/excel_career/career_ledger.csv)
- [official_notices.csv](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jihui_hao/excel_career/official_notices.csv)
- [excel_verdicts.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jihui_hao/excel_career/excel_verdicts.json)
- [summary.json](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jihui_hao/excel_career/summary.json)
- [report.md](file:///d:/coding/论文审查/reports/ranked_author_full_audits/jihui_hao/excel_career/report.md)
