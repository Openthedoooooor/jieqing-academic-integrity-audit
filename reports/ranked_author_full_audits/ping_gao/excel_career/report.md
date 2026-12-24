# Full-Career Disambiguation, Official Notice Census & Legal OA Source Data Excel Audit: Ping Gao (高平)

- **ORCID**: `0000-0002-6930-7989`
- **Institution**: Medical Research Institute / Guangdong Academy of Medical Sciences / Guangdong Provincial People's Hospital / South China University of Technology (formerly USTC; Johns Hopkins Chi V. Dang postdoc)
- **Verified OpenAlex ID**: `A5047395375` (**major conflation caught & purged**: OpenAlex merged **82** animal-science papers from a South China Agricultural University homonym onto this profile!)
- **Ranking Seed**: Batch-2 Author #5 (overall rank #10; `5` seed confirmed L1s: `3` Source Data Excel + `2` Primer/shRNA BLAST; `1` qualified)

## 1. Full-Career Disambiguation Summary

| Metric | Value |
|---|---:|
| Raw candidates (OpenAlex + PubMed) | 301 |
| Notice records separated | 8 |
| Homonyms purged (incl. **82** SCAU animal-science) | 202 |
| False-purge check recoveries (`10.1128/mcb.00440-07`, `10.1021/jm301191p`) | 2 |
| **Deduplicated true career corpus (`n`)** | **91** (2007–2026) |
| First author | 3 (incl. 2 also corr) |
| Last and corresponding | 26 |
| Last (not flagged corr) | 6 |
| Corresponding (non-last / co-corr) | 20 |
| Total last or corresponding | 52 |
| Middle author | 36 |
| Seed confirmed L1 DOIs resolved | **5 / 5** |

## 2. Official Notices Census (100% PubMed + Crossref)

- Checked **91** disambiguated career papers (**84** PMIDs, **90** DOIs): **0** retractions, **0** expressions of concern, **3** corrected papers (**5** notice records):
  1. `10.1016/j.ccr.2010.08.009` (*Cancer Cell* 2010, middle) — Erratum `10.1016/j.ccr.2010.10.011` (Oct 2010).
  2. `10.1038/ncomms15278` (*Nature Communications* 2017, last_and_corr) — Author Correction `10.1038/ncomms16195` (PMID `29600805`, Mar 2018; Menin / c-Myc).
  3. `10.1007/s13238-022-00906-6` (*Protein & Cell* 2022, corr) — Correction `10.1093/procel/pwaf036` (PMID `40468822`, Jun 2025 / Jan 2026; DOCK1 / metformin).
- Neither of the 2 recovered papers (`10.1128/mcb.00440-07`, `10.1021/jm301191p`) carries any official notice. Full table in [official_notices.csv](official_notices.csv).

## 3. Legal OA Source Data Excel Forensics (Raw OOXML)

- **Deduplicated OA Excel papers audited**: **15** (**84** cached `.xlsx` workbooks across *Nature*, *Nat Cancer*, *Nat Chem Biol*, *Nat Immunol*, *Nat Commun*, *Cell Death Dis*, *EMBO J*, *EMBO Rep*, *Adv Sci*, *Protein & Cell*, *Life Sci Alliance*).
- **Seed Excel L1s verbatim re-verified**: **3 / 3** (all `corr` or `last_and_corr`!).
- **New unflagged L1s found**: **0** (`1` qualified watch item — NOT escalated to L1 under 0%-FP strictness).
- **Clean OA Excel controls**: **`11/15`** (`5` initially unflagged + `6` raw alerts cleared as 0%-FP benign; `1` additional watch item `10.1038/s41467-023-37227-z` held out of L1).

### Confirmed Excel L1 Table (`3/3` Seed L1s Verbatim Re-Verified from Raw `xl/worksheets/*.xml`)

| DOI | Year | Journal | Role (pos) | Workbook & Sheet (`<f>`) | Verbatim OOXML Evidence |
|---|---:|---|---|---|---|
| `10.1038/s41467-024-45712-2` | 2024 | Nature Communications | `last_and_corr` (19/19) | `MOESM4` :: `Supplementary Fig. 1a` (`sheet49.xml`, WB `<f>=157`, sheet `<f>=55`) | 55/56 glycolysis genes use `-LOG(D_row,10)` in Col E and `D_row == J_row`. **ONLY Row 26 (`HKDC1`)** breaks formula (`E26 <f>=None`): `D26=0.0393153318970296`, `J26=0.0243153318970296` (exact `J26-D26 = -0.0150000000000000`), `E26=1.61411979806517` (`-log10(J26)`, not `-log10(D26)=1.405438053701`). |
| `10.1038/s41589-024-01776-1` | 2024 | Nature Chemical Biology | `corr` (14/15) | `MOESM12` :: `Sheet1` (`sheet1.xml`, WB `<f>=0`, all 10 MOESM `<f>=0`) | 14–16 decimal tail-preserving edits in Fig. 1h Input%: `G18=1.61916308056378` → `E20=0.219163080563789` (`-1.4`) → `G21=0.61916308056378877` (`-1.0`); `H18=1.45324905511828` → `D20=0.24532490551182801` (leading `'0.2'` insert) → `H21=0.84532490551182826` (`+0.6`). |
| `10.1038/s43018-021-00299-1` | 2021 | Nature Cancer | `corr` (19/20) | `MOESM4` :: `Figure 1` (`sheet1.xml`, WB `<f>=0`) | Fig 1e BioRep 1: `K92:M92 == N92:P92` exact 15-sig-fig clone (`17.892864846895637`, `17.979293839027871`, `17.88167230176478`), `N93-K93=+3.000000000000004`, `O93-L93=+3.000000000000007`, `P93-M93=+2.999999999999975` (exact `+3.0` Ct = `8×`). Fig 1i: 16+ exact 15-sig-fig clones (`E151:J153` vs `E161:J163`). |

### Qualified Watch Item (NOT Escalated to L1 — 0% FP)

- `10.1038/s41467-023-37227-z` (*Nat Commun* 2023, `corr` 19/20, `MOESM8` :: `Figure 3e`, `<f>=0`): 2 exact 9-decimal duplicates (`H5=I7=-1.329159664`; `F8=G12=-0.241270432`) and 1 exact `+1.000000000` shift (`H9=-1.477944251` vs `D10=-0.477944251`) among 54 relative proteomics intensity cells. Held as **watch** because raw MS intensities are unavailable to rule out quantized `log2` ratios.

### Cleared Benign Raw Alerts (`6`) & Unflagged Clean Controls (`5`) → **`11/15` Clean**

- **Cleared benign (6)**: `10.1038/s41589-023-01391-6` (exact `count/176` fractions in MOESM29; `<f>=30` in MOESM19), `10.1038/s41590-023-01719-3` (IEEE-754 1–4 dec tails), `10.1038/s41467-024-51882-w` (IEEE-754 2–3 dec tails + reused reference control), `10.1038/s41467-023-43988-4` (IEEE-754 1–3 dec tails), `10.1038/s41467-019-13485-8` (proteomics MW duplicates + IEEE-754), `10.1038/s41419-021-04199-1` (uniform `0.9982496198` normalization factor).
- **Initially unflagged clean (5)**: `10.1002/advs.202416590`, `10.1007/s13238-021-00846-7`, `10.15252/embj.2021108028`, `10.15252/embr.202051519`, `10.26508/lsa.202402978`.

### Seed Non-Excel L1s Verified in Career Corpus (`2`)

- `10.1038/s44318-024-00201-6` (*The EMBO Journal* 2024, `last_and_corr` 12/12) — Primer/shRNA BLAST seed (EPCAM identical F/R primers).
- `10.1038/s44319-026-00829-x` (*EMBO Reports* 2026, `corr` 10/11) — Primer/shRNA BLAST seed (MVK primers match PMVK).

## Deliverables
- `career_ledger.csv`
- `official_notices.csv`
- `excel_verdicts.json`
- `summary.json`
- `report.md`
