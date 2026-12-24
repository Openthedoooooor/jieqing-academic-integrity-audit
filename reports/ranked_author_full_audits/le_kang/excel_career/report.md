# Full-Career Scientific Integrity Audit: R39 Le Kang (康乐)

- **ORCID**: `0000-0003-4262-2329` | **OpenAlex**: `A5049091907`
- **Primary Affiliation**: State Key Laboratory of Integrated Management of Pest Insects and Rodents, Institute of Zoology, Chinese Academy of Sciences (IOZ CAS) / Hebei University
- **Retained Unique Career Papers**: **457** (purged **273** homonyms / mismatches / duplicate eLife `.saN` sub-DOIs: 218 initial + 48 medical/materials homonyms + 7 eLife sub-DOIs)
- **Seeds Retained**: **3/3** (`10.1038/s41586-025-09110-y`, `10.1038/s41467-024-48658-7`, `10.7554/elife.74554`)
- **Authorship Roles**: `corresponding_last`: 269, `co_corresponding`: 36, `first`: 28, `middle`: 119, `unknown`: 5

## 1. Official Notices Sweep (Crossref + PubMed + EuropePMC)
- **Retractions**: **0**
- **Expressions of Concern (EOCs)**: **0**
- **Genuine Errata / Corrections**: **4 papers**
  - `10.1007/s13238-021-00822-1` (*Protein & Cell* 2021, middle) → Correction `10.1007/s13238-021-00854-7`
  - `10.1007/s13238-019-0648-6` (*Protein & Cell* 2019, corresponding_last) → Correction `10.1007/s13238-019-00688-4`
  - `10.1603/ec11289` (*J Econ Entomol* 2012, corresponding_last) → Erratum in Aug 2012 issue (`105(4):v`)
  - `10.1007/s13238-010-0143-6` (*Protein & Cell* 2010, corresponding_last) → Erratum `10.1007/s13238-011-1031-4`
- *(5 PLOS Crossref `NEW_VERSION` records are metadata updates, not errata. 4 homonym cardiology/cancer notices cleanly purged.)*

## 2. Full-Career Legal OA Source Data Excel OOXML Audit (100% Clean Denominators)

| Cohort | Unique Papers w/ Source Data | Audited Clean | Confirmed L1 | Qualified L2 | L1 Rate |
|---|---:|---:|---:|---:|---:|
| **All Career (deduped)** | **17** | **11** | **5** (3 seeds + **2 NEW**) | **1** | **29.41%** |
| **Corresponding / Last** | **14** | **8** | **5** | **1** | **35.71%** |
| **First / Middle** | **3** | **3** | **0** | **0** | **0.0%** |

## 3. Confirmed Formula-Free L1 Findings (5/16 Unique Source Data Papers — ALL 5 Last/Co-Corresponding)

### [SEED] `10.1038/s41586-025-09110-y` (*Nature* 2025, `corresponding_last`, `<f>=0`)
- MOESM6_ESM.xlsx (sheet 'Figure 3a', <f>=0): ALL 42/42 cells across 6 columns of two chemically distinct biosynthetic intermediates — CA (H5:M12) and 4VP (V5:AA12) — are 100% byte-for-byte identical (e.g. H5:H12 == V5:V12: 1.357859, 1.445903, 4.938726, 1.800257, 3.098733, 1.467124). Also repeated control blocks in MOESM9_ESM.xlsx Fig 6a (A4:A8==D4:D8; J4:J9==M4:M9) and MOESM15_ESM.xlsx ED Fig 8d (A5:A10==D6:D11).

### [SEED] `10.1038/s41467-024-48658-7` (*Nature Communications* 2024, `corresponding_last`, `<f>=2`)
- MOESM8_ESM.xlsx: (1) sheet 'Fig. 2' (<f>=0 on copied blocks): 10/10 values of pre-miR-276 (AB3:AC7: dsGfp & dshnRNP M) are identical to 9-10 sig digits to mature miR-276 (AQ3:AR7: e.g. AC3:AC7 = 0.904726736, 0.420974889, 0.720088626, 1.11521418, 0.620384047). (2) sheet 'Supplementary Fig. 14': V3:V7 (dsPtpb1+agomir-NC) vs Q4:Q8 (miR-276 dsHEPH) exact constant ratio k=0.27199259 (max_rel_dev=2.04e-16).

### [SEED] `10.7554/elife.74554` (*eLife* 2022, `corresponding_last`, `<f>=0`)
- elife-74554-fig2-figsupp1-data1-v1.xlsx (Sheet1, <f>=0): BNIP3 dsGFP (G4:G8: 60.96883, 29.04061, 54.94819, 25.45717, 60.54769) == 8.000000x PDK dsGFP (A4:A8: 7.621104, 3.630077, 6.868524, 3.182146, 7.568461, max_rel_dev=1.74e-7); BNIP3 dsHif-1a1 (H4:H8) == 8.000000x PDK dsHif-1a2 (C4:C8, max_rel_dev=7.94e-8). Also fig2-data1-v1.xlsx: W6:W10 (Normoxia dsHif-1a1) == AC34:AC38 (Hypoxia dsHif-1a1).

### [**NEW NON-SEED**] `10.7554/elife.74581` (*eLife* 2022, `co_corresponding`, `<f>=0`)
- DOUBLE formula-free L1 (<f>=0): (1) elife-74581-fig1-data1-v1.xlsx (Sheet1): 13/13 consecutive 6-decimal values in FIG 1D / S-male (Q63:Q75, solitary males) are 100% identical to FIG 1E / G-male (T63:T75, gregarious males; rows T38:T62 are blank before T63:T75 mirrors Q63:Q75 verbatim: 0.520173, 0.833611, 0.653551, 0.448483, 0.473491, 0.421807, 0.346782, 0.255085, 0.303434, 0.291764, 0.286762, 0.278426, 0.195065). (2) elife-74581-fig3-figsupp1-data1-v1.xlsx (Sheet1): 10/10 consecutive 6-decimal values duplicated verbatim inside column E '5-6 days' (E11:E20 == E31:E40: 0.516616, 0.527211, 0.838176, 0.754375, 0.475357, 0.720501, 0.694172, 0.637341, 0.545031, 0.583721; P < 1e-40).

### [**NEW NON-SEED**] `10.1038/s41586-020-2610-4` (*Nature* 2020, `corresponding_last`, `<f>=86`)
- 41586_2020_2610_MOESM4_ESM.xlsx (sheet 'Figure 1h', <f>=0, 0.5 ng/uL cohort n=36 paired dual-choice arena times E5:F40): ALL 8 consecutive paired rows (16/16 cells) E5:F12 are byte-for-byte identical in exact order to E25:F32 (offset +20 rows, 0.01 s precision, P < 1e-30): (2.8, 569.6), (2.36, 586.16), (436.84, 35.88), (4.8, 566.8), (2.24, 579.76), (0.8, 579.56), (0.76, 564.56), (3.04, 551.92). Note: MOESM6_ESM.xlsx Figure 3a D43:D49 == G56:G62 was rigorously ruled out as BENIGN (same OR35 x 4VA experimental pair across orthogonal matrix slices).

## 4. Qualified L2 & Benign False-Positive Exclusions
- **`10.1038/s41559-023-02059-z`** (*Nature Ecology & Evolution* 2023, `middle`): **CLEAN / BENIGN FP EXCLUDED** — identical `logCPM` columns across pairwise contrasts in `edgeR::glmQLFTest` output (`MOESM4_ESM.xlsx`).
- **`10.1186/s12864-021-08172-2`** (*BMC Genomics* 2021, `corresponding_last`): **QUALIFIED L2** — overlapping `D1` vs `D3` `LeafCutter Bin100` benchmark subset in `Table S5-1` (`MOESM6_ESM.xlsx`), not classified as L1.

## 5. Clean Unique Source Data Papers
- `10.1038/s44318-025-00428-x` (*The EMBO Journal* 2025, `corresponding_last`, 4 xlsx, `<f>=0`) — CLEAN
- `10.1186/s40168-023-01556-4` (*Microbiome* 2023, `co_corresponding`, 4 xlsx, `<f>=0`) — CLEAN
- `10.1186/s12864-021-07585-3` (** 2021, `middle`, 7 xlsx, `<f>=0`) — CLEAN
- `10.7554/elife.65279` (*eLife* 2021, `co_corresponding`, 7 xlsx, `<f>=613`) — CLEAN
- `10.1007/s13238-019-0648-6` (*Protein & Cell* 2019, `corresponding_last`, 1 xlsx, `<f>=1`) — CLEAN
- `10.7554/elife.41362` (*eLife* 2019, `corresponding_last`, 7 xlsx, `<f>=0`) — CLEAN
- `10.1038/s41467-018-03437-z` (*Nature Communications* 2018, `corresponding_last`, 2 xlsx, `<f>=5`) — CLEAN
- `10.7554/elife.22526` (*eLife* 2017, `corresponding_last`, 5 xlsx, `<f>=0`) — CLEAN
- `10.7554/elife.26591` (*eLife* 2017, `co_corresponding`, 4 xlsx, `<f>=0`) — CLEAN
- `10.1186/1471-2164-15-1156` (** 2014, `middle`, 3 xlsx, `<f>=0`) — CLEAN
