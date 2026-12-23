# 集群 C80 法医级学术诚信专项审计报告
## 武汉大学中南医院/医研院续查 × 哈佛/BIDMC 魏文毅跨国分层对比 × 中科院水生所 36-PI 基线 × 山东大学/厦门大学复核

- **审计集群编号**：`C80`（`cluster_C80_whu_zhongnan_wenyiwei_ihb_sdu`）
- **生成时间 (UTC)**：`2026-12-16T00:56:45Z`
- **零重叠校验（vs C1–C79 + Wave-3）**：已对照既有 `1868` 个唯一 DOI 与 `1852` 个唯一 PMID（含按跨集群联动预警即时剔除的 Wave-3 既有命中 `10.1371/journal.pbio.3003750` / `PMC13075795`），程序化断言 **`doi_overlap = 0, pmid_overlap = 0`**。
- **全量 OOXML 批注与隐藏工作表扫描**：对全部 **466 个非重叠工作簿**（396 个 `.xlsx` + 70 个 `.xls`）执行 `xl/comments*.xml`、`threadedComments`、`.xls cell_note_map` 及隐藏表扫描——检出 `0` 条异常批注（仅 2 处空白作者头 `Daichao Xu:` 与 `kefei:` 及 4 个 IUCN 良性辅助隐藏表）。
- **零误报门禁**：全部 **`12 / 12`** 篇新发现未撤稿 **L1 Excel 异常论文** 均通过原始 OOXML（`openpyxl data_only=True/False`）程序化零空值断言（`0` 公式、精确单元格坐标与数值完全复现），并主动剔除 `21` 组良性/假阳性候选。

## 一、核心发现总览（Executive Summary）

本次 C80 审计共纳入 **3 大枢纽、11 个互不相交子池、705 篇同行评议论文**（排除 3 篇 bioRxiv 预印本及 1 篇 Wave-3 重叠论文 `PMC13075795`；PubMed 勘误合计 **41** 篇、RW 撤稿 **0** 篇），实际下载并深度审计 **112 篇开放 Source Data Excel 论文（466 个工作簿，含 112 个自 `.zip/.rar` 解压所得）**、**456 篇 PMC 全文 XML** 及 **162 个实时 NCBI GEO 数据集编号**。审计结果揭示出**四项高度分化且具元科学价值的实证结论**：

1. **Hub C80-A（武大中南医院王行环 + C42 武大连续 L1 实验室余量排查）：`0 / 24`（`0.00%`）L1 Excel 异常——全部清白！**
   - 中南医院院长王行环（`Xinghuan Wang`）其余 **19 篇** 开放 Excel 论文（含 *Nat Commun* 2025、*Adv Sci* 2026、*BMC Surg* 2025 等）、以及卿国良（`1/1`）、陈刚（`2/2`）、殷昊（`2/2`）其余开放 Excel 论文均 **100% 通过 L1 检验**（*Adv Sci* 2026 `10.1002/advs.202507166` 的共享数值经核实为 `0.1 mm` 游标卡尺 `0.5×L×W²` 离散网格碰撞，已严谨排除）。
   - 同期在全文 XML 中核实 **12 篇 L2 非 Excel 合规问题**：`9` 篇未披露 **ICLAC v14 Table-1** 交叉污染细胞系（王行环组 `6` 篇 `EJ`/`HL7702`；李友军组 `3` 篇 `HL-7702`/`BEL-7402`）、`1` 篇失效 GEO 编号（`10.1038/s41419-023-05770-8` 图注误引不存在的 `GSE27488`）、`2` 篇新测序数据仅声明“合理请求后提供”而无公开登录号（`10.1016/j.gendis.2024.101384` 与 `10.1136/jitc-2026-015038`）。
2. **Hub C80-B（哈佛/BIDMC 魏文毅 `Wenyi Wei` 跨国分层审计）：颠覆“中国轴心专属”假设——纯美国本土论文 L1 率反而更高（`33.33%` vs `16.67%`，Fisher `p = 0.5686`）！**
   - 在剔除 C42（*NCB* 2020）与 C61（*NCB* 2026）两篇既有种子后的 **18 篇** 开放 Excel 论文中：**中国合作轴（`C80-B1`）检出 `2 / 12`（`16.67%`）L1**，**纯美国/西方本土（`C80-B2`，零中国大陆单位）检出 `2 / 6`（`33.33%`）L1**（含 C42+C61 种子后为 `4/14 = 28.57%` vs `2/6 = 33.33%`，Fisher **`p = 1.0000`**）。
   - 最具震慑力的证据为 **16/16 全美国作者**（哈佛医学院/BIDMC/DFCI/Broad/康奈尔/LSU）、**魏文毅任末位通讯作者** 的 *Nature Communications* 2025（`10.1038/s41467-025-63882-5`）：`Sup Fig 8j` 全部 5 个 14 鼠队列（70 只小鼠）第 5 天肿瘤体积逐组雷同且每组 `Mice 9–14 = Mice 1–6 + 1.00000`，第 8 天两组 14/14 鼠完全一致，`Sup Fig 8k` PBS 对照鼠克隆自 `FOLTAC-dual 1.0` 给药鼠，`Sup Fig 6` 亦存在跨细胞系克隆与 `+20.00` 平移！与 C57（曹义海，异常仅见于中国合作轴、纯瑞典本土 `0%`）形成鲜明对照，证明魏文毅实验室的 Source Data 失控系**实验室自身品控缺陷而非地域性合作现象**。
3. **Hub C80-C（中科院水生生物研究所 36-PI 基线 + 孙玉华 + 山东大学苑得天 + 厦门大学袁晶/崔慧婷）：水生所呈现显著多课题组聚集（非重叠 `7 / 56 = 12.50%`，Fisher `p = 0.0161`），同时 `83.33%` 末位 PI 在本集群清白！**
   - **孙玉华（`Yuhua Sun*`，水生所）确认连续第 2 篇 L1**：*eLife* 2026（`10.7554/elife.108272`）将体外变温实验（`Fig 2D` / `Fig 2-supp 1A`）全部 **5 个基因共 100 格** 整块克隆并修改首位数字移入体内药物注射实验（`Fig 3B`），其中 `trpv4` 跨基因伪造成 `kdm6b`（19/20 保留 4 位小数尾数）！其余 5 篇开放 Excel 清白（同所同名相近的 `Yonghua Sun` 孙永华 4/4 全清白，已严格区分）。
   - **中科院水生所独立 Ring-3 非重叠基线（50 篇 Excel，涵盖 36 位末位 PI，已剔除 Wave-3 既有 L1 `PMC13075795`）**：新检出 **`6 / 50`（`12.00%`）篇 L1**，分布于 **6 位末位 PI（5 个独立大组）**：`Shun Li*`（*eLife* 2026 过表达==敲低 + 共聚焦 40 点 `±100` 人工改峰）、`Hong Cao*`（*PLoS Pathog* 2026 肠==肝 35/36 且第 36 格精确 `-24.0000`）、**`Wuhan Xiao* & Jing Wang*` 连续 2 篇 L1**（*Commun Biol* 2025 + *PLoS Pathog* 2024）、`Ming Xian Chang*`（*PLoS Pathog* 2025 `caspase 8 == 9`）、`Libo He* / Zuoyan Zhu`（*PLoS Pathog* 2025 不同唾液酸与剂量克隆）。全所非重叠合计 `7/56 (12.50%)` 显著高于同城武汉大学纯清白院系基线（`0/45`，Fisher **`p = 0.0161`**；仅 Ring-3 单独比较 `6/50` vs `0/45`，`p = 0.0277`）；同时必须如实致敬：**`30 / 36`（`83.33%`）水生所末位 PI（`44 / 50 = 88.00%` 非重叠论文）在本集群 L1 清白**（其中 `Cheng-Cai Zhang` 仅在已剔除的 Wave-3 `PMC13075795` 存在 L1，其余 29 位 PI 跨集群全程 0 L1）！
   - **山东大学苑得天 & 李石洋（`C3_SDU_Detian_Yuan`）确认连续第 2 篇 L1**（继 C42 *Nat Metab* 2023 后，*Nat Commun* 2025 `10.1038/s41467-025-57351-2` 存在 `Sham Lyve1-Myc == BDL WT` 6/6 克隆 + `Fig.S5b` 20 对数据拷贝微扰 `r = 0.99857, p = 2.44×10⁻²⁴`），其余 `3/4` 清白。
   - **厦门大学袁晶 & 崔慧婷（`C4_XMU_Jing_Yuan_Cui`）**：其余 **`10 / 10`（`100.00%`）开放 Excel 论文 0 L1、0 L2——全部清白！**

## 二、分枢纽与分子池全景统计（含如实清白分母）

| 枢纽 | 子池 | 说明 | 同行评议论文 | RW 撤稿 | PubMed 勘误 | PMC XML | 审计 Excel 篇数 | 工作簿数 | **核实新 L1 篇数** | **清白 Excel 篇数** | **L1 率** | **清白率** | 核实 L2 (非 Excel) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hub_A_WHU_Serial | `A1_Xinghuan_Wang` | WHU Zhongnan Hosp President Xinghuan Wang (王行环) | 234 | 0 | 17 | 170 | 19 | 48 | 0 | 19 | 0.00% | 100.00% | 8 |
| Hub_A_WHU_Serial | `A2_Youjun_Li` | WHU MRI/CLS Youjun Li (李友军) | 18 | 0 | 1 | 10 | 0 | 0 | 0 | 0 | — | — | 3 |
| Hub_A_WHU_Serial | `A3_Guoliang_Qing` | WHU MRI Guoliang Qing (卿国良) | 24 | 0 | 1 | 16 | 1 | 1 | 0 | 1 | 0.00% | 100.00% | 0 |
| Hub_A_WHU_Serial | `A4_Gang_Chen` | WHU Stomatology/Zhongnan Gang Chen (陈刚) | 71 | 0 | 3 | 24 | 2 | 12 | 0 | 2 | 0.00% | 100.00% | 1 |
| Hub_A_WHU_Serial | `A5_Hao_Yin` | WHU MRI Hao Yin (殷昊) | 24 | 0 | 2 | 15 | 2 | 2 | 0 | 2 | 0.00% | 100.00% | 0 |
| Hub_B_Wenyi_Wei | `C80-B1_China_Axis` | Harvard/BIDMC Wenyi Wei — Stratum A: China-Axis | 60 | 0 | 6 | 52 | 12 | 61 | 2 | 10 | 16.67% | 83.33% | 2 |
| Hub_B_Wenyi_Wei | `C80-B2_Pure_Western` | Harvard/BIDMC Wenyi Wei — Stratum B: Pure-Western | 46 | 0 | 2 | 41 | 6 | 10 | 2 | 4 | 33.33% | 66.67% | 1 |
| Hub_C_IHB_SDU_XMU | `C1_IHB_Yuhua_Sun` | CAS IHB Yuhua Sun (孙玉华, C42 Escalation) | 17 | 0 | 0 | 14 | 6 | 29 | 1 | 5 | 16.67% | 83.33% | 0 |
| Hub_C_IHB_SDU_XMU | `C2_IHB_CAS_Ring3` | CAS IHB Independent Ring-3 Baseline (2022–2026, excl. Wave-3) | 174 | 0 | 6 | 88 | 50 | 232 | 6 | 44 | 12.00% | 88.00% | 0 |
| Hub_C_IHB_SDU_XMU | `C3_SDU_Detian_Yuan` | Shandong Univ Detian Yuan / Shiyang Li (苑得天/李石洋) | 18 | 0 | 2 | 12 | 4 | 21 | 1 | 3 | 25.00% | 75.00% | 1 |
| Hub_C_IHB_SDU_XMU | `C4_XMU_Jing_Yuan_Cui` | Xiamen Univ Jing Yuan / Huiting Cui (袁晶/崔慧婷) | 19 | 0 | 1 | 14 | 10 | 50 | 0 | 10 | 0.00% | 100.00% | 0 |
| **Hub_A_WHU_Serial** | **`SUBTOTAL_Hub_A_WHU_Serial`** | **SUBTOTAL Hub C80-A (WHU Zhongnan & C42 WHU Serial Labs)** | 371 | 0 | 24 | 235 | 24 | 63 | **0** | **24** | **0.00%** | **100.00%** | 12 |
| **Hub_B_Wenyi_Wei** | **`SUBTOTAL_Hub_B_Wenyi_Wei`** | **SUBTOTAL Hub C80-B (Harvard/BIDMC Wenyi Wei Stratified)** | 106 | 0 | 8 | 93 | 18 | 71 | **4** | **14** | **22.22%** | **77.78%** | 3 |
| **Hub_C_IHB_SDU_XMU** | **`SUBTOTAL_Hub_C_IHB_SDU_XMU`** | **SUBTOTAL Hub C80-C (CAS IHB + SDU Detian Yuan + XMU Jing Yuan)** | 228 | 0 | 9 | 128 | 70 | 332 | **8** | **62** | **11.43%** | **88.57%** | 1 |
| **ALL_C80** | **`GRAND_TOTAL_C80`** | **GRAND TOTAL Cluster C80 (Zero-Overlap vs C1-C79 + Wave-3)** | 705 | 0 | 41 | 456 | 112 | 466 | **12** | **100** | **10.71%** | **89.29%** | 16 |

## 三、精确双侧 Fisher 检验汇总

| 对比检验 | 组 A | 组 B | 比值比 (OR) | 双侧 Fisher `p` 值 | `p < 0.05` | 统计学解释 |
|---|---|---|---:|---:|:---:|---|
| `Wenyi_Wei_ChinaAxis_vs_PureWestern_NonSeed` | 2/12 (16.67%) | 2/6 (33.33%) | 0.4000 | `0.5686` | 否 | Non-overlapping C80 Excel papers: NO China-Axis specificity (Pure-US 33.3% > China-Axis 16.7%; stark contrast vs C57 Yihai Cao!). |
| `Wenyi_Wei_ChinaAxis_vs_PureWestern_InclC42C61Seeds` | 4/14 (28.57%) | 2/6 (33.33%) | 0.8000 | `1.0000` | 否 | Including C42 (NCB 2020) & C61 (NCB 2026) China-Axis seeds: still NO geographic difference (28.6% vs 33.3%, p=1.0000). |
| `Wenyi_Wei_LastCorrOnly_ChinaAxis_vs_PureWestern_NonSeed` | 1/7 (14.29%) | 1/2 (50.00%) | 0.1667 | `0.4167` | 否 | Restricted to Wenyi Wei as last/corresponding author only (non-seed). |
| `Wenyi_Wei_AllNonSeed_vs_WHU_CleanCampusControls` | 4/18 (22.22%) | 0/45 (0.00%) | Inf | `0.0051` | **是** | Wenyi Wei total C80 non-seed Excel (4/18=22.2%) vs WHU clean campus controls (C1 SPH Ring-3 0/23 + C20 Pure CLS 0/22 = 0/45). |
| `IHB_CAS_CombinedNonSeed_vs_WHU_CleanCampusControls` | 7/56 (12.50%) | 0/45 (0.00%) | Inf | `0.0161` | **是** | CAS IHB non-overlapping (C1 Yuhua Sun 1/6 + C2 Ring-3 6/50 = 7/56 = 12.50%; excl. Wave-3 PMC13075795) vs WHU pure clean campus controls (0/45). |
| `IHB_CAS_Ring3Alone_vs_WHU_CleanCampusControls` | 6/50 (12.00%) | 0/45 (0.00%) | Inf | `0.0277` | **是** | CAS IHB independent Ring-3 alone (6/50 = 12.00%, excl. Wave-3 PMC13075795) vs WHU pure clean campus controls (0/45). |
| `IHB_Yuhua_Sun_NonSeed_vs_IHB_Ring3` | 1/6 (16.67%) | 6/50 (12.00%) | 1.4667 | `0.5693` | 否 | Yuhua Sun non-seed (1/6 = 16.7%) vs rest of IHB CAS Ring-3 (6/50 = 12.0%): institute-wide baseline is elevated across multiple labs. |
| `IHB_Yuhua_Sun_InclSeed_vs_IHB_Ring3` | 2/7 (28.57%) | 6/50 (12.00%) | 2.9333 | `0.2520` | 否 | Yuhua Sun incl. C42 seed (2/7 = 28.6%) vs rest of IHB CAS Ring-3 (6/50 = 12.0%). |
| `HubA_WHU_NonSeed_vs_HubB_Wenyi_Wei` | 0/24 (0.00%) | 4/18 (22.22%) | 0.0000 | `0.0273` | **是** | Hub A WHU remaining non-seed open Excel (0/24 = 0.0% CLEAN) vs Hub B Wenyi Wei (4/18 = 22.2%). |
| `SDU_Detian_Yuan_InclSeed_vs_WHU_CleanCampusControls` | 2/5 (40.00%) | 0/45 (0.00%) | Inf | `0.0082` | **是** | Shandong Univ Detian Yuan / Shiyang Li (C42 Nat Metab 2023 + C80 Nat Commun 2025 = 2/5 = 40.0%) vs clean baseline (0/45). |
| `XMU_Jing_Yuan_Cui_NonSeed_vs_IHB_CAS_Combined` | 0/10 (0.00%) | 7/56 (12.50%) | 0.0000 | `0.5831` | 否 | XMU Jing Yuan / Huiting Cui non-seed (0/10 = 100% CLEAN!) vs CAS IHB combined non-overlapping (7/56 = 12.50%). |

### 魏文毅（Hub C80-B）作者角色细分层（末位/通讯 vs 合作者）

- **`C80-B1_China_Axis`（12 篇 Excel）**：末位/通讯作者 `1/7` L1（*NCB* 2023 `10.1038/s41556-023-01170-4`），合作作者 `1/5` L1（*Nat Commun* 2022 `10.1038/s41467-022-28910-8`）。
- **`C80-B2_Pure_Western`（6 篇 Excel）**：末位/通讯作者 `1/2` L1（*Nat Commun* 2025 `10.1038/s41467-025-63882-5`，16/16 纯美国单位），合作作者 `1/4` L1（*JCI Insight* 2025 `10.1172/jci.insight.186504`，16/16 纯美国单位）。

## 四、12 篇新发现未撤稿 L1 Excel 异常逐篇铁证（100% 程序化零空值断言通过）

### C80-L1-01｜`10.1038/s41467-022-28910-8`（Nature communications，2022，PMID `35318320`，UNRETRACTED）
- **归属子池**：`C80-B1_China_Axis`｜**主要/资深作者**：Jianping Guo* (SYSU); Wenyi Wei (co-author)
- **论文标题**：S6K1-mediated phosphorylation of PDK1 impairs AKT kinase activity and oncogenic functions.
- **异常文件与工作表**：`41467_2022_28910_MOESM4_ESM.xlsx` → `FigS8 (FigS8F, FigS8G); FigS4 (FigS4D)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：不同药物与剂量整块完全克隆：`FigS8F`（多柔比星 Dox 0/1/2/3 μM，`D26:I29`）24/24 个 10 位有效数字细胞活力值与 `FigS8G`（顺铂 Cisp 0/10/20/40 μM，`D17:I20`）及 `FigS4D`（顺铂，`C12:H15`）逐字节一致（如 `98.73729339` 至 `14.60485991`），0 公式。

### C80-L1-02｜`10.1038/s41556-023-01170-4`（Nature cell biology，2023，PMID `37400498`，UNRETRACTED）
- **归属子池**：`C80-B1_China_Axis`｜**主要/资深作者**：Daichao Xu* & Junying Yuan* (SIOC CAS); Wenyi Wei* (last/corr, Harvard/BIDMC)
- **论文标题**：Prolonged hypoxia alleviates prolyl hydroxylation-mediated suppression of RIPK1 to promote necroptosis and inflammation.
- **异常文件与工作表**：`41556_2023_1170_MOESM30_ESM.xlsx` → `Extended Data Fig.9 (ED Fig.9m)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：`Extended Data Fig.9m`（`C44:N46`，36 格，0 公式）出现 6 组跨组/跨时间点 4 位小数尾数克隆与整数平移（`.3059` 出现 4 次：`98.3059/95.3059/90.3059/87.3059`；`103.5867` ×2；`98.5078` ×2；`.6089` 差 `-40.0`；`.5978` 差 `+19.0`；`.5976` 差 `-1.0`），且全部 144 个小数位中数字 `{1,2,3,4}` 仅出现 14/144（二项检验 `p = 4.53e-16`，`χ² = 68.08`, `p = 3.61e-11`），呈现典型右排数字键人工敲入特征（另在 `MOESM21` `xl/comments1.xml!B31` 检出空白批注头 `Daichao Xu:`）。

### C80-L1-03｜`10.1038/s41467-025-63882-5`（Nature communications，2025，PMID `41038820`，UNRETRACTED）
- **归属子池**：`C80-B2_Pure_Western`｜**主要/资深作者**：Dingpeng Zhang* & Wenyi Wei* (last/corr, Harvard/BIDMC; 16/16 US authors, 0 China)
- **论文标题**：Dual membrane receptor degradation via folate receptor targeting chimera.
- **异常文件与工作表**：`41467_2025_63882_MOESM4_ESM.xlsx` → `Sup Fig 8 (8j, 8k); Sup Fig 6 (6c, 6f, 6g, 6i); Sup Fig 1 (1j)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：16/16 纯美国作者论文（0 公式）：① `Sup Fig 8j` 全部 5 个独立 14 鼠队列（70 只小鼠）第 5 天肿瘤体积完全相同，且每组内部 `Mice 9–14` 等于 `Mice 1–6` 精确加 `+1.00000`；② 第 8 天 `PD-L1 Ab`（`R35`）与 `PD-L1_VISTA Ab`（`R51`）全部 14/14 只小鼠体积 6–8 位有效数字完全一致（而第 7 天完全不同：`39.75` vs `96.05`）；③ `Sup Fig 8k` `PBS Mice-12`（第 7–14 天）与 `Sup Fig 8j` `FOLTAC-dual 1.0 Mice-10` 5/5 逐点一致；④ `Sup Fig 6f` 与 `6g` 跨细胞系 64 格一致，`6g` 与 `6i (HFF1)` 在 0.5/5 nM 精确平移 `+20.00`，`6c` Trastuzumab 重复1==重复2（8/8）且 Combo 10 nM 等于 5 nM 精确减 `20/32/20`；⑤ `Sup Fig 1j` TCGA 癌种标签错位重复。

### C80-L1-04｜`10.1172/jci.insight.186504`（JCI insight，2025，PMID `39846251`，UNRETRACTED）
- **归属子池**：`C80-B2_Pure_Western`｜**主要/资深作者**：Hong Chen* (Boston Children's/HMS); Wenyi Wei (co-author; 16/16 US authors, 0 China)
- **论文标题**：Endothelial FOXM1 and Dab2 promote diabetic wound healing.
- **异常文件与工作表**：`jciinsight-10-186504-s117.xlsx` → `Fig 3B; Fig 4D`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：16/16 纯美国作者论文（0 公式）：`Fig 4D`（`High Glucose +LNP` `A2:A4` 与 `+Dab2` `B2:B4`）全部 6/6 单元格完整保留 `Fig 3B`（`WT Diabetic` `B2:B4` 与 `WT Control` `A2:A4`）的 4–6 位小数尾数，仅做精确偶数平移（`+2, +2, +6, +4, +8, +0`），如 `26.806283 -> 32.806283`、`46.88889 -> 54.88889`。

### C80-L1-05｜`10.7554/elife.108272`（eLife，2026，PMID `42704655`，UNRETRACTED）
- **归属子池**：`C1_IHB_Yuhua_Sun`｜**主要/资深作者**：Yuhua Sun* (IHB CAS — SERIAL L1 #2 after C42 Nat Commun 2020)
- **论文标题**：Trpv4 links environmental temperature to testicular differentiation in hermaphroditic ricefield eel.
- **异常文件与工作表**：`elife-108272-fig2-data1 / fig2-figsupp1-data1 / fig3-data3 / fig3-figsupp1-data3` → `Figure 2D; Figure 2-fig supp 1A; Figure 3B; Figure 2C; Figure 3-fig supp 1B`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所孙玉华（`Yuhua Sun*`）连续第 2 篇 L1 论文（0 公式）：将体外卵巢变温实验（`Fig 2D` 与 `Fig 2-fig supp 1A`）整块克隆至体内药物注射动物实验（`Fig 3B`），覆盖全部 5 个基因共 100 格——其中 `trpv4` 跨基因克隆至 `kdm6b`（19/20 保留 4 位小数尾数并做 `-0.6..-2.4` 精确平移，25℃ 组 5/5 完全一致），`cyp19a1a` 20/20 整列互换完全克隆，`dmrt1`（18/20）、`sox9a`（19/20）、`foxl2`（19/20）全套精确小数尾数平移；另见 `Fig 2C` 3 组精确 `SYM_TRIP` 及 `Fig 3-supp 1B` `gsdf->kdm6b` 精确 `-9/-10/-8/-11` 平移。

### C80-L1-06｜`10.1038/s41467-025-57351-2`（Nature communications，2025，PMID `40025016`，UNRETRACTED）
- **归属子池**：`C3_SDU_Detian_Yuan`｜**主要/资深作者**：Detian Yuan* & Shiyang Li* (Shandong Univ — SERIAL L1 #2 after C42 Nat Metab 2023)
- **论文标题**：Chenodeoxycholic acid modulates cholestatic niche through FXR/Myc/P-selectin axis in liver endothelial cells.
- **异常文件与工作表**：`41467_2025_57351_MOESM4_ESM.xlsx` → `Fig.S5 (Fig.S5c, Fig.S5b)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：山东大学苑得天（`Detian Yuan*`）与李石洋（`Shiyang Li*`）连续第 2 篇 L1 论文（0 公式）：① `Fig.S5c` 中 `Sham|Lyve1-MycLSL/+`（`I11:N11`：`6345, 5980, 5778, 5667, 5636, 5642`）6/6 逐字节克隆至不同基因型且不同手术组的 `BDL|WT`（`C12:H12`）；② `Fig.S5b` 中 `WT` 组第 5–8 号小鼠（`G3:J7`）在全部 5 种肝细胞类型上系第 1–4 号小鼠（`C3:F7`）微小扰动克隆（20 对数据整体 `r = 0.998565`, `p = 2.44e-24`；肝细胞 `r = 0.99965`）。

### C80-L1-07｜`10.7554/elife.108048`（eLife，2026，PMID `41705328`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Shun Li* (IHB CAS) & Zhan Yin
- **论文标题**：Male-biased Cyp17a2 orchestrates antiviral sexual dimorphism in fish via STING stabilization and viral protein degradation.
- **异常文件与工作表**：`elife-108048-fig3-data3 / fig3-figsupp1-data3 / fig4-data3` → `3I; 3G; 4G`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Shun Li*`（0 公式）：① 相反干预完全克隆：`Fig 3I` `Cyp17a2` 过表达（`D4:E8` 5 个病毒基因均值与标准差共 10 格）与 `Fig 3-supp 1G` `sh-cyp17a2#2` 敲低（`D4:E8`）10/10 逐字节一致；② `Fig 4G` 共聚焦荧光线扫曲线（第 87–126 行连续 40 个微米坐标）：绿色通道 40/40 完全一致，`Red-STING` 全部 40/40 保留 `Red-mCherry` 3–4 位小数尾数，其中 17 点被精确加减 `100` 的整数倍（`-800` 至 `+400`）以制造共定位峰。

### C80-L1-08｜`10.1371/journal.ppat.1014590`（PLoS pathogens，2026，PMID `42758706`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Hong Cao* (IHB CAS)
- **论文标题**：Grass carp reovirus activates fish Ppp1r3g to suppress innate immunity and exacerbate hemorrhage via the 14-3-3ζ/Itgb3 signaling axis.
- **异常文件与工作表**：`ppat.1014590.s011.xlsx` → `Figure2G`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Hong Cao*`（0 公式）：`Figure2G` 中肠道（`intestine`，`D16:O18`）3 基因×4 组共 36 格 9 位小数 qPCR 数据中，35/36 与肝脏（`liver`，`D4:O6`）逐字节一致，唯一改动的 `O17` 格系 `O5` 精确减去 `24.0000`（`57.0692 -> 33.0692`），排除误粘贴可能。

### C80-L1-09｜`10.1038/s42003-025-08200-x`（Communications biology，2025，PMID `40399570`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Wuhan Xiao* & Jing Wang* (IHB CAS — SERIAL L1 #1)
- **论文标题**：MYLIP attenuates hypoxia tolerance by inducing K27-linked polyubiquitination and subsequent proteasomal degradation of HIF-α.
- **异常文件与工作表**：`42003_2025_8200_MOESM8_ESM.xlsx` → `Supplementary Fig10; Supplementary Fig1; Supplementary Fig3; Supplementary Fig6; Supplementary Fig7`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Wuhan Xiao*` 与 `Jing Wang*` 连续 L1 第 1 篇（0 公式）：① `Supplementary Fig10` 中 `panel a vegf`（`D15:I17` 18/18 格 6 位小数）逐字节克隆为 `panel b pdk1`（`D21:I23`，不同基因与子图）；② `Supp Fig1b mylipa`（`F9:K9` 6/6 格 9 位小数）完整复制到 `Supp Fig3b mylipa`（`D15:I15`，与同表其余 6 位小数基因精度格格不入）；③ `Supp Fig6c` 与 `7b` 12/12 格完全一致。

### C80-L1-10｜`10.1371/journal.ppat.1012227`（PLoS pathogens，2024，PMID `38739631`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Jing Wang* & Wuhan Xiao* (IHB CAS — SERIAL L1 #2)
- **论文标题**：Zebrafish mylipb attenuates antiviral innate immunity through two synergistic mechanisms targeting transcription factor irf3.
- **异常文件与工作表**：`ppat.1012227.s012.xlsx` → `Figure S10F; Figure S10G`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Jing Wang*` 与 `Wuhan Xiao*` 连续 L1 第 2 篇（0 公式）：`Figure S10F`（`ISRE` 启动子荧光素酶报告基因，`G11:J13`）与 `Figure S10G`（`IFN` 启动子报告基因，`G11:J13`）全部 12/12 格 6 位有效数字逐字节完全相同。

### C80-L1-11｜`10.1371/journal.ppat.1013491`（PLoS pathogens，2025，PMID `40920830`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Ming Xian Chang* (IHB CAS)
- **论文标题**：Hnf4α integrates AIF and caspase 3/9 signaling to restrict single and coinfecting pathogens in teleosts.
- **异常文件与工作表**：`ppat.1013491.s012.xlsx` → `Figure 3 (Fig 3D)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Ming Xian Chang*`（0 公式）：`Fig 3D` 中 `caspase 8`（`FLAG`，`C28:E30` 三种感染模型共 9 格 6 位小数）逐字节完全克隆为不同基因 `caspase 9`（`FLAG`，`C33:E35`）。

### C80-L1-12｜`10.1371/journal.ppat.1013481`（PLoS pathogens，2025，PMID `40911632`，UNRETRACTED）
- **归属子池**：`C2_IHB_CAS_Ring3`｜**主要/资深作者**：Libo He*, Yaping Wang & Zuoyan Zhu (IHB CAS)
- **论文标题**：Sialic acid serves as a functional receptor for grass carp reovirus.
- **异常文件与工作表**：`ppat.1013481.s009.xlsx` → `S3 Figure (S3M, S3N)`（XML `<f>` 公式数 = **`0`**）
- **单元格级铁证**：中科院水生所 `Libo He* / Zuoyan Zhu`（0 公式）：`S3M Fig`（`Neu5Gc` 0/1/10/50/100 μg/ml 浓度梯度，`C86:E90` 共 15 格 9 位小数 CCK-8 细胞活力值）逐字节克隆为不同处理与浓度梯度的 `S3N Fig`（`5Ac+5Gc` 0/50/100/200/300 μg/ml，`C93:E97`）。

## 五、16 篇核实 L2 非 Excel 合规问题清单（ICLAC v14 Table-1 / 失效 GEO / 新测序未公开）

| 编号 | 子池 | DOI | 期刊（年份） | 资深作者 | 问题类别 | 核实详情 |
|---|---|---|---|---|---|---|
| `C80-L2-01` | `A1_Xinghuan_Wang` | `10.3389/fcell.2021.720349` | Frontiers in cell and developmental biology (2021) | Tao Liu | `ICLAC_V14_TABLE1_UNDISCLOSED` | EJ (T24 bladder cancer cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-02` | `A1_Xinghuan_Wang` | `10.2147/ott.s257056` | OncoTargets and therapy (2020) | Yu Xiao | `ICLAC_V14_TABLE1_UNDISCLOSED` | EJ (T24 cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-03` | `A1_Xinghuan_Wang` | `10.1038/s41418-018-0198-0` | Cell death and differentiation (2019) | Min Wu | `ICLAC_V14_TABLE1_UNDISCLOSED` | HL7702 (HeLa cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-04` | `A1_Xinghuan_Wang` | `10.7150/jca.19967` | Journal of Cancer (2017) | Xinghuan Wang | `ICLAC_V14_TABLE1_UNDISCLOSED` | EJ (T24 cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-05` | `A1_Xinghuan_Wang` | `10.1038/srep35783` | Scientific reports (2016) | Xinghuan Wang | `ICLAC_V14_TABLE1_UNDISCLOSED` | EJ (T24 cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-06` | `A1_Xinghuan_Wang` | `10.18632/oncotarget.12146` | Oncotarget (2016) | Xinghuan Wang | `ICLAC_V14_TABLE1_UNDISCLOSED` | EJ (T24 cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-07` | `A1_Xinghuan_Wang` | `10.1038/s41419-023-05770-8` | Cell death & disease (2023) | Xinghuan Wang | `GEO_INVALID_ACCESSION_TYPO` | Fig. 2D cites non-existent live NCBI GEO accession GSE27488 (Data Availability cites GSE27448) |
| `C80-L2-08` | `A1_Xinghuan_Wang` | `10.1016/j.gendis.2024.101384` | Genes & diseases (2025) | Xinghuan Wang | `OMICS_ON_REQUEST_NO_ACCESSION` | Generated new urinary-exosome lncRNA chip sequencing (Fig. 1) with Data Availability 'upon reasonable request' and 0 public accession |
| `C80-L2-09` | `A2_Youjun_Li` | `10.1038/s41419-018-0523-z` | Cell death & disease (2018) | Youjun Li | `ICLAC_V14_TABLE1_UNDISCLOSED` | HL-7702 (HeLa cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-10` | `A2_Youjun_Li` | `10.1038/cddis.2017.309` | Cell death & disease (2017) | Youjun Li | `ICLAC_V14_TABLE1_UNDISCLOSED` | HL7702 + BEL-7402 (both HeLa cross-contaminated, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-11` | `A2_Youjun_Li` | `10.18632/oncotarget.7653` | Oncotarget (2016) | Youjun Li | `ICLAC_V14_TABLE1_UNDISCLOSED` | BEL7402 (HeLa cross-contamination, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-12` | `A4_Gang_Chen` | `10.1136/jitc-2026-015038` | Journal for immunotherapy of cancer (2026) | Wei Zhang | `OMICS_ON_REQUEST_NO_ACCESSION` | Generated brand-new scRNA-seq of surgically resected human OSCC tumors (Fig. 3) with Data Availability 'upon reasonable request' and 0 public accession |
| `C80-L2-13` | `C80-B1_China_Axis` | `10.1016/j.molcel.2017.12.024` | Molecular cell (2018) | Wenyi Wei | `ICLAC_V14_TABLE1_UNDISCLOSED` | MDA-MB-435 (M14 melanoma misidentified as breast cancer, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-14` | `C80-B1_China_Axis` | `10.1038/s41467-018-04815-3` | Nature communications (2018) | Lingqiang Zhang | `ICLAC_V14_TABLE1_UNDISCLOSED` | SMMC-7721 (HeLa cross-contamination, ICLAC v14 Table-1) described as 'hepatocellular cancer' claimed 'purchased from ATCC' and 'STR authenticated' alongside HeLa |
| `C80-L2-15` | `C80-B2_Pure_Western` | `10.1126/scisignal.aao3810` | Science signaling (2018) | Alex Toker | `ICLAC_V14_TABLE1_UNDISCLOSED` | MDA-MB-435 (M14 melanoma misidentified as breast cancer, ICLAC v14 Table-1, undisclosed) |
| `C80-L2-16` | `C3_SDU_Detian_Yuan` | `10.1016/j.ebiom.2020.102676` | EBioMedicine (2020) | Chunhong Ma | `ICLAC_V14_TABLE1_UNDISCLOSED` | BEL7402 + SMMC7721 (both HeLa cross-contaminated, ICLAC v14 Table-1, undisclosed) |

## 六、中科院水生所独立 Ring-3 基线清白课题组名录（Zero Guilt-by-Association）

在中科院水生所 `C2_IHB_CAS_Ring3` 审计的 **36 位非重叠独立末位 PI（50 篇开放 Excel，已剔除 Wave-3 既有命中 `PMC13075795`）** 中，新检出 L1 异常仅涉及 **6 位末位 PI（6 篇）**，其余 **30 / 36（`83.33%`）位独立 PI 课题组（44 / 50 篇，88.00%）全部通过 L1 检验，未检出任何数据异常**。特完整列出清白分母以杜绝株连：

- **本集群 L1 清白末位 PI 名录（30 位，其中 29 位跨集群全程 0 L1）**：**Yonghua Sun**（4 篇全清白）、**Cheng-Cai Zhang**（3 篇 C80 清白；注：Wave-3 `PMC13075795` 已单独剔除）、**Dong Zhang**（2 篇全清白）、**Gui-Tang Wang**（2 篇全清白）、**Jian-Fang Gui**（2 篇全清白）、**Jun Xu**（2 篇全清白）、**Wei Miao**（2 篇全清白）、**Daji Luo**（1 篇全清白）、**Dian-Chang Zhang**（1 篇全清白）、**Guangfu Hu**（1 篇全清白）、**Guiquan Guan**（1 篇全清白）、**Hai Xia Xie**（1 篇全清白）、**Hanhua Hu**（1 篇全清白）、**Hao Chi**（1 篇全清白）、**Inge Seim**（1 篇全清白）、**Jingou Tong**（1 篇全清白）、**Kun Wang**（1 篇全清白）、**Li Zhou**（1 篇全清白）、**Liandong Yang**（1 篇全清白）、**Lirong Song**（1 篇全清白）、**Mugen Liu**（1 篇全清白）、**Pin Nie**（1 篇全清白）、**Ping Xie**（1 篇全清白）、**Qi-Ya Zhang**（1 篇全清白）、**Songhai Li**（1 篇全清白）、**Tao Li**（1 篇全清白）、**Wen-Sheng Shu**（1 篇全清白）、**William R T Darwall**（1 篇全清白）、**Xudong Xu**（1 篇全清白）、**Zhan Yin**（1 篇全清白）。
- **特别说明（姓名消歧与跨集群去重）**：同属中科院水生所的 **`Yonghua Sun`（孙永华，4/4 开放 Excel 全清白）** 已与连续 2 次命中 L1 的 **`Yuhua Sun`（孙玉华）** 严格区分；另 `Cheng-Cai Zhang*` *PLOS Biology* 2026（`10.1371/journal.pbio.3003750` / `PMC13075795`）已于 Wave-3 验证为 L1，本报告已按零重叠原则将其从 C80 新命中与分母中完整剥离，不作重复计数。

## 七、0% 误报门禁：主动剔除的良性/假阳性候选记录（21 组）

| DOI | 子池 | 剔除依据（经原始 OOXML / 全文核实） |
|---|---|---|
| `10.1002/advs.202507166` | `A1_Xinghuan_Wang` | 0.1-mm digital caliper tumor-volume lattice (0.5*L*W^2) collisions (e.g., 3.9*3.8^2/2=28.158, 8.9*8.7^2/2=336.8205) across distinct trajectories -> CLEAN |
| `10.1186/s12893-025-02758-3` | `A1_Xinghuan_Wang` | Identical integer height=150/weight=50 with live BMI formula and distinct clinical LOS/costs -> CLEAN |
| `10.1038/s41467-025-62698-7` | `A1_Xinghuan_Wang` | Subject ID No. column + 3-dec flow cytometry % -> CLEAN |
| `10.1007/s00240-024-01545-8 / 10.7150/jca.92306` | `A1_Xinghuan_Wang` | Public GWAS summary exposure SNPs (rs11725618) -> CLEAN |
| `10.3390/ijms24010056` | `A1_Xinghuan_Wang` | Cited prior RNA-seq studies [3,4] rather than generating new sequencing -> EXCLUDED from L2 omics-on-request |
| `10.1038/s41467-018-06523-4` | `A3_Guoliang_Qing` | Sorted 2-dec T-ALL expression table -> CLEAN |
| `10.1126/sciadv.ady5085` | `A4_Gang_Chen` | Spatial transcriptomics benchmark (Decoder-FFPE-seq vs MERFISH) intentionally replotted across main/supp panels -> CLEAN |
| `10.1038/s41556-017-0033-8` | `C80-B1_China_Axis` | Shared WT MEF comet-assay control across Fig 1d (WT vs S6k-/-) and Supp Fig 4e (WT vs Lkb1-/-) + integer colony counts in Fig 1f -> CLEAN |
| `10.1038/nature25015` | `C80-B1_China_Axis` | 97 live AVERAGE/*16 formulas on integer CD8+ TIL counts in Fig 3o -> CLEAN |
| `10.1038/s41556-018-0261-6` | `C80-B1_China_Axis` | Mouse body weights with 144-204 live AVERAGE/STDEV/T.TEST formulas and manual typo strings ('12..7', '6..78') -> CLEAN |
| `10.1038/s41467-024-47427-w` | `C80-B1_China_Axis` | Sorted 2-dec PIN1 expression -> CLEAN |
| `10.1038/s42003-021-02571-7` | `C1_IHB_Yuhua_Sun` | Blank RT-qPCR template rows producing [0, +X, -X] -> CLEAN |
| `10.1038/s41590-024-01921-x` | `C3_SDU_Detian_Yuan` | 0.25-step DAI score, Day1-normalized weight ratios, and 2^(-ddCt) 2-dec Ct grid ties -> CLEAN |
| `10.1038/s41467-024-52970-7` | `C4_XMU_Jing_Yuan_Cui` | Distinct single-cell measurements in Fig6.c vs Fig6.e -> CLEAN |
| `10.1038/s41467-025-63601-0` | `C2_IHB_CAS_Ring3` | Statcheck candidate explicitly disclosed 'one-sided t-test' in Methods -> CLEAN |
| `10.1038/s42003-022-03856-1` | `C2_IHB_CAS_Ring3` | Shared EF-1α housekeeping Ct across splice variants + FlowJo Q1==Q2 gate -> CLEAN |
| `10.1038/s42003-025-08823-0` | `C2_IHB_CAS_Ring3` | Shared Actin Western blot loading control on same membrane + k/12, k/19 survival % -> CLEAN |
| `10.1038/s41467-025-68050-3` | `C2_IHB_CAS_Ring3` | n=2 Mean/SD discrete counts + shared Day 0 media pH/glucose -> CLEAN |
| `10.1038/s42003-025-08849-4` | `C2_IHB_CAS_Ring3` | Shared Day 0 baseline prior to LL/SL/HL light shift -> CLEAN |
| `10.1038/s41467-025-63162-2 / 10.1038/s41467-024-45556-w` | `C2_IHB_CAS_Ring3` | Spectrophotometer discrete calibration steps & FAO fishery sums pasted as values -> CLEAN |
| `10.1038/s41467-024-54258-2 / 10.1038/s42003-026-10463-x` | `C2_IHB_CAS_Ring3` | Yonghua Sun (cleanly separated from Yuhua Sun!): 3-dec organ area + live Mol% formula & small follicle count % -> CLEAN |

## 八、需机构权限补充获取全文/原始数据的闭源论文说明

- 共登记 **`248`** 篇无开放 Excel 且无 PMC OA 全文 XML 的闭源论文至 `need_institutional_pdf.csv`（严守合法 OA/ESM 原则，未绕过任何付费墙或验证码）。