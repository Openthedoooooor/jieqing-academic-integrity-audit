# Wave-1 杰青生命科学与医学全队列（3,151 篇）多组学数据登录号合规与跨篇复用审查报告

- **生成时间（UTC）**：`2026-12-15T16:37:48Z`（统计基准日期：`2026-12-16`）
- **数据源（只读）**：`/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl`
- **合规声明**：本报告严格基于官方数据库 API（NCBI E-utilities / GEO SOFT / ENA Portal / PRIDE REST v2 / MetaboLights）与 PMC 全文 XML 客观记录技术异常与数据不可及状态，不直接作主观学术不端定性，所有 L1/L2 告警均须结合原始论文与数据库页面人工复核。

## 一、全队列宏观概览（Master Ledger 核心指标）

| 指标 | 实测数值 | 说明 |
| :--- | ---: | :--- |
| 杰青队列总论文数 | **3151** | 2018–2027 生命科学与医学 NSFC 杰青论文 |
| 含 PMCID 论文数 / 可抓取全文 XML 数 | 1974 / **1838** | 其余 136 篇受出版商 XML 下载限制 |
| NCBI `elink` 关联 BioProject / GDS 论文数 | 0 / 199 | 100 PMIDs/批全量关联 |
| 检出含多组学登录号论文数（占比） | **702** (22.28%) | 合并摘要、PubMed XML、NCBI `elink` 与 PMC 全文 |
| 论文-登录号总关联条目数 / 去重唯一登录号数 | 1656 / **1596** | 涵盖 GEO、BioProject、SRA、PRIDE/ProteomeXchange、MTBLS、NGDC/GSA |
| 国际库可核验唯一登录号数 | **1399** | 另登记 CNCB-NGDC (`PRJCA`/`CRA`) 197 个（受站方反爬拦截未绕过） |
| 官方公开且有效（Public & Valid） | **1375** (**98.28%**) | 经 NCBI/GEO/ENA/PRIDE/MTBLS 实测公开 |
| 不存在 / 404 死链（`not_found`） | **9** (**0.64%**) | 权威接口明确返回不存在 |
| 仍处未公开/保密状态（`private_embargoed`） | **15** (**1.07%**) | 其中发表超 6 个月未释放已单列告警 |
| 检出技术异常总数（L1 / L2） | **18**（L1: **11** / L2: **7**） | 分类：{'PERPETUALLY_UNRELEASED_OVER_12M': 11, 'CROSS_PAPER_ACCESSION_COLLISION': 1, 'MALFORMED_ACCESSION_TYPO': 2, 'UNRELEASED_6_TO_12M': 1, 'UNRELEASED_6_TO_12M_OR_LONG_EMBARGO': 3} |

## 二、各公共数据库分布与合规统计

| 数据库类型 | 唯一登录号数 | 公开有效 | 未公开/保密 | 不存在 (404) | 反爬未直查 / 接口异常 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `BIOPROJECT_DDBJ` | 1 | 1 | 0 | 0 | 0 |
| `BIOPROJECT_ENA` | 20 | 20 | 0 | 0 | 0 |
| `BIOPROJECT_NCBI` | 368 | 360 | 0 | 8 | 0 |
| `GEO_SERIES` | 882 | 878 | 3 | 1 | 0 |
| `METABOLIGHTS` | 19 | 11 | 8 | 0 | 0 |
| `NGDC_BIOPROJECT` | 69 | 0 | 0 | 0 | 69 |
| `NGDC_GSA` | 128 | 0 | 0 | 0 | 128 |
| `PRIDE` | 85 | 81 | 4 | 0 | 0 |
| `SRA_STUDY` | 24 | 24 | 0 | 0 | 0 |

## 三、按发表年份的多组学数据可及性合规趋势（`yearly_omics_compliance.csv`）

| 年份 | 总论文数 | PMC全文数 | 含组学论文数 (占比) | 可核验条目 | 公开有效率 | 不存在率 | 超6月仍保密数 (占比) | 物种矛盾 | TCGA异常 |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2018 | 16 | 9 | 3 (18.75%) | 3 | 100.0% | 0.0% | 0 (0.0%) | 0 | 0 |
| 2019 | 41 | 18 | 1 (2.44%) | 2 | 100.0% | 0.0% | 0 (0.0%) | 0 | 0 |
| 2020 | 71 | 41 | 12 (16.9%) | 22 | 100.0% | 0.0% | 0 (0.0%) | 0 | 0 |
| 2021 | 129 | 69 | 17 (13.18%) | 27 | 100.0% | 0.0% | 0 (0.0%) | 0 | 0 |
| 2022 | 137 | 98 | 22 (16.06%) | 46 | 97.83% | 0.0% | 1 (2.17%) | 0 | 0 |
| 2023 | 263 | 150 | 39 (14.83%) | 63 | 100.0% | 0.0% | 0 (0.0%) | 0 | 0 |
| 2024 | 667 | 388 | 162 (24.29%) | 291 | 98.28% | 0.34% | 4 (1.37%) | 0 | 0 |
| 2025 | 848 | 530 | 210 (24.76%) | 443 | 99.1% | 0.23% | 3 (0.68%) | 0 | 0 |
| 2026 | 973 | 534 | 236 (24.25%) | 559 | 97.5% | 1.25% | 2 (0.36%) | 0 | 0 |
| 2027 | 6 | 1 | 0 (0.0%) | 0 | - | - | 0 | 0 | 0 |

## 四、高产单位与核心期刊多组学合规画像（Top 15）

### 4.1 按依托机构（含组学论文数 Top 15）
| 机构名称 | 总论文 | 含组学论文 | 可核验条目 | 公开有效率 | 不存在数 | 超6月保密数 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| University of Chinese Academy of Sciences | 118 | 31 | 56 | 100.0% | 0 | 0 |
| College of Animal Science and Technology | 16 | 12 | 17 | 100.0% | 0 | 0 |
| Tsinghua Institute of Multidisciplinary Biomedical Research | 15 | 11 | 29 | 100.0% | 0 | 0 |
| Fudan University | 29 | 10 | 14 | 100.0% | 0 | 0 |
| Peking University | 37 | 10 | 39 | 97.44% | 0 | 1 |
| College of Life Sciences | 41 | 9 | 20 | 100.0% | 0 | 0 |
| Chinese Academy of Agricultural Sciences | 20 | 7 | 21 | 100.0% | 0 | 0 |
| Tsinghua-Peking Center for Life Sciences | 27 | 7 | 26 | 100.0% | 0 | 0 |
| Sun Yat-sen University | 20 | 6 | 15 | 100.0% | 0 | 0 |
| Center for Global Health | 9 | 5 | 11 | 100.0% | 0 | 0 |
| Chinese Academy of Medical Sciences | 25 | 5 | 9 | 100.0% | 0 | 0 |
| Institute of Neuroscience | 12 | 5 | 14 | 100.0% | 0 | 0 |
| National Clinical Research Center for Geriatric Disorders | 12 | 5 | 7 | 85.71% | 1 | 0 |
| Sichuan Agricultural University | 14 | 5 | 9 | 100.0% | 0 | 0 |
| Beijing Institute for Stem Cell and Regenerative Medicine | 4 | 4 | 5 | 100.0% | 0 | 0 |

### 4.2 按发表期刊（含组学论文数 Top 15）
| 期刊名称 | 总论文 | 含组学论文 | 可核验条目 | 公开有效率 | 不存在数 | 超6月保密数 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Nature communications | 219 | 121 | 293 | 97.95% | 0 | 3 |
| Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 253 | 88 | 206 | 97.57% | 4 | 1 |
| Proceedings of the National Academy of Sciences of the United States of America | 104 | 43 | 56 | 100.0% | 0 | 0 |
| Genome biology | 22 | 19 | 46 | 100.0% | 0 | 0 |
| Cell proliferation | 30 | 15 | 37 | 100.0% | 0 | 0 |
| Plant biotechnology journal | 33 | 15 | 13 | 100.0% | 0 | 0 |
| The EMBO journal | 25 | 14 | 44 | 97.73% | 0 | 1 |
| International journal of molecular sciences | 46 | 12 | 21 | 100.0% | 0 | 0 |
| Nucleic acids research | 30 | 12 | 42 | 100.0% | 0 | 0 |
| Protein & cell | 26 | 12 | 35 | 97.14% | 0 | 0 |
| eLife | 33 | 12 | 17 | 100.0% | 0 | 0 |
| Signal transduction and targeted therapy | 31 | 11 | 20 | 95.0% | 0 | 0 |
| Scientific data | 12 | 10 | 28 | 96.43% | 1 | 0 |
| Cell discovery | 29 | 9 | 13 | 100.0% | 0 | 0 |
| EMBO reports | 14 | 9 | 14 | 100.0% | 0 | 0 |

## 五、L1 / L2 级异常明细清单（需人工逐条核验）

共检出 **18** 条候选异常（完整字段见 `accession_anomalies.csv`）：

| 级别 | 类型 | 登录号 | PMID | 年份 | 期刊 | 通讯/末位 PI | 异常摘要 |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `MTBLS5380` | `36432617` | 2022 | Nutrients | Fangbo Xia | 登录号 MTBLS5380（METABOLIGHTS）在论文发表 48.8 个月后（2022-11-21）仍处于官方锁定未公开/保密状态（预计释放日：未设定）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `MTBLS8218` | `38263319` | 2024 | Nature communications | Hong Wu | 登录号 MTBLS8218（METABOLIGHTS）在论文发表 34.8 个月后（2024-01-23）仍处于官方锁定未公开/保密状态（预计释放日：未设定）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `PXD044955` | `38664976` | 2024 | Advanced science (Weinheim, Ba | Yu Rao | 登录号 PXD044955（PRIDE）在论文发表 31.7 个月后（2024-04-25）仍处于官方锁定未公开/保密状态（预计释放日：未设定；官方返回：{   "description": "Dataset PXD044955 has not yet been released by iProX",   "error_code": "DatasetN）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `GSE256427` | `39331521` | 2024 | Plant physiology | Shuai Zhang | 登录号 GSE256427（GEO_SERIES）在论文发表 23.8 个月后（2024-12-23）仍处于官方锁定未公开/保密状态（预计释放日：Feb 17, 2028）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `GSE236190` | `39570029` | 2024 | FASEB journal : official publi | Qinghui Ai | 登录号 GSE236190（GEO_SERIES）在论文发表 24.6 个月后（2024-11-28）仍处于官方锁定未公开/保密状态（预计释放日：May 15, 2027）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `PRJNA1193680` | `39607735` | 2024 | Plant physiology | Aide Wang | 论文发表已满 23.8 个月（2024-12-23），但声明的登录号 PRJNA1193680 （BIOPROJECT_NCBI）在官方数据库（ncbi_eutils_bioproject）中仍检索不到任何公开记录或 SRA 读段。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `MTBLS11105` | `39773662` | 2025 | Stem cell research & therapy | Yan Xu | 登录号 MTBLS11105（METABOLIGHTS）在论文发表 23.3 个月后（2025-01-07）仍处于官方锁定未公开/保密状态（预计释放日：未设定）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `MTBLS10954` | `39979265` | 2025 | Cell death & disease | Lili Zhou | 登录号 MTBLS10954（METABOLIGHTS）在论文发表 21.8 个月后（2025-02-20）仍处于官方锁定未公开/保密状态（预计释放日：未设定）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `PRJNA1232059` | `40448601` | 2025 | Advanced science (Weinheim, Ba | Haitao Wu | 论文发表已满 18.6 个月（2025-05-28），但声明的登录号 PRJNA1232059 （BIOPROJECT_NCBI）在官方数据库（ncbi_eutils_bioproject）中仍检索不到任何公开记录或 SRA 读段。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `PXD065595` | `40695785` | 2025 | Nature communications | Guohui Li | 登录号 PXD065595（PRIDE）在论文发表 16.8 个月后（2025-07-22）仍处于官方锁定未公开/保密状态（预计释放日：未设定；官方返回：{   "description": "Dataset PXD065595 has not yet been released by iProX",   "error_code": "DatasetN）。 |
| **L1** | `PERPETUALLY_UNRELEASED_OVER_12M` | `PRJNA1133975` | `41173802` | 2026 | Advanced science (Weinheim, Ba | Feng Cui | 论文发表已满 13.6 个月（2025-10-28），但声明的登录号 PRJNA1133975 （BIOPROJECT_NCBI）在官方数据库（ncbi_eutils_bioproject）中仍检索不到任何公开记录或 SRA 读段。 |
| **L2** | `CROSS_PAPER_ACCESSION_COLLISION` | `GSE222636` | `38228612;41832971` | 2026 | Nature communications || Prote | Falong Lu || Fan Yang | Two distinct papers with non-overlapping PIs/grants both claim GSE222636 (elink_official & deposited_own_data). Repo title: Selective binding of retrotransposons by ZFP352 facilita |
| **L2** | `MALFORMED_ACCESSION_TYPO` | `PRJNA117633749` | `42010313` | 2026 | Scientific data | Meng Li | 已发表论文打印了无效/畸形登录号 PRJNA117633749（官方返回 HTTP 404），经同文 BioSample/关联记录交叉核验，真实对应有效登录号应为 PRJNA1176337（出版排版或笔误导致死链）。 |
| **L2** | `MALFORMED_ACCESSION_TYPO` | `GSE24208725` | `42210780` | 2026 | Advanced science (Weinheim, Ba | Jing Zhou | 已发表论文打印了无效/畸形登录号 GSE24208725（官方返回 HTTP 404），经同文 BioSample/关联记录交叉核验，真实对应有效登录号应为 GSE242087（出版排版或笔误导致死链）。 |
| **L2** | `UNRELEASED_6_TO_12M` | `PRJNA1231219` | `42161908` | 2026 | Bone research | Yong Zhou | 论文发表已满 6.9 个月（2026-05-20），但声明的登录号 PRJNA1231219 （BIOPROJECT_NCBI）在官方数据库（ncbi_eutils_bioproject）中仍检索不到任何公开记录或 SRA 读段。 |
| **L2** | `UNRELEASED_6_TO_12M_OR_LONG_EMBARGO` | `PXD048783` | `41606198` | 2026 | The EMBO journal | Jiani Chen | 登录号 PXD048783（PRIDE）在论文发表 10.6 个月后（2026-01-28）仍处于官方锁定未公开/保密状态（预计释放日：未设定；官方返回：{   "description": "Dataset PXD048783 has not yet been released by iProX",   "error_code": "DatasetN）。 |
| **L2** | `UNRELEASED_6_TO_12M_OR_LONG_EMBARGO` | `MTBLS14276` | `42098112` | 2026 | Nature communications | Peng-Fei Tu | 登录号 MTBLS14276（METABOLIGHTS）在论文发表 7.3 个月后（2026-05-07）仍处于官方锁定未公开/保密状态（预计释放日：未设定）。 |
| **L2** | `UNRELEASED_6_TO_12M_OR_LONG_EMBARGO` | `GSE173212` | `42386734` | 2026 | Nature communications | Jiamu Du | 登录号 GSE173212（GEO_SERIES）在论文发表 5.5 个月后（2026-07-01）仍处于官方锁定未公开/保密状态（预计释放日：Jan 01, 2028）。 |

## 六、近期发表（< 6 个月）尚未公开登录号观察清单（Watchlist，非违规判定）

| 登录号 | 数据库 | PMID | 发表日期 | 距今月数 | 期刊 | PI | 状态 |
| :--- | :--- | :--- | :---: | ---: | :--- | :--- | :--- |
| `MTBLS10913` | `METABOLIGHTS` | `42736281` | 2026-08-14 | 4.07 | Nature communications | Xiaobing Wang | private_recent_under_6m (unspecified) |
| `MTBLS14670` | `METABOLIGHTS` | `42543382` | 2026-08-03 | 4.44 | Signal transduction and target | Weiran Li | private_recent_under_6m (unspecified) |
| `MTBLS9799` | `METABOLIGHTS` | `41206935` | 2026-08-01 | 4.5 | Protein & cell | Bing Zhao | private_recent_under_6m (unspecified) |
| `PRJNA1426135` | `BIOPROJECT_NCBI` | `42545862` | 2026-08-03 | 4.44 | Advanced science (Weinheim, Ba | Lin Wang | unreleased_recent_under_6m |
| `PRJNA1436113` | `BIOPROJECT_NCBI` | `43017724` | 2026-11-12 | 1.12 | Philosophical transactions of  | Jing Ye | unreleased_recent_under_6m |
| `PRJNA1437887` | `BIOPROJECT_NCBI` | `43017724` | 2026-11-12 | 1.12 | Philosophical transactions of  | Jing Ye | unreleased_recent_under_6m |
| `PXD055027` | `PRIDE` | `42736281` | 2026-08-14 | 4.07 | Nature communications | Xiaobing Wang | private_recent_under_6m (unspecified) |

## 七、人工复核与零误报过滤记录（Verification Audit Trail）

- **ProteomeXchange Central 联合校验**：PRIDE REST v2 仅收录 EBI PRIDE 节点；经增补 `proteomecentral.proteomexchange.org` 联合核验，32 个托管于中国 iProX / jPOST / MassIVE 的 `PXD*` 全部确证公开有效，仅 4 个由 ProteomeXchange 官方明确返回 `has not yet been released by iProX` 纳入未释放统计。
- **Sigma-Aldrich 试剂货号过滤**：人工抽检发现 4 篇论文中的 4 位 `SRPxxxx`（`SRP3027`、`SRP4304`、`SRP4388`、`SRP8029`）实为 Sigma-Aldrich 重组蛋白试剂货号，已将 SRA Study 正则升级为 `[SED]RP\d{6,}` 彻底根除误报。
- **句级上下文与跨篇共享登录号人工核验**：初筛检出 6 组非重叠 PI 共享 GEO 登录号；句级去重自动排除 5 组明确标注下载复用的历史公共数据集（`GSE209713`、`GSE66582`、`GSE73952`、`GSE129516`、`GSE136103`），剩余 1 组 `GSE222636`（PMID `38228612` *Nature Communications* vs `41832971` *Protein & Cell*）经人工核对原文，系后者在 Data Availability 将先前公开数据集与自测数据分段并列所致（属措辞歧义，非盗用冲突），故全队列 **0 项确证恶意跨篇盗用冲突**。
- **出版排版畸形编号核验**：检出 2 例实证死链印刷错误并定级 L2（非虚构造假）：① *Scientific Data*（PMID `42010313`）正文打印 9 位无效编号 `PRJNA117633749`（HTTP 404），经同文 BioSample `SAMN44502867` 反查确证真实项目为 `PRJNA1176337`；② *Advanced Science*（PMID `42210780`）正文出现 `GSE24208725`（HTTP 404），系期刊 XML 将有效编号 `GSE242087` 与参考文献上标 `25` 粘连所致。
- **单摘要双物种模型误报排除**：初筛 `GSE244234`（PMID `38321204`, *Nature Cell Biology*）因该刊无开放 PMC 全文 XML、摘要侧重人类白血病而 GEO 存小鼠测序数据被初判物种差异，经人工核对 GEO 官方标题与论文标题完全一致，属常规人-鼠双模型研究，已优化规则排除。
- **CNCB-NGDC (`PRJCA`/`CRA`) 透明登记**：全队列共检出 197 个中国国家基因组科学数据中心登录号；因站方对自动请求触发反爬校验，严守合规原则未绕过反爬，单列登记且不计入 404/未公开率分母。
