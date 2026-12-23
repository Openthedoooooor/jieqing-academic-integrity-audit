# RT-01 Independent Hostile Red Team Report: Un-Red-Teamed Source Data Excel Shard 1

- **Total papers audited**: **90** (`redteam_verdict = API_LOCKED_UNFLAGGED`)
- **Raw workbooks parsed on R2**: **85/90** (51 cached + 36 newly fetched via official OA APIs; 1 legacy `.xls` verified via `xlrd`; 1 HTML Table 2 verified directly from BMC; 2 Wiley `advs` unavailable)
- **Live Crossref/EuropePMC/PubMed sweep**: **0 retracted**, **0 EOC**, **2 published Corrections**, **0 non-Mainland China leaks**

## Verdict Breakdown

| Verdict | Count | Share of Total |
|---|---:|---:|
| `CONFIRMED_PRIORITY_L1` | 81 | 90.0% |
| `QUALIFIED_L1_ALT_POSSIBLE` | 4 | 4.4% |
| `UNVERIFIABLE_NO_RAW_ARTIFACT` | 2 | 2.2% |
| `ALREADY_CORRECTED_OR_EOC` | 1 | 1.1% |
| `RETRACT_CLAIM_FP` | 1 | 1.1% |
| `DEMOTE_TO_L2` | 1 | 1.1% |

**Confirmed Priority L1 survival**: **81/90 (90.0%)** overall, **81/88 (92.0%)** among verifiable artifacts.

## Key Red Team Catches (Hostile Audits That Changed / Refined Claims)

1. **RETRACT_CLAIM_FP (FP-12 Misclassification) — `10.1038/s41419-023-05814-z`**: Listed in the Excel L1 shard with `excel_mechanisms = exact_block_copy`, yet its own brief states it is a pure private GEO accession (`GSE154395`). Raw OOXML scan of `41419_2023_5814_MOESM2_ESM.xlsx` (4 sheets, 0 formulas) found **0 anomalies**.
2. **DEMOTE_TO_L2 (Severity Leakage) — `10.1038/s42003-026-10332-7`**: Raw OOXML confirmed `dup_rows=10`, but the originating cluster's own `evidence_brief` explicitly says `严格定级 L2，需核查成图是否误用同组数据`. It should not be counted in the L1 shard.
3. **ALREADY_CORRECTED_OR_EOC (Conservative Quarantine) — `10.1002/advs.202512494`**: Live Correction `10.1002/advs.76534` (PMID `42559670`, 2026-08-06) confirmed. Full text at `PMC13445308` was gated by reCAPTCHA — stopped immediately per protocol (no bypass). Quarantined out of unaddressed L1.
4. **FP-9 Checked & Ruled Out — `10.1038/s42003-025-09067-8`**: Published Author Correction `10.1038/s42003-026-09544-8` (PMID `41699052`, 2026-02-16) was fetched verbatim from Nature and **only fixes the acronym `FMN (formononetin)` in the Introduction**. It does NOT address Fig. 5B/5C/7F.
5. **Modality Mislabeling (Real Defect, Wrong Modality) — `10.1186/s12871-024-02540-7`**: Verified directly from BMC HTML Table 2 — Row 25 `Intraoperative Sufentanil (ug)` == Row 27 `Intraoperative Etomidate (mg)` == `18.15(2.90) | 17.80(1.95) | 18.17(2.21) | 18.16(1.93)`. Real L1 defect, but it is an inline HTML/JATS table, NOT a Source Data Excel workbook.
6. **QUALIFIED_L1_ALT_POSSIBLE (4 papers)**:
   - `10.1002/advs.201900739`: `Fig1B L4:L16 == S4A L4:L16` (13/13 integers, broken row sum in Fig1B), but `Figure 1B` has 117 live formulas — plausible copy-paste mix-up rather than synthetic RNG.
   - `10.1038/s42003-026-10253-5`: 14 formulas flagged by automated detector in `figure 2` (`=B92/0.946`) are benign normalization (FP-1); separate drag-fill claim in Figs 3–6 requires targeted lane verification.
   - `10.1038/s41423-026-01453-4`: `Fig.1G` present (14 sheets, `f=0`), generic detectors did not hit the claimed `+100` shift or `2D==2H`.
   - `10.1038/s42003-023-05645-w`: `Fig1c` has 400 body-weight rows (`f=0`), generic row/col matcher did not trigger the claimed 74-mouse dual-day clone.
7. **UNVERIFIABLE_NO_RAW_ARTIFACT (2 papers)**: `10.1002/advs.202403095`, `10.1002/advs.202416401` (Wiley `Advanced Science` workbooks not cached on R2 and unavailable via legal OA APIs).

## Verified Live Fabrication Formula Smoking Guns (Raw OOXML)

- **`10.1038/s42003-023-05581-9`** (`total_f=6`): `figure1!AB15 = =AA15*0.571617`, `figure1!AB16 = =AA16*0.571617`.
- **`10.1038/s42003-024-06820-3`** (`total_f=60`): `Fig5G!F9 = =C9+0.08`, `I9 = =C9-0.09` (`-0.081446` negative fluorescence), `F10 = =C10+0.08`, `I10 = =C10-0.09`.
- **`10.1186/s12915-021-01070-9`** (`total_f=80`): `Table S2!D47 = =B53*3-B47-C47`, `G47 = =E53*3-E47-F47`, `V47 = =T53*3-T47-U47`, `Y47 = =W53*3-W47-X47`, `D48 = =B54*3-B48-C48`.

## FP-10 Authorship Hygiene Note

- Automated country matching initially flagged 2 papers that were **false alarms**: `10.1038/s41420-023-01322-3` (API 429/503; confirmed Nanjing Medical University / Nanjing University) and `10.1186/s12915-025-02353-1` (`Shenzhen-Hong Kong Institute of Brain Science` substring triggered `HK_TW_MO`; confirmed Fuqiang Xu, Wuhan/Shenzhen CAS). **0/90** non-Mainland leaks.
