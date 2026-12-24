**[简体中文](../../具体案例/范祖森_中国科学院生物物理研究所/README.md) | English** · [Case Studies Index](../README.md) · [Main Report](../../README.en.md)

# Zusen Fan (Institute of Biophysics, CAS): Full-Career Three-Modality Integrity Audit Dossier

**ORCID:** `0000-0002-7866-8217` · **Institution:** Institute of Biophysics, Chinese Academy of Sciences / University of Chinese Academy of Sciences (IBP, CAS / UCAS; former postdoctoral fellow, Judy Lieberman lab, Harvard CBR Institute) · **Disambiguated Corpus:** `125` papers (`91` last-author, `90` corresponding-author) · **Last Updated:** 2026-12-24

> **At a Glance:** Once `54` homonyms and non-article entries are stripped from the record, Zusen Fan's public bibliography carries **zero retractions**, **zero expressions of concern**, and **`4` confirmed errata or corrections** (with one mislinked PubMed erratum rejected as a false positive). Yet a three-modality audit of legally open-access materials reveals a strikingly asymmetric pattern. Among **`10` OOXML-auditable Source Data Excel papers**, **`5/10` (`50.0%`)** contain confirmed L1 numerical anomalies spanning **four distinct first authors**—including a **newly uncovered, unretracted 2024 *Nature Communications* paper** (`10.1038/s41467-024-50987-6`). Across **`40` legal OA full-text XML papers** (`1,052` unique oligos BLASTed), **`3/40` (`7.5%`)** contain confirmed 0-mismatch wrong-target or chimeric primer pairs (with *Nature Communications* 2021 `10.1038/s41467-021-26718-6` constituting a **dual-modality Excel + BLAST L1**), while `ICLAC v14` cell-line screening and closed-form math/`statcheck` both return **`0/40`**. By contrast, all **`53/53` (`100.0%`)** legally harvested OA papers inspected for image integrity (`1,205` atomic panels) are **visually clean**, with zero confirmed duplications. All **`7` unique unretracted L1 papers** carry no correction or retraction notice.

![Zusen Fan Full-Career Three-Modality Integrity Audit Profile](figures/fig1_career_and_audit_profile_en.png)

---

## 1. Author Disambiguation & Official Notice Census

Rigorous integrity reviews avoid two recurring errors: conflating same-name authors, and counting pre-existing journal notices as new discoveries. Anchoring authorship to institutional lineage (Harvard CBR Institute → IBP CAS / UCAS), co-author networks, and ORCID `0000-0002-7866-8217`, this dossier merges OpenAlex primary profile `A5090352464` (`130` raw works), split profile `A5113821551` (`2` non-article entries), and `53` additional PubMed candidates (`185` raw candidates total).

| Metric | Count | Verification Basis |
|---|---:|---|
| Raw multi-database candidates | `185` | OpenAlex main (`130`) + split (`2`) + PubMed extra (`53`) |
| Recovered from PubMed | `2` | `PMID 19644510` (*Cell Death Differ* 2009), `PMID 21979465` (*Cell Death Differ* 2012) |
| Purged homonyms & non-articles | `54` | `51` PubMed homonyms/notices, `1` plant-biology homonym (2001), `2` dataset depositions |
| Separated notice records | `4` | Tracked separately from the primary paper denominator |
| **True career corpus** | **`125`** | `2` early 1999 entries + `123` peer-reviewed works from 2001–2026 |
| **Author role breakdown** | `9` first / `91` last / `25` middle | Including **`90`** corresponding-author records |
| **Retractions / EOCs** | **`0` / `0`** | Dual-verified via PubMed XML and live Crossref API |
| **Confirmed errata / corrections** | **`4`** | *Cell* 2003, *Nat Immunol* 2016, *Cell Res* 2020, *Cell Res* 2022 |
| **Rejected PubMed mislink (FP)** | **`1`** | `10.1038/s41422-020-0339-0` actually corrects unrelated `10.1038/s41422-020-0317-6` |

> Underlying ledgers: [career_ledger_125.csv](../../具体案例/范祖森_中国科学院生物物理研究所/tables/career_ledger_125.csv) · [official_notices_4.csv](../../具体案例/范祖森_中国科学院生物物理研究所/tables/official_notices_4.csv) · [verified_anomalies_and_controls.csv](../../具体案例/范祖森_中国科学院生物物理研究所/tables/verified_anomalies_and_controls.csv).

Of the `4` confirmed notices, `10.1016/s0092-8674(03)00808-0` (*Cell* 2003) pertains to Harvard CBR postdoctoral work; `10.1038/ni0416-469e` (*Nat Immunol* 2016) fixes a minor Figure 1 legend-title typo; `10.1038/s41422-020-0352-3` (*Cell Res* 2020) updates author information; and `10.1038/s41422-022-00734-7` (*Cell Res* 2022) replaces original Fig. 1c and Fig. 1e colon panels (its Source Data workbooks `MOESM9–11` audited clean here).

---

## 2. Modality I: OOXML Source Data Excel Forensics (`5/10` L1, `5/10` Clean)

Across `55` legally downloaded supplementary files, **`45` Excel workbooks** (`42` OOXML `.xlsx` parsed directly at the raw `xl/worksheets/*.xml` `<v>`/`<f>` layer, plus `3` legacy non-OOXML `.xls` unparsed) span `12` papers, yielding **`10` OOXML-auditable papers**.

### A. Confirmed L1 Excel Findings (`5/10 = 50.0%`, All Unretracted, 4 Distinct First Authors)

| Year | Journal | DOI | First Author | Status | `<f>` | Verbatim Raw OOXML Evidence |
|---|---|---|---|---|---:|---|
| 2024 | *Nat Commun* | `10.1038/s41467-024-50987-6` | Yang Gu | **NEW L1** | `0` | `MOESM8`: `12/12` bit-exact 10-dp floats `[0.9170604218, 0.8806914525, 1.2022481256]` repeated verbatim across **4 distinct cell/patient cohorts & 2 figures** (`Hep3B Non-CSC`, `PLC Non-Sphere`, `Patient #4 Non-Sphere`, `Patient #6 Non-Sphere`); plus `Fig.6!G21 == H21 = 0.4470550794` |
| 2025 | *Nat Immunol* | `10.1038/s41590-025-02081-2` | Nian Liu | Re-verified | `0` | **`90/90`** bit-exact cross-workbook clones across `MOESM4/5/6/10` (three 30-cell blocks: `MOESM10!C31:E40 == MOESM6!C5:E14`, `MOESM4!C35:L37 == MOESM5!G5:P7`, `MOESM5!G29:P31 == MOESM6!C20:L22`) |
| 2022 | *Nat Commun* | `10.1038/s41467-022-32322-z` | Nian Liu | Re-verified | `0` | **`30/30`** bit-exact `shCtrl` clones (`Fig. S1!C41:E50 == Fig. S4!C18:E27`); `Fig. 4!F3:H12` vs `Fig. S1!F29:H38` shows `4/30` exact clones and **`29/30`** exact `0.01`-tail locks |
| 2021 | *Nat Commun* | `10.1038/s41467-021-26718-6` | Yanying Wang | **DUAL L1** | `0` | `Figure 7a` cols `O/R/U/X/AA`: **`25/25`** exact integer shifts (`+7..+11`) preserving full 6-dp mantissas; `Figure 1c → S4c` 7-dp mantissa lock (plus 6 wrong-target primer pairs; see Section 3) |
| 2018 | *Nat Cell Biol* | `10.1038/s41556-018-0194-0` | Pingping Zhu | Re-verified | `0` (`Fig.5`) | `MOESM6::Fig.5`: WT **`8/10`** rows satisfy exact `±15.000000000000%` (`Col C = 1.15×B`, `Col D = 0.85×B`); **`28/30`** rows across WT/KO#1/KO#2 satisfy exact midpoint locks (`≤ 1e-12`) |

> **Fairness note:** In the newly flagged 2024 *Nature Communications* paper (`10.1038/s41467-024-50987-6`), `78` integer `+1` shifts in `Fig.1H` were separately excluded as benign `log2` low-count sequencing values (`log2(3) = 1.584963`). The L1 finding rests strictly on the `12/12` verbatim 10-dp floats across `Fig. 6c` and `Fig. S1f`.

### B. Mathematical Acquittal & Clean Controls (`5/10 = 50.0%`)

To prevent false positives, every flagged pattern was tested against benign mathematical transformations. The standout acquittal is **2026 *Nature Communications* (`10.1038/s41467-026-71620-8`)**: although `Fig. 1a` Col D contains `15` integer-shifted 15-dp mantissa pairs, inverting the transform yields **`2^x / 2^D3` as an exact multiple of `1/3` on `34/34` rows** (`13/34` exact integers to `err ≤ 5e-13`; `21/34` exact `x.33333 / x.66667`), proving they are benign `log2` means of 3 biological replicate integer read counts. Four additional OA Excel papers audited clean:
- `10.1038/s41467-025-66486-1` (*Nat Commun* 2026): `5` workbooks, `198` live formulas, zero cross-sheet exact clones;
- `10.1038/s41467-025-63155-1` (*Nat Commun* 2025): `MOESM11` is a single-cell RNA-seq `log1p` expression matrix; `MOESM3–7` clean;
- `10.1038/s41422-022-00645-7` (*Cell Res* 2022): Source Data `MOESM9–11` clean (separate Nov 2022 image correction noted above);
- `10.1038/s41467-020-17944-5` (*Nat Commun* 2020): `MOESM3` clean.

---

## 3. Modality II: Legal OA Primer BLAST & Full-Text XML (`3/40` L1)

Across **`40` legal OA PMC JATS XMLs** (`2013–2026`, `31` last-author) and **`48` supplementary (ESM) files**, `1,067` raw oligo occurrences (`75.5%` from ESM) yielded **`1,052` unique sequences** screened via `blastn-short` against Human+Mouse RefSeq RNA and `hg38 + chrM`.

### A. Confirmed L1 Primer-Swap Papers (`3/40 = 7.5%`, All 0-mm Exact RefSeq Matches, All Unretracted)

1. **NEW Dual-Modality L1 — *Nat Commun* 2021 (`10.1038/s41467-021-26718-6`, last author, `MOESM1_ESM.pdf`)**
   Already an Excel L1 (Section 2), this paper also publishes **6 complete unrelated human primer pairs (12/12 oligos at `0 mm`)**:
   - `TRMT6` → **`HAND2-AS1`** (`NR_136197.1`)
   - `TRMT61A` → **`INO80`** (`NR_104038.2`)
   - `PPARD` → **`RUVBL2`** (`NR_135578.2`)
   - `PPARA` → **`BMPR1A`** (`XM_047425680.1`)
   - `PPARG` → **`ID1`** (`NM_181353.3`)
   - `TCF7` → **`HNF4A`** (`NM_001287183.2`)

2. **NEW Cross-Paper Copy-Paste — *Nat Commun* 2017 (`10.1038/s41467-017-01788-7`, last author, `MOESM1_ESM.pdf` L183)**
   `mMaf` pairs a genuine `Mouse:MAF` forward primer (`AGGATGGCTTCAGAACTGGC`, `0 mm`) with a **`Mouse:TTLL9`** reverse primer (`TGCTCATCCATGTAGGTGTGG`, `0 mm`)—verbatim identical to `mTTLL9_R` in Zusen Fan's own *Nat Commun* 2018 (`10.1038/s41467-018-03008-2`).

3. **Seed Re-Verified & Expanded — *Nat Commun* 2018 (`10.1038/s41467-018-03008-2`, `MOESM1_ESM.docx` Table 1)**
   Direct re-verification confirms **5 chimeric or cross-species primer pairs** (all `0 mm`): `mSox2` (`F=Sox2 / R=Zfp42`), `hSOX2` (`F=SOX2 / R=ZFP42`), `mRex1` (`F=Zfp42 / R=Rexo1`), `hREX1` (`F=ZFP42 / R=POU5F1P4`), and `hESRRB` (`F=Human ESRRB / R=Mouse Esrrb`).

### B. Clean XML Arms & Acquittals

- **BLAST-clean OA XMLs:** **`37/40` (`92.5%`)** (official gene synonyms `CCP2/3/4 = AGBL2/3/1`, `Klf2`, and predicted snoRNA host loci properly excluded).
- **ICLAC v14 Table-1 misidentified cell lines:** **`0/40` (`0.0%`)**. One automated hit—`DAPT` in `10.1002/advs.202504054` (*Adv Sci* 2025)—was acquitted because body text explicitly refers to the Notch/γ-secretase chemical inhibitor drug, not the HeLa-contaminated cell line.
- **Closed-form math / `statcheck`:** **`0/40` (`0.0%`)**.

---

## 4. Modality III: Legal OA Image Forensics (`53/53` Clean) & Scope Boundaries

Using strictly AWS S3 `pmc-oa-opendata` and HTTP-200 OA publisher PDFs, **`53` legal OA papers** (out of `134` PubMed-disambiguated candidates; **`1,205` atomic panels**) underwent RootSIFT + RANSAC affine matching, warped-overlap NCC, and flip/rotation sweeps across **`72,786` candidate pairs**. All **`31` compact 4-panel Inferno diffmap plates and context verification crops** were inspected visually:

- **Confirmed image duplications / manipulations:** **`0`** (**`53/53 = 100.0%`** clean).
- **Notable verifications:** `PMID 25225459` (*J Exp Med* 2014) Fig. 2F (`NCC = 0.9417`) is a paired high-magnification inset of the exact same KO bone marrow H&E section; `PMID 26426078` (*J Clin Invest* 2015) `7721` vs `LM3` `OCT4` strips show distinct pixels across all three bands under 4× Inferno diffmap; `PMID 23472109` (*PLoS One* 2013) carries a minor legend typo (`"40uM"` printed twice) with zero data-integrity impact.
- **Unaudited boundary transparently disclosed:** **`81/134`** non-OA or embargoed articles (including the `4` previously corrected papers) could not be legally harvested for image screening and are reported strictly as **unaudited**, not clean. Likewise, `250` unresolved oligo strings reached the 300 s timeout cap in local NCBI `nt`; only 0-mm RefSeq hits verified directly from raw XML/DOCX/PDF tables are reported as L1 findings.

---

## 5. Fair Attribution & Editorial Next Steps

Taken together, the record points neither to an isolated clerical slip nor to pervasive image splicing. Within the legally auditable open-access corpus, image and cell-line screening are clean, whereas **OOXML Source Data anomalies (`5/10`) recur across four distinct first authors between 2018 and 2025**, **three *Nature Communications* papers carry 0-mm wrong-target or cross-paper-copied primers**, and **2021 *Nature Communications* (`10.1038/s41467-021-26718-6`) fails both modalities simultaneously**. Because Zusen Fan serves as last or corresponding author on all `7` unique unretracted L1 papers, the proportionate next step is for the corresponding author to supply unedited raw experimental records, instrument exports, and verified primer sequences to the respective journals (*Nature Communications*, *Nature Immunology*, and *Nature Cell Biology*) for independent editorial review.
