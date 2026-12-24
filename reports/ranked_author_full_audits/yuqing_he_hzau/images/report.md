# Modality 3 Image Forensics Report — Rank 140 (`overall_rank 142`): Yuqing He (何予卿)

- **Institution**: National Key Laboratory of Crop Genetic Improvement, Huazhong Agricultural University (HZAU)
- **Identifiers**: ORCID `0000-0002-4855-5991` | OpenAlex `A5100722617`
- **Seeds**: `10.1007/s11032-022-01347-z` (`PMC10248653`) & `10.1038/s41467-026-78253-x` (`PMC13645721`)
- **Result Summary**: **`0` L1 / `2` L2 / `0` L3** (`0` findings in last/corresponding-author papers; both `L2` findings are in **middle-author** papers)

## 1. Strict Disambiguation & Denominators
- **Verified corpus**: `84` records (`83` excluding `Published Erratum` notice `PMID 40614720` for `PMID 40311617`).
  - Match basis: `44` ORCID/HZAU-email anchored, `25` exact forename + HZAU + rice/plant, `8` initials + HZAU + rice, `7` exact forename + rice co-author network.
- **Purged homonyms**: `406` rejected (`150` no Yuqing He author, `109` clinical/other institution, `102` non-HZAU non-rice, `45` ZAAS virology/agro homonym).
- **Legal OA PMCID targets**: `53` (`23` pre-2022, `30` in 2022–2026; `38` corresponding_last, `1` co_corresponding, `14` middle). NCBI ID converter confirmed `0` additional PMCIDs among the 31 non-PMCID papers.
- **AWS S3 `pmc-oa-opendata` harvest**: **`41 / 53` papers harvested** with native high-resolution figures (`253` native figures, `910` panels; `0` PDF fallbacks).
  - By era: **`20` pre-2022** (`349` panels) | **`21` in 2022–2026** (`561` panels).
  - By role: **`30` last/corresponding** (`29` corresponding_last + `1` co_corresponding) | **`11` middle**.
  - Unavailable on S3 (`12`): `10` *Molecular Breeding* (Springer, incl. seed `PMC10248653`), `1` *The Plant Cell* (`PMC9048946`), `1` *PNAS* (`PMC4593105`).
- **Official notices in verified corpus**: `PMID 40311617` (*Cell* 2025, `ErratumIn: 40614720`) and `PMID 24633159` (*Nat Genet* 2014, `ErratumIn: Nat Genet. 2014 Jun;46(6):657`).

## 2. 2-Stage CV Screening
- Feature-extracted panels: `893 / 910` (`17` skipped low texture).
- Pairs checked: `13,386` intra-paper pairs (exhaustive) + `398,278` cross-paper Stage-1 pairs (`654` Stage-2 RootSIFT/RANSAC checks).
- CV candidates: `200` (`152` intra-figure, `47` intra-paper cross-figure, `1` cross-paper).
- Plates rendered & visually inspected locally via high-res `read_file`: **`18` candidate plates + `3` native-DPI verification plates**.

## 3. Confirmed `L2` Findings (Both Middle-Author Papers)

### `R140-IMG-L2-01` — `PMC11022805` (`10.1111/pbi.14271`, *Plant Biotechnology Journal* 2024)
- **Attribution**: Yuqing He is **`middle` author (position 6/7)** (fair attribution applies).
- **Live Crossref status**: `update-to: []` (no correction/retraction).
- **Location**: Figure 3a (`PA / PG / PS` vs `FFA / DAG / TAG`, y-axis `0–4.5 µmol/g FW`).
- **Finding**: Pixel-identical bar-chart duplication across distinct lipid classes. All **15 bars**, **15 error bars**, and **13 significance asterisks (`*`/`**`)** match identically; only the x-axis labels differ.
- **Metrics**: RootSIFT/RANSAC `64/74` inliers (`0.865`), `hp_ncc = 0.9129`, `raw_ncc = 0.9813`, `overlap = 0.881`; native interior `140×130` `TM_CCOEFF_NORMED = 0.99142`, `MAE = 4.01/255`, `dx = 345 px`.
- **Plates**: `plates/IF03.jpg`, `plates/VERIFY_PMC11022805_Fig3a.jpg`.

### `R140-IMG-L2-02` — `PMC10006513` (`10.1016/j.jare.2022.05.010`, *Journal of Advanced Research* 2023)
- **Attribution**: Yuqing He is **`middle` author (position 5/6)** (fair attribution applies).
- **Live Crossref status**: `update-to: []` (no correction/retraction).
- **Location**: Figure 3E (`OsRbcL` vs `OsCab1` relative transcript levels).
- **Finding**: All **5 genotype bars** (`WT`, `OsABCG43-OE4`, `OsABCG43-OE9`, `osabcg43-1`, `osabcg43-2`) have **identical pixel bar heights** (`delta = [0, 0, 0, 0, 0] px`; pitch-black bar tops in 4× Inferno diffmap), while the **error bars and asterisks differ** clearly (most visibly on `osabcg43-2`).
- **Metrics**: RootSIFT/RANSAC `133/175` inliers (`0.760`), `hp_ncc = 0.7874`, `raw_ncc = 0.9086`, `overlap = 0.962`; native box RGB `r = 0.91245`, `MAE = 11.42/255`.
- **Plates**: `plates/IF05.jpg`, `plates/VERIFY_PMC10006513_Fig3E.jpg`.

## 4. Notable Verified Rejections (`0%` FP)
- **Seed `PMC13645721` (`10.1038/s41467-026-78253-x`, *Nat Commun* 2026, `corresponding_last`)**: `CF00` (`Fig 6a` vs `Fig 7a`) is a benign Natural Earth world-map base layer reuse for distinct allele/combination plots. Minor benign legend typo noted (`T-Ghd7-0` repeated in Fig 7a legend).
- **`PMC11050437` (`10.3390/ijms25084149`, *IJMS* 2024, `corresponding_last`)**: `CF10` (`Fig 4A qGW5` vs `Fig 6A qGL9`) verified via `plates/VERIFY_PMC11050437_Grains.jpg` as distinct grain photographs and distinct SEM micrographs.
- **`PMC8252478` (`10.1111/jipb.13011`, *JIPB* 2021, `corresponding_last`)**: `CF02` (`g007` vs `g008`) is an orphaned S3 graphic export matching Fig 6 (`g008`).
- **Other 13 rendered plates** (`XP00`, `CF01`, `CF03`, `CF06`, `IF00`, `IF01`, `IF02`, `IF04`, `IF12`, `IF15`, `IF16`, `IF19`, `IF22`): rejected as benign template charts, Graphical Abstract reuse, split-channel vs merged protoplast microscopy, PCA/ideogram plots, or distinct negative-control fluorescence frames.
