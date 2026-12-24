# Modality 3 Image Forensics Audit — Rank 138 (`overall_rank 140`): Youming Lu (`鲁友明`)

- **Institution**: Tongji Medical College, Huazhong University of Science and Technology (formerly LSU Health Sciences Center, University of Central Florida, University of Calgary)
- **Identifiers**: ORCID `0000-0002-6754-4411` | OpenAlex `A5033478356`
- **Seeds**:
  - `10.1038/s41467-025-58591-y` (`PMID 40210897`, `PMC11985912`, *Nat Commun* 2025, `last/corr`, `HUST`, Crossref `update-to`: **none**)
  - `10.1038/s43587-025-01028-4` (`PMID 41419665`, `PMC12823430`, *Nat Aging* 2026, `last/corr`, `HUST`, Crossref `update-to`: **none**)
- **Overall Modality 3 Verdict**: **CLEAN** — **0 confirmed `L1`/`L2`/`L3`** image integrity findings across **57 harvested legal OA papers** (**438 native figures**, **2,175 extracted sub-panels**).

---

## 1. Strict Disambiguation & Denominators

Anchored on ORCID `0000-0002-6754-4411`, PubMed EFetch XML (`"Lu, Youming"` & `"Lu, You-Ming"` + initials strictly gated by affiliation/domain), and EuropePMC. OpenAlex returned `HTTP 429` (rate-limited), so the authoritative corpus derives from ORCID + PubMed + EuropePMC.

| Metric | Count |
|---|---:|
| Candidate PMIDs EFetched | 192 |
| **Accepted verified papers (all)** | **131** |
| **Rejected homonyms / out-of-scope** | **61** (`no_target_author_name`: 7, `homonym_no_aff_or_coauthor`: 41, `unrelated_domain_homonym`: 11, `initials_unverified`: 2) |
| Accepted with PMCID (incl. notices) | 85 |
| Primary OA PMCID corpus (excl. notices) | 80 |
| Notice-linked records flagged (PubMed XML) | 16 (8 erratum/author-correction pairs; **0 retractions**) |

### Clean Denominator Breakdown

| Stratification | All Verified (`n=131`) | Primary OA PMCID (`n=80`) |
|---|---:|---:|
| **Era**: `pre-2022` / `2022–2026` | 79 / 52 | 45 / 35 |
| **Affiliation**: `US/Canada` / `HUST` | 14 / 117 | 6 / 74 |
| **Role**: `last/corr` / `middle` | 70 / 61 | 40 / 40 |

*Prior published errata/author corrections noted (for transparency, 0 retractions)*: `10.1186/s40478-016-0398-0` (*Acta Neuropathol Commun* 2016 → Erratum 2017), `10.1007/s12035-017-0621-4` (*Mol Neurobiol* 2018 → Erratum 2018), `10.1038/s41422-020-0273-1` (*Cell Res* 2020 → Erratum 2021), `10.1111/acel.13144` (*Aging Cell* 2020), `10.1038/s41418-020-00685-9` (*Cell Death Differ* 2021 → Correction 2024), `10.1038/s41421-024-00706-8` (*Cell Discov* 2024 → Author Correction 2025), `10.1038/s41593-025-02137-4` (*Nat Neurosci* 2026 → Author Correction 2026).

---

## 2. Legal OA S3 Harvest & 2-Stage CV Screening (Executed on R2)

- **AWS S3 `pmc-oa-opendata` harvest** (`OMP_NUM_THREADS=4`, 4 workers):
  - `57 / 80` papers yielded native-resolution figures (`438` native figures, `2,175` extracted sub-panels; `23` older/embargoed PMCIDs unavailable via S3).
  - Both seed papers harvested cleanly (`PMC11985912`: 8 figs / 74 panels; `PMC12823430`: 17 figs / 109 panels).
- **2-Stage RootSIFT/RANSAC/Bio-HP-NCC/dHash CV screen**:
  - `2,154` panels feature-extracted (`21` skipped low-texture).
  - `59,522` intra-paper pairs checked.
  - `2,318,781` cross-paper pairs screened (Stage 1 vectorized dHash + HP-NCC) → `1,783` checked (Stage 2 SIFT/RANSAC) → **`0` cross-paper hits**.
  - `432` raw CV candidates → `33` publisher `_OC`/`_PB` mirror file pairs removed (`PMC9327780`, Taylor & Francis duplicate assets) → **`399` non-mirror candidates** (`83` intra-paper cross-figure, `316` intra-figure; `198` bio-like, `201` non-bio; `398` translation/scale, `1` `rot18`).

---

## 3. Mandatory High-Resolution Local Visual Gate (`read_file`, 28 Plates)

All **28 top diverse comparison plates** (`plates/plate_01_*.jpg` – `plates/plate_28_*.jpg`, each `<=200 KB`, side-by-side + 4× Inferno diffmap + CLAHE + 50/50 overlay) were visually inspected locally at `MediaResolution="high"` and cross-checked against JATS XML captions where needed:

- **Confirmed `L1` / `L2` / `L3`**: **`0`**
- **Benign false positives cleared**: **`28 / 28`**
  - Chart / bar / MWM / fiber-photometry template matches: `14` plates (incl. `PMC11985912` Fig5/Fig8 `rot18`, `PMC12823430` `Extended Data Fig. 2` 8M vs 11M MWM cohorts, `PMC11333582` Fig3–5, `PMC6313134`, `PMC11952098`).
  - Graphical abstract / working model / Scheme mirrors: `4` plates (`PMC10866652` JCI GA, `PMC13864735` GA vs Scheme 1, `PMC12823430` `Extended Data Fig. 4` GPR120 structure re-displayed in `Extended Data Fig. 10` working model).
  - Split-channel IF overlays (same FOV): `2` plates (`PMC13864735` `Figure 8` DAPI/multiplex IF, `PMC8410866` `Figure 9` ANP/Merge).
  - Distinct microscopy / protein-structure / schematic-layout pairs: `8` plates (`PMC11789155`, `PMC10120297`, `PMC13864735` `Figure 5`, `PMC8393810`, `PMC11967786`, `PMC8744342`).

Full per-plate verdicts are recorded in [image_verdicts.json](image_verdicts.json) and machine-readable metrics in [summary.json](summary.json).

---

## 4. Hygiene & Storage Compliance

- All bulky temporary directories on R2 (`raw_figs/`, `pdfs/`, `xmls/`) have been deleted.
- Programmatic audit confirms **`0` absolute server home-directory path leaks** and **`0` raw email leaks** in all synced JSON/MD deliverables.
