# Modality 3: Legal OA Image Forensics Report — Cliff Y. Yang (Rank 99)

- **Subject**: Cliff Y. Yang (Sun Yat-sen University Zhongshan School of Medicine; formerly UC San Diego Ananda Goldrath lab)
- **Identifiers**: ORCID `0000-0002-2162-2912` | OpenAlex `A5035657151`
- **Seeds**: `10.1038/s41467-021-24352-w`, `10.1038/s41467-026-69959-z`
- **Verdict**: **CLEAN (`0` confirmed L1/L2 image duplication or manipulation hits across 5/5 legal OA figure-bearing papers, 129 raster images/pages, ~643 visual sub-panels, and 24/24 locally visually inspected comparison plates)**

## 1. Verified Corpus & Legal OA Coverage

Career anchored strictly via verified ORCID XML, exact forename disambiguation, and verified immunology affiliations (`12` verified career articles total; generic `Y. Yang` / unrelated `Cliff Yang` homonyms such as `10.1021/acs.joc.5c00476`, `10.1111/ans.16722`, and `10.1136/gutjnl-2025-335577` were strictly excluded).

| Year | PMCID | DOI | Journal | Era / Geography | Authorship Role | Legal OA Figures Harvested | Crossref Notice |
|---:|---|---|---|---|---|---|:---:|
| 2026 | `PMC13039115` | `10.1038/s41467-026-69959-z` | *Nature Communications* | `SYSU_China` | `corresponding_last` | 6 main figs + 58 supp pages (MOESM1–3) | None |
| 2024 | `PMC10762000` | `10.1038/s41467-023-43650-z` | *Nature Communications* | `SYSU_China` | `co_corresponding` | 7 main figs + 46 supp pages (MOESM1–3) | None |
| 2021 | `PMC8253787` | `10.1038/s41467-021-24352-w` | *Nature Communications* | `SYSU_China` | `corresponding_last` | 8 main figs + 29 supp pages (MOESM1–2) | None |
| 2019 | `PMC6719428` | `10.1084/jem.20190041` | *J. Exp. Med.* | `US_China_collab` | `corresponding_last` | 8 main figs (incl. GA) + 6 SM pages | None |
| 2011 | `PMC3320042` | `10.1038/ni.2131` | *Nature Immunology* | `US_other` | `middle` | 7 main figs + 11 supp pages | None |

- **Unavailable legally via AWS S3 `pmc-oa-opendata` (XML-only / non-OA / paywalled)**: `PMC4547994` (*Immunity* 2015), `PMC3943952` (*J Immunol* 2014), `PMC3507145` (*Blood* 2012), `PMC3872000` (*Nat Immunol* 2011), `PMC2854242` (*Curr Opin Immunol* 2010, Review), `10.1126/sciimmunol.abq2424` (*Sci Immunol* 2023), `10.1007/978-1-0716-2938-3_17` (*Methods Mol Biol* 2023). No paywall, CAPTCHA, or anti-bot gate was bypassed.

## 2. Two-Stage CV Screening & Exact Denominators

- **Harvest source**: Public AWS S3 bucket `pmc-oa-opendata` (`PMCXXXXXXX.1/` layout).
- **Raster images/pages screened**: `129` (`36` standalone main figures + `93` raster-containing supplementary PDF pages; `57` pure-text/reporting-summary pages skipped automatically).
- **Approximate visual sub-panels**: `~643`
- **Pairs checked**: `8,256` all-pairs (`intra-paper` + `cross-paper`) + `129` intra-figure self-match scans.
- **Dedicated main-figure-only sanity sweep**: `36` main figures (`630` pairs); maximum `Bio-HP-NCC` across all pairs was **`0.118`** (`raw_ncc = -0.129`), confirming zero main-figure cross-panel or cross-paper duplication was masked by supplementary Peer Review / Reporting Summary text hits.
- **Raw CV candidates**: `111` (`32` cross-paper).
- **Top candidate plates rendered & visually verified locally (`MediaResolution="high"`)**: `24 / 24`.

## 3. Visual Verification Breakdown (24/24 Plates → 0% FP)

Every single one of the 24 shortlisted comparison plates was visually inspected at high resolution:
- **12 plates** (`#01, #02, #03, #05, #07, #08, #09, #10, #11, #12, #18, #20`): **Peer Review File (`MOESM3` / `MOESM2`) echoes** — either quoting a published figure (`Fig. 3h/3i`, `Supplementary Fig. 6c`) or repeating the same rebuttal paragraph to two separate reviewers.
- **3 plates** (`#04, #13, #22`): **Nature Portfolio Reporting Summary boilerplate templates** (shared header, Data policy, flow-cytometry gating boilerplate).
- **7 plates** (`#15, #16, #17, #19, #21, #23, #24`): **Shared caption text strings** (`"Supplementary Fig. 1/2/3/5/6/8"`, `"Supplementary Table 1/2"`).
- **2 plates** (`#06, #14`): **Intra-figure Western blot assay label templates** (`PMC10762000` `Fig. 7I` `mTLR9WT Zdhhc3+/+` vs `Zdhhc3-/-` and `Fig. 6E` `CpG A 4hrs` vs `24hrs`). In both cases, SIFT keypoints locked onto identical repeated text/lane headers, while high-resolution overlay and 4x Inferno diffmaps confirmed the **actual Western blot bands and quantification plots are visibly distinct across all lanes**.

## 4. Hygiene & Cleanup

- `0` home-directory path leaks and `0` raw email addresses in `summary.json`, `image_verdicts.json`, and `report.md`.
- Raw downloaded figures, PDFs, and intermediate rendered pages deleted from R2 after syncing compact deliverables and the 24 JPEG verification plates.
