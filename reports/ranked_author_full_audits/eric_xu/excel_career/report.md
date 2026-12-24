# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit — H. Eric Xu (徐华强 / R43)

## 1. Identity & Disambiguation
- **ORCID**: `0000-0002-6829-8144`
- **OpenAlex IDs**: `A5052217844`, `A5124143581`, `A5125622084`
- **Affiliations**: Shanghai Institute of Materia Medica (SIMM), CAS / Nanjing University of Chinese Medicine (NJUCM) / Van Andel Research Institute (earlier/joint)
- **True Career Corpus**: **387** peer-reviewed papers (`1994-2026`)
- **Raw Sources**: OpenAlex=201, ORCID=338, EuropePMC ORCID=362, PubMed PMIDs=316, Merged candidates=403
- **Purged Homonyms**: **1** (`10.1016/j.nima.2026.171402`, *Nucl Instrum Methods Phys Res A* 2026, low-radioactivity detector nickel physics)
- **Preprints Separated**: **3**
- **Shared-Lab Tagging**: `shared_with_JinPeng_Sun_Xiao_Yu` = **5**, `independent` = **382**
- **Seeds Verified**: **3/3** retained (`10.1038/s41467-022-33851-3`, `10.1038/s41467-026-71455-3`, `10.1038/s41594-026-01806-7`)

## 2. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern (EOC)**: **0**
- **Unique Papers with Corrections / Errata**: **15**
- **Total Deduplicated Notice Records**: **46** (32 corrections/errata records + 14 standalone/update records)

## 3. Legal OA Source Data Excel OOXML Audit — Clean Denominators
- **Candidates Probed**: **266** (Nature portfolio `10.1038/` + OA PMCIDs)
- **Papers with Legal OA Excel Source Data (`total_with_source_data`)**: **40** (**81** `.xlsx` workbooks parsed directly via OOXML)
- **Confirmed Hard L1**: **8 / 40** (**3** prior seeds + **5** newly discovered unflagged L1s!)
- **Qualified L2**: **0 / 40**
- **Audited Clean (`audited_clean`)**: **32 / 40** (**80.0%**), including **16** raw alerts cleared by anti-FP controls (GCD plate-reader quantization, concentration/elution x-axes, cryo-EM FSC curves, shared WT controls, `pEC50` subtraction).

### Breakdown by Authorship Role & Shared-Lab Attribution
| Subset | Audited Excel Papers | Confirmed L1 | Qualified L2 | Clean |
|---|---:|---:|---:|---:|
| `corresponding_last` / `co_corresponding` | 31 | 6 | 0 | 25 |
| `middle` | 9 | 2 | 0 | 7 |
| `shared_with_JinPeng_Sun_Xiao_Yu` | 1 | 1 | 0 | 0 |
| `independent` | 39 | 7 | 0 | 32 |

## 4. Confirmed L1 Evidence Table (Zero-Formula `<f>=0`)
### `10.1038/s41467-026-71455-3` (2026 *Nature Communications*) — `seed_reproduced` | `co_corresponding` | `independent`
- **Mechanism**: Pasted identical 9-decimal values across 6 columns (Fig. 1e) and exact 12-15 decimal duplicate pairs (Fig. 1d); prior master ledger also records exact +1.000000000 shift & repeating SEMs.
- **Formula cells in evidence**: `0` | **P-value**: `<1e-20`
- 41467_2026_71455_MOESM6_ESM.xlsx :: Fig. 1e!D26:I26 = 0.572969326 (6/6 consecutive columns identical to 9 decimal digits, <f>=0).
- 41467_2026_71455_MOESM6_ESM.xlsx :: Fig. 1d!G17=H17=-0.0148446423882076; L22=M22=101.290760869565; J23=K23=82.3325234293648 (<f>=0).

### `10.1038/s41594-026-01806-7` (2026 *Nature Structural & Molecular Biology*) — `seed_reproduced` | `co_corresponding` | `independent`
- **Mechanism**: Complete 8-point dose-response replicate duplication to 15 significant digits inside PTH1R593-LA PTH block (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-50`
- 41594_2026_1806_MOESM13_ESM.xlsx :: Extended_Data_Fig. 1 (Extended_Data_Fig.1b, PTH1R593-LA PTH) D23:D30 == E23:E30 (8/8 rows identical to 15 digits, <f>=0):
-   log-7: 98.621971834068205; log-8: 100.234243817147; log-9: 95.098858982156003; log-10: 63.925423796108603;
-   log-11: 13.2454880740503; log-12: 8.8920693684188006; log-13: -2.3199031699908801; log-14: -3.26394955161705.

### `10.1038/s41467-022-28683-0` (2022 *Nature Communications*) — `new_unflagged_discovery` | `co_corresponding` | `independent`
- **Mechanism**: Cross-mutant full 8-point replicate duplication (Y145A vs D191A) plus intra-block 8-point replicate duplication, both to 15 significant digits (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-50`
- 41467_2022_28683_MOESM3_ESM.xlsx :: Figure 3d (Y145A vs D191A) R8:R15 == U8:U15 (8/8 rows identical to 15 digits: 99.984644689521701, 99.106769103322307, 95.404629388290203, 64.458263017435897, 11.2476902476633, 5.4176311255947898, 6.3271628239050903, 6.6839099231872696).
- 41467_2022_28683_MOESM3_ESM.xlsx :: Supplementary Fig. 9b I9:I16 == J9:J16 (8/8 rows identical to 15 digits: 5.1667823117229696, 5.2997885386986701, 7.2948819433341896, 32.699071295693102, 93.482917023588598, 105.386974337914, 98.8031661026167, 83.108431319483898).

### `10.1038/s41467-022-33851-3` (2022 *Nature communications*) — `seed_prior_master_ledger` | `corresponding_last` | `shared_with_JinPeng_Sun_Xiao_Yu`
- **Mechanism**: Sample-size inflation (n=5 -> n=8) via unrounded duplicate replicates (prior master ledger L1; MOESM6_ESM.xlsx harvested & verified on disk).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-6 (prior master ledger)`
- Prior master ledger record: DOI 10.1038/s41467-022-33851-3 (PMC9637140, PMID 36335102, Nat Commun 2022); exact_block_copy; symmetric_midpoints.
- Co-authored within shared Qilu/SIMM cluster (corresponding_last, tagged shared_with_JinPeng_Sun_Xiao_Yu per project attribution anchor).

### `10.1038/s41467-021-24058-z` (2021 *Nature Communications*) — `new_unflagged_discovery` | `co_corresponding` | `independent`
- **Mechanism**: Multiple full-curve 7-to-8-row exact replicate column duplications to 15 significant digits across 3 distinct figure sheets (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-100`
- 41467_2021_24058_MOESM4_ESM.xlsx :: Fig. 2c (WT GLP-1R) D3:D9 == E3:E9 (7/7 rows, 15 digits: 98.834196851955596, 98.597136741256605, 95.027941990452405, 71.027267418471297, 7.00995995448221, 5.4590994171992104, 2.5789298479593499).
- 41467_2021_24058_MOESM4_ESM.xlsx :: Fig. 2c (K346A) J3:J9 == M3:M9 (7/7 rows, 15 digits: 101.127254932081, 100.717384647228, 99.607411605543803, 97.445068913560704, 90.718765211858994, 84.216228530536696, 88.656120697272598).
- 41467_2021_24058_MOESM4_ESM.xlsx :: Supplementary Fig. 8a (GLP-1) D4:D10 == E4:E10 & F4:F10 == G4:G10 (14 cells, 15 digits) + LY3502970 B14:B18 == C14:C18 & F14:F18 == G14:G18 (10 cells, 15 digits).
- 41467_2021_24058_MOESM4_ESM.xlsx :: Supplementary Fig.5b I3:I10 == L3:L10 (8/8 rows, 15 digits: 79.5803052720658, 84.907562960356501, 74.622827019349003, 22.113487707513102, ...).

### `10.1038/s41589-021-00866-8` (2021 *Nature Chemical Biology*) — `new_unflagged_discovery` | `middle` | `independent`
- **Mechanism**: Entire 3-replicate x 8-row matrix duplicated identically to 10-12 digits between two distinct mutants (M121L vs M121I) (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-100`
- 41589_2021_866_MOESM5_ESM.xlsx :: Supplementary Table 4 U5:W12 (M121L, reps 1-3) == X5:Z12 (M121I, reps 1-3) (24/24 cells identical to 10-12 digits; e.g., U6=X6=-1.081315422, V6=Y6=-13.43225421, W6=Z6=-4.838460991, U10=X10=20.85214502, V10=Y10=-1.962745117, W10=Z10=20.24502819).

### `10.1038/s41589-021-00918-z` (2021 *Nature Chemical Biology*) — `new_unflagged_discovery` | `middle` | `independent`
- **Mechanism**: Intra-construct Repeat 5 == Repeat 6, cross-construct Repeat 2/3 duplication (CCL15(30-92) vs CCL15(31-92)), and 9,991-row MD trajectory column duplication (CCL15L-bound vs CCL15M-bound) (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-100`
- 41589_2021_918_MOESM3_ESM.xlsx :: Fig. 1d (CCL15(29-92)) Y5:Y12 (Repeat 5) == Z5:Z12 (Repeat 6) (8/8 rows identical to 11-15 digits: 17.5878974, 39.9119217, 85.1474447, 92.9700013, 100.5765581, 97.8081884, 97.0342831, 105.2018671).
- 41589_2021_918_MOESM3_ESM.xlsx :: Fig. 1d AB5:AB12 (CCL15(30-92) Repeat 2) == AH5:AH12 (CCL15(31-92) Repeat 2) & AC5:AC12 (Repeat 3) == AI5:AI12 (Repeat 3) (16/16 cells identical across two constructs).
- 41589_2021_918_MOESM10_ESM.xlsx :: Extended Fig.9a (TM1) D5:D (CCL15L-bound) == E5:E (CCL15M-bound) (9,991 identical 7-8 digit values; TM2/TM3 differ).

### `10.1038/s41467-020-18945-0` (2020 *Nature Communications*) — `new_unflagged_discovery` | `co_corresponding` | `independent`
- **Mechanism**: Identical 8-point 8-10 digit replicate column pasted across 4 positions spanning two figure tabs and distinct mutant blocks (H210A / I289A) (<f>=0).
- **Formula cells in evidence**: `0` | **P-value**: `<1e-50`
- 41467_2020_18945_MOESM3_ESM.xlsx :: Figure 2e!AJ3:AJ10 == Figure 2e!AM3:AM10 == Figure 2f!F3:F10 == Figure 2f!R3:R10 (8/8 rows identical across 4 columns: 106.876885, 105.027119, 101.179874, 90.4430969, 57.6188530, 41.1322233, 3.31842911, -11.202219).

## 5. Benign FP Traps Cleared (0% FP Discipline)
- `10.1038/s41422-022-00672-4`: Low-precision quantized values (0.824, 0.143, 0.005; benign).
- `10.1038/s41467-020-17933-8`: Radius (nm) x-axis (benign).
- `10.1038/s41467-021-25364-2`: pEC50 vs delta-pEC50 arithmetic subtraction of WT pEC50 (benign).
- `10.1038/s41467-022-30041-z`: Superose 6 Volume (mL) & cryo-EM FSC Resolution (1/A) (benign).
- `10.1038/s41467-023-36170-3`: SEC elution volume x-axis shifted by 0.25 mL (benign).
- `10.1038/s41467-023-36182-z`: Cryo-EM FSC Resolution (1/A) and Model-vs-map curves (benign).
- `10.1038/s41467-023-36998-9`: GCD integer-quantization check: uniform plate-reader steps (0.51684256, 5.08424754, 5.20755755) normalized by max-min (benign FP cleared).
- `10.1038/s41467-024-47207-6`: Normalized integer plate counts (1/19 and 1/14 steps in FigS6; 3/73 in Fig 2c-f; benign FP cleared).
- `10.1038/s41467-026-77484-2`: Low-precision 3-decimal plate-reader/SEC quantization (benign FP cleared).
- `10.1038/s41467-026-78196-3`: GCD integer-quantization check: uniform plate-reader step 0.02537 (=100/3941) (benign FP cleared).
- `10.1038/s41586-023-06775-1`: MM-GBSA energy bin quantization & uniform step 0.1579218 in Fig.3 (benign FP cleared).
- `10.1038/s41586-024-07437-6`: Extended Figure 5 shared WT reference curve plotted in Subsite A & Subsite B panels (benign).
- `10.1038/s41586-026-10633-1`: log(nM) concentration axis shifted by log10(50)=1.69897 (benign x-axis).
- `10.1038/s41589-023-01339-w`: ligand (log M) concentration axis (benign).
- `10.1038/s41594-022-00816-5`: Shared L169A/F174A/W238A control columns repeated across plotting groups (benign FP cleared).
- `10.1038/s41594-026-01838-z`: HPLC Time (min)/%B gradient + low-precision patch-clamp quantization (benign).
