# Authoritative Disambiguated Ranking of Flagged Authors (Batches of 5)

- **Universe:** `1,234` confirmed priority L1 papers (`1,228` `CONFIRMED_PRIORITY_L1` + `6` `INHERITED_ADV_PRIORITY_API_VERIFIED`) + `195` `QUALIFIED_L1_ALT_POSSIBLE` secondary papers (`1,429` total unique DOIs).
- **Metadata Coverage:** `1,429 / 1,429` (`100.0%`) resolved via OpenAlex batch API (`1,410`) + PubMed XML fallback (`19`); `1,387 / 1,429` (`97.1%`) carry an ORCID on the last/corresponding author; `354 / 354` blank-PI confirmed L1 DOIs fully backfilled (`backfilled_354_metadata.json`).
- **Disambiguation Rule:** Strict entity-level deduplication by `ORCID` first (catching multi-OpenAlex-ID splits for the same researcher such as Wen Liu, Haiming Wei, and Ying Zhu), then `OpenAlex Author ID`, then `(normalized_name, ROR/institution)`. Homonymous researchers at different institutions (e.g., `Wen Liu` Xiamen Univ vs Shandong Univ; `Yong Xu` Liaocheng Univ vs NMU; `Yong Liu` Wuhan Univ vs Nankai Univ; `Yan Wang` CAMS & PUMC vs AMU) are NEVER merged.
- **Total Disambiguated Senior Authors (`>= 2` confirmed L1 papers):** `237` (`2` `COMPLETED_CAMS`, `150` `COMPLETED_BATCH_1..30` [Top-150 complete], `85` `UNAUDITED` remaining).
- **Sorting Key:** Descending `(confirmed_l1_count, qualified_count, last_author_l1_count)`.

## Completed CAMS Cohort & Top-150 National Ranked Full-Career Audits (Batches 1–30 Complete)

> **Status Update (2026-12-24):** All **150 national ranked investigators** (overall queue ranks `1, 3–136, 138–152`, excluding Bo Huang `#2` and Yan Wang `#137` already completed under `COMPLETED_CAMS`) have completed full-career three-modal audits and are published as bilingual dossiers in `具体案例/` and `case_studies/` (**158 total dossiers = Top-150 + 8 CAMS/PUMC**). See `author_ranking_batches_of_5.csv` for per-author `COMPLETED_BATCH_1..30` status tags.

| Status | Overall Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last-Author L1 | Backfilled | Modalities |
|---|---:|---|---|---|---:|---:|---:|---:|---|
| `COMPLETED_CAMS` | 2 | Bo Huang (黄波) | CAMS & PUMC | `0000-0001-8476-1138` | **7** | 8 | 6 | 3 | Source Data Excel(5); Primer/shRNA BLAST (R1)(2); Image Forensics (CV / GPU)(1) |
| `COMPLETED_CAMS` | 137 | Yan Wang | CAMS & PUMC | `0000-0003-2563-255X` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(2) |
| `COMPLETED_BATCH_1` | 5 | Wen Liu (刘文) | Xiamen University | `0000-0003-3434-4162` | **6** | 0 | 3 | 0 | Primer/shRNA BLAST (R1)(5); Source Data Excel(3) |
| `COMPLETED_BATCH_1` | 6 | Yuguo Chen | SDU | `0000-0001-9501-2546` | **6** | 0 | 2 | 0 | Source Data Excel(4); Primer/shRNA BLAST (R1)(1); Image Forensics (CV / GPU)(1) |
| `COMPLETED_BATCH_1` | 7 | Peng Jiang (江鹏) | Center for Life Sciences | `0000-0002-4218-0092` | **5** | 1 | 5 | 0 | Source Data Excel(5) |
| `COMPLETED_BATCH_1` | 8 | Zusen Fan | CAS | `0000-0002-7866-8217` | **5** | 1 | 5 | 0 | Source Data Excel(4); Primer/shRNA BLAST (R1)(1) |
| `COMPLETED_BATCH_1` | 15 | Xiaoping Miao | Wuhan University | `0000-0002-6818-9722` | **5** | 0 | 2 | 0 | Source Data Excel(5) |

## Queue Archive — Batches 1 through 25 (`COMPLETED_BATCH_2..26`: Overall Ranks `1, 3–131`) & Remaining Batch 26+

> **Important Backfill Alert:** Several authors jumped to `>= 4` confirmed L1 papers after backfilling the `354` blank-PI DOIs, notably **`Zhi Zhang` (USTC, `7` confirmed L1, `4` previously blank!)**, **`Jun Yu Zhou` (Nankai Univ, `5` confirmed L1, `4` previously blank!)**, **`Weiguo Zou` (CAS, `4`, `3` blank)**, **`Jihui Hao` (TMUCIH, `4`, `3` blank)**, **`Fanjiang Kong` (CAS, `4`, `3` blank)**, **`Jie Zhang` (Xiamen Univ, `5`, `3` blank)**, and **`Sheng-Cai Lin` (Xiamen Univ, `5`, `2` blank)**.

### Batch 1 (Unaudited Ranks 1–5)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 1 | Xiaochun Bai | 3rd Affil. Hosp., Southern Med. Univ. | `0000-0001-9631-4781` | **11** | 0 | 4 | 0 | Source Data Excel(10); Primer/shRNA BLAST (R1)(1) | `10.1038/s41413-018-0041-8`; `10.1038/s41467-021-26302-y`; `10.1038/s41467-023-41858-7` |
| 3 | Zhi Zhang | USTC | `0000-0002-4205-3181` | **7** | 0 | 1 | 4 | Source Data Excel(6); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-024-44704-6`; `10.1038/s41467-025-57050-y`; `10.1038/s41467-025-58851-x` |
| 4 | Jianbo Tian | Wuhan University | `0000-0001-9493-694X` | **6** | 0 | 3 | 0 | Source Data Excel(6) | `10.1038/s41467-023-41690-z`; `10.1038/s41467-025-62826-3`; `10.1038/s41467-025-67238-x` |
| 9 | Haiming Wei | USTC | `0000-0002-1675-6502` | **5** | 1 | 3 | 0 | Source Data Excel(5) | `10.1016/j.xcrm.2024.101476`; `10.1038/s41467-021-24412-1`; `10.1038/s41467-026-69620-9` |
| 10 | Ping Gao | GAMS | `0000-0002-6930-7989` | **5** | 1 | 2 | 1 | Primer/shRNA BLAST (R1)(3); Source Data Excel(3) | `10.1038/s41467-024-45712-2`; `10.1038/s41589-024-01776-1`; `10.1038/s43018-021-00299-1` |

### Batch 2 (Unaudited Ranks 6–10)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 11 | Jie Zhang | Xiamen University | `0000-0003-1040-5848` | **5** | 0 | 4 | 3 | Source Data Excel(4); Primer/shRNA BLAST (R1)(2) | `10.1038/s41380-025-03217-4`; `10.1038/s41593-026-02317-w`; `10.1038/s42255-022-00643-4` |
| 12 | Sheng-Cai Lin | Xiamen University | `0000-0003-1993-8376` | **5** | 0 | 4 | 2 | Source Data Excel(5) | `10.1007/s11427-021-2099-7`; `10.1038/nature23275`; `10.1038/s41422-025-01195-4` |
| 13 | Bo Zhong | Wuhan University | `0000-0002-3832-2895` | **5** | 0 | 3 | 0 | Source Data Excel(5) | `10.1038/s41418-026-01838-y`; `10.1038/s41423-024-01131-3`; `10.1038/s41467-020-19318-3` |
| 14 | Jun Yu Zhou | Nankai University | `0000-0003-3131-7804` | **5** | 0 | 2 | 4 | Source Data Excel(5) | `10.1038/s41467-025-60677-6`; `10.1038/s41467-026-68492-3`; `10.1038/s41467-026-76995-2` |
| 16 | Jin-Peng Sun | SDU | `0000-0003-3572-1580` | **4** | 2 | 2 | 0 | Source Data Excel(4) | `10.1038/s41467-024-54305-y`; `10.1038/s41586-025-08792-8`; `10.1038/s41589-022-01084-6` |

### Batch 3 (Unaudited Ranks 11–15)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 17 | Weiguo Zou | CAS | `0000-0003-2516-0302` | **4** | 1 | 3 | 3 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41413-021-00148-y`; `10.1038/s41467-022-32138-x`; `10.1038/s41467-025-64361-7` |
| 18 | Jihui Hao | TMUCIH | `0000-0002-1607-1730` | **4** | 1 | 2 | 3 | Source Data Excel(3); Image Forensics (CV / GPU)(1) | `10.1038/s41392-026-02641-4`; `10.1038/s41467-025-67197-3`; `10.1038/s41467-025-68099-0` |
| 19 | Ling Zheng | Wuhan University | `0000-0002-6545-4180` | **4** | 0 | 4 | 0 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1002/advs.202416401`; `10.1038/s41419-026-08944-2`; `10.1038/s41467-023-39713-w` |
| 20 | Quan Yuan | Sichuan University | `0000-0002-2836-1081` | **4** | 0 | 4 | 1 | Primer/shRNA BLAST (R1)(2); Source Data Excel(2) | `10.1002/advs.202308786`; `10.1002/advs.202407346`; `10.1038/s41467-020-19360-1` |
| 21 | Yong Xu | Liaocheng University | `0000-0003-1470-9371` | **4** | 0 | 4 | 0 | Primer/shRNA BLAST (R1)(3); Image Forensics (CV / GPU)(1) | `10.1002/advs.202101957`; `10.1016/j.redox.2021.102079`; `10.3389/fcell.2020.00340` |

### Batch 4 (Unaudited Ranks 16–20)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 22 | Yufeng Zhang | Wuhan University | `0000-0001-8702-5291` | **4** | 0 | 4 | 1 | Primer/shRNA BLAST (R1)(3); Source Data Excel(1) | `10.1038/s41368-023-00225-4`; `10.1038/s41368-023-00270-z`; `10.1038/s41368-026-00443-6` |
| 23 | Lili Chen (陈莉莉) | Wuhan Union Hospital | `0000-0002-9965-8990` | **4** | 0 | 3 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1); Image Forensics (CV / GPU)(1) | `10.1002/advs.77447`; `10.1038/s41467-023-39744-3`; `10.1038/s42255-024-01057-0` |
| 24 | Quentin Liu | SYSU | `0000-0002-0999-9805` | **4** | 0 | 2 | 1 | Source Data Excel(4) | `10.1038/s41392-025-02159-1`; `10.1038/s41467-025-64066-x`; `10.1038/s41594-023-01165-7` |
| 25 | Dongxin Lin | SYSU | `0000-0002-8723-8868` | **4** | 0 | 1 | 0 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-019-09712-x`; `10.1038/s41467-021-23904-4`; `10.1038/s41467-026-76940-3` |
| 26 | Fanjiang Kong | CAS | `0000-0001-7138-1478` | **4** | 0 | 0 | 3 | Source Data Excel(4) | `10.1038/s41467-021-25800-3`; `10.1038/s41467-022-34153-4`; `10.1038/s41467-023-42608-5` |

### Batch 5 (Unaudited Ranks 21–25)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 27 | Ying Zhu | Wuhan University | `0000-0002-3813-7577` | **4** | 0 | 0 | 0 | Source Data Excel(4) | `10.1038/s41467-025-62826-3`; `10.1038/s41467-025-67238-x`; `10.1038/s41467-026-70222-8` |
| 28 | Yong Tian | CAS | `0000-0002-8790-1148` | **4** | 0 | 0 | 0 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-018-03008-2`; `10.1038/s41467-021-26718-6`; `10.1038/s41467-022-32322-z` |
| 29 | Bin Qi (祁斌) | Yunnan University | `0000-0003-2261-1550` | **3** | 2 | 3 | 1 | Source Data Excel(3) | `10.1038/s41467-024-47530-y`; `10.1038/s41467-025-63712-8`; `10.1371/journal.pbio.3004016` |
| 30 | Jun Cui | SYSU | `0000-0002-8000-3708` | **3** | 2 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-023-41218-5`; `10.1038/s41564-023-01357-3`; `10.7554/elife.100601` |
| 31 | Wencheng Zhang | CAMS & PUMC | `0000-0002-9416-6540` | **3** | 1 | 3 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1038/s41419-021-03671-2`; `10.1038/s41467-023-36409-z`; `10.1038/s41467-023-41567-1` |

### Batch 6 (Unaudited Ranks 26–30)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 32 | Huafeng Zhang | USTC | `0000-0001-9923-7531` | **3** | 1 | 2 | 1 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-024-45712-2`; `10.1038/s41589-024-01776-1`; `10.1038/s43018-021-00299-1` |
| 33 | Linyong Zhu (朱麟勇) | ECUST | `0000-0002-0398-7213` | **3** | 1 | 1 | 2 | Source Data Excel(3) | `10.1038/s41467-019-10004-7`; `10.1038/s41467-021-21964-0`; `10.1038/s41592-026-03061-6` |
| 34 | Tianxin Lin | SYSU | `0000-0003-3180-8697` | **3** | 1 | 1 | 0 | Primer/shRNA BLAST (R1)(3); Source Data Excel(1) | `10.1002/advs.202405997`; `10.1038/s41467-025-63377-3`; `10.1186/s12943-019-1037-8` |
| 35 | Xiao Yu | SDU | `0000-0003-1119-8334` | **3** | 1 | 1 | 0 | Source Data Excel(3) | `10.1038/s41467-022-33851-3`; `10.1038/s41589-022-01084-6`; `10.1038/s41589-023-01456-6` |
| 36 | Baosheng Guo | Nanjing Drum Tower Hospital | `0000-0002-4510-5418` | **3** | 0 | 3 | 0 | Source Data Excel(3) | `10.1038/s41467-025-59861-5`; `10.1038/s42255-024-00989-x`; `10.1038/s43587-026-01075-5` |

### Batch 7 (Unaudited Ranks 31–35)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 37 | Biao Yan | Shanghai Jiao Tong University | `0000-0002-7338-6413` | **3** | 0 | 3 | 0 | Image Forensics (CV / GPU)(2); Primer/shRNA BLAST (R1)(1) | `10.1002/mco2.728`; `10.1167/iovs.66.4.26`; `10.1186/s12951-024-03079-y` |
| 38 | Guozhi Xiao | SUSTech | `0000-0002-4269-2450` | **3** | 0 | 3 | 1 | Source Data Excel(3) | `10.1038/s41467-022-28692-z`; `10.1038/s43587-021-00165-w`; `10.7554/elife.81792` |
| 39 | Ji Li | Central South University | `0000-0003-0931-5562` | **3** | 0 | 3 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1002/ctm2.1660`; `10.1038/s41467-024-50970-1`; `10.1038/s41467-026-70153-4` |
| 40 | Le Kang (康乐) | CAS | `0000-0003-4262-2329` | **3** | 0 | 3 | 0 | Source Data Excel(3) | `10.1038/s41467-024-48658-7`; `10.1038/s41586-025-09110-y`; `10.7554/elife.74554` |
| 41 | Sibao Wang | CAS | `0000-0002-5880-0815` | **3** | 0 | 3 | 2 | Source Data Excel(3) | `10.1038/s41467-025-57343-2`; `10.1038/s41467-025-65407-6`; `10.1038/s41564-021-00899-8` |

### Batch 8 (Unaudited Ranks 36–40)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 42 | Yong Liu | Wuhan University | `0000-0001-7771-4181` | **3** | 0 | 3 | 0 | Source Data Excel(3) | `10.1038/s41467-025-68276-1`; `10.1038/s41556-024-01418-7`; `10.1038/s42255-022-00631-8` |
| 43 | Guangxun Meng | CAS | `0000-0003-4634-4661` | **3** | 0 | 2 | 2 | Image Forensics (CV / GPU)(2); Source Data Excel(1) | `10.1038/s41467-023-36323-4`; `10.1155/2017/9692546`; `10.1371/journal.ppat.1011789` |
| 44 | H. Eric Xu | Nanjing University of Chinese Medicine | `0000-0002-6829-8144` | **3** | 0 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-022-33851-3`; `10.1038/s41467-026-71455-3`; `10.1038/s41594-026-01806-7` |
| 45 | Huisheng Liu | Guangzhou Laboratory | `0000-0001-5371-7943` | **3** | 0 | 2 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(2) | `10.1038/s41392-024-01790-8`; `10.1038/s41467-024-50611-7`; `10.1038/s41467-025-59735-w` |
| 46 | Jian Zheng | SYSU | `0000-0001-9831-7038` | **3** | 0 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-019-09712-x`; `10.1038/s41467-021-23904-4`; `10.1038/s41588-022-01173-1` |

### Batch 9 (Unaudited Ranks 41–45)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 47 | Peng Cao | USTC | `0009-0001-6712-429X` | **3** | 0 | 2 | 1 | Source Data Excel(3) | `10.1038/s41467-024-44704-6`; `10.1038/s41467-025-58851-x`; `10.1038/s41467-025-67765-7` |
| 48 | Xia Zhu | USTC | `0000-0001-6732-9570` | **3** | 0 | 2 | 3 | Source Data Excel(3) | `10.1038/s41467-025-57050-y`; `10.1038/s41467-025-68057-w`; `10.1038/s42255-022-00688-5` |
| 49 | Xiaodong Zhang | Tianjin University | `0000-0002-7212-0138` | **3** | 0 | 2 | 3 | Source Data Excel(3) | `10.1038/s41467-022-32411-z`; `10.1038/s41467-025-64637-y`; `10.1126/sciadv.abk1210` |
| 50 | Xiaofeng Fang | Tsinghua University | `0000-0003-1161-9186` | **3** | 0 | 2 | 1 | Source Data Excel(3) | `10.1038/s41467-025-61528-0`; `10.1038/s41586-026-10591-8`; `10.1038/s41589-022-01196-z` |
| 51 | Xiaoying Bian | SDU | `0000-0002-1356-3211` | **3** | 0 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-021-24645-0`; `10.1038/s41467-023-42387-z`; `10.1038/s41467-024-54191-4` |

### Batch 10 (`COMPLETED_BATCH_11` — Overall Ranks 52–56)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 52 | Xu Chen | SYSU | `0000-0002-8425-036X` | **3** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(3); Source Data Excel(1) | `10.1002/advs.202405997`; `10.1038/s41467-025-63377-3`; `10.1186/s12943-019-1037-8` |
| 53 | Xuliang Deng | Peking University | `0000-0003-1838-6274` | **3** | 0 | 2 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1038/s41392-026-02912-0`; `10.1038/s41467-023-39744-3`; `10.1038/s41467-024-54576-5` |
| 54 | Yongjin J. Zhou (周雍进) | Dalian Institute of Chemical Physics | `0000-0002-2369-3079` | **3** | 0 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-026-72163-8`; `10.1038/s41589-022-01014-6`; `10.1038/s42255-022-00601-0` |
| 55 | Zhiqiang Liu | Shandong Tumor Hospital | `0000-0002-0677-8097` | **3** | 0 | 2 | 0 | Source Data Excel(3) | `10.1038/s41467-021-21386-y`; `10.1038/s41467-023-37013-x`; `10.1038/s41467-025-56506-5` |
| 56 | Baohua Liu | Shenzhen University | `0000-0002-1599-8059` | **3** | 0 | 1 | 1 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-026-76351-4`; `10.1038/s42255-024-01184-8`; `10.1093/cvr/cvae011` |

### Batch 11 (`COMPLETED_BATCH_12` — Overall Ranks 57–61)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 57 | Changtao Jiang | Peking University | `0000-0002-5206-2372` | **3** | 0 | 1 | 0 | Source Data Excel(3) | `10.1038/s41586-022-05299-4`; `10.1038/s41586-025-08792-8`; `10.1038/s44161-023-00364-1` |
| 58 | Chaojun Li | State Key Laboratory of Reproductive Medicine | `0000-0001-9474-7321` | **3** | 0 | 1 | 0 | Source Data Excel(3) | `10.1038/s41420-023-01322-3`; `10.1038/s41467-020-14450-6`; `10.1186/s13041-023-01010-4` |
| 59 | Chengqi Yi | Peking University | `0000-0003-2540-9729` | **3** | 0 | 1 | 0 | Source Data Excel(3) | `10.1038/s41467-021-26718-6`; `10.1038/s41587-025-02956-7`; `10.1038/s41590-024-02047-w` |
| 60 | Jinsong Liu | USTC | `0000-0003-2317-0558` | **3** | 0 | 1 | 0 | Source Data Excel(3) | `10.1038/s41467-024-55481-7`; `10.1038/s42003-024-06820-3`; `10.1038/s42003-025-07854-x` |
| 61 | Lei Zheng | Nanfang Hospital | `0000-0003-2576-8780` | **3** | 0 | 1 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1002/jev2.70152`; `10.1016/j.jpha.2024.101041`; `10.1038/s41467-026-77551-8` |

### Batch 12 (`COMPLETED_BATCH_13` — Overall Ranks 62–66)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 62 | Lige Leng (冷历歌) | Xiamen University | `0000-0002-4288-4743` | **3** | 0 | 1 | 2 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41593-026-02317-w`; `10.1038/s42255-022-00643-4`; `10.1371/journal.pbio.3002033` |
| 63 | Pengfei Tu (屠鹏飞) | Peking University | `0000-0003-3553-1840` | **3** | 0 | 1 | 0 | Image Forensics (CV / GPU)(2); Source Data Excel(1) | `10.1021/acscentsci.2c00107`; `10.18632/aging.102240`; `10.3389/fphar.2021.642480` |
| 64 | Shengxi Wu (武胜昔) | Air Force Medical University | `0000-0002-3210-9567` | **3** | 0 | 1 | 0 | Source Data Excel(3) | `10.1038/s41467-021-25353-5`; `10.1038/s41467-022-28429-y`; `10.1038/s41467-025-59473-z` |
| 65 | Wenyi Wei (魏文毅) | Beth Israel Deaconess Medical Center | `0000-0003-0512-3811` | **3** | 0 | 1 | 2 | Source Data Excel(3) | `10.1038/s41556-023-01170-4`; `10.1038/s41556-025-01610-3`; `10.1038/s41556-026-01926-8` |
| 66 | Xiang-Hong Ou (欧湘红) | Guangdong Provincial People's Hospital | `0000-0001-9047-1612` | **3** | 0 | 1 | 3 | Source Data Excel(3) | `10.1038/s41467-020-18680-6`; `10.1038/s41467-024-50731-0`; `10.1038/s41467-026-70492-2` |

### Batch 13 (`COMPLETED_BATCH_14` — Overall Ranks 67–71)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 67 | Yan Lü (陆炎) | Shanghai Jiao Tong University | `0000-0003-3468-2241` | **3** | 0 | 1 | 1 | Source Data Excel(3) | `10.1038/s41590-025-02100-2`; `10.1038/s41590-026-02454-1`; `10.1038/s42255-022-00627-4` |
| 68 | Yuxia Zhang (张玉霞) | Guangzhou Women and Children Medical Center | `0000-0003-2715-0925` | **3** | 0 | 1 | 0 | Source Data Excel(3); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-024-50878-w`; `10.1038/s41467-025-68104-6`; `10.1038/s44161-023-00314-x` |
| 69 | Chen-Song Zhang (张宸崧) | Xiamen University | `0000-0001-5218-0101` | **3** | 0 | 0 | 2 | Source Data Excel(3) | `10.1038/s41422-025-01195-4`; `10.1038/s41586-024-08329-5`; `10.1038/s41586-024-08348-2` |
| 70 | Cheng Luo (罗成) | Chinese Academy of Sciences | `0000-0003-3864-8382` | **3** | 0 | 0 | 1 | Primer/shRNA BLAST (R1)(2); Source Data Excel(1) | `10.1038/s41467-022-30338-z`; `10.1038/s41467-023-41435-y`; `10.7150/thno.30707` |
| 71 | Hui Xie (谢辉) | Central South University | `0000-0002-8526-2637` | **3** | 0 | 0 | 0 | Primer/shRNA BLAST (R1)(3) | `10.1186/s10020-024-00900-0`; `10.1186/s12951-025-03948-0`; `10.3389/fimmu.2018.02647` |

### Batch 14 (`COMPLETED_BATCH_15` — Overall Ranks 72–76)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 72 | Kun Huang (黄昆) | Huazhong University of Science and Technology | `0000-0002-0808-2325` | **3** | 0 | 0 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1002/advs.202416401`; `10.1038/s41419-026-08944-2`; `10.1038/s41467-023-40036-z` |
| 73 | Qing Jiang (蒋青) | Nanjing Drum Tower Hospital | `0000-0002-2552-9686` | **3** | 0 | 0 | 0 | Source Data Excel(3) | `10.1038/s41467-025-59861-5`; `10.1038/s42255-024-00989-x`; `10.1038/s43587-026-01075-5` |
| 74 | Tao Xu (徐涛) | Guangzhou Laboratory | `0000-0002-8260-9754` | **3** | 0 | 0 | 0 | Primer/shRNA BLAST (R1)(2); Source Data Excel(2) | `10.1038/s41392-024-01790-8`; `10.1038/s41467-024-50611-7`; `10.1371/journal.pgen.1009607` |
| 75 | Yun Zhang (张运) | Qilu Hospital of Shandong University | `0000-0003-4432-6144` | **3** | 0 | 0 | 0 | Source Data Excel(2); Primer/shRNA BLAST (R1)(1) | `10.1038/s41392-023-01560-y`; `10.1038/s41467-024-49315-9`; `10.1038/s41467-024-51030-4` |
| 76 | Wei Li (李卫) | Guangzhou Women and Children's Medical Center / ex-IOZ CAS | `0000-0002-6235-0749` | **2** | 3 | 1 | 0 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-021-25227-w`; `10.1083/jcb.202108015` |

### Batch 15 (`COMPLETED_BATCH_16` — Overall Ranks 77–81)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 77 | Jinfang Zhang (张金方) | Wuhan University | `0000-0001-8487-6007` | **2** | 2 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-59621-5`; `10.1038/s41590-024-02047-w` |
| 78 | Xiangliang Yang (杨祥良) | Huazhong University of Science and Technology | `0000-0003-0683-8763` | **2** | 2 | 1 | 2 | Source Data Excel(2) | `10.1038/s41467-019-11718-4`; `10.1038/s41467-025-61675-4` |
| 79 | Baoxue Ge (戈宝学) | Tongji University | `0000-0002-4086-8299` | **2** | 1 | 2 | 2 | Source Data Excel(2) | `10.1038/s41467-025-65012-7`; `10.1038/s41564-024-01701-1` |
| 80 | Chengjiang Gao (高成江) | Shandong University | `0000-0002-9365-4497` | **2** | 1 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-021-23219-4`; `10.1371/journal.ppat.1011902` |
| 81 | Lingqiang Zhang (张令强) | State Key Laboratory of Proteomics | `0000-0002-9795-2141` | **2** | 1 | 2 | 1 | Primer/shRNA BLAST (R1)(1); Source Data Excel(1) | `10.1038/s41467-018-07895-3`; `10.1038/s41467-019-10824-7` |

### Batch 16 (`COMPLETED_BATCH_17` — Overall Ranks 82–86)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 82 | Xiangdong Fu (傅向东) | IGDB, CAS | `0000-0001-9285-7543` | **2** | 1 | 2 | 0 | Source Data Excel(2) | `10.1038/s41586-018-0415-5`; `10.1038/s41588-025-02376-y` |
| 83 | Yihai Cao (曹义海) | Karolinska Institutet | `0000-0003-1308-0065` | **2** | 1 | 2 | 0 | Source Data Excel(2) | `10.1038/s41392-026-02952-6`; `10.1038/s41467-023-43350-8` |
| 84 | Rong-Rong He (何蓉蓉) | Jinan University | `0000-0001-5505-5672` | **2** | 1 | 1 | 0 | Source Data Excel(2) | `10.1038/s41467-020-15324-7`; `10.1038/s41467-023-40794-w` |
| 85 | Shuai Chen (陈帅) | Nanjing University (MARC) / Drum Tower | `0000-0002-8511-911X` | **2** | 1 | 1 | 0 | Source Data Excel(2) | `10.1038/s41467-022-31735-0`; `10.1038/s41467-025-65141-z` |
| 86 | Wei Xiong (熊伟) | University of Science and Technology of China | `0000-0002-1585-3749` | **2** | 1 | 1 | 0 | Source Data Excel(2) | `10.1038/s41589-023-01528-7`; `10.1038/s41589-025-01984-3` |

### Batch 17 (`COMPLETED_BATCH_18` — Overall Ranks 87–91)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 87 | Yi Yang (杨弋) | East China University of Science and Technology | `0000-0001-7896-1184` | **2** | 1 | 1 | 1 | Source Data Excel(2) | `10.1038/s41467-023-37830-0`; `10.1038/s41592-026-03061-6` |
| 88 | Yulin Li (李玉林) | Beijing Anzhen Hospital, CMU | `0000-0001-7909-0763` | **2** | 1 | 1 | 0 | Source Data Excel(2) | `10.1038/s41467-021-23787-5`; `10.1038/s41467-025-56885-9` |
| 89 | Zhao Shan (单昭) | Yunnan University | `0000-0001-5064-1023` | **2** | 1 | 1 | 1 | Source Data Excel(2) | `10.1038/s41467-025-63712-8`; `10.7554/elife.107023` |
| 90 | Bin Li (李斌) | Soochow University Orthopedic Institute | `0000-0001-8516-9953` | **2** | 1 | 0 | 0 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-025-58059-z`; `10.1186/s12951-024-02823-8` |
| 91 | Gang Chen (陈刚) | Wuhan University School of Stomatology | `0000-0003-3332-3511` | **2** | 1 | 0 | 0 | Source Data Excel(2) | `10.1038/s41467-025-59621-5`; `10.1038/s41590-024-02047-w` |

### Batch 18 (`COMPLETED_BATCH_19` — Overall Ranks 92–96)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 92 | Xianjun Chen (陈显军) | East China University of Science and Technology | `0000-0002-8475-332X` | **2** | 1 | 0 | 1 | Source Data Excel(2) | `10.1038/s41467-023-37830-0`; `10.1038/s41592-026-03061-6` |
| 93 | Zi-Jiang Chen (陈子江) | Shandong University | `0000-0001-6637-6631` | **2** | 1 | 0 | 0 | Source Data Excel(2) | `10.1038/s41467-026-70932-z`; `10.1038/s43587-025-00927-w` |
| 94 | Aifu Lin (林爱福) | Zhejiang University | `0000-0002-3968-3617` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s42255-020-00325-z`; `10.1038/s42255-022-00616-7` |
| 95 | Bin Li (李斌) | Shanghai Institute of Immunology / Tongji Univ. | `0000-0002-7640-8884` | **2** | 0 | 2 | 1 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-023-44391-9`; `10.15252/embr.202050308` |
| 96 | Bin Zhang (张兵) | Tianjin University | `0000-0003-0542-1819` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-65333-7`; `10.1038/s41467-026-71016-8` |

### Batch 19 (`COMPLETED_BATCH_20` — Overall Ranks 97–101)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 97 | Bo Tang (唐波) | Shandong Normal University | `0000-0002-8712-7025` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-63749-9`; `10.1038/s41467-026-71350-x` |
| 98 | Cheng Xiao (肖诚) | Xuzhou Medical University | `0000-0001-9649-7450` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-59857-1`; `10.1371/journal.pbio.3003923` |
| 99 | Cheng-Chao Ruan (阮承超) | Fudan University | `0000-0001-5229-9428` | **2** | 0 | 2 | 2 | Source Data Excel(2) | `10.1038/s41467-024-46357-x`; `10.1038/s41590-026-02454-1` |
| 100 | Cliff Y. Yang (杨克礼) | Sun Yat-sen University | `0000-0002-2162-2912` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-021-24352-w`; `10.1038/s41467-026-69959-z` |
| 101 | Feifan Guo (郭非凡) | Fudan University | `0000-0001-6628-7647` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-026-71581-y`; `10.1038/s42003-022-03609-0` |

### Batch 20 (`COMPLETED_BATCH_21` — Overall Ranks 102–106)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 102 | Feng Rao (饶枫) | Southern University of Science and Technology | `0000-0002-6038-6406` | **2** | 0 | 2 | 1 | Source Data Excel(2) | `10.1038/s41467-021-22941-3`; `10.1038/s41589-025-02005-z` |
| 103 | Guangshuo Ou (欧光朔) | Center for Life Sciences | `0000-0003-1512-7824` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-026-78399-8`; `10.1371/journal.pbio.3000369` |
| 104 | Guilian Zhang (张桂莲) | Second Affiliated Hospital of Xi'an Jiaotong University | `0000-0002-9682-093X` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1002/advs.202411873`; `10.1038/s41598-024-53788-5` |
| 105 | Guoliang Cui (崔国梁) | University of Science and Technology of China | `0000-0001-5559-7957` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-024-50341-w`; `10.1038/s42255-026-01462-7` |
| 106 | Guoliang Qing (卿国良) | Wuhan University | `0000-0002-7892-2860` | **2** | 0 | 2 | 2 | Source Data Excel(2) | `10.1038/s41467-021-27609-6`; `10.1038/s41467-024-46572-6` |

### Batch 21 (`COMPLETED_BATCH_22` — Overall Ranks 107–111)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 107 | Hao Wang (王浩) | National Center for Nanoscience and Technology | `0000-0002-1961-0787` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-023-44665-2`; `10.1038/s41565-026-02355-2` |
| 108 | Hongjie Yao (姚红杰) | First Affiliated Hospital of Guangzhou Medical University | `0000-0003-2144-0147` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41392-026-02696-3`; `10.1038/s44318-024-00086-5` |
| 109 | Jiang Wei Wu (吴江维) | Northwest A&F University | `0000-0002-6183-6368` | **2** | 0 | 2 | 1 | Source Data Excel(2) | `10.1371/journal.pbio.3003581`; `10.1371/journal.pbio.3004061` |
| 110 | Jianqing Wu (吴剑卿) | Jiangsu Province Hospital | `0000-0003-0030-201X` | **2** | 0 | 2 | 1 | Source Data Excel(1); Image Forensics (CV / GPU)(1) | `10.1038/s41419-019-1519-z`; `10.1038/s41467-025-56002-w` |
| 111 | Jianxiang Zhang (张建祥) | Army Medical University | `0000-0002-0984-2947` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-022-34878-2`; `10.1038/s41467-025-62248-1` |

### Batch 22 (`COMPLETED_BATCH_23` — Overall Ranks 112–116)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 112 | Jing Yuan (袁晶) | Xiamen University | `0000-0002-8907-9143` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-023-38516-3`; `10.1038/s41467-025-64158-8` |
| 113 | Jingdun Xie (谢敬敦) | Sun Yat-sen University Cancer Center | `0000-0002-3820-8435` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1172/jci174847`; `10.1038/s41467-026-72932-5` |
| 114 | Kai Li (李凯) | Third Affiliated Hospital of Southern Medical University | `0000-0003-3763-574X` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-023-39113-0`; `10.1038/s41467-026-70221-9` |
| 115 | Kang Ning (宁康) | Huazhong University of Science and Technology | `0000-0003-3325-5387` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1186/s12915-021-01070-9`; `10.1038/s41564-026-02351-1` |
| 116 | Keqiang Ye (叶克强) | SIAT, CAS (ex-Emory) | `0000-0002-7657-8154` | **2** | 0 | 2 | 0 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1016/j.isci.2026.115201`; `10.1038/s41467-026-69866-3` |

### Batch 23 (`COMPLETED_BATCH_24` — Overall Ranks 117–121)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 117 | Lei Li (李磊) | First Affiliated Hospital of Xi'an Jiaotong University | `0000-0003-4928-8722` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(1); Source Data Excel(1) | `10.1002/advs.202509123`; `10.1038/s41556-025-01610-3` |
| 118 | Li Bai (白丽) | University of Science and Technology of China | `0000-0002-9028-1920` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-020-14332-x`; `10.1038/s41467-024-45208-z` |
| 119 | Min Liu (刘敏) | Shandong Normal University | `0000-0002-1626-7100` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-026-76995-2`; `10.1371/journal.pbio.3003975` |
| 120 | Qian Li (李骞) | Shanghai Jiao Tong University School of Medicine (joint XZMU) | `0000-0003-1300-3377` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-021-24670-7`; `10.1038/s41467-025-56871-9` |
| 121 | Qinghua Zhou (周庆华) | Jinan University | `0000-0003-0468-9266` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-022-34315-6`; `10.1038/s41467-026-69943-7` |

### Batch 24 (`COMPLETED_BATCH_25` — Overall Ranks 122–126)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 122 | Qingjun Zhou (周庆军) | Shandong First Medical University (Eye Inst.) | `0000-0002-7770-9275` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(1); Source Data Excel(1) | `10.1038/s41467-025-60476-z`; `10.1167/iovs.67.2.16` |
| 123 | Qionghai Dai (戴琼海) | Tsinghua University (corrected from Fudan co-affil.) | `0000-0001-7043-3061` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-024-45745-7`; `10.1038/s41467-024-48575-9` |
| 124 | Shuanghu Yuan (袁双虎) | First Affiliated Hospital of USTC (Anhui Cancer Hosp.) | `0000-0002-8327-2524` | **2** | 0 | 2 | 0 | Biomedical Statcheck / Recomputed Stats(1); Closed-Form Clinical / ML Table Math(1) | `10.1155/2020/2576563`; `10.3389/fonc.2024.1490348` |
| 125 | Shujuan Liu (刘淑娟) | Xijing Hospital, Air Force Medical University | `0000-0003-0211-627X` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(2) | `10.1038/s41419-019-2221-x`; `10.1038/s41419-024-07311-3` |
| 126 | Tao Wang (王涛) | Wuhan University of Technology | `0000-0002-5887-534X` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-023-42071-2`; `10.1038/s41467-024-51359-w` |

### Batch 25 (`COMPLETED_BATCH_26` — Overall Ranks 127–131)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 127 | Wei Jiang (蒋卫) | Wuhan University (MRI / Zhongnan Hospital) | `0000-0002-6463-7356` | **2** | 0 | 2 | 2 | Source Data Excel(2) | `10.1038/s41467-022-32295-z`; `10.1038/s41467-024-54151-y` |
| 128 | Wei Kong (孔炜) | Peking University Health Science Center | `0000-0001-6720-6810` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41586-025-08792-8`; `10.1038/s44161-023-00364-1` |
| 129 | Wei Xing (邢伟) | Third Affiliated Hospital of Soochow University | `0000-0003-2140-2685` | **2** | 0 | 2 | 1 | Closed-Form Clinical / ML Table Math(2) | `10.1186/s13244-024-01623-w`; `10.3389/fonc.2023.1118351` |
| 130 | Wei-Cai Yang (杨维才) | IGDB, Chinese Academy of Sciences | `0000-0003-0252-7079` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-62067-4`; `10.1038/s41477-020-0599-1` |
| 131 | Weidong Han (韩为东) | Chinese PLA General Hospital (301 Hospital) | `0000-0003-3207-3899` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-020-20696-x`; `10.1038/s41467-024-51495-3` |


### Batch 26 (`COMPLETED_BATCH_27` — Overall Ranks 132–136)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 132 | Wenjie Zheng (郑文洁) | PUMCH, CAMS & PUMC | `0000-0002-3165-8185` | **2** | 0 | 2 | 1 | Source Data Excel(2) | `10.1038/s41467-024-53528-3`; `10.1038/s41467-025-63348-8` |
| 133 | Xiao Yu (余潇) | SMU / GDAMS *(label fixed)* | `0000-0003-2491-9110` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1371/journal.pbio.3002961`; `10.7554/elife.87935` |
| 134 | Xiao-Qiu Zhou (周小秋) | Sichuan Agricultural University | `0000-0001-5266-0041` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(2) | `10.1016/j.aninu.2025.03.018`; `10.1186/s40104-025-01224-7` |
| 135 | Xinhua Zhang (张新华) | Zhongnan Hospital of WHU | `0000-0003-0267-428X` | **2** | 0 | 2 | 0 | Primer/shRNA BLAST (R1)(1); Image Forensics (CV / GPU)(1) | `10.1038/s41419-022-04522-4`; `10.3389/fonc.2021.630706` |
| 136 | Yan Jin (晋艳) | USTC 1st Affil. Hosp. | `0000-0002-9250-2766` | **2** | 0 | 2 | 1 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-024-44704-6`; `10.3389/fncel.2022.898346` |

### Batch 27 (`COMPLETED_BATCH_28` — Overall Ranks 138–142)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 138 | Yang Hou (侯阳) | Zhejiang University | `0000-0001-9795-8503` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-62290-z`; `10.1038/s41467-026-73899-z` |
| 139 | Youjun Li (李友军) | Wuhan University | `0000-0003-0133-1277` | **2** | 0 | 2 | 2 | Source Data Excel(2) | `10.1002/advs.202403629`; `10.1038/s41467-024-50138-x` |
| 140 | Youming Lu (鲁友明) | HUST Tongji Med. | `0000-0002-6754-4411` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-025-58591-y`; `10.1038/s43587-025-01028-4` |
| 141 | Yuhua Sun (孙玉华) | IHB, CAS | `0000-0001-7902-9022` | **2** | 0 | 2 | 2 | Source Data Excel(2) | `10.1038/s41467-020-16799-0`; `10.7554/elife.108272` |
| 142 | Yuqing He (何予卿) | Huazhong Agricultural University | `0000-0002-4855-5991` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1007/s11032-022-01347-z`; `10.1038/s41467-026-78253-x` |

### Batch 28 (`COMPLETED_BATCH_29` — Overall Ranks 143–147)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 143 | Zhenji Gan (甘振继) | Nanjing University (MARC) | `0000-0001-5940-207X` | **2** | 0 | 2 | 0 | Source Data Excel(2) | `10.1038/s41467-023-42690-9`; `10.1038/s41467-025-66684-x` |
| 144 | Zhiyong Qian (钱志勇) | West China Hosp., SCU | `0000-0003-2992-6424` | **2** | 0 | 2 | 0 | Source Data Excel(1); Image Forensics (CV / GPU)(1) | `10.1038/s41467-025-56507-4`; `10.7150/thno.19680` |
| 145 | Axel Behrens (阿克塞尔·贝伦斯) | ICR London | `0000-0002-1557-1143` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1038/s41586-024-07620-9`; `10.1038/s41586-025-09574-y` |
| 146 | Baohui Liu (刘宝辉) | Guangzhou University | `0000-0003-3491-8293` | **2** | 0 | 1 | 1 | Source Data Excel(2) | `10.1038/s41467-021-25800-3`; `10.1038/s41467-024-50623-3` |
| 147 | Bin Huang (黄斌) | SMU 3rd Affil. Hosp. | `0000-0001-6295-6647` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1038/s41467-026-68399-z`; `10.1038/s43587-022-00285-x` |

### Batch 29 (`COMPLETED_BATCH_30` — Overall Ranks 148–152)

| Rank | Author (EN / CJK) | Institution | ORCID | Conf L1 | Qual L1 | Last L1 | Blank-PI Backfilled | Modalities | Sample DOIs |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 148 | Bin Xue (薛斌) | Nanjing Medical University | `0000-0002-5472-1300` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1038/s41467-020-14450-6`; `10.1186/s13041-023-01010-4` |
| 149 | Binqing Fu (傅斌清) | USTC | `0000-0002-7713-0001` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1016/j.xcrm.2024.101476`; `10.1038/s41467-026-69620-9` |
| 150 | Ceng Luo (罗层) | Air Force Medical University | `0000-0003-3742-7713` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1038/s12276-026-01857-2`; `10.1038/s41467-022-28429-y` |
| 151 | Changhua Zhang (张常华) | SYSU 7th Affil. Hosp. | `0000-0003-4358-4096` | **2** | 0 | 1 | 0 | Source Data Excel(2) | `10.1038/s41586-024-07620-9`; `10.1038/s41586-025-09574-y` |
| 152 | Chengqian Yin (尹成骞) | Shenzhen Bay Laboratory | `0000-0003-4247-6245` | **2** | 0 | 1 | 0 | Source Data Excel(1); Primer/shRNA BLAST (R1)(1) | `10.1038/s41467-024-54140-1`; `10.1038/s41467-025-56344-5` |

## Full Dataset Summary

| Confirmed L1 Count | Disambiguated Senior Authors |
|---:|---:|
| 11 | 1 |
| 7 | 2 |
| 6 | 3 |
| 5 | 9 |
| 4 | 13 |
| 3 | 47 |
| 2 | 162 |

## Notes on Completed CAMS Cohort (< 2 Confirmed L1s in Current Senior-Author View)

- `Bo Huang` (`0000-0001-8476-1138`, CAMS & PUMC): `7` confirmed L1, `8` qualified L1 -> `COMPLETED_CAMS`.
- `Yan Wang` (`0000-0003-2563-255X`, CAMS & PUMC): `2` confirmed L1 -> `COMPLETED_CAMS` (strictly separated from `Yan Wang`, AMU, `0000-0002-8150-5486`).
- `Pingping Li` (`0000-0003-0679-270X`), `Sen Zhang` (`0000-0003-1409-5795`), `Yanni Ma` (`0000-0003-2737-4347`), `Yao Ma` (`0000-0001-8752-0970`), `Ye Zhang` (`0000-0002-3494-7206`), `Yiqun Geng` (`0009-0001-5953-2912`), `Fang Hua` (`0000-0001-6214-1384`), and `Zhuo-Wei Hu` (`0000-0001-9569-1016`): all have `<= 1` confirmed L1 as senior author in this exact `1,234` reconciled set (completed via expanded career-level CAMS audits).
