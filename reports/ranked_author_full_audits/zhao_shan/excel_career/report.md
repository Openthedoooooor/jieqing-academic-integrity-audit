# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel OOXML Audit: Zhao Shan (单昭)

- **Canonical Name**: Zhao Shan (`单昭`, verified on `ynu.edu.cn`; ORCID `given-names="Zhao"`, `family-name="Shan"`)
- **ORCID**: `0000-0001-5064-1023`
- **OpenAlex ID**: `A5077703539`
- **Institution**: Yunnan University (Center for Life Sciences, School of Life Sciences; prior: UTHealth Houston & Univ. of Colorado Denver)
- **Ranking Note**: Assigned prompt label Rank #88; `author_ranking_batches_of_5.csv` lists `overall_rank=89, batch_number=17`.

---

## 1. Career Disambiguation & Shared-Lab Split (`career_ledger.csv`)

| Metric | Count |
|---|---:|
| Raw merged candidate DOIs (ORCID + EuropePMC + PubMed) | 63 |
| Homonyms purged (unrelated HIV-1 integrase / spine / COF / urban land use, etc.) | 21 |
| **True disambiguated DOI records (2018–2026)** | **42** |
| — Peer-reviewed base articles / reviews | **16** |
| — `bioRxiv` preprints | 9 |
| — `eLife` version records (`.1`/`.2`/`.3`/`.4`) | 16 |
| — `eLife` reviewed preprint (`10.7554/elife.111041`) | 1 |

### Attribution Split (16 Peer-Reviewed Base Articles)

| Subset | Count | Roles (last / penult. / first / middle) |
|---|---:|---|
| **Shared with R28 Bin Qi (`祁斌`, `0000-0003-2261-1550`)** | **7** | 4 / 2 / 0 / 1 |
| **Independent of Bin Qi** | **9** | 4 / 0 / 4 / 1 |
| **Total peer-reviewed base articles** | **16** | **8 / 2 / 4 / 2** |

---

## 2. Official Notice Census (`official_notices.csv`)

- **Crossref checked**: `42 / 42` DOIs (+ `38` PubMed XML records `CommentsCorrectionsList` & `PublicationTypeList`).
- **Official Retractions**: **0**
- **Official Expressions of Concern (EOC)**: **0**
- **Official Author Corrections / Errata**: **1** (independent, pre-Yunnan):
  - `10.1002/hep.29733` (*Hepatology* 2018, **first author**, independent UTHealth Houston) → Correction **`10.1002/hep.30144`** (PMID `30117567`, *Hepatology* 2018 Aug;68(2):794).
- **Benign version / preprint links logged**: **97**.

---

## 3. Legal OA Source Data Excel OOXML Forensics (`excel_verdicts.json`)

**140 verified, valid OOXML `.xlsx` workbooks** (+ **1 legacy `.xls`**) totaling **`15,679` `<f>` formulas** across **10 papers** were harvested directly from legal OA publisher CDNs (`cdn.elifesciences.org`, `static-content.springer.com`, `journals.plos.org`) — including **6 `eLife` papers previously unaudited in Bin Qi's run** due to PMC HTML anti-bot stubs.

| DOI | Year | Journal | Shared w/ Bin Qi? | Zhao Shan Role | Valid `.xlsx` | Formulas | `kb6` | `mid` | `dup` | `fgap` | Verdict |
|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|
| `10.7554/elife.107023` | 2026 | *eLife* | Independent | `last` (16/16)* | 13 | 996 | 0 | 8 | 2 | 0 | **CONFIRMED_PRIORITY_L1_SEED_REVERIFIED_WITH_RATIONAL_LATTICE_NUANCE** |
| `10.1038/s41467-025-63712-8` | 2025 | *Nature Communications* | Shared (Qi) | `middle` (4/6) | 19 | 1,594 | 16 | 30 | 2 | 0 | **CONFIRMED_PRIORITY_L1_SEED_REVERIFIED_WITH_NUANCE** |
| `10.1371/journal.pbio.3003685` | 2026 | *PLOS Biology* | Shared (Qi) | `last` (11/11)* | 2 | 8,686 | 2 | 3 | 23 | 0 | **QUALIFIED_ALTERNATIVE_POSSIBLE** |
| `10.7554/elife.109206` | 2026 | *eLife* | Independent | `last` (6/6)* | 16 | 3,043 | 0 | 1 | 9 | 2 | **CLEAN_CONTROL** |
| `10.7554/elife.108646` | 2026 | *eLife* | Independent | `last` (9/9)* | 9 | 0 | 0 | 0 | 2 | 0 | **CLEAN_CONTROL** |
| `10.7554/elife.104028` | 2025 | *eLife* | Shared (Qi) | `penultimate` (7/8) | 21 | 234 | 11 | 27 | 11 | 0 | **CLEAN_CONTROL** |
| `10.7554/elife.92994` | 2024 | *eLife* | Shared (Qi) | `last` (4/4)* | 9 | 454 | 0 | 0 | 9 | 0 | **CLEAN_CONTROL** |
| `10.1038/s44321-026-00548-9` | 2026 | *EMBO Molecular Medicine* | Shared (Qi) | `last` (9/9)* | 34 | 75 | 4 | 1 | 5 | 0 | **CLEAN_CONTROL** |
| `10.1038/s41467-024-55013-3` | 2024 | *Nature Communications* | Shared (Qi) | `penultimate` (7/8)* | 15 | 597 | 1 | 0 | 0 | 0 | **CLEAN_CONTROL** |
| `10.7554/elife.68571` | 2021 | *eLife* | Independent | `first` (1/17) | 2 | 0 | 1 | 15 | 1 | 0 | **CLEAN_CONTROL** |

### Key Verbatim OOXML Verification & 0% FP Notes

1. **`10.7554/elife.107023` (Independent, last\*, L1 seed — CRITICAL RATIONAL-LATTICE DISCOVERY)**:
   - All `13/13` valid `.xlsx` workbooks harvested from `cdn.elifesciences.org`; workbook total `<f>` formulas = **`996`** (exact match to prior RT34 inventory).
   - **Fair-attribution nuance**: Every one of the 8 midpoint triplets in `elife-107023-fig2-data1-v1.xlsx::Figure 2B` (*"The percentage initial mass"*) is an **exact rational fraction (`100 × k / N`) to machine precision (`err <= 4.4×10⁻¹⁶`)**: e.g. Col D (`159/747, 164/747, 169/747`), Col F `Chi3l1-KpKO NCD` (`113/2328, 122/2328, 131/2328, 140/2328`), Col I (`748/2535, 776/2535, 804/2535`), Col L (`485/2160, 591/2160, 697/2160`). That reflects **FP-13 discrete mass-ratio lattice arithmetic**, not off-lattice fabrication.
   - `elife-107023-fig1-data1-v1.xlsx::Figure 1E == Figure 1F`: benign re-plotting of identical `GSE130970` `Chil1` cohort values by score.
2. **`10.1038/s41467-025-63712-8` (Shared w/ Bin Qi, middle 4/6, L1 seed)**:
   - **Attribution guardrail**: Zhao Shan is **middle author (4/6)**; R28 Bin Qi (`0000-0003-2261-1550`) is last/corresponding\*.
   - `19` valid `.xlsx`, `1,594` formulas (exact match to R28 audit). `MOESM4::SS vs NGM up!C2924 = 5.6789071745202504` matches `elife.104028::supp1::C610 = 5.67890717452025` identically, proving shared *C. elegans* RNA-seq dataset/pipeline provenance.
3. **`10.1371/journal.pbio.3003685` (Shared w/ Bin Qi, last 11/11, QUALIFIED seed)**:
   - Re-verified verbatim: `Fig.1E!E5:E10` (`LB`) == `Fig.2C!B5:B10` (`LB-K12`): `[21.708, 13.743, 21.239, 19.512, 19.978, 17.592]`, plus `S9B.Fig!N17:N24` exact `+1.00` drag-fill sequence `[22.27..29.27]`.
4. **All 7 Non-Seed, Non-Qualified Papers (`7/7 CLEAN_CONTROL`)**:
   - Newly audited `eLife` papers (`elife.109206`, `elife.108646`, `elife.104028`, `elife.92994`, `elife.68571`) plus `s44321-026-00548-9` and `s41467-024-55013-3` are all verified clean after ruling out rational fractions (`37/81`), MaxQuant peptide/coverage columns, pasted `2^-ddCt` values, and shared RNA-seq table values.
   - **New L1 Excel papers discovered beyond seeds**: **0**.
