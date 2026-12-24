# Full-Career Disambiguation, Official Notices & Legal OA Source Data Excel OOXML Audit: Huafeng Zhang (张华凤)

- **ORCID**: `0000-0001-9923-7531`
- **OpenAlex ID**: `A5100603592`
- **Institution**: University of Science and Technology of China (USTC, Hefei; earlier Johns Hopkins postdoc with Gregg L. Semenza)
- **Shared-Group Attribution Note**: Huafeng Zhang is a long-term close collaborator of **Ping Gao (高平, audited in Batch 2, Rank 10)**. Every paper and Excel denominator below is explicitly stratified as `shared_with_Ping_Gao` vs `independent_of_Ping_Gao` to ensure zero double-counting and fair attribution.
- **Seed Confirmed Excel L1s**: `3/3` resolved and verbatim re-verified from raw `xl/worksheets/*.xml`.

## 1. Full-Career Disambiguation Summary

| Metric | Value |
|---|---:|
| Raw deduplicated candidates (ORCID + OpenAlex + PubMed + EuropePMC) | 227 |
| Notice records separated | 2 |
| Purged homonyms / non-HZ records | 123 |
| — Bo Huang / CAMS IBMS / PUMC / HUST Tongji homonyms purged | 10 |
| — Non-HZ Ping Gao co-lookup records excluded | 68 |
| False-purge check recoveries (`10.1172/jci69244`, JCI 2013 w/ Gregg Semenza) | 1 |
| **Deduplicated true career corpus (`n`)** | **102** (2007-2026) |
| `shared_with_Ping_Gao` | 50 |
| `independent_of_Ping_Gao` | 52 |
| Last and corresponding (`last_and_corr`) | 26 |
| Co-corresponding (`corr`) | 20 |
| Last (not flagged corr) | 5 |
| First (`first` + `first_and_corr`) | 4 |
| Middle | 47 |
| Seed L1 DOIs retained | **3 / 3** |

> **Critical Homonym Safeguard**: Confirmed zero leakage of the CAMS IBMS / PUMC / HUST Tongji `Huafeng Zhang` homonym (Bo Huang's lab, e.g., `10.1038/s41556-024-01503-x`, `10.1038/s41590-023-01662-3`, `10.1038/s41467-018-03225-9`, `10.1038/s41467-020-15636-8`, `10.1016/j.immuni.2025.07.018`). All 10 Tongji/CAMS records were strictly purged.

## 2. Official Notices Census (Crossref + PubMed)

- Checked **102** career papers (**101** DOIs, **91** PMIDs):
  - **0** Retractions
  - **0** Expressions of Concern
  - **3** unique papers with **Corrections** (`4` notice records):
    1. `10.1007/s13238-022-00906-6` (*Protein & Cell* 2022, `shared_with_Ping_Gao`) — PubMed ErratumIn `40468822` (`10.1093/procel/pwaf036`)
    2. `10.1038/ncomms15278` (*Nature Communications* 2017, `shared_with_Ping_Gao`) — Author Correction `10.1038/ncomms16195` (PMID `29600805`)
    3. `10.1172/jci64993` (*JCI* 2013, `independent_of_Ping_Gao`) — PubMed ErratumIn

## 3. Legal OA Source Data Excel OOXML Forensics (Stratified Denominators)

- **16 OA Excel papers harvested & audited** (`84` `.xlsx` OOXML workbooks + `8` legacy `.xls` files = **`92` total files**).
- **Overall**: **`3/16` confirmed Excel L1** (ALL 3 are existing Ping-Gao-shared seeds), **`0` newly discovered L1s**, **`1/16` qualified watch** (not escalated to L1), **`12/16` clean**.

### Stratified Clean Denominators

| Stratum | OA Excel Papers | Confirmed L1 | Qualified Watch | Clean (Benign Cleared + Unflagged) |
|---|---:|---:|---:|---:|
| **`shared_with_Ping_Gao`** | 13 | 3 (3/3 seeds) | 1 | **9/13** |
| **`independent_of_Ping_Gao`** | 3 | **0** | 0 | **3/3** |
| `last_or_corr` | 10 | 3 | 1 | 6/10 |
| `middle_or_first` | 6 | 0 | 0 | 6/6 |

### Verbatim OOXML Proof of Confirmed Excel L1s (`3/3` Seed L1s — ALL `shared_with_Ping_Gao`)

1. **`10.1038/s41467-024-45712-2`** (*Nat Commun* 2024, `corr`, `shared_with_Ping_Gao`) — `MOESM4` :: `Supplementary Fig. 1a` (`sheet49.xml`, sheet `<f>=55`):
   - 55/56 glycolysis genes use `=-LOG(D_row,10)` in Col E and `D_row == J_row`.
   - **Only Row 26 (`HKDC1`)** breaks the formula (`E26 <f>=None`): `D26=0.0393153318970296`, `J26=0.0243153318970296` (exact `J26 - D26 = -0.0150000000000000`), `E26=1.61411979806517` (`-log10(J26)`, not `-log10(D26)=1.405438053701`).
2. **`10.1038/s41589-024-01776-1`** (*Nat Chem Biol* 2024/2025, `last_and_corr`, `shared_with_Ping_Gao`) — `MOESM12` :: `Sheet1` (`sheet1.xml`, `<f>=0` across all 10 MOESM workbooks):
   - 14–16 decimal tail-preserving edits in Fig. 1h Input%:
     - `G18=1.61916308056378` → `E20=0.219163080563789` (`-1.4`) → `G21=0.61916308056378877` (`-1.0`)
     - `H18=1.45324905511828` → `D20=0.24532490551182801` (leading `'0.2'` insert) → `H21=0.84532490551182826` (`+0.6`)
3. **`10.1038/s43018-021-00299-1`** (*Nat Cancer* 2021/2022, `last_and_corr`, `shared_with_Ping_Gao`) — `MOESM4` :: `Figure 1` (`sheet1.xml`, `<f>=0`):
   - Fig. 1e BioRep 1: `K92:M92 == N92:P92` exact 15-sig-fig clones (`17.892864846895637`, `17.979293839027871`, `17.88167230176478`); `K93:M93` vs `N93:P93` shifted by exact **`+3.0` Ct** (`25.471731074201696→28.471731074201699`, `24.961787681803592→27.9617876818036`, `25.342558662002524→28.342558662002499`).
   - Fig. 1i: `E151:G151 == E161:G161` exact 15-sig-fig clones (`15.212946233846427`, `15.411500008965135`, `15.204046239208832`).

### Qualified Watch (Not L1 — 0% FP)

- `10.1038/s41467-023-37227-z` (*Nat Commun* 2023, `last_and_corr`, `shared_with_Ping_Gao`): `MOESM8 :: Figure 3e` (`<f>=0`) has 2 exact 9-dec duplicates (`H5=I7=-1.329159664`; `F8=G12=-0.241270432`) and 1 exact `+1.0` shift (`H9=-1.477944251` vs `D10=-0.477944251`). Held out of L1 because raw MS intensities are unavailable.

### Independent Papers (`3/3` Clean, 0 L1)

- `10.1038/s41556-020-0510-3` (*Nat Cell Biol* 2020, `middle`, 14 xlsx): IEEE-754 3–4 dec tails only (`CLEAN_BENIGN_CLEARED`).
- `10.1038/s41421-023-00634-z` (*Cell Discovery* 2023/2024, `middle`, 1 xlsx): Untargeted LC-MS metabolomics feature pair (`0.639_148.03712` vs `0.651_102.03162`, exact `Δm = 46.00550 Da = HCOOH` in-source adduct/fragment) (`CLEAN_BENIGN_CLEARED`).
- `10.1186/s12915-021-01112-2` (*BMC Biology* 2021, `middle`, 1 xlsx): 0 raw alerts (`CLEAN_UNFLAGGED`).

## Deliverables
- `career_ledger.csv`
- `official_notices.csv`
- `excel_verdicts.json`
- `summary.json`
- `report.md`
