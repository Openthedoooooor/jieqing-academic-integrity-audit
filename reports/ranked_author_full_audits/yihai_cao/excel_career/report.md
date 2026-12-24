# Modality 1 Audit Report — Rank 82: Yihai Cao (曹义海)

- **Institution**: Karolinska Institutet, Stockholm, Sweden (with extensive Mainland China collaborations)
- **ORCID**: `0000-0003-1308-0065` | **OpenAlex**: `A5073365279` (API 429 rate-limited; disambiguated via ORCID + EuropePMC + PubMed E-utilities + Crossref)
- **Audit Scope**: Career disambiguation (1997–2026), official notices (Retractions / EOCs / Errata), and legal OA Source Data Excel raw OOXML forensics.

## 1. Clean Career Denominator & Attribution Stratification

- Raw PubMed candidates fetched: **588**
- Homonyms / non-matches removed: **311** (`168` initial non-matches, `135` *Yang Cao* Karolinska epidemiologist, `1` *Yuli Cao*, `7` additional *Y Cao* Karolinska/Örebro epidemiology/GI/psychiatry papers)
- **Clean Yihai Cao career corpus**: **277 papers** (1997–2026; **170** with PMCID/OA; **53** `10.1038/` Nature Portfolio papers, **24** from 2019–2026)

| Dimension | Category | Count | Share |
|---|---|---:|---:|
| Geography | `Sweden_EU_only` | 143 | 51.6% |
| Geography | `Sweden_China_collab` | 108 | 39.0% |
| Geography | `other_intl` | 26 | 9.4% |
| Author Role | `last/corresponding` | 146 | 52.7% |
| Author Role | `middle` | 119 | 43.0% |
| Author Role | `co-corresponding` | 12 | 4.3% |

## 2. Official Notices Audit (PubMed XML + Crossref)

- DOIs checked via Crossref: **274** (+ 277 PubMed XML `<PublicationTypeList>` & `<CommentsCorrectionsList>`)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Published Author Corrections / Errata**: **9 distinct original papers** (`14` unique PMIDs / `24` notice records; 5 `Published Erratum` notice PMIDs paired with their originals):
  - `Sweden_EU_only` (`last/corresponding`): `PMID 9486976` (JCI 1998), `PMID 12730369` (PNAS 2003), `PMID 15192038` (Circ Res 2004), `PMID 15488757` (Cancer Cell 2004)
  - `Sweden_EU_only` (`middle`): `PMID 27457520` (Cancer Res 2016)
  - `Sweden_China_collab` (`last/corresponding`): `PMID 29305395` (J Exp Med 2018)
  - `Sweden_China_collab` (`middle`): `PMID 28622289` (Cell Death Differ 2017), `PMID 35760869` (Nat Metab 2022)
  - `other_intl` (`middle`): `PMID 24487586` (J Clin Invest 2014; erratum Dec 2025 `PMID 41321321`)

## 3. Legal OA Source Data Excel OOXML Forensics (0% FP)

- Candidate OA / Springer-Nature papers screened: **191** (`53` `10.1038/`, `7` `10.1186/`, `170` PMCID)
- Papers with legally harvested Excel Source Data: **8 papers**, **35 workbooks** (`.xlsx`: **34**, `.xls`: **1**; `xl/comments*.xml`: **0**)
- Attribution note: **2/2 Verified L1 Excel papers are `Sweden_China_collab`**; `0` verified L1 Excel hits in `Sweden_EU_only` (note: few pre-2019 `Sweden_EU_only` papers have Excel Source Data).

### Verified L1 Findings

1. **`PMID 37993438` / `PMC10665320` — `10.1038/s41467-023-43350-8` (*Nature Communications*, 2023)**
   - **Geography / Role**: `Sweden_China_collab` | `last/corresponding` | Live Erratum: **NO**
   - **Workbook**: `41467_2023_43350_MOESM4_ESM.xlsx` (`54` sheets; `core.xml` creator: `Takahiro Seki`, `lastModifiedBy`: `Administrator`)
   - **Raw XML `<f>` count**: `1` workbook-total (`sheet39!A1 = AVERAGE(R15:X15)`); **`0` formulas** in `Fig.5c`, `Fig.5d`, and `Fig.6f`.
   - **Re-verified known L1 (`Fig.6f`)**: `Data3` CA9 hypoxic area (`G6:H13`) fabricated from `Data2` cleaved-caspase-3+ apoptotic cells (`D6:E13`) via exact 4-decimal fractional offsets (`.8750` 8/8; `.1880` 7/8).
   - **Brand-new L1 expansion (`Fig.5c` — all 3 IHC panels!)**:
     - `Data2` Apoptotic Vehicle (`D6:D13`) → Mirabegron (`E6:E13`): **6/8 exact `.9975` offset** (`7/8` locked to `...975` / `...75`: R6 `-1.0025`, R7–R9 `+0.9975`, R10–R11 `+1.9975`, R12 `+2.8975`).
     - `Data2` Apoptotic Mirabegron (`E6:E13`) → `Data3` CA9 Vehicle (`G6:G13`): **6/8 exact `.9262` offset** (**8/8 locked to `...62`**: R7 `+64.9262`, R8 `+56.9262`, R9 `+61.9262`, R10 `+74.9262`, R11 `+64.9262`, R12 `+64.9262`, R6 `+60.7262`, R13 `+76.1562`).
     - `Data3` CA9 Vehicle (`G6:G13`) → Mirabegron (`H6:H13`): **6/8 exact `.3825` offset** (**8/8 locked to `...75`**: R7 `-8.6175`, R8 `-0.6175`, R9 `+4.3825`, R10 `-8.6175`, R11 `-18.6175`, R12 `-8.6175`, R6 `-1.4175`, R13 `-10.9575`).
     - `Data1` Ki67 (`A6:A13`, `B6:B13`): Mirabegron has **8/8 ending in exact 2-digit suffix `88`** at 6 decimal places; Vehicle has **7/8 ending in digit `4`** at 5 decimal places.
   - **Supplemental non-L1 observation (`Fig.5d`, `visWAT weight`)**: `D6:D13` (Vehicle) has 8/8 ending in `...667` and `E6:E13` (Mirabegron) has 8/8 ending in `...375` (0 formulas; possible constant mean-shift normalization — kept separate from L1 headline to enforce 0% FP).

2. **`PMID 40473608` / `PMC12141490` — `10.1038/s41467-025-60476-z` (*Nature Communications*, 2025)**
   - **Geography / Role**: `Sweden_China_collab` | `middle` (pos 15/17) | Live Erratum: **NO**
   - **Workbook**: `41467_2025_60476_MOESM4_ESM.xlsx` (`core.xml` creator: `Administrator`, `lastModifiedBy`: `曲明俐`)
   - **Raw XML `<f>` count**: `0` workbook-total; `0` in `Fig.6k`.
   - **Re-verified known L1 (`Fig.6k`)**: Seahorse OCR `AAV-Ucp2` replicate #3 (`H4:H15`) equals exact arithmetic midpoint `(F+G)/2` across **12/12 timepoints** (`n=2` inflated to `n=3`, leaving telltale 7th decimal `5` on odd-sum rows).

### Benign / Explained & Clean Workbooks (0% FP)

- **`PMID 36482111` (`10.1038/s42255-022-00697-4`, *Nat Metab* 2022, 9 workbooks)**: `BENIGN_EXPLAINED` — 31 raw anomalies verified as co-housed cage-averaged `food intake` (`2b`, `EF1b`, `Extended Figure3a`, 2–3 mice/cage) and `0.025 g` discrete pellet-increment traces (`2k`, `EF4h`).
- **`PMID 35760869` (`10.1038/s42255-022-00593-x`, *Nat Metab* 2022, 9 workbooks)**: `BENIGN_EXPLAINED` (single `...6667` terminal-digit lock in `Fig. 2i` = average of 3/6 observations; paper has published erratum `PMID 36076077`).
- **`PMID 35922508` (`10.1038/s41586-022-05030-3`, *Nature* 2022, 12 workbooks)**: `CLEAN` in Excel OOXML forensics (10/12 created by `Takahiro Seki`; `MOESM6` has `18` `<f>` formulas, others `0`).
- **`PMID 42860426` (`10.1038/s41392-026-02952-6`, *STTT* 2026, shared w/ R6 Yuguo Chen, 1 workbook)**: `CLEAN` in Excel OOXML forensics (`wb_f=0`, `creator='Microsoft Office User'`, `lastModifiedBy='Xu Jing'`).
- **`PMID 32709869` (`10.1038/s41467-020-17525-6`, *Nat Commun* 2020, 1 `.xlsx`)**: `CLEAN`.
- **`PMID 33547300` (`10.1038/s41467-021-21085-8`, *Nat Commun* 2021, 1 `.xls`)**: `CLEAN`.
