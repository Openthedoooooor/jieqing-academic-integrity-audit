# Full-Career Integrity Audit Report — R41 Yong Liu (刘勇)

## 1. Identity Disambiguation (Extreme Homonym Guardrail)
- **Canonical Name**: Yong Liu (刘勇)
- **ORCID**: `0000-0001-7771-4181`
- **OpenAlex ID**: `A5100371096` *(WARNING: OpenAlex conflates unrelated Yong Liu homonyms under this ID and stamps the ORCID onto the merged profile; we strictly ignored OpenAlex's author-level ORCID stamp and only accepted direct ORCID API / EuropePMC-ORCID / PubMed-ORCID links or WHU College of Life Sciences / SIBS CAS INS / UT Southwestern affiliations.)*
- **Total candidates screened**: `428`
- **Retained career papers**: **`145`** (`true_orcid_verified`: 127, `seed_doi`: 3, `whu_or_ins_life_sci_aff`: 14, `whu_or_ins_topic_match`: 1)
- **Purged homonyms**: **`283`** (`purged_oa_homonym_other_aff`: 174, `purged_non_life_sci_aff`: 101, `purged_no_anchor`: 6, `purged_nankai_homonym`: 2)
- **Notable homonym excluded**: `10.1038/s41467-025-60570-2` (*Nat Commun* 2025, Nankai University `[REDACTED_EMAIL]`, pos 10/10)
- **Authorship role breakdown (145 retained)**: `corresponding_last`: 26, `co_corresponding`: 15, `last_author`: 4, `first`: 6, `middle`: 92, `not_found`: 2

## 2. Official Notices Sweep (Crossref + PubMed)
- **Retractions**: **0**
- **Expressions of Concern**: **0**
- **Corrections / Errata**: **4 papers** (`10` raw Crossref/PubMed notice rows deduplicated across cross-references):
  1. `10.1093/lifemedi/lnaf027` (2025, *Life Medicine*, `co_corresponding`) → `ErratumIn` (`10.1093/lifemedi/lnag031`, Sep 2026)
  2. `10.1084/jem.20231395` (2024, *J Exp Med*, `middle`) → `Correction` / `ErratumIn` (`10.1084/jem.2023139511052025c`, Nov/Dec 2025)
  3. `10.1038/s41419-019-2039-6` (2019, *Cell Death Dis*, `co_corresponding`) → `Correction` (`10.1038/s41419-020-2346-y`, Feb 2020)
  4. `10.1152/ajpendo.00479.2011` (2012, *AJP Endocrinol Metab*, `middle`) → `ErratumIn` (Dec 2012)

## 3. Full-Career Legal OA Source Data Excel OOXML Audit
### Clean Denominators
| Stratum | `total_with_source_data` | `confirmed_l1` | `qualified_l2` | `audited_clean` |
|---|---:|---:|---:|---:|
| **Corresponding / Last** | **3** | **3** (100.0%) | 0 | 0 |
| **Middle author** | **7** | **3** (42.9%) | 0 | **4** (57.1%) |
| **Total** | **10** | **6** (60.0%) | **0** | **4** (40.0%) |

- **Newly discovered non-seed Excel L1s**: **0** (all 6 confirmed L1s were already present in the master ledger: 3 `corresponding_last` seeds + 3 `middle`-author collaborations).
- **Benign FP traps verified and ruled out**: `10.1038/s41556-024-01418-7` (`MOESM9::Fig.3` `affine_ratio_synthesis` hits were pixel-distance axes `Distance (pixel)` `0, 4.051, 5.063...`).

### Confirmed L1 Verbatim Cell-Level Proofs (All Re-Verified Directly in Raw OOXML)
#### A. Corresponding / Last Author Seeds (3/3 Confirmed L1)
1. **`10.1038/s41467-025-68276-1`** (*Nat Commun* 2026, `corresponding_last` 25/25, SEED)
   - `41467_2025_68276_MOESM4_ESM.xlsx::FIG.1d` (`<f>=0`, `exact_block_copy`, `log10P = -23.0`):
   - `S18:S30 == U18:U30` (13/13 consecutive weekly HFD body weights verbatim identical: `22.6, 23, 25, 25.2, 28, 29.8, 31.4, 35.1, 37.8, 39.8, 44.2, 46.3, 48.2`).
2. **`10.1038/s41556-024-01418-7`** (*Nat Cell Biol* 2024, `corresponding_last` 19/19, SEED)
   - `41556_2024_1418_MOESM19_ESM.xlsx::Extended data Fig.2` Panel `b` (`Pearson's R value (above threshold) | Ctrl`, `<f>=0`, `intra_col_block_copy`):
   - `S4:S9 == S17:S22` (`-0.5, -0.15, -0.06, -0.07, -0.09, -0.13`) and `S11:S16 == S24:S29` (`-0.13, -0.27, -0.34, -0.14, -0.2, -0.23`), duplicating 12/13 consecutive Ctrl samples while `Tg/SA/HS` columns remain distinct.
3. **`10.1038/s42255-022-00631-8`** (*Nat Metab* 2022, `corresponding_last` 23/23, SEED)
   - `42255_2022_631_MOESM18_ESM.xlsx::ED Fig. 1d` (`Activity_30oC`, `<f>=0`, `exact_block_copy`, `log10P = -49.7`):
   - `Ern1fl/fl`: `B4:B27 == H4:H27` (24/24 verbatim identical: `596.2, 318.6, 680.5, 243.8, 904.2, ..., 1883, 1848.6, 857.5`).
   - `Ern1AKO`: `L4:L27 == R4:R27` (24/24 verbatim identical: `1633.8, 1006.6, 288.5, 1510.8, 331.8, ..., 334.25, 873.8, 881.75`).

#### B. Middle-Author Prior Master-Ledger L1s (3/3 Confirmed L1)
4. **`10.1038/s41467-023-40571-9`** (*Nat Commun* 2023, `middle` 11/13)
   - `41467_2023_40571_MOESM4_ESM.xlsx::Supplementary Figure 4` (`Fig S4a`, `<f>=0`, `offset_tail_lock`, `log10P = -21.4`):
   - `10A/miR-204 EV-db/db`: `I3:I11 == G3:G11 + 1.000` (9/9 days `19.7->20.7 .. 46.57->47.57`), `H3:H8 == G3:G8 + 0.600` (6/6 days, 9/9 hundredths digits identical); `MCF-10A EV-db/db`: `C4:C8 == B4:B8 + 0.600` and `D4:D8 == B4:B8 + 0.300`.
5. **`10.1038/s41467-023-39713-w`** (*Nat Commun* 2023, `middle` 14/15)
   - `41467_2023_39713_MOESM4_ESM.xlsx` (30.49 MB full workbook, cross-sheet literal values):
   - `Fig.7` (`Fig 7j`) vs `Fig.9` (`Fig 9l`): `WT` control `B124:E128 == B115:E119` verbatim to 7 decimals (`Pgc1a`: `1.07023, 0.8589122, 1.1229, 1.078923`); `H1.2AKO` shuffled with leading-digit shifts preserving trailing decimals (`Pgc1a` `H127=1.7823 -> I118=2.7823 [+1.0]`, `Fasn` `H124=0.8612 -> I115=0.6612 [-0.2]`, `Acaca` `H125=0.149 -> I116=0.249 [+0.1]`, `Acly` `G126=0.199 -> H117=0.599 [+0.4]`, `Acox1` `G128=1.5792 -> H119=1.7792 [+0.2]`).
6. **`10.1038/s41586-021-04127-5`** (*Nature* 2021, `middle` 29/35)
   - `41586_2021_4127_MOESM20_ESM.xlsx::Extended Data Figure 9` (`extended data figure 9l`, HFD ITT, `<f>=0`, `exact_block_copy`, `log10P = -18.0`):
   - `IL-27p28f/f-HFD`: `B71:E75 == F71:I75` across all 5 timepoints (`0/30/60/90/120 min`, 20/20 cells verbatim identical, doubling `n=4` to `n=8`).

### Audited Clean Papers (4/4 Middle Author)
- `10.1038/s41586-026-11308-7` (2026, *Nature*, `middle`, 14 xlsx, `<f>=58`, 0 hits)
- `10.1038/s41388-024-02988-4` (2024, *Oncogene*, `middle`, 1 xlsx, `<f>=0`, 0 hits)
- `10.1002/advs.202204038` (2023, *Advanced Science*, `middle`, 2 xlsx, `<f>=0`, 0 hits)
- `10.1038/s41467-018-05309-y` (2018, *Nat Commun*, `middle`, 1 xlsx, `<f>=0`, 0 hits)
