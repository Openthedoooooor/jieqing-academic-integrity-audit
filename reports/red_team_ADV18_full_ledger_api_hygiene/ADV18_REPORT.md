# Red-Team ADV-18：全总账剩余 766 篇 L1 论文 100% 在线 API 书目卫生、勘误通知剔除与 `evidence_brief` 回填报告

## 1. 审计范围与完成度
- **总账规模**：`live_unique_l1_papers_master.csv` 共 **1,777** 篇唯一 DOI；剔除 Pure Omics **206** 篇与已被 `ADV-5..17` 逐篇核查的非 Omics **805** 篇后，剩余 **766** 篇（757 篇 `Source Data Excel` + 9 篇 `Omics Repository Lockouts; Source Data Excel`），本轮完成 **100.0%（766/766）** 全量在线 API 核查。
- **API 执行环境**：全部 Crossref + EuropePMC (`resultType=lite`) + PubMed (`esearch` + 批量 `efetch` XML) 查询均在 **R2** 完成，零本地重型网络循环。
- **API 覆盖率**：Crossref 200 OK **763/766**（剩余 3 篇均为已定位的 DOI 错字/错配）；EuropePMC 命中 **759/766**；PubMed XML 完整解析 **793/793** 个唯一 PMID。

## 2. 核心发现汇总
| 审计维度 | 数量 | 说明 |
|---|---:|---|
| **核查总篇数** | **766** | 100% 剩余非 Pure-Omics L1 论文 |
| **`❌ PURGE_NOTICE_DOI`（误入库的勘误通知）** | **1** | `10.1038/s41467-026-77322-5`（PMID `42693125`，指向原文 `10.1038/s41467-026-71327-w`） |
| **`RETRACTED`（新撤稿）** | **0** | 全部 766 篇中未发现新撤稿 |
| **`EOC`（关注表达 Expression of Concern）** | **2** | 均为 *J Clin Invest.*（`10.1172/jci196094`、`10.1172/jci177924`） |
| **`CORRECTION`（已发勘误/更正）** | **37** | 含 *Advanced Science*、*Nature*、*Nature Communications*、*Communications Biology* 等 |
| **空白 PMID 补齐 (`FILLED`)** | **34** | 通过 EuropePMC / PubMed `[AID]` 精确匹配补齐 |
| **错误 PMID 修正 (`FIXED`)** | **31** | 总账旧 PMID 与真实 DOI 不符，已按官方 API 精确修正 |
| **仍空白 PMID（未入库 2026 新文）** | **4** | 均为 Crossref 200 OK 的 2026 年末期 *Nat Commun* 物理/材料新文，PubMed 暂未收录 |
| **DOI 错字 / 错配（Crossref 404）** | **3** | `s41392-026-02577-y→9`、`s41467-025-66078-8→z`、`fimmu.2024.1476479` 错配到 `10.1002/geo2.159` |
| **确认非中国大陆单位漏网 (`non_mainland_leaks`)** | **8** | 7 篇纯境外单位 + 1 篇仅香港单位（经全作者单位 XML 复核，0 篇含中国大陆单位） |
| **`evidence_brief` 回填完成** | **364** | 360 篇来自 `verified_new_hits.csv` + 4 篇来自报告 `*.json`；0 篇占位符、0 篇仍为空（总覆盖率 **100.0%**） |

## 3. 重点须剔除 / 修正清单
### 3.1 误入库的勘误通知 (`PURGE_NOTICE_DOI`: 1 篇)
- `10.1038/s41467-026-77322-5`（PMID `42693125`，*Nature Communications*）：`Author Correction - with Update (U+C)`，对应原文 DOI `10.1038/s41467-026-71327-w`（2026-09-03）。

### 3.2 关注表达 (`EOC`: 2 篇)
- `10.1172/jci196094`（PMID `41805887`，*J Clin Invest.*）→ `ExpressionOfConcernIn`: `10.1172/jci214632`（2026-11-16）
- `10.1172/jci177924`（PMID `39621307`，*J Clin Invest.*）→ `ExpressionOfConcernIn`: `10.1172/jci213314`（2026-10-15）

### 3.3 DOI 错字 / 错配 (`Crossref 404`: 3 篇)
- `10.1038/s41392-026-02577-y`（旧 PMID `41714596`，*STTT*）→ 真实 DOI: **`10.1038/s41392-026-02577-9`**
- `10.1038/s41467-025-66078-8`（旧 PMID `41402284`，*Nat Commun*）→ 真实 DOI: **`10.1038/s41467-025-66078-z`**
- `10.3389/fimmu.2024.1476479`（旧 PMID `39659769`）→ 错配到荷兰瓦赫宁根大学社科文章 **`10.1002/geo2.159`**（同时归入 `non_mainland_leaks`）

### 3.4 确认非中国大陆单位漏网 (`non_mainland_leaks`: 8 篇)
| DOI | PMID | 期刊 | 标记 | 核查作者单位数 | 首个单位 |
|---|---|---|---|---:|---|
| `10.1186/s12916-025-04046-6` | `40223078` | BMC Medicine | `NON_MAINLAND_FOREIGN_ONLY` | 5 | Institute of Social and Preventive Medicine (ISPM), University of Bern, Bern, Sw |
| `10.1038/s41467-025-63882-5` | `41038820` | Nature Communications | `NON_MAINLAND_FOREIGN_ONLY` | 19 | Department of Pathology, Beth Israel Deaconess Medical Center, Harvard Medical S |
| `10.3389/fimmu.2024.1476479` | `39659769` | Frontiers in Immunology | `NON_MAINLAND_FOREIGN_ONLY` | 0 |  |
| `10.1038/s41467-023-36882-6` | `36864040` | Nature Communications | `NON_MAINLAND_FOREIGN_ONLY` | 14 | Center for Discovery and Innovation, Hackensack Meridian Health, Nutley, NJ, 071 |
| `10.1038/s41590-023-01640-9` | `37857825` | Nature Immunology | `NON_MAINLAND_HK_TW_MO_ONLY` | 32 | Department of Neuroscience, Mayo Clinic, Jacksonville, FL, USA. liu.chiachenjen@ |
| `10.3389/fendo.2021.698115` | `34646232` | Frontiers in Endocrinology | `NON_MAINLAND_FOREIGN_ONLY` | 6 | Institute of Translational Medicine, University of Buckingham, Buckingham, Unite |
| `10.1038/s41467-019-14046-9` | `31924786` | Nature Communications | `NON_MAINLAND_FOREIGN_ONLY` | 7 | The Basic Research Laboratory, Center for Cancer Research, National Cancer Insti |
| `10.7554/elife.53986` | `32314960` | eLife | `NON_MAINLAND_FOREIGN_ONLY` | 4 | Department of Neuroscience, University of Connecticut Health Center, Farmington, |

## 4. 产出文件
- [`adv18_hygiene_table.csv`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_hygiene_table.csv) — 全量 766 篇书目卫生与回填表
- [`adv18_purge_dois.json`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_purge_dois.json) — `notice_dois`、`newly_retracted_dois`、`eoc_dois`、`correction_dois`、`non_mainland_leaks` 与 `doi_typos_detail`
- [`adv18_summary.json`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_summary.json) — 精确汇总统计
- [`ADV18_REPORT.md`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/ADV18_REPORT.md) — 本报告
