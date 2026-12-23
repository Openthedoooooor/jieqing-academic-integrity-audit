# Methodology Wave M28: Zero-Pre-Subtraction, Blinded *PLOS Biology* + *eLife* Source Data Excel Benchmark

- **Design**: Exact journal-matched `60` pure Mainland China (`30 PLOS Biology + 30 eLife`) vs `60` pure US/EU (`30 PLOS Biology + 30 eLife`) = **`120` papers (`429` valid Source Data workbooks)**, `2023–2026`, `seed=20261225`.
- **Zero Pre-Subtraction**: NO exclusion of `local_master`, `audit.science`, or `M21` prior to random sampling. Only multi-region CN+US/EU co-corresponding papers were excluded.
- **Strict Blinding + M15b Lesson Applied**: All 120 papers scanned under opaque IDs `M28-001`..`M28-120` using the full 12-detector OOXML/BIFF8 Excel suite, followed by untruncated sheet/header QA for every `tail_locks`, `exact_block_copy`, `const_ratio`, `midpoint`, `row_clone`, and `suspicious_formulas` alert. Grades locked in `blind_grades_locked.json` (`sha256: 8c7467c6e3a9f104...`) **before** unblinding.

## Head-to-Head Unbiased Results (CN vs US/EU)

| Stratum | Arm | N Papers | Workbooks | L1 | L1 Rate (95% Wilson CI) | L2 | Fisher Exact p (two-sided) |
|---|---|---:|---:|---:|---|---:|---|
| **Overall** | Mainland China | 60 | 237 | **2** | **3.33%** [0.92%, 11.36%] | 0 | OR=inf, p=0.4958 |
| **Overall** | US/EU | 60 | 192 | **0** | **0.00%** [0.00%, 6.02%] | 0 | — |
| *PLOS Biology* | Mainland China | 30 | 86 | **2** | **6.67%** [1.85%, 21.32%] | 0 | OR=inf, p=0.4915 |
| *PLOS Biology* | US/EU | 30 | 77 | **0** | **0.00%** [0.00%, 11.35%] | 0 | — |
| *eLife* | Mainland China | 30 | 151 | **0** | **0.00%** [0.00%, 11.35%] | 0 | OR=nan, p=1.0000 |
| *eLife* | US/EU | 30 | 115 | **0** | **0.00%** [0.00%, 11.35%] | 0 | — |

## Sub-Region Breakdown
`{'US_EU|US|eLife': 9, 'US_EU|EU|PLoS Biol': 14, 'US_EU|EU|eLife': 21, 'CN|CN|PLoS Biol': 30, 'US_EU|US|PLoS Biol': 16, 'CN|CN|eLife': 30}`

## Post-Hoc Overlap Check
- `in_local_master`: 0/120
- `in_audit_science`: 0/120
- `in_m21`: 0/120

## Verified L1 Hits (Blinded, Pre-Unblinding Locked)

### `M28-075` — **L1** (CN / `CN`, *PLoS Biol* 2026)
- **DOI**: `10.1371/journal.pbio.3004016` | **PMCID**: `PMC13649122` | **File**: `journal.pbio.3004016.s027.xlsx`
- **Title**: Pathogen subversion of neuro-epidermal signaling impairs lysosomal function to disrupt collagen homeostasis in Caenorhabditis elegans
- **Post-hoc Overlap**: `in_local_master=False`, `in_audit_science=False`, `in_m21=False`
- **Type**: Multi-sheet keyboard-walk data fabrication (Fig 2E & Fig 7C)
- **Forensic Evidence**: Sheet 'Fig 2E' (Diameter of lysosomes(um), OP50 column): 26/26 consecutive manually typed keyboard-walk values (1.23456, 1.98765, 1.54321, 1.6789, 1.4321, 1.17654, 1.12345, 1.56789, 1.34567, 1.78901, 1.45678, 1.19012, followed by last-digit +3/-2 cycling). Sheet 'Fig 7C' (NUC-1::pHTomato per lysosome, rows 102-112+): abrupt transition at observation 100 from 15-digit floats to 35 keyboard-walk values across all 4 columns including 34.56789012, 56.78901234, 42.10987653, 26.54321987, 11.23456789, 37.65432198, 21.09876543, 13.45678901.

### `M28-113` — **L1** (CN / `CN`, *PLoS Biol* 2023)
- **DOI**: `10.1371/journal.pbio.3002256` | **PMCID**: `PMC10501593` | **File**: `journal.pbio.3002256.s011.xlsx`
- **Title**: A novel TOX3-WDR5-ABCG2 signaling axis regulates the progression of colorectal cancer by accelerating stem-like traits and chemoresistance
- **Post-hoc Overlap**: `in_local_master=False`, `in_audit_science=False`, `in_m21=False`
- **Type**: Exact 48/48 cross-drug dataset duplication (S Fig. 5 A OXA vs S Fig. 5 E Reg)
- **Forensic Evidence**: Sheet 'S Fig.5': S Fig. 5 E (labeled 'Reg' = Regorafenib, R88-R93) is an exact 48/48 cell clone of S Fig. 5 A (labeled 'OXA' = Oxaliplatin, R6-R11) across both LOVO and HCT116 cell lines (24/24 raw colony counts identical: R6=R88 [422,132,700,530,763,467,1230,790], R7=R89 [450,152,763,530,772,395,1254,847], R8=R90 [453,117,834,503,804,404,1244,838]; plus 24/24 normalized replicate values identical to 8 dp). Note: inadvertent copy-paste vs intentional reuse cannot be adjudicated from Excel alone.

## Quarantine & Attribution Policy
- Novel Mainland China L1 hits (`in_local_master==False` & `in_m21==False` & `arm==CN`) are saved ONLY in `verified_new_hits.csv`.
- ALL US/EU hits are strictly quarantined in `international_control_hits_m28.csv`.
- ALL unbiased hits regardless of region/overlap are recorded in `all_unbiased_hits_m28.csv`.
- Exact cross-panel duplications may reflect inadvertent copy-paste rather than intentional fabrication without raw laboratory notebooks.
