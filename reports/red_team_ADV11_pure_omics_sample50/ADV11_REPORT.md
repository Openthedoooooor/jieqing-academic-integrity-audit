# ADV-11 对抗性红队审计报告：206 篇 Pure Omics 不可用登录号 L1 论文分层随机抽样 (`N=50`, `SEED=20261211`)

- **审计日期**：`2026-12-21`
- **计算节点**：远端服务器 `R1` (`Lu-1`)，实时调用 Crossref、PubMed、EuropePMC/NCBI PMC full-text XML、MetaboLights API、PRIDE v2、ProteomeCentral、iProX ProXI 与 NCBI E-utilities
- **样本设计**：对 `live_unique_l1_papers_master.csv` 中全部 **206 篇** Pure Omics (`l1_modalities == 'Omics Repository Lockouts'`) 论文按数据库分层：
  - `MTBLS`（总体 **188 篇，占 91.3%**）：随机抽取 **32 篇** (`SEED=20261211`)
  - `GSE/PRJNA`（总体 **10 篇，占 4.9%**）：**100% 全查（10/10）**
  - `PXD/IPX`（总体 **8 篇，占 3.9%**）：**100% 全查（8/8）**
  - `GSA/OMIX`（总体 **0 篇**）：该 Pure Omics L1 池中无记录
- **实时出版状态**：`50/50` 全部为 **`CLEAN`**（`0` 撤稿，`0` 勘误/关注声明）。

## 1. 核心裁决汇总（按数据库分层 & 95% Wilson CI）

| 数据库分层 | 总体 / 样本 | 🔴 CONFIRMED_STILL_UNAVAILABLE | 🟠 CONTROLLED_OR_EMBARGOED | ❌ RETRACT_CLAIM_NOW_PUBLIC_OR_FP | 95% Wilson CI (主裁决) |
|---|---:|---:|---:|---:|---|
| `MTBLS` | `188 / 32` | `0 (0.0%)` | `32 (100.0%)` | `0 (0.0%)` | `[89.3%, 100.0%]` |
| `PXD/IPX` | `8 / 8` | `0 (0.0%)` | `0 (0.0%)` | `8 (100.0%)` | `[67.6%, 100.0%]` |
| `GSE/PRJNA` | `10 / 10` | `10 (100.0%)` | `0 (0.0%)` | `0 (0.0%)` | `[72.2%, 100.0%]` |
| `GSA/OMIX` | `0 / 0` | `0` | `0` | `0` | — |
| **未加权样本合计** | **`206 / 50`** | **`10 (20.0%)`** | **`32 (64.0%)`** | **`8 (16.0%)`** | — |
| **分层加权外推至 206 篇总体** | **`206`** | **`~10.0 (4.9%)`** | **`~188.0 (91.3%)`** | **`~8.0 (3.9%)`** | — |

## 2. 三大红队关键发现

### 2.1 `PXD/IPX` 8/8 (100%) 全为镜像漏检假阳性 (`❌ RETRACT_CLAIM_NOW_PUBLIC_OR_FP`)
- 此前扫描器仅查询了 `PRIDE v2` 与 `ProteomeCentral`（对中国本土提交至 iProX 的 ProteomeXchange 数据集均返回 **HTTP 404**）。
- 本次在 R1 上补查 **iProX ProXI API** (`https://www.iprox.cn/proxi/datasets/{ID}`)，并加入阴性对照 `PXD99999999`（返回 `{"accession":null,"title":null,...}`）：全部 **8/8 篇 `PXD*` 数据集均真实存在且已公开**（HTTP 200 且含完整标题、提交人与元数据）：
  - `PXD044955`: *Degradation-based protein profiling: case study of Celastrol*
  - `PXD059071`: *Deacetylation of ACLY-mediaed RNA m6A-modification of PMAIP1 promotes chemoresistance in colorectal cancer*
  - `PXD059700`: *LC-MS/MS analysis of mice treated with chronic stress*
  - `PXD065595`: *Identification of citrate binding proteins*
  - `PXD052275`: *Mouse myocardial proteomic screening*
  - `PXD058892`: *Chronic ER stress induced cell-surface chaperones as the therapeutic targets of CAR cells in acute myeloid leukemia*
  - `PXD035912`: *iPSC-derived cardiomyocytes reveal mechanisms of arrhythmogenesis in TMEM43-related arrhythmogenic right ventricular cardiomyopathy*
  - `PXD056832`: *Benchmarking analysis workflows for data-independent acquisition single-cell proteomics*
- *注*：`10.1038/s41467-025-65174-4` 同时标注了别名 `IPX0009767000`（ProXI 接口对 `IPX*` 编号返回 null），但对应主号 `PXD056832` 已完全公开。

### 2.2 `MTBLS` 32/32 (100%) 全部为平台私有/审核队列 HTTP 401 (`🟠 CONTROLLED_OR_EMBARGOED`)
- **0/32** 为 `404` 不存在假编号；**0/32** 已转为公开；**32/32** 全部返回 **`private_or_curation_401`**（发表时长 `12.6–71.6` 个月）。
- 该结果再次验证了 `SKILL.md` Iron Law #3（MetaboLights 内部 Locked-401 vs Public-200 随机对照试验）：`HTTP 401` 高度反映 **EBI MetaboLights 平台审核与释放积压**，不能归类为“数据造假”或“伪造不存在的登录号”。
- *API 备注*：`https://www.ebi.ac.uk/metabolights/ws/studies/public` 现已返回 HTTP 400（将 `public` 误解析为研究 ID），故本次全部采用单研究端点 `/ws/studies/{ID}` 与 `/ws/studies/{ID}/meta-info` 逐条实测。

### 2.3 `GSE/PRJNA` 10/10 (100%) 确认为至今仍未公开/404 (`🔴 CONFIRMED_STILL_UNAVAILABLE`)
- 全部 10 篇（发表时长 `12.3–26.8` 个月）的作者自建主 BioProject/GEO 登录号在 NCBI E-utilities (`gds` / `bioproject` / `sra`) 中至今均返回 **0 条记录**。
- 其中 `advs.202505671`、`advs.202517426` 与 `s44318-025-00394-4` 正文中同时引用了其他已公开的参考编号（如 `PRJNA437000`、`GSE103617`、`PRJNA1076161`），凸显严格区分“作者自建数据”与“引用第三方数据”的必要性。

## 3. 治理结论与行动建议

1. **严禁将 `Pure Omics` 混入 `L1 数据造假` 总计**：206 篇总体中外推仅 **~10 篇（4.9%，全部来自 `GSE/PRJNA`）** 确认为至今 404 未释放；**~188 篇（91.3%）** 属 MetaboLights 平台 HTTP 401 审核积压；**8 篇（3.9%）** 为 PRIDE/ProteomeCentral 同步滞后导致的 **100% 假阳性**。必须将 `Pure Omics` 严格独立为 **Open-Science Compliance（开放科学合规性）指标**。
2. **立即修正蛋白质组学扫描器**：查询 `PXD*` 时必须同时校验 `iProX ProXI`，且严格检查 JSON 中 `accession` 与 `title` 非空（防止把 `{"accession":null}` 误判为公开或漏判镜像）。
3. **从 `live_unique_l1_papers_master.csv` 撤回或重标那 8 篇 `PXD/IPX` 假阳性记录**。

## 4. 输出文件

- `d:\coding\论文审查\reports\red_team_ADV11_pure_omics_sample50\adv11_verdicts.csv`
- `d:\coding\论文审查\reports\red_team_ADV11_pure_omics_sample50\adv11_summary.json`
- `d:\coding\论文审查\reports\red_team_ADV11_pure_omics_sample50\ADV11_REPORT.md`
