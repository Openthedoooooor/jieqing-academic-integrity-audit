**[简体中文](../../具体案例/唐波_山东师范大学/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Bo Tang (Shandong Normal University / Laoshan Laboratory): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-8712-7025` · **OpenAlex:** `A5100679233` (API returned `HTTP 429` during collection; career reconstructed from authoritative PubMed and EuropePMC APIs) · **Verified Affiliation:** College of Chemistry, Chemical Engineering and Materials Science, Shandong Normal University; Laoshan Laboratory · **Disambiguated Career Corpus:** `856` verified works (`1997–2026`; `697` `corresponding_last` = `81.4%`) · **Audit Rank:** `96` · **Last Updated:** 2026-12-24

> **Domain Context & Attribution Boundary:** Bo Tang leads a large analytical-chemistry, bioimaging, photocatalysis, and electrocatalysis program collaborating with multiple clinical and chemistry groups. Without access to raw instrument exports, laboratory notebooks, and author replies, every finding below reflects **reproducible quantitative anomalies, Source Data packaging defects, or historical reagent-authentication notices**—**not determinations of intent**. Domain-specific safeguards separate legitimate shared axes (wavelength, electrolysis time, XPS baseline fits) and synthetic DNA nanoprobes from genuine biological or numeric anomalies.

> **At a Glance:**
> - **Official Notice Census (`856` verified works, `1997–2026`):** **`0` retractions**, **`0` Expressions of Concern (EOCs)**, and **`5` routine errata/corrigenda**.
> - **Modality I — Legal OA Source Data Excel OOXML (`12` papers / `17` valid `.xlsx` workbooks; `2` HTML/JS stubs skipped cleanly):**
>   - **`6/12` (`50.0%`) CLEAN** after filtering benign shared x-axes, reference curves, and XPS fits.
>   - **`2/12` Priority Investigation seeds reproduced** (both `corresponding_last`): *Nature Communications* 2025 (`10.1038/s41467-025-63749-9`) exhibits 9-digit decimal-tail-locked exact clones and `±0.100000000` shifts between `Fig. 5E` (`ATP`) and `Fig. 5F` (`CCO`), plus `17` `±0.100000000` matches across `Supp. Fig. 21a/b`; *Nature Communications* 2026 (`10.1038/s41467-026-71350-x`) reproduces `25/25` cross-species (`L. a` vs `B. longum`) 6-dp exact or `±0.1/+0.4` shifts.
>   - **`4/12` net-new secondary packaging/assembly anomalies** (`3` `corresponding_last`, `1` `middle`): an exact `2,576/2,576` 5-dp spectrum header swap/reuse, a `101/101` `0.5 nm` vs `1.0 nm` absorbance wavelength-step mismatch, an LSV column-shift mispairing, and one middle-author `12`-cell table duplication (`S23c == S23d`).
> - **Modality II — Chemistry/Bioimaging-Safe BLAST & PMC JATS XML (`121/121` OA XMLs + `22` ESMs):**
>   - **Biological primers (BLAST):** **`121/121` (`100.0%`) CLEAN** (`9` synthetic DNA nanoprobe/aptamer strands properly segregated; sole biological primer pair targets human `HOTTIP` accurately).
>   - **Statistical math (`statcheck`):** **`121/121` (`100.0%`) CLEAN** (`0` reporting or arithmetic errors).
>   - **Cell-line authentication (`ICLAC v14` Table-1):** **`105/121` (`86.8%`) CLEAN**; **`16/121` (`13.2%`)** primary wet-lab papers (`20` paper–cell-line pairs: `L-02`/`HL-7702`/`L02` `×15`, `SMMC-7721` `×3`, `BGC-823` `×2`; `15` senior, `1` middle) used HeLa-contaminated/misidentified lines. **`0` false STR authentication claims**. Strictly harmonized as a **reagent authentication notice, NOT data fabrication**.
> - **Modality III — Legal OA Image Forensics (`121/121` OA papers, `1,167` figures, `4,780` panels, `2,192` experimental-data panels, `36/36` shortlisted plates visually verified):** **`121/121` (`100.0%`) CLEAN** (`0` confirmed image duplications).

![Bo Tang Full-Career Three-Modality Audit Profile](fig1_career_and_audit_profile_en.png)

---

## 1. Career Disambiguation, Trajectory & Official Notice Census

Identity disambiguation was anchored strictly to ORCID `0000-0002-8712-7025` and verified Shandong Normal University / Laoshan Laboratory affiliations using **PubMed E-utilities/XML** and the **EuropePMC API** (OpenAlex `A5100679233` returned `HTTP 429` during collection, and ORCID's public works endpoint returned `0` items).

### A. Disambiguated Career Summary (`n = 856`)

| Metric | Count | Share / Note |
|---|---:|---|
| Total verified works (`1997–2026`) | **`856`** | Union of PubMed ORCID (`471`), EuropePMC ORCID (`471`), PubMed aff. (`853`), EuropePMC aff. (`863`) |
| Homonyms purged (Modality I baseline) | `10` | No ORCID or SDNU/Laoshan match (M2/M3 independently purged `174` and `1` homonyms respectively) |
| **`corresponding_last` author** | **`697`** | **`81.4%`** |
| `middle` author | `114` | `13.3%` |
| `first` author | `44` | `5.1%` |
| `unknown` role | `1` | `0.1%` |
| Nature Portfolio (`10.1038/*`) | `22` | Primary pool for Modality I Source Data Excel screening |
| PMC OA records (with PMCID) | `127` | `121` legally harvested and analyzed across M2 & M3 |

Publication output expanded from `33` works in `2016` to a sustained `60–82` works per year across `2019–2026`, with senior/last-author share consistently exceeding `85%` in recent years.

### B. Official Notice Census (PubMed XML + Crossref `updated-by`)

- **Retractions: `0`.**
- **Expressions of Concern (EOCs): `0`.**
- **Verified Errata / Corrigenda: `5`** (routine published corrections):

| Notice DOI (`PMID`) | Journal (Year) | Position | Target PMID | Verification Basis |
|---|---|---|---|---|
| `10.1038/s41467-025-61100-w` (`40537511`) | *Nature Communications* (2025) | `12/13` | `40442065` | ORCID + SDNU |
| `10.1021/acs.analchem.1c03908` (`34592095`) | *Analytical Chemistry* (2021) | `9/9` | `34191493` | ORCID |
| `10.1039/d1cc90224e` (`34165133`) | *Chemical Communications* (2021) | `8/8` | `34114576` | SDNU affiliation |
| `10.7150/thno.56023` (`33408765`) | *Theranostics* (2021) | `5/5` | `31281544` | SDNU affiliation |
| `10.1039/c8sc90012d` (`30288250`) | *Chemical Science* (2018) | `4/5` | `29675180` | SDNU affiliation |

---

## 2. Modality I: Legal OA Source Data Excel OOXML Forensics

Of `23` candidate papers checked (`22` Nature Portfolio + `1` *Science Advances*), two extra PMC OA links (`10.1039/d5sc05222j` and `10.1016/j.redox.2023.102969`) returned HTML/JS stubs and were skipped cleanly without bypassing. In total, **`12` papers and `17` valid `.xlsx` workbooks** were audited at raw OOXML level.

**Summary: `6/12` (`50.0%`) CLEAN; `2/12` Priority Investigation seeds reproduced (matching the master ledger); `4/12` net-new secondary packaging/assembly anomalies (`3` `corresponding_last`, `1` `middle`).**

### A. Priority Investigation Seeds (`2/12`, Both `corresponding_last`, Reproduced)

1. ***Nature Communications* 2025 — `10.1038/s41467-025-63749-9` (`PMC12485038` / `PMID 41028003`, pos `8/8` last author)**
   - **Collaboration context:** Joint corresponding teams across Shandong Normal University / Laoshan Laboratory and Qilu Hospital Emergency Medicine.
   - **Workbook & formula status:** `41467_2025_63749_MOESM4_ESM.xlsx` (`47` sheets; **`workbook_total_formulas = 2`, `target_range_formulas = 0`**).
   - **Reproducible anomaly:** Cross-assay 9-digit decimal-tail-locked exact clones and `±0.100000000` shifts between **`Figure 5E` (`ATP fold-change`)** and **`Figure 5F` (`CCO activity fold-change`)**: `Normal` **`5/5`** exact (`Figure 5E!D5:H5 == Figure 5F!D6:H6`), `Hypoxia` **`5/5`** exact **`+0.100000000`** (`Figure 5E!D6:H6 + 0.1 == Figure 5F!D7:H7`), and `HCU (NIR)` **`3/5`** exact **`-0.100000000`** (`Figure 5E!D8,F8,H8 - 0.1 == Figure 5F!D9,F9,H9`). Separately, **`Supplementary Fig. 21(a)` (`CCO activity`)** vs **`Supplementary Fig. 21(b)` (`ATP level`)** shows **`17`** high-precision `±0.100000000` matches. Live status: unretracted, no erratum.

2. ***Nature Communications* 2026 — `10.1038/s41467-026-71350-x` (`PMC13237280` / `PMID 41951622`, pos `12/12` last author)**
   - **Collaboration context:** Joint corresponding teams across Shandong Normal University / Laoshan Laboratory and Hunan Normal University.
   - **Workbook & formula status:** `41467_2026_71350_MOESM9_ESM.xlsx` (`30` sheets; **`workbook_total_formulas = 3`, `target_range_formulas = 0`**).
   - **Reproducible anomaly:** Reproduced **`25/25`** cross-species exact or constant-offset (`±0.1` / `+0.4`) matches at `6` decimal places between `L. a` (`Fig. 4b-c`, cols `3–7`) and `B. longum` (cols `33–37`), including `0.862631 → 0.962631` (`+0.100000`), `3.474867 → 3.874867` (`+0.400000`), and `1.00556 == 1.00556`. The master ledger also notes additional sample-block offset and `BP2 == BP1` probe-clone flags in the same workbook. Live status: unretracted, no erratum.

### B. Net-New Secondary Packaging / Assembly Anomalies (`4/12`, Alternative Explanations Possible)

All four workbooks below contain `0` formulas and exhibit patterns consistent with Source Data packaging, header-swap, wavelength-grid, or copy-paste assembly issues—distinct from the two Priority Investigation seeds:

| DOI (Year) | Journal | Role | Workbook | Anomaly & Plausible Explanation |
|---|---|---|---|---|
| `10.1038/s41467-026-76734-7` (2026) | *Nat Commun* | `corresponding_last` | `MOESM3_ESM.xlsx` (`110` sheets) | All **`2,576/2,576`** wavenumber transmittance values in `figure S4!F` (`PDT-COF`) match `figure S23a!D` (`PDT-COF after photocatalytic reaction for 10h`) with `max_abs_diff = 0.0`, while `figure S23a!C` (`PDT-COF`) differs (`max_abs_diff = 0.08718`); consistent with a column-header swap or pristine-spectrum reuse |
| `10.1038/s41467-026-71910-1` (2026) | *Nat Commun* | `corresponding_last` | `MOESM5_ESM.xlsx` (`57` sheets) | **`101/101`** exact 5-dp absorbance values from `Fig. 2b` (`Alkaline seawater`, `500–600 nm`, **`0.5 nm` step**) are pasted 1-to-1 onto `Supplementary Fig. 19` (`500–600 nm`, **`1.0 nm` step**), producing a `2×` wavelength-step mismatch |
| `10.1038/s41467-024-51130-1` (2024) | *Nat Commun* | `corresponding_last` | `MOESM4_ESM.xlsx` (`23` sheets) | Column-shift mispairing in `Fig. 5K!A1` (`NiFe LDH LSV`): pairs `NiFe LDH/NF` current (`1004`, `Fig. 2a!D2`) with `RuO2/NF` potential (`1.90213`, `Fig. 2a!E2`) |
| `10.1038/s41467-025-60620-9` (2025) | *Nat Commun* | **`middle`** | `MOESM5_ESM.xlsx` (`35` sheets) | Exact **`12`-cell** numeric duplication (`6` scan rates × `2` curves, `4–5` dp) between `Figure S23c` (`PW12-CoFe LDH/NF`) and `Figure S23d` (`CoFe LDH/NF`); likely accidental copy-paste during compilation |

### C. Clean Workbooks (`6/12 = 50.0%`)

- `10.1038/s42003-024-06245-y` (*Commun Biol* 2024, `corresponding_last`, `5` sheets): no anomalies.
- `10.1038/s41467-024-47121-x` (*Nat Commun* 2024, `corresponding_last`, `29` sheets): no anomalies.
- `10.1038/s41467-024-50687-1` (*Nat Commun* 2024, `corresponding_last`, `77` sheets): `39` benign reciprocal/arithmetic formulas (`=1/D23`, `=555*4`) and repeated ABTS reference curves.
- `10.1038/s41467-024-50519-2` (*Nat Commun* 2024, `corresponding_last`, `14` sheets): benign shared electrolysis-time x-axes explicitly labeled in the sheet header.
- `10.1038/s41467-025-60413-0` (*Nat Commun* 2025, `middle`, `26` sheets): benign XPS background baseline fits.
- `10.1038/s41467-025-67352-w` (*Nat Commun* 2025, `middle`, `78` sheets): continuous 5-dp heat-map matrix grid; no cloning or constant-offset anomaly.

---

## 3. Modality II: Chemistry/Bioimaging-Safe BLAST & PMC JATS XML Forensics

From `849` EuropePMC candidates (`174` homonyms purged, `4` errata/correction notices skipped), `671` verified non-notice publications yielded **`121/121` OA PMC JATS XMLs** and **`22` ESM files** across `11` papers (`0` XML fetch failures). Both Priority Investigation seeds are CLEAN in Modality II.

| Sub-check | Scanned Denominator | Verified Findings | Clean Denominator | Classification |
|---|---:|---:|---:|---|
| Biological primer / siRNA / sgRNA BLAST | `121` XMLs + `22` ESMs (`2` bio oligos; `9` synthetic probes segregated) | **`0`** | **`121/121` (`100.0%`)** | No wrong-target or `F == R` primers |
| Statistical reporting & `statcheck` | `121` XMLs (`1/121` inline *P*-value; `0` APA `t/F/χ²/OR/HR/RR`) | **`0`** | **`121/121` (`100.0%`)** | No arithmetic or decision errors |
| **`ICLAC v14` cell-line register** | `121` XMLs (`608` entries; `38` raw → `18` FP/review purged) | **`16` unique papers** (`20` pairs; **`0` false STR claims**) | **`105/121` (`86.8%`)** | **Reagent auth. notice (NOT fabrication)** |

- **Synthetic probe firewall:** Only `1` paper (`PMC6613566`, `2019`) reported biological gene-targeting primers (`HOTTIP` F/R, referenced `54×` in XML; both matched human `ENSG00000243766.8`). Nine synthetic DNA nanoprobe/aptamer/hairpin strands were explicitly segregated rather than misclassified as wrong-target RT-qPCR primers.
- **Primary `ICLAC v14` Table-1 usage (`16` unique papers / `20` pairs, `2016–2025`):** Predominantly historical use of `L-02` / `HL-7702` / `L02` (`15` pairs) as putative normal hepatocytes, alongside `SMMC-7721` (`3` pairs) and `BGC-823` (`2` pairs); `15` papers list Bo Tang as last/second-last author and `1` as middle author. **Zero papers made false `"no misidentified lines / STR-authenticated"` declarations.** This reflects a widespread historical reagent-sourcing issue in Chinese bioimaging literature, not evidence of data fabrication.
- **Purged false positives (`18`):** Journal DOI prefix collisions (`cac2`, *Cancer Communications*, `2`), bibliography author surnames (`McCoy` `4`, `Yamada` `3`), and review/reference-only citations (`9`).

<details>
<summary>Expand full list of 16 primary wet-lab papers (20 ICLAC v14 Table-1 pairs)</summary>

| Year | PMCID | DOI | Role | ICLAC ID | Canonical Line | Matched Token | Count |
|---:|---|---|---|---|---|---|---:|
| 2025 | `PMC12406947` | `10.1039/d5sc04436g` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC-7721` | 2 |
| 2024 | `PMC11575585` | `10.1039/d4sc04962d` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2024 | `PMC10755098` | `10.1016/j.redox.2023.102969` | last | `ICLAC-00575` | `L-02` | `L-02` | 3 |
| 2023 | `PMC10510312` | `10.1021/jacs.3c04303` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2022 | `PMC9354259` | `10.1021/jacs.2c03832` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 2 |
| 2022 | `PMC8759067` | `10.1021/jacs.1c07954` | middle | `ICLAC-00575` | `L-02` | `HL-7702` | 11 |
| 2021 | `PMC8179478` | `10.1039/d0sc05937d` | second_last | `ICLAC-00575` | `L-02` | `HL-7702` | 4 |
| 2020 | `PMC8163019` | `10.1039/d0sc02922j` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC-7721` | 3 |
| 2020 | `PMC8163019` | `10.1039/d0sc02922j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 7 |
| 2020 | `PMC7164213` | `10.1186/s12951-020-00617-2` | last | `ICLAC-00570` | `BGC-823` | `BGC-823` | 4 |
| 2020 | `PMC7164213` | `10.1186/s12951-020-00617-2` | last | `ICLAC-00575` | `L-02` | `L02` | 4 |
| 2019 | `PMC7066677` | `10.1039/c9sc04384e` | last | `ICLAC-00554` | `SMMC-7721` | `SMMC7721` | 4 |
| 2019 | `PMC7066677` | `10.1039/c9sc04384e` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2019 | `PMC6735366` | `10.7150/thno.34837` | last | `ICLAC-00570` | `BGC-823` | `BGC-823` | 2 |
| 2019 | `PMC6735366` | `10.7150/thno.34837` | last | `ICLAC-00575` | `L-02` | `L02` | 23 |
| 2019 | `PMC6592181` | `10.7150/thno.33783` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 7 |
| 2018 | `PMC5869990` | `10.1039/c7sc03878j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 1 |
| 2017 | `PMC5642195` | `10.1039/c7sc02330h` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 6 |
| 2017 | `PMC5427680` | `10.1039/c6sc04293g` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 2 |
| 2016 | `PMC5964966` | `10.1039/c5sc04099j` | last | `ICLAC-00575` | `L-02` | `HL-7702` | 3 |

</details>

---

## 4. Modality III: Legal OA Image Forensics (`121/121 = 100.0%` CLEAN)

Using legal public storage (`AWS S3 pmc-oa-opendata`), `124` OA papers were screened and **`121`** yielded standalone or PDF-extracted figures spanning `2014–2026` (**`1,167` figures**, **`4,780` segmented panels**). Following two-pass computer-vision screening on remote compute, **`36/36` shortlisted comparison plates** were visually inspected at high resolution.

| Pass | Scope | Papers | Panels | Raw Candidates | Plates Verified | Confirmed Hits |
|---|---|---:|---:|---:|---:|---:|
| **Pass 1 (General)** | Intra-figure ORB copy-move, intra-paper & cross-paper dHash | `124` (`121` w/ figs) | `4,780` | `641` (`36` cross-paper) | `20` | **`0`** |
| **Pass 2 (Experimental Data)** | Primary research only (excluding TOC graphics, portraits, reviews) | `119` | `2,192` | `97` | `16` | **`0`** |
| **Total** | **Legal OA image corpus (`2014–2026`)** | **`121`** | **`4,780`** | **`738`** | **`36/36`** | **`0` (`100.0%` CLEAN)** |

All `36` shortlisted plates resolved as benign: standard RSC/ACS/Cell Press graphical-abstract repeats, split-channel confocal and turn-on time-lapse fluorescence (`0 h → 4 h/6 h`), distinct IVIS mouse acquisitions confirmed via `4×` Inferno difference maps, dark negative controls sharing `0–100 μm` scale bars, and repeated RSC author-biography portraits or flow-cytometry axis templates.

---

## 5. Attribution & Scope Limitations

1. **Divergent profile across modalities:** Bo Tang's verified record shows **`0` retractions**, **`0` EOCs**, **`121/121` (`100.0%`) CLEAN** legal OA images (`1,167` figures), and **`121/121` (`100.0%`) CLEAN** biological primer and `statcheck` checks. Integrity concerns concentrate strictly on numerical anomalies inside *Nature Communications* Source Data Excel spreadsheets—led by the two reproduced Priority Investigation seeds—rather than image duplication or reagent-target mismatches.
2. **Multi-institution corresponding structure:** Both Priority Investigation seeds are co-corresponding collaborations involving external clinical or university groups (Qilu Hospital Emergency Medicine; Hunan Normal University), and one of the four secondary packaging anomalies is a middle-author paper. Determining how those spreadsheets were assembled requires raw instrument exports and responses from all corresponding teams.
3. **Scope boundary:** This dossier relies solely on legally accessible open-access literature, public bibliographic APIs, and published Source Data supplements. Paywalled supplements, lab notebooks, and internal processing scripts lie outside the scope of this review.
