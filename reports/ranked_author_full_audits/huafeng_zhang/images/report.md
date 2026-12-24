# Full-Career Legal OA Image Forensics Audit — R31 Huafeng Zhang (张华凤)

- **Rank / Batch**: Batch 7 #1 — R31
- **Identity Pins**: ORCID `0000-0001-9923-7531` | OpenAlex `A5100603592`
- **Institutions**: University of Science and Technology of China (USTC, Hefei); former postdoctoral fellow at Johns Hopkins University School of Medicine
- **Audit Date**: 2026-12-24
- **Compliance**: Strictly Legal OA only (zero paywall/403 bypasses); all heavy compute executed remotely; zero PII and zero PDFs synced locally.

## 1. Identity-Pinned Corpus & Shared-Lab Attribution

| Metric | Count |
|---|---:|
| Raw deduplicated candidates (ORCID + OpenAlex + EuropePMC) | 163 |
| Purged homonyms (pre-screen affiliation/topic filter) | 15 |
| Purged homonyms (post-visual OpenAlex merge artifact: Northwest A&F pepper papers `10.1093/hr/uhac203`, `10.3390/ijms23052537`) | 2 |
| **Total purged homonyms** | **17** |
| Separate correction / corrigendum notices (`10.1038/ncomms16195`, `10.1172/jci69244`) | 2 |
| **Net clean disambiguated career papers** | **144** |
| — `shared_with_Ping_Gao` (overlapping Batch 2 Ping Gao dossier) | 51 |
| — `independent_of_Ping_Gao` | 93 |
| Retracted clean papers (both JHU Semenza-lab postdoc era, `independent_of_Ping_Gao`) | 2 |

> **Fair Attribution Note on Retracted Papers**: The 2 retracted papers in the career corpus (`10.1073/pnas.0909353106` [*PNAS* 2009, `PMC2764905`] and `10.1074/jbc.m800102200` [*JBC* 2008, `PMC2447655`]) are early Johns Hopkins University postdoctoral papers from the Semenza laboratory and are distinct from Huafeng Zhang's independent USTC laboratory output.

## 2. Legal Open Access Harvest Denominator

| Status | Raw Attempted (147) | Notes |
|---|---:|---|
| `oa_harvested` | **39** | `24` reused legally from Batch 2 Ping Gao OA PDFs + `15` OpenAlex direct HTTP-200 OA PDFs (**36 net clean** after separating 2 homonyms & 1 *JCI* corrigendum PDF) |
| `paywalled_or_403` | 38 | Not bypassed |
| `oa_fetch_failed_or_html` | 14 | Non-PDF HTML landing pages or network timeouts |
| `no_oa_url` | 56 | No legal OA PDF URL available |

Net clean OA coverage split: **25 `shared_with_Ping_Gao`** + **11 `independent_of_Ping_Gao`** = **36 net clean OA PDFs**.

## 3. Bounded Scalable CV Screening

- **Total panels extracted**: `1,847` (`1,192` atomic sub-panels; `1,701` non-chart photo/blot panels)
- **Panels ORB-indexed**: `1,670` across `37` PDFs with embedded images
- **Intra-paper exhaustive matching**: `47,296` pairs verified (`IoA < 0.35`, skipping parent/child) → `546` geometric hits
- **Cross-paper bounded matching**: pHash + FLANN LSH shortlist = `537` pairs (capped at `K <= 2,000`) → `537` verified → `14` geometric hits
- **Visual plates rendered & inspected**: **`32/32`** (`2.54 MB` total, all `< 150 KB` each)

## 4. Visual Verification Verdicts (`0%` False Positives)

- **New Unretracted L1**: **`0`** (`0` independent, `0` shared with Ping Gao)
- **New Unretracted L2**: **`0`**
- **Ground-Truth / Corrigendum Recalls (`2`)**:
  1. **`PMC5424160`** (`10.1038/ncomms15278`, 2017 *Nature Communications*, **`shared_with_Ping_Gao`**, Plate `#03`): Fig. 6l vs Fig. 6n (Nile Red / Merge). Already covered by Author Correction *Nat Commun* 2018 Mar 30;9:16195 (`10.1038/ncomms16195`, `PMC5882464`).
  2. **`PMC3533298`** (`10.1172/jci64993`, 2012 *Journal of Clinical Investigation*, **`independent_of_Ping_Gao`**, Plates `#07` & `#22`): Matched its own published 2013 *JCI* Corrigendum (`10.1172/jci69244`), confirming it is NOT an unretracted cross-paper duplication.
- **Additional Shared Known-Corrected Paper in Corpus**: `PMC9237198` (`10.1007/s13238-022-00906-6`, 2022 *Protein & Cell*, `shared_with_Ping_Gao`) — already corrected via `10.1093/procel/pwaf036` (`PMC12888915`) and already tracked in Ping Gao's Batch 2 dossier.
- **Benign FP / Homonym Rejections**: `29/32` plates rejected (publisher logos, same-page layered heatmap/3D molecular raster duplicates, schematic icon, same-figure fluorescence/BF channel splits, bar/curve/KM-table templates, Western blot box/label frames, and 3 plates from 2 purged Northwest A&F pepper homonyms).
