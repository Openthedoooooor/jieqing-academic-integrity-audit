# Modality 1 Audit Report — Chengqian Yin (`尹成骞`, SZBL)
**Rank**: 150 (`overall_rank 152` in master CSV) | **ORCID**: `0000-0003-4247-6245` | **OpenAlex**: `A5009124230`  
**Verified Career Arc**: USTC BSc (2010) → Drexel University PhD (2012–2016) → Boston University (Rutao Cui lab) & Harvard/MGH Postdoc (2016–2020) → Shenzhen Bay Laboratory (SZBL) PI (2020–present).

## 1. Homonym Firewall & Full-Career Corpus
- **Merged candidates** (ORCID + OpenAlex + PubMed XML + EuropePMC): **70**
- **Kept clean corpus**: **35** papers (`SZBL_China`: 14, `US_BostonUniv` incl. Harvard-MGH: 16, `PhD_DrexelUniv`: 5)
  - Author roles: `first`: 4, `last`: 4, `middle_or_other`: 27
- **Purged homonyms**: **35** papers cleanly isolated:
  - *Chengqian Yin*, Beijing Anzhen Hospital, Capital Medical University (Cardiology / Valvular Heart Disease)
  - *Chang-Qing Yin*, Westlake University / Zhejiang University (`Yin CQ` initials-only collision)
  - Other unrelated affiliations (Harbin Renal Division, *Huan Jing Ke Xue*)

## 2. Official Notices (PubMed XML + Live Crossref `updated-by`)
- **35/35** kept DOIs checked live via Crossref `updated-by` and PubMed `CommentsCorrectionsList`.
- **0 Retractions**, **0 Expressions of Concern**, **0 Errata/Corrigenda** found across the verified corpus.

## 3. Legal OA Source Data Excel OOXML Forensics (AWS S3 `pmc-oa-opendata`)
- **6 papers with extracted Excel workbooks** (**17 unique `.xlsx` workbooks scanned**, all 12 detectors + comments/metadata + 11 Benign FP Traps + Guardrails #1–#8).
- **Transparent large-archive skips**: `PMC11914110` (*EMBO J* 2025) `MOESM3_ESM.zip` (105.08 MB) and `MOESM8_ESM.zip` (272.57 MB) exceeded the 50 MB download cap and were logged transparently (`MOESM4–7` & `MOESM9` unpacked and scanned cleanly; `4/4` Excel workbooks **CLEAN**).

### Headline Verdicts (`4/6 CLEAN | 1/6 Priority L1 | 1/6 Qualified L2`)

| PMCID / DOI | Journal (Year) | Author Role | Workbooks | Disposition | Key Raw Evidence |
|---|---|---|---|---|---|
| `PMC11746948` / `10.1038/s41467-025-56344-5` | *Nat Commun* (2025) | **last** (SZBL) | 3 (`MOESM3,4,7`) | **🔴 Priority L1 (Seed #1 Reproduced)** | **`MOESM7` sheet `Fig. 6` (Fig. 6a, A375 RSL3)**: `wb_formulas=0`, `target_range_formulas=0`. Comparing `sh-Ctrl` (`P2`, `P:R`) vs `sh-Ctrl` (`AB2`, `AB:AD`): Rep #2 (`Q3:Q12 == AC3:AC12`) and Rep #3 (`R3:R12 == AD3:AD12`) are **20/20 bit-identical**. Rep #1 matches at `0 μM` (`101.7`), then subtracts **exact `-5.0` across 6 consecutive doses** (`0.025`: `100→95`, `0.05`: `98.6→93.6`, `0.1`: `90→85`, `0.25`: `63.4→58.4`, `0.5`: `28.8→23.8`, `1`: `13.9→8.9`), then `-2.0, +1.0, +0.8` at `2.5–10 μM`. Also 2 half-unit (`...5`) midpoints in `Fig. 5` (`D20:F20`, `J21:L21`). *Supp Fig. 9 `HT1080 DMSO` (30/30 identical) segregated as benign shared control.* |
| `PMC11582648` / `10.1038/s41467-024-54140-1` | *Nat Commun* (2024) | middle (18/19) | 1 (`MOESM4`) | **CLEAN (Excel)** | 15 sheets, `wb_formulas=0`, 0 comments, 0 detector hits. Seed #2 belongs to a non-Excel modality (e.g., BLAST/image). |
| `PMC12646662` / `10.1172/jci188249` | *J Clin Invest* (2025) | **middle (4/10)** (BU) | 1 (`s142.xlsx`) | **🟠 Qualified L2 (Net-New, Middle Author)** | 97 sheets, `wb_formulas=0`. Sheet **`S2F` Day 3** (`B2:B6` `WT` vs `C2:C6` `C618S`): **5/5 bit-identical values** (`[5.082, 3.726, 3.888, 5.29, 4.5125]`, `p=1.0000`); Days 6/9/12 differ completely and remain NS (`p=0.73, 0.54, 0.19`). Yin is **middle author (4/10)**, not corresponding/last. |
| `PMC11914110` / `10.1038/s44318-025-00369-5` | *EMBO J* (2025) | **last** (SZBL) | 4 (from ZIPs) | **CLEAN** | 0 detector hits, 0 flagged comments across `2A-B,D-F,H-I`, `3C,E,J,L-M`, `4F,O,Q-R`, `5E-F,I-J,M-N`. |
| `PMC11096375` / `10.1038/s41467-024-48347-5` | *Nat Commun* (2024) | middle (15/20) | 1 (`MOESM4`) | **CLEAN** | 11 sheets, `wb_formulas=20`, 0 detector hits, 0 flagged comments. |
| `PMC5772495` / `10.1038/s41467-017-02687-7` | *Nat Commun* (2018) | middle (4/30) | 7 (`MOESM3–9`) | **CLEAN** | 1 raw D1 alert (`Annotation` `Start_Position == End_Position`) rejected as benign SNV coordinates. |

## 4. Benign False-Positive Rejections
- `PMC11746948` `MOESM3` (`Palmitoylated proteins`): 21 integer `-5` hits are benign spectral counts (`5` vs `0`).
- `PMC11746948` `MOESM7` (`Supplementary Fig. 9`, `HT1080 DMSO`): 30/30 identical cells across all 3 replicates — segregated as potential shared control (`Trap #1`).
- `PMC11746948` `MOESM7` (`Supplementary Fig. 1`): repeated dose axis (`0, 0.025, 0.05, ...`) — benign axis column (`Trap #2`).
- `PMC12646662` `s142.xlsx` (`S10A`): `slope=-1.0, intercept=1.0` — benign complementary proportions summing to `1.0` (`Trap #5`).
- `PMC5772495` `MOESM4` (`Annotation`): `Start_Position == End_Position` — benign SNV coordinates.

## 5. Privacy & Hygiene Verification
- All deliverables scrubbed of server user paths, Windows paths, emails, and raw non-author Excel usernames (`docProps/core.xml` redacted).
- Bulky temporary downloads removed from R2 after sync.
