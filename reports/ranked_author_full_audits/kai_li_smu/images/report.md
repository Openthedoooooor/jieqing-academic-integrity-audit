# Modality 3 Image Forensics Report — Rank 113: Kai Li (李凯, Third Affiliated Hospital of Southern Medical University)

- **ORCID**: `0000-0003-3763-574X` | **OpenAlex**: `A5114021252`
- **Seeds verified live**: `10.1038/s41467-023-41858-7` (2023, `PMC10550997`, last/corr) and `10.1038/s41467-026-68399-z` (2026, `PMC12909930`, last/corr)
- **Overall Image Forensics Verdict**: **CLEAN (`20/20 = 100.0%` CLEAN; `0` L1/L2 verified cross-condition raster duplications; `0.0%` FP)**

## 1. Extreme Homonym Firewall & Corpus Denominators
Because **"Kai Li" (`李凯`)** is an extreme collision name, every candidate record was anchored strictly on ORCID `0000-0003-3763-574X`, verified `Third Affiliated Hospital of Southern Medical University` / `Academy of Orthopedics` / `Guangdong Provincial Key Laboratory of Bone and Joint Degeneration Diseases` affiliation, or verified co-authorship with `Xiaochun Bai` / `Bin Huang` at SMU.
- **Note on OpenAlex**: Anonymous IP daily quota was exhausted on the remote compute server at audit time (resets 22:42 UTC); seed DOIs verified cleanly via OpenAlex, and full corpus discovery used the authoritative **ORCID Public API + strict EuropePMC queries + live Crossref notice check**.
- **Purged homonyms**: **147** (`no_exact_kai_li_author`: 130, `homonym_firewall`: 16, `neg_aff_homonym`: 1)
- **Accepted verified corpus**: 48 total records -> 44 unretracted research articles -> **24 OA PMC research articles** (`middle`: 20, `last`: 3, `first`: 1; `2016–2020`: 5, `2021–2026`: 19)
- **AWS S3 (`pmc-oa-opendata.s3.amazonaws.com`) harvest**: 23 targets -> **20 harvested OK** (`147` native figures, `646` extracted sub-panels; 3 unavailable on S3: `PMC5217670`, `PMC6143527`, `PMC8325158`)

## 2. Two-Stage CV Screening (R2, `OMP_NUM_THREADS=4`)
- **Valid RootSIFT panels**: `643 / 646`
- **Intra-paper pairs checked**: `14,574` -> `30` raw CV candidates
- **Cross-paper candidates**: `0` (out of `375` Stage-1 FLANN shortlisted pairs)
- **Rendered deduplicated evidence plates**: `8` (all visually inspected locally at high resolution via `read_file`)

## 3. High-Res Local Visual Gate Verdicts (`8/8` BENIGN)
| Plate | Paper (Year, Role) | Panels | `hp_ncc` | Verdict |
|---|---|---|---:|---|
| `plate_01` | `PMC9816912` (2023, middle) | `ga1 <-> gr1` | 0.9691 | BENIGN — Graphical Abstract reusing Fig. 1 schematic |
| `plate_02` | `PMC7426490` (2021, middle) | `fx1_s1 <-> gr1_s1` | 0.9690 | BENIGN — Graphical Abstract reusing Fig. 1 schematic |
| `plate_03` | `PMC7426490` (2021, middle) | `fx1_s0 <-> gr1_s0` | 0.9649 | BENIGN — Graphical Abstract reusing Fig. 1 schematic |
| `plate_04` | `PMC7875052` (2021, middle) | `g003 <-> g008_s0` | 0.3901 | BENIGN — Labeled surgical-procedure diagram thumbnail |
| `plate_05` | `PMC10236342` (2023, middle) | `g006_s1 <-> g007` | 0.2647 | BENIGN — Matched template layout; distinct IF & bar heights |
| `plate_06` | `PMC12909930` (2026, last/Seed #2) | `Fig3_s11 <-> Fig3_s13` | 0.9481 | BENIGN — White grid/header/black-BG CV FP; distinct nuclei |
| `plate_07` | `PMC13248760` (2026, middle) | `g005_s1 <-> g005_s2` | 0.7930 | BENIGN — Reused vector cartoon mouse schematic icon |
| `plate_08` | `PMC9816912` (2023, middle) | `gr5_s1 <-> gr5_s2` | 0.7716 | BENIGN — Matched bar-chart axes/style; distinct data |

## 4. Live Crossref Notice Check
- `PMC8901653` (`10.1038/s41413-022-00204-1`, *Bone Res* 2022, middle author) has an existing published **Correction** (`10.1038/s41413-023-00276-7` / `PMC10359267`). Automated CV screening over all 41 extracted panels of `PMC8901653` yielded **0 residual duplication alerts**.
- No retractions were found in the verified corpus.

## 5. Hygiene & Cleanup
- `0` remote user-path leaks and `0` raw email addresses across synced JSON/MD deliverables.
- Bulky temporary raw figures, sub-panels, and XML caches deleted on R2 after plate sync.
