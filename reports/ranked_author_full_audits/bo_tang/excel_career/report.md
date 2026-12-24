# Modality 1 Integrity Audit Report — Rank 96: Bo Tang

- **Affiliation**: College of Chemistry, Chemical Engineering and Materials Science, Shandong Normal University; Laoshan Laboratory
- **ORCID**: `0000-0002-8712-7025` | **OpenAlex**: `A5100679233` *(OpenAlex API returned HTTP 429 during this run; ORCID public `/works` returned 0 items)*
- **Seed DOIs**: `10.1038/s41467-025-63749-9`, `10.1038/s41467-026-71350-x` (both retained & verified)

## 1. Full-Career Disambiguation & Clean Denominators
- **Total verified works (1997–2026)**: **856** (union of PubMed ORCID: 471, EuropePMC ORCID: 471, PubMed SDNU/Laoshan: 853, EuropePMC SDNU/Laoshan: 863)
- **Purged homonyms**: **10** (`epmc_no_bt_sdnu_match`)
- **Authorship role breakdown**: `corresponding_last` **697** (81.4%), `middle` **114** (13.3%), `first` **44** (5.1%), `unknown` **1** (0.1%)
- **Nature Portfolio (`10.1038/*`)**: **22** articles | **PMC OA**: **127** articles

## 2. Official Notices Audit (PubMed XML + Crossref `updated-by`)
- **Verified Bo Tang (SDNU/Laoshan or ORCID) notices**: **5**
  - **Retractions**: **0**
  - **Expressions of Concern**: **0**
  - **Errata / Corrigenda**: **5**
    1. `PMID 40537511` (`10.1038/s41467-025-61100-w`, *Nat Commun* 2025, pos `12/13`, ORCID+SDNU verified, ErratumFor `40442065`)
    2. `PMID 34165133` (`10.1039/d1cc90224e`, *Chem Commun* 2021, pos `8/8`, SDNU verified, ErratumFor `34114576`)
    3. `PMID 33408765` (`10.7150/thno.56023`, *Theranostics* 2021, pos `5/5`, SDNU verified, ErratumFor `31281544`)
    4. `PMID 30288250` (`10.1039/c8sc90012d`, *Chem Sci* 2018, pos `4/5`, SDNU verified, ErratumFor `29675180`)
    5. `PMID 34592095` (`10.1021/acs.analchem.1c03908`, *Anal Chem* 2021, pos `9/9`, ORCID verified, ErratumFor `34191493`)

## 3. Legal OA Source Data Excel OOXML Forensics
- **Candidates checked**: 23 (22 Nature Portfolio + 1 *Sci Adv*). Two extra PMC OA papers (`10.1039/d5sc05222j`, `10.1016/j.redox.2023.102969`) yielded HTML/JS stubs and were skipped cleanly without bypassing.
- **Valid `.xlsx` audited**: **12 papers / 17 workbooks**
- **Summary verdicts**:
  - **Priority Investigation (`L1`, seed reproduced)**: **2 / 12** (`0` net-new `L1`)
  - **Qualified — Alternative Explanations Possible (`L2`, net-new)**: **4 / 12** (`3` `corresponding_last`, `1` `middle`)
  - **CLEAN (post spectroscopy/x-axis/baseline FP filtering)**: **6 / 12 (50.0%)**

### Priority Investigation (`L1`, Seed Reproduced)
1. **`10.1038/s41467-025-63749-9`** (*Nat Commun* 2025, `corresponding_last`, `MOESM4_ESM.xlsx`, 47 sheets, `workbook_total_formulas=2`, `target_range_formulas=0`): Cross-assay 9-digit decimal-tail-locked ±0.100000000 shifts and exact clones between `Figure 5E` (`ATP fold-change`) and `Figure 5F` (`CCO activity fold-change`) — Normal 5/5 exact, Hypoxia 5/5 `+0.100000000`, HCU (NIR) 3/5 `-0.100000000` — plus **17** high-precision ±0.100000000 cross-assay matches between `Supplementary Fig. 21(a)` (`CCO activity`) and `Supplementary Fig. 21(b)` (`ATP level`).
2. **`10.1038/s41467-026-71350-x`** (*Nat Commun* 2026, `corresponding_last`, `MOESM9_ESM.xlsx`, 30 sheets, `workbook_total_formulas=3`, `target_range_formulas=0`): Reproduced **25/25** cross-species exact / ±0.1 / +0.4 matches between `L. a` (`Fig. 4b-c` cols 3–7) and `B. longum` (cols 33–37), e.g., `0.862631 → 0.962631` (`+0.100000`) and `3.474867 → 3.874867` (`+0.400000`).

### Qualified Packaging / Assembly Anomalies (`L2`, Net-New)
1. **`10.1038/s41467-026-76734-7`** (*Nat Commun* 2026, `corresponding_last`, `MOESM3_ESM.xlsx`): All **2,576** points in `figure S4!F` (`PDT-COF`) match `figure S23a!D` (`PDT-COF after photocatalytic reaction for 10h`) with `max_abs_diff = 0.0`, while `figure S23a!C` (`PDT-COF`) differs (`max_abs_diff = 0.08718`). Consistent with header swap or pristine-spectrum reuse.
2. **`10.1038/s41467-026-71910-1`** (*Nat Commun* 2026, `corresponding_last`, `MOESM5_ESM.xlsx`): **101/101** exact 5-dp absorbance values from `Fig. 2b` (`Alkaline seawater`, 500–600 nm, **0.5 nm step**) appear on `Supplementary Fig. 19` (`Alkaline seawater`, 500–600 nm, **1.0 nm step**), indicating a 2× wavelength-step mismatch.
3. **`10.1038/s41467-024-51130-1`** (*Nat Commun* 2024, `corresponding_last`, `MOESM4_ESM.xlsx`): Column-shift/mispairing in `Fig. 5K!A1` (`NiFe LDH LSV`): pairs `A2=1004` (`NiFe LDH/NF` current from `Fig. 2a!D2`) with `B2=1.90213` (`RuO2/NF` potential from `Fig. 2a!E2`).
4. **`10.1038/s41467-025-60620-9`** (*Nat Commun* 2025, **`middle`**, `MOESM5_ESM.xlsx`): Exact 12-cell numeric duplication (`6 scan rates × 2 curves`, 4–5 dp) between `Figure S23c` (`PW12-CoFe LDH/NF`) and `Figure S23d` (`CoFe LDH/NF`).

### Clean Papers (6 / 12 = 50.0%)
- `10.1038/s42003-024-06245-y`, `10.1038/s41467-024-47121-x`, `10.1038/s41467-024-50687-1` (39 benign formulas + repeated ABTS reference), `10.1038/s41467-024-50519-2` (benign repeated electrolysis-time x-axes), `10.1038/s41467-025-60413-0` (benign XPS background fits), `10.1038/s41467-025-67352-w` (continuous 5-dp heat-map grid).

*Note: Without lab notebooks, raw instrument files, and author replies, forensic findings denote reproducible quantitative anomalies and investigation priority tiers rather than determinations of intent.*
