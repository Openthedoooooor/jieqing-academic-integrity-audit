# Rank 111 — Jing Yuan (`袁晶`, Xiamen University) Modality 2 Audit Report

**Modality**: *Plasmodium*/Parasite-Safe Oligo/BLAST + ESM `.docx/.xlsx` + PMC JATS XML ICLAC v14 & Clinical/ML Math  
**ORCID**: `0000-0002-8907-9143` | **OpenAlex**: `A5043219268`  
**Seeds**: `10.1038/s41467-023-38516-3`, `10.1038/s41467-025-64158-8`  
**Field**: Malaria *Plasmodium* genetics (*P. yoelii* 17XNL / *P. falciparum* / *Anopheles*)

## 1. Clean Denominators, Homonym Firewall, Era & Role Split

| Metric | Count | Notes |
|---|---:|---|
| Total malaria items retained | **39** | Union of Europe PMC (ORCID + name), ORCID API, PubMed ESearch/EFetch |
| Primary peer-reviewed articles | **32** | Excluding 1 notice, 5 preprints, 1 patent entry |
| Primary OA articles audited (JATS XML) | **26** | 100% downloaded & parsed (`26/26` XMLs + `1/1` notice XML) |
| Notices segregated | **1** | `PMC8408611` (`10.15252/embj.2021109070`, correction to `PMC7327484`) |
| Preprints segregated | **5** | bioRxiv / Research Square preprints |
| Patents segregated | **1** | 2011 malaria-compounds patent without DOI/PMID/journal |
| Homonyms / non-malaria purged | **68** | Strictly purged Shenzhen Third People's Hospital COVID/infectious-disease & unrelated `Jing Yuan` records |

**Primary Peer-Reviewed Era Split (`n=32`)**: `NIH_NIAID_US`: 4, `NIH_NIAID_US_inferred`: 2, `XMU_China`: 25, `XMU_China_inferred`: 1
**Primary Peer-Reviewed Role Split (`n=32`)**: `corr_or_last`: 19, `first_or_co1`: 2, `middle`: 11
**Audited OA Role Split (`n=26`)**: `corr_or_last`: 15, `first_or_co1`: 2, `middle`: 9

## 2. Sub-Modality Results (0% FP Verified)

| Sub-Modality | Audited Denominator | Verified Hits | Clean Rate | Notes |
|---|---:|---:|---:|---|
| Parasite-safe Oligo (`F==R` / homopolymer / dup-pair) | **26 OA papers** (`78` oligo rows across `2` papers with parsed tables) | **1** (`JY-SEQ-001`, pure `F==R` copy-paste) | `25/26` (`96.2%`) | All `78` *Plasmodium*/vector oligos segregated (ZERO blasted against human/mouse RefSeq); `0` mammalian host oligos requiring BLAST |
| ICLAC v14 Cell Line Screen (`608` entries: 560 T1 + 48 T2) | **26 OA XMLs** | **0** | `26/26` (`100.0%`) | Hyphen-normalized; parasite strains (`17XNL`, `3D7`, `Dd2`, `NF54`, etc.) cleared |
| `statcheck` + Fraction-Pct + OR/HR/RR CI Math | **26 OA XMLs** | **0** | `26/26` (`100.0%`) | `scipy.stats` enabled; `0` decision-error mismatches |

## 3. Verified Finding (`JY-SEQ-001`, Live Crossref Confirmed Unretracted)

- **Paper**: *eLife* 2022 (`PMC9293000`, `PMID: 35775739`, `10.7554/eLife.77447`, `corr_or_last`, `XMU_China`) — *Inner membrane complex proteomics reveals a palmitoylation regulation critical for intraerythrocytic development of malaria parasite* (verified unretracted via live PubMed `esummary` & Crossref API: `references=[]`, no retraction/erratum/correction notice).
- **Artifact**: `elife-77447-supp3.xlsx` (`Sheet2`, section *Oligos for PCR-based site mutagenesis*, cells `D84` & `F84`).
- **Label**: `cdpk1_C252A` — `VWSCGVI (249-255 residues) replaced with VWSAGVI`.
- **Defect**: Exact verbatim 44-nt same-strand `F == R` copy-paste:
  - Forward (`D84`): `AATGAAAAATGTGATGTCTGGTCAGCTGGTGTAATTATGTATAT`
  - Reverse (`F84`): `AATGAAAAATGTGATGTCTGGTCAGCTGGTGTAATTATGTATAT`
- **Control comparison**: All other 7 mutagenesis rows in the same section (`R077–R083`: `dhhc2_C128A`, humanized `dhhc2_C128A`, `gap45_C5A`, `gap45_C140A`, `gap45_C156A/C158A`, `gap45_C169A/C172A`, `cdpk1_C3A`) contain properly reverse-complementary F/R primer pairs.
- **Calibrated assessment**: Pure `F==R` copy-paste reporting error in a supplementary Excel primer table (not a BLAST wrong-target error; does not by itself imply experimental data fabrication).

## 4. Cleared Automated Alerts (`0%` FP Gate)

- **`JY-CLR-001` (`PMC9293000`, `elife-77447-supp3.xlsx`, rows `R044/R045/R047/R048`)**: `Pisp3-BirA*-Cyto`, `Pisp3-Tb-Cyto`, `Pisp1-BirA*-Cyto`, and `Pisp1-Tb-Cyto` share the same `NheI+ATG+HA-tag` / `NcoI+HA-tag-RC` duplex oligo. Cleared as **100% BENIGN** intentional cytoplasmic control tag cassette.

## 5. External Access Limitations (Transparently Disclosed)

- **Springer Nature ESM HTTP 503**: During the audit window, `static-content.springer.com` returned `HTTP/1.1 503 Backend is unhealthy` (Varnish), preventing automated download of supplementary MOESM `.xlsx/.docx/.zip` files for **7** *Nature Communications* papers (listed in `summary.json`). JATS XMLs for all 26 primary OA papers were retrieved and audited cleanly.
- **OpenAlex HTTP 429**: Mitigated via full union of Europe PMC (ORCID + name), ORCID Public API, and PubMed ESearch/EFetch.
- **eLife v3 retrieval**: All 4 `PMC9293000` supplementary files (`.xlsx`/`.docx`) were successfully downloaded via versioned `cdn.elifesciences.org` `-v3` URLs.

## 6. Hygiene Confirmation

- Remote path leaks (`[REMOTE_PATH]): **0**
- Raw email addresses: **0**
- Parasite-safe protocol enforced: **YES** (`0` *Plasmodium*/*Anopheles* oligos blasted against human/mouse RefSeq)
