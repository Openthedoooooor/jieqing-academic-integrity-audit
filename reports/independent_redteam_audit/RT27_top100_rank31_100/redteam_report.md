# RT-27 Red Team Report: Hostile Cross-Examination of Top-100 Ranks 31–100 & 7 M11/M12 XML Table Clones

- **Scope**: All **70 / 70** papers in Top-100 Ranks `#31–#100` (`ADV-2` & `ADV-3`) + all **7 / 7** `method_M11`/`method_M12` HTML/XML table-clone papers mislabeled as `Source Data Excel` (+ clarification of the 4 extra rows swept into RT-24's "11" regex count).
- **Live API Coverage (R2)**: **77 / 77** PubMed E-utilities `efetch` XML (`0` hallucinated DOIs, **`0` live retractions**), **76 / 77** Crossref API (`#77` rate-limited HTTP 429 on retry), **1** live EOC (`#36`), **13** live Errata/Correction notices (all verified).
- **Raw Artifact Coverage (R2)**: **70** cached ESM directories inventoried; **33** targeted raw OOXML workbook checks (**31/33** reproduced to exact cells/values); **7 / 7** M11/M12 raw NCBI PMC JATS XMLs fetched and parsed.

## 1. Verdict Summary — Top-100 Ranks 31–100 (`n = 70`)

| RT-27 Verdict | Ranks 31–60 | Ranks 61–100 | Total (31–100) | % |
|---|---:|---:|---:|---:|
| `CONFIRMED_PRIORITY_L1` | 19 | 23 | **42** | **60.0%** |
| `QUALIFIED_L1_ALT_POSSIBLE` | 8 | 9 | **17** | **24.3%** |
| `NON_MAINLAND_LEAK` (**NEW!**) | 1 | 4 | **5** | **7.1%** |
| `ALREADY_CORRECTED_OR_EOC` | 1 | 2 | **3** | **4.3%** |
| `RETRACT_CLAIM_FP` (**+1 NEW!**) | 1 | 1 | **2** | **2.9%** |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | 0 | 1 | **1** | **1.4%** |
| **Total** | **30** | **40** | **70** | **100.0%** |

## 2. Critical New Findings (Missed by Both ADV-2 & ADV-3)

### 2.1 NEW False Positive Caught: `#87` (`10.1038/s42255-025-01379-7`, *Nature Metabolism* 2025) — **FP-4**
- **Prior AI claim**: "Fig. 3g: 9/9 rows exact 16-digit IEEE-754 midpoints (`field1==mean==(field2+field3)/2`)".
- **Raw OOXML proof (`MOESM9::Fig. 3g`)**: `Sham`, `MCAO-3d`, and `MCAO-7d` are all `0`. The 9 non-zero values in `MCAO-14d/30d/90d` (`697.3599, 710.2739, 761.9302, 774.8443, 826.5006, 942.7272, 981.4695`) are **EXACT integer multiples (`54, 55, 59, 60, 64, 73, 76`) of `12.91407249424106` (= `1 / 0.0774349 mm²` field-area normalization)**! The prior script hit `(0 + 2x)/2 == x` across `0` baselines and mistook discrete cell counts/mm² for synthetic midpoints.
- **Verdict**: **`RETRACT_CLAIM_FP`** (joins **`#54`** `10.1038/s41467-024-45101-9`, independently re-confirmed as `FP-2` shared `0 min` UV-vis baseline `597/597` vs `0/597` at `5 min`).

### 2.2 FIVE `NON_MAINLAND_LEAK` Papers Inside Top-100 Ranks 31–100 (**FP-10**)
Live PubMed XML authorship check caught **5 papers** NOT led by Mainland China institutions (all 5 missed by ADV-2/ADV-3):
1. **`#34` `10.1038/s41556-020-0485-0`** (*NCB* 2020): First Yi Lu (**UC Berkeley**), last/corr **Kunxin Luo (UC Berkeley, `kluo@berkeley.edu`)**; only #2 has secondary Xiamen Univ affil. Raw `18/18` droplet clone IS reproduced.
2. **`#61` `10.1038/s41467-021-23659-y`** (*Nat Commun* 2021): First Haibo Wang (**HKU**), last/corr **Hongzhe Sun (HKU, Hong Kong SAR, `hsun@hku.hk`)**. Quarantined under FP-10.
3. **`#62` `10.1038/s41467-021-27683-w`** (*Nat Commun* 2022): First Bingyang Dai (**CUHK**), last/corr **Ling Qin (CUHK, Hong Kong SAR, `lingqin@cuhk.edu.hk`)**; co-authors #19–20 Nanjing Univ. Raw `24/25 exact + -13.00` IS reproduced.
4. **`#63` `10.1038/s41586-023-06519-1`** (*Nature* 2023): First Jun Sun (**Weill Cornell**), last/corr **Matthew B Greenblatt (Weill Cornell, NY, USA, `mag3003@med.cornell.edu`)**; only #23 is Xiamen Univ.
5. **`#99` `10.1038/s41590-023-01640-9`** (*Nat Immunol* 2023): First Chia-Chen Liu (**Mayo Clinic/Biogen, USA**), last/corr **Guojun Bu (Mayo Clinic, FL, USA / HKUST, Hong Kong SAR, `gbu@ust.hk`)**. Raw `60/60` exact `L==M==N` IS reproduced.

### 2.3 Three `ALREADY_CORRECTED_OR_EOC` Papers (**FP-9**)
- **`#36` `10.1038/ncomms2282`**: Live **Editorial Expression of Concern** (`10.1038/s41467-025-62941-1`, 2025-08-15, PMID `40817264`).
- **`#73` `10.1038/s41556-019-0352-z`**: Live **Author Correction** (`10.1038/s41556-026-02185-3`, 2026-12-03, PMID `43132866`) explicitly fixing **Fig. 7c** tumour-growth measurements.
- **`#82` `10.1038/s41467-025-56648-6`**: Live **Author Correction** (`10.1038/s41467-026-79734-9`, 2026-11-30, PMID `43113644`) explicitly fixing **Fig. 4g/f & Supp Fig. 6e** Source Data copy-paste errors.

### 2.4 Resolution of the 1 `PENDING` Paper (`98/99` Badge): `#100` (`10.1038/s41421-022-00409-y`, `PMC9053567`)
- `MOESM3_ESM.xlsx` holds **225 benign unit/50× dilution formulas** (`=S2`, `=V2*W2/1000000`, `=Y2*59/60*1/5/50` — FP-1/FP-3).
- The remaining image claim compares `Fig. 1f` (CD68+N IF) vs `Fig. 4i` (Cas3+N IF; caption notes *"two adjacent lung sections"*). No lossless full-DPI image plates are cached on R2, so **`#100` → `UNVERIFIABLE_NO_RAW_ARTIFACT`**.

## 3. Raw NCBI PMC XML Audit of the 7 M11/M12 HTML/XML Table-Clone Papers (`PIPE-BUG-03`)
> **Clarification of RT-24's "11" count**: Only **7** papers in `live_unique_l1_papers_master.csv` are actual `method_M11`/`method_M12` HTML/XML table clones mislabeled as `Source Data Excel`. The other 4 rows matched by RT-24's heuristic regex (`s41418-026-01927-y`, `s13059-026-04058-2`, `s41588-025-02407-8` [Rank #67], `s41467-021-23787-5`) belong to other cluster Excel/Supp Table streams.

| DOI | PMCID | Stream | RT-27 Verdict | Raw XML Verification |
|---|---|---|---|---|
| `10.3389/fonc.2026.1897789` | `PMC13529475` | M12 | `CONFIRMED_PRIORITY_L1` | Table 9: `EGR1 mRNA` == `VEFGA mRNA` (typo!) `0.010162 \| 0.3862 (0.1199, 0.6525) \| 0.005865` |
| `10.1155/prm/3949302` | `PMC12767416` | M11 | `QUALIFIED_L1_ALT_POSSIBLE` | **RT-27 downgrade**: Table 1 cloned Right's Mean(SD) into Left (`p=0.148`), but Table 2 shows real Left Baseline `26.10±6.51` vs `24.57±6.93` (`p=0.15`) — clerical row copy-paste error |
| `10.1186/s12871-024-02540-7` | `PMC11055234` | M12 | `CONFIRMED_PRIORITY_L1` | Table 2: `Sufentanil (ug)` == `Etomidate (mg)` across all 4 arms (`18.15(2.90) ... 18.16(1.93)`) |
| `10.3389/fneur.2024.1408360` | `PMC11231956` | M11 | `CONFIRMED_PRIORITY_L1` | Table 5: `E (pmol/L)` vs `Cor (ng/ml)` verbatim 5-timepoint p-value clone (`0.870, 0.006, 0.001, 0.002, 0.656`) |
| `10.2147/dddt.s381048` | `PMC9511707` | M12 | `CONFIRMED_PRIORITY_L1` | Table 2: `BE (mmol/L)` == `HCO3 (mmol/L)` (`−0.83±1.56 \| −0.56±1.71 \| 0.13±1.4`), `P=0.09` vs `0.23` |
| `10.3389/fimmu.2022.953334` | `PMC9589269` | M12 | `CONFIRMED_PRIORITY_L1` | Table 2 `TT, s` vs Table 3 `Urea, mmol/L` cross-table clone (`p=0.091` vs `0.412`; `0.0001` vs `0.315`; 72h both `0.544`) |
| `10.1016/j.phymed.2021.153612` | `PMC8161732` | M11 | `CONFIRMED_PRIORITY_L1` | Table 2: `Increased WBC count` == `Respiratory failure/ARDS` (`66 (59.5) \| 43 (79.6) \| 23 (40.4) \| 5.78 (2.48–13.49) \| <0.001#`) |

All 7 are **genuine anomalies** (0 FPs), **NOT** Excel files — the pipeline MUST reclassify them from `Source Data Excel` to `Within-Paper HTML/XML Table Cloning`.

## 4. Impact on v3 Badge `"Top-100 真异常精度: 99.0% (98/99)"`
- The headline badge **cannot stand as unadjusted** because Ranks 31–100 alone contain:
  - **2 pure data FPs** (`#54` FP-2 + **`#87` NEW FP-4**)
  - **5 `NON_MAINLAND_LEAK` papers** (`#34, #61, #62, #63, #99`)
  - **3 `ALREADY_CORRECTED_OR_EOC` papers** (`#36, #73, #82`)
  - **1 `UNVERIFIABLE_NO_RAW_ARTIFACT`** (`#100`, resolving the `99` denominator)
- Strict unaddressed Mainland-China `CONFIRMED_PRIORITY_L1` in Ranks 31–100: **42 / 70 (60.0%)** (or **59 / 70 = 84.3%** including `QUALIFIED_L1_ALT_POSSIBLE`).
