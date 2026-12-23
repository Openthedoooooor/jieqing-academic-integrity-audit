**简体中文 | [English](../INDEPENDENT_VERIFICATION_FINAL_REPORT_EN.md)**

# 独立外部红队 40 路全栈对抗复核终局裁决报告
**Independent External Red Team Audit — Final Master Verdict (`RT-01` through `RT-40`)**

- **复核日期**：2026-12-21
- **作战规模**：**40 路独立红队子 Agent**（全部运行于 `Gemini Helium (Medium)`，主协调器 `Gemini Neon (High)`），重计算全部部署于 **R1**（48 核）与 **R2**（104 核）远程服务器；总计独立复核/重扫 **>100,000 个缓存与实时 OA 工作簿、PMC JATS XML、全分辨率证据图板、RefSeq/gDNA BLAST 与 1,539 篇全量 OpenAlex/Crossref/PubMed 实时 API**。
- **单篇复核覆盖率**：主总账 **`1,539 / 1,539`** 篇 100% 经过实时 API/元数据与来源追溯审计，其中 **`1,533 / 1,539 (99.61%)`** 由 `RT-01..RT-40` 完成逐篇独立复核（含原 AI 完全未红队的全部 `714` 篇 `API_LOCKED_UNFLAGGED` Excel + `3` 篇漏审图像 + 全部 `254` 闭合公式 + `202` BLAST + `42` 图像 + `27` *Nature* 主刊 + `162` 旗舰子刊 + `31` 简称 `Nat*` 子刊 + `14` Statcheck + `2` PDF 矢量 + `60` 公告全文 + `208` 组学）。
- **核心机读产物**：
  - 全量 1,539 篇红队最终裁决明细：[master_redteam_reconciled_1539.csv](file:///d:/coding/论文审查/reports/independent_redteam_audit/master_redteam_reconciled_1539.csv)
  - 全量统计汇总 JSON：[master_redteam_summary.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/master_redteam_summary.json)
  - 可执行清洗/剥离/降级补丁清单：[redteam_actionable_patch_manifest.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/redteam_actionable_patch_manifest.json)
  - 汇总编译脚本：[compile_40agent_master_redteam.py](file:///d:/coding/论文审查/reports/independent_redteam_audit/compile_40agent_master_redteam.py)

---

## 一、总评：硬核取证底盘扎实，但宏观招牌、归因卫生与源码工程存在多处严重失实

> [!IMPORTANT]
> **红队总裁决：`CONDITIONAL PASS ON CORE FORENSICS / FAIL ON v3 HEADLINE CLAIMS & PIPELINE HYGIENE`**
>
> 1. **底盘真实性经受住最严苛考验**：在 1,539 篇主总账中，**纯数据取证假阳性（`RETRACT_CLAIM_FP`）仅 `11` 篇（`0.71%`）**，**已撤稿残留 `0` 篇（`0.00%`）**，**直接确证优先调查 L1 高达 `1,228` 篇（叠加 API 校验继承共 `1,234` 篇 = `80.18%`）**。更关键的是，全项目最具科学冲击力的**“全球机制分水岭”（纯欧美 *Nature* `0/240` 合成型 vs 3.33% `1.0×` 复制；新加坡 NUS/A*STAR `2/20` 合成型；10 年临床回归 XML `p=0.00385`；17 年 BLAST 零改善 vs ICLAC 暴跌 5 倍）**经红队补齐 `.xls` / Rule #7 重扫 1,228 个工作簿后**全部稳健存活**。
> 2. **但 v3 报告多项招牌结论被红队直接证伪或击穿**：
>    - **“Top-10 综合旗舰医院 `0/300 (0.00%)`”为重大失实（证伪）**：实际样本仅 `240` 篇（去重 `239` 篇）、真实 L1 为 **`4/240 (1.67%)`**，系把“去重后新发现 `novel_l1 = 0`”偷换成了患病率。
>    - **“精英生科 `0/153`”与“中科院 16 所 `4/290` 零预扣净分母”均失实**：相关队列预先排除了 **4.3 万至 14.3 万个既往 DOI**（Pre-Subtraction Bias），属于残差率而非无偏患病率。
>    - **三项显著性热点检验全部反转失守（NS）**：哈医大药学 `27.3% vs 0% (p=0.0367*)` 因混入 2 篇发现种子剔除后跌为 **`1/7 vs 0/20 (p=0.259, NS)`**；*Nature Chemistry* `4/40 (p=0.0195*)` 剔除香港大学漏网论文后跌为 **`3/39 (p=0.0665, NS)`**；`C7` 胡新央组剔除中间非通讯作者后跌为 **`2/13 vs 2/60 (p=0.143, NS)`**；`M16+M21` 三时代趋势剔除 2 篇非内地/双通讯论文后跌为 **`p=0.0669 (NS)`**。
>    - **“Top-100 真异常精度 99.0% (98/99)”严重粉饰**：第 31–100 名未处置内地优先调查仅 **`42/70 (60.0%)`**，且抓出 **5 篇非内地漏网**、**3 篇已勘误/EOC** 与 **2 篇纯假阳性**（含全新发现的 **FP-13 离散计数/视野面积量化中点幻觉** `#87` *Nature Metabolism* 2025）。
>    - **主总账须强制剥离 `100` 篇（`6.50%`）并单列 `195` 篇（`12.67%`）`QUALIFIED`**；另暴露 **18 组中文重名错并**、**1 例假造 DOI 顶替英国 *Immunity* 论文**、**38 条错配 PMCID**、**31 篇漏标实时勘误**、**464 篇空 `evidence_brief`** 与 **10 处核心源码 Bug**。

---

## 二、主总账 1,539 篇红队全量校准矩阵（零漂移机算）

| 红队最终裁决类别 | 论文数 | 占比 | 治理动作 |
|---|---:|---:|---|
| **`CONFIRMED_PRIORITY_L1`（红队直接原件确证）** | **1,228** | 79.79% | **保留**：硬核未处置中国内地优先调查 L1 |
| **`INHERITED_ADV_PRIORITY_API_VERIFIED`（API/元数据全检继承）** | **6** | 0.39% | **保留**：合计硬核优先 L1 = **`1,234` 篇（`80.18%`）** |
| **`QUALIFIED_L1_ALT_POSSIBLE`（存在合理良性/替代解释）** | **195** | 12.67% | **必须分栏单列**：不得混入“铁证造假”主计数 |
| **`DEMOTE_TO_L2`（实为 L2 或自标 L2 误升泄漏）** | **34** | 2.21% | **移出 L1 → L2** |
| **`NON_MAINLAND_LEAK`（FP-10 非中国内地通讯主导）** | **28** | 1.82% | **移出内地主账 → 国际/港澳台隔离区** |
| **`ALREADY_CORRECTED_OR_EOC`（FP-9 已有针对性勘误或 EOC）** | **27** | 1.75% | **移出“未处置 L1” → 已处置/EOC 专区** |
| **`RETRACT_CLAIM_FP`（纯假阳性误报）** | **11** | 0.71% | **永久清除** |
| **`ALREADY_RETRACTED`（已撤稿残留）** | **0** | 0.00% | **零残留通过** |
| **`UNVERIFIABLE_NO_RAW_ARTIFACT`（无公开/缓存原件）** | **10** | 0.65% | **暂挂待查**（跨服抢救已从 65 降至 10，降幅 84.6%） |
| **合计（`live_unique_l1_papers_master.csv`）** | **1,539** | **100.00%** | **强制移出 `100` 篇（`6.50%`），活跃内地 L1 = `1,234` 优先 + `195` 限定** |

### 按模态精准拆解（`RT-01`–`RT-40` 交叉仲裁后）

| 原始模态标签 | 总数 | 确证优先 | API继承 | 限定保留 | 降级 L2 | 非内地漏网 | 已勘误/EOC | 纯假阳性 | 不可核验 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Source Data Excel | 1,016 | 836 | 6 | 116 | 10 | **22** | 17 | 4 | 5 |
| Closed-Form Clinical / ML | 254 | 183 | 0 | 37 | **19** | 1 | 2 | **7** | 5 |
| Primer/shRNA BLAST (R1) | 190 | 150 | 0 | 29 | 3 | 2 | 6 | **0** | 0 |
| Image Forensics (CV / GPU) | 42 | 31 | 0 | 7 | 0 | 2 | 2 | **0** | 0 |
| Biomedical Statcheck *(12/14 实为 M8)* | 13 | 9 | 0 | 3 | 1 | 0 | 0 | **0** | 0 |
| BLAST + Excel 双杀 | 11 | 10 | 0 | 1 | 0 | 0 | 0 | **0** | 0 |
| Omics + Excel *(Omics 标签全为 FP-12)* | 9 | 7 | 0 | 1 | 0 | 1 | 0 | **0** | 0 |
| PDF-Vector *(1/2 实为 Excel)* | 2 | 2 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Statcheck + Excel | 1 | 0 | 0 | 0 | 1 | 0 | 0 | **0** | 0 |
| Omics + BLAST *(Omics 为 FP-12)* | 1 | 0 | 0 | 1 | 0 | 0 | 0 | **0** | 0 |

---

## 三、全案 11 篇新抓纯假阳性（`RETRACT_CLAIM_FP`）与 28 篇非内地漏网（`NON_MAINLAND_LEAK`）

### 3.1 必须永久清除的 11 篇纯假阳性（原 `ADV-1..18` 全部漏放！）
1. **`10.1038/s42255-025-01379-7`**（*Nat Metab* 2025，Top-100 第 87 名，`RT-27/34`）：**全新 FP-13 离散计数/显微视野面积整格量化中点幻觉**——`MOESM9::Fig. 3g` 全部 `35/35` 三联体均为整数细胞数除以视野面积 `0.0774349 mm²`（`Δ = 12.91407249`），并非 16 位 IEEE-754 合成中点。
2. **`10.1038/s41467-024-45101-9`**（*Nat Commun* 2024，Top-100 第 54 名，`RT-27`）：**FP-2 共享基线**——`SFig 5b` 明确标注 `'0 min'` 共同零点基线。
3. **`10.1371/journal.ppat.1013481`**（*PLOS Pathog* 2025，`RT-26`）：**FP-4 舍入/等差网格**——所谓 143 处重复实为 `[5e-6, 5e-6, 6e-6]` 舍入与 `+0.06` 步长网格 `[0.06, 0.12, 0.18]`。
4. **`10.1038/s41419-023-05814-z`**（*Cell Death Dis* 2023，`RT-01/24`）：**FP-12 纯组学假冒 Excel**——无任何 Excel 异常，实为私有 GEO `GSE154395`（且原表已标 `L2-Omics Excluded from Excel L1 Rate`）。
5–11. **7 篇闭合公式漏网 FP-6（`RT-13`）**：`10.1186/s12877-026-07277-1`（Z 误标 β，6/6 行 `B²=Wald`）、`10.21037/tp-2026-0587`（5 折 CV 均值）、`10.3389/fmed.2025.1603472`（5 折 CV 均值）、`10.3389/fonc.2025.1485393`（5 折 CV + 3 分类）、`10.1186/s12885-024-11995-3`（阈值高度重合）、`10.1007/s12672-023-00837-6`（小样本单假阳天花板重合）、`10.21037/jgo-23-587`（像素级分割定义）。

### 3.2 必须移出中国内地主总账的 28 篇非内地漏网（FP-10）
- **4 篇零中国作者纯海外论文（`RT-10/12/15/25/26`）**：
  - `10.1016/j.immuni.2019.09.006`（**假造 DOI 顶替英国 KCL/伯明翰论文 `PMID 31628053`**！真实黄波 Paper 17 为 `10.1016/j.immuni.2019.06.014` 且已有 2025 勘误 `10.1016/j.immuni.2025.06.015`）
  - `10.1038/s41590-020-0730-5`（丹麦奥胡斯大学，0 中国作者）
  - `10.1038/s42255-020-00289-0`（美国 NINDS/NIH，0 中国作者）
  - `10.1172/jci.insight.186504`（美国波士顿儿童医院/哈佛 BWH，0 中国作者）
- **3 篇 *Nature* 主刊仅海外通讯作者（`RT-29/32` 官网直验）**：`10.1038/s41586-023-06519-1`（美国威尔康奈尔）、`10.1038/s41586-022-04888-7`（英国伦敦 ICR，`ADV-4` 错标）、`10.1038/s41586-022-05030-3`（瑞典卡罗林斯卡）。
- **其余 21 篇无内地通讯作者漏网**：含哈佛/DFCI/BWH（`s41556-020-0562-4` Top-100 #9、`s41467-023-38443-3`、`s41467-020-18379-8`）、UC Berkeley（`s41556-020-0485-0` Top-100 #34）、耶鲁/西北/罗格斯/NIH/宾州州立/UIUC/Tufts/芝加哥大学、荷兰阿姆斯特丹/乌得勒支、法国艾克斯-马赛、以及港澳高校（HKU `s41467-021-23659-y` & `s41557-026-02233-3`、CUHK `s41467-021-27683-w`、HK PolyU `s41467-024-53006-w`、HKUST/Mayo `s41590-023-01640-9`、澳门大学 `thno.122009`）。*(完整 28 篇清单见 [redteam_actionable_patch_manifest.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/redteam_actionable_patch_manifest.json))*

---

## 四、v3 总报告核心科学结论“存活 vs 证伪”终审裁决表

| v3 总报告招牌主张 | 红队裁决 | 独立重算与原件实证 | 责任红队 |
|---|---|---|---|
| **全球机制分水岭**：纯欧美 *Nature* `0/240` 合成型 vs `8/240 (3.33%)` `1.0×` 复制；新加坡 `2/20` 合成型 | **✅ 核心存活** *(修正 3 处瑕疵)* | R1 补齐 `.xls`/中点/`Rule #7` 重扫全部 `1,228` 工作簿，欧美/日/韩均 `0` 新增合成假阴性，360 篇零泄漏；但欧美工作簿数为 **`1,035`**（非 >1,060），夏威夷 *Sci Adv* 实跨 7,882 行且漏报第 5 列 | `RT-16` |
| **`M34` 10 年临床回归 XML (`2.14% vs 0.00%, p=0.00385**`) & `M22/M23/M24`** | **✅ 核心存活** *(修正滞后与暴露不对称)* | `M34` 回归 `15/700 vs 0/350` 确证（Med-AI 须删 1 篇旧 FP 改 `3/300`）；`M22/M24` 虽有 SPSS 暴露不对称，剥离 `C1/C2` 及 FP-6 后 `OR=4.34–8.36, p<1e-6` 仍稳健；385 篇零泄漏 | `RT-18`, `RT-31` |
| **17 年杰青 BLAST (`9.18%, p=0.79`) & ICLAC 暴跌 5 倍 (`8.14%→1.62%, p=1.42e-6`)** | **✅ 算术存活** *(早期样本稀疏须分时代)* | `1,184` 篇/`512` 含序列零跨波重复、零非内地漏网；ICLAC L2 抽检 `53/54 (98.1%)` 确属正文实测使用（仅 1 例引言 FP）；仅实时 MD 仍残留旧版 v1 数字 | `RT-18`, `RT-22`, `RT-39` |
| **视觉图像 (42 篇)、BLAST (202 篇)、*Nature* 主刊 (27 篇) 纯取证精度** | **✅ 纯取证零 FP / ⚠️ 须清非内地与勘误** | 视觉 `0/42` 视觉 FP、BLAST `0/202` 错靶 FP、*Nature* 主刊 `0/27` 数学 FP；但三者分别含 `2`/`1`/`3` 篇非内地漏网及多篇已勘误（`Nature` 严格内地通讯为 **24 篇**） | `RT-09`, `RT-11`, `RT-12`, `RT-32` |
| **黄波 21 篇证据包（11 🔴 / 1 🔵 / 9 🟠）** | **✅ 11/11 科学存活 / ❌“已闭环”FAIL** | 11 篇优先全部复现（0 FP）；但主总账仍把 4 篇已降级 `🟠` 标为 `PRIORITY`、漏掉 Paper 17（假 DOI 顶替且有 2025 勘误）、NCBI 脚本 429 报错 5/14、汇总表残留已撤回旧措辞 | `RT-12`, `RT-21`, `RT-25` |
| **Pure Omics 198 篇剥离 (`MTBLS 401` 排队非造假)** | **✅ 100% 普查确认** | R1 升级为全量普查：`220/220` MTBLS 均 `HTTP 401`，0 漏网 iProX 镜像 FP；但主总账仍留 10 个跨模态 `MTBLS 401` 标签、`live_interim_synthesis_report.md` 仍印 `Omics L1=208` | `RT-19`, `RT-20` |
| **Top-10 综合旗舰医院 `0/300 (0.00%)`** | **❌ 彻底证伪（重大失实）** | `C216+C218+C246` 实际仅 **`240` 篇（239 唯一）**且含 **`4/240 (1.67%)` L1**，系把 `novel_l1 = 0` 错当患病率，另漏算 `C208 (1/80)` | `RT-17`, `RT-37` |
| **精英生科 `0/153` & 中科院 16 所 `4/290`“零预扣净分母”** | **❌ 证伪（预先剔除偏差）** | `C193/C194` 预排 **50,110 DOI**，`C181/C200/C201/C190/C183` 预排 **4.3–14.3 万 DOI**，中科院 16 所 `37.2%` 非零预扣；`PKU/THU 0/40` 与 `NWPU/BIT 0/30` 隐去同群阳性臂 | `RT-17`, `RT-37` |
| **哈医大药学 `27.3% vs 0% (p=0.0367*)`** | **❌ 证伪（种子纳入偏差）** | `3/11` 混入 2 篇发现种子；剔除后跌为 **`1/7 vs 0/20 (p=0.259, NS)`**，且 `7/9` Crossref 超时静默记为 `false` | `RT-18`, `RT-24`, `RT-28` |
| ***Nature Chemistry* `4/40 (10.0%, p=0.0195*)`** | **❌ 显著性失守（NS）** | 剔除香港大学漏网 `s41557-026-02233-3` 后为 **`3/39 (7.69%)`**，对生医基线 **`p=0.0665 (NS)`**（对欧美 *Nature* `p=0.0753`） | `RT-03`, `RT-24`, `RT-28` |
| **郑大化材 `4/39 (10.26%)` & `C9 vs 211` & `ZZU1H 15.6%`** | **⚠️ 双重污染 / 缩水** | 郑大化材重算 9 篇洁净 + 混入郑州轻工业大学（校准 `3/29 = 10.34%`）；`PMC12749790` 同时计入 C9 和 211（去重仍 `p=1.00`）；`ZZU1H` 含 2 篇非本院通讯（校准 `3/30 = 10.0%`）；校本部 vs 附属医院缩至 `7/96 (p=0.0454)` 且属事后池化 | `RT-18`, `RT-28`, `RT-35` |
| **`C7` 胡新央 `3/14 vs 2/60 (p=0.0439*)` & `M16+M21` 时序** | **❌ 显著性失守（NS）** | `C7` 剔除中间非通讯作者后跌为 **`p=0.143 (NS)`**；`M16+M21` 剔除 2 篇非内地/双通讯后跌为 **`p=0.0669 (NS)`** | `RT-32`, `RT-36` |
| **Top-100 真异常精度 `99.0% (98/99)`** | **❌ 严重粉饰** | 第 31–100 名未处置内地优先调查仅 **`42/70 (60.0%)`**（含 `QUALIFIED` `84.3%`），含 5 非内地、3 已勘误/EOC、2 纯 FP（`#54`, `#87`） | `RT-09`, `RT-27` |
| ***Nature* 旗舰子刊 `163 篇 (0% FP)`** | **❌ 统计漏算且 ADV-17 橡皮图章** | 漏算 31 篇简称 `Nat ...`（真实 194 篇）、混入 `Nature protocols`；`ADV-17` 对 `21/24` 篇自动复现为 0 的论文直接盖章 `PRIORITY`；含 8 篇非内地漏网 | `RT-10`, `RT-26` |

---

## 五、系统性源码缺陷、归因伦理风险与数据卫生债（必须先修再发版）

1. **10 项核心工程 Bug（`RT-19`, `RT-23`, `RT-24`）**：
   - **`BUG-08`（共享公式空文本缺陷）**：`quick_ooxml_triage.py` 与 41 个 R2 聚类目录共 70 个脚本用 `f_el.text` 替代 `f_el is not None`，把 Excel 拖拽共享公式子单元格 `<f t="shared" si="..."/>` 误计为“0 公式”。导致全库 245 篇宣称 `<f>=0` 的论文中 **`88` 篇（`35.9%`）实际含 `<f>` 标签**（虽在 30 篇精准工作表验证中 `0/30` 致纯 FP-1，但属严重 Rule #2 违规）。
   - **`norm_tier()` 与 `max()` 管道提升 Bug**：正则先查 `\bL1\b` 后查 `\bL2\b`，把字面写着 `'L2 ... Excluded from L1 Rate'` 的论文错升为 L1；单调 `max()` 覆盖了后续聚类明确降级 L2 的裁决（共致 **8 篇高置信 L2 泄漏**）。
   - **报告硬编码与断链**：`build_grand_trends_report_v3.py` 全部 3 张 SVG 图表与关键数字均为硬编码；`build_live_meta_analysis.py` 未从 `pm_pairs` 清除 198 篇纯组学导致 `Omics=208` 残留、且 151/179 个聚类分母断裂为 `X/0 (0.0%)`；未读取 `summary_zh_or_en`/`summary_en`/`evidence_zh` 导致 **464 篇 `evidence_brief` 为空**（已确认 0 孤儿）。
   - **基准校验集样本内过拟合（`RT-39`）**：所有“0% FPR / 100% recall”均系 `N=1–3` 洁净对照样本内硬调参，实战原始检出器 FP 率高达 `94%–99.4%`。
2. **作者公平归因与重名伦理风险（`RT-29`）**：
   - 主总账抓出 **18 组确证中文重名错并**（如 `Lei Zhang` 4 篇实为 4 位完全不同学者，把中国林科院树木遗传学家错并进医学/骨科；`Li Zhang` 混入美国 NIH 学者）。
   - **中间作者连坐**：华东师大 `Dali Li` `3/3 (100%)`、协和 `Tao Cheng` `2/3 (67%)` 均非通讯作者却被挂在 PI 栏。
   - **`build_p0_campus_shortlist.py` 短串灾难**：匹配 `"lin"/"jiang"/"hong"` 乱给无关学者加 `+50` 连犯分，甚至把 *ACS Nano* 肿瘤论文错归给水稻院士 `Jiayang Li / Hong Yu`。
3. **元数据卫生与滞后（`RT-14`, `RT-15`, `RT-25`, `RT-30`, `RT-38`）**：
   - **38 条错配 `pmcid`**（如乔杰论文配了“威德尔海豹基因组”）与 **10 条 LLM 漂移标题**——`RT-38` 已 100% 证实**全部为单纯元数据污染（`0/48` 张冠李戴误审）**并输出 36 条真实 PMCID 回填表。
   - **31 篇漏标实时勘误**（全库共 88 篇公告，仅 57 篇同步）、**72/80 缺失 PMID 已实时补齐**、**42 本期刊名拼写碎片化**、`audit_statistics_master.csv` 停留在 12/16 严重滞后、`institution_tier_comparison.csv` 存在 `+44.1%`（顶刊 `+70.5%`）多标签全计数虚增。
   - **反向边界核查（`RT-22`）**：73 条永久剔除中 `71/73 (97.3%)` 合理，但 *Nature* 2025 `10.1038/s41586-025-08656-1` 仅因 Excel 降级 L2 被连带抹除了其独立的 BLAST L1 实锤；同时 L2 抽检发现 `4/25` Excel L2（如 *Nat Chem Biol* 2026 `s41589-026-02195-0` 9/9 精确中点）与 `3/12` 图像 L2 实为漏网 L1 候选。

---

## 六、发版前强制整改路线图（v4 发布准入门槛）

1. **P0（账本与补丁落地）**：应用 [redteam_actionable_patch_manifest.json](file:///d:/coding/论文审查/reports/independent_redteam_audit/redteam_actionable_patch_manifest.json)——永久删除 **11 篇 `RETRACT_CLAIM_FP`**、隔离 **28 篇 `NON_MAINLAND_LEAK`**、降级 **34 篇 `DEMOTE_TO_L2`**、移出 **27 篇 `ALREADY_CORRECTED_OR_EOC`**、将 **195 篇 `QUALIFIED`** 与 **`1,234` 篇 `PRIORITY`** 严格分栏报告；用 `RT-15/38` 输出回填 **72 个 PMID**、修复 **38 个错配 PMCID**、同步 **31 篇实时勘误**，并将假造英国 *Immunity* DOI 替换为真实 `10.1016/j.immuni.2019.06.014`（标注 2025 勘误待查）。
2. **P0（撤回/改写失实宏观结论）**：立即撤回“Top-10 综合医院 `0/300 (0.00%)`”、“精英生科 `0/153` 无偏零检出”、“中科院 16 所零预扣净分母”、“哈医大药学 `p=0.0367*`”、“*Nature Chemistry* `p=0.0195*`”、“`C7` `p=0.0439*`”及“Top-100 99.0%”不实口径，改用红队校准后精确数值与无偏分母。
3. **P1（核心源码与消歧重构）**：修复 `build_live_meta_analysis.py`（`norm_tier` 正则顺序、保留后置降级、从 `pm_pairs` 清除纯组学、补全 `evidence_brief` 与 151 个聚类分母、规范化 42 本期刊名、补全国家黑名单）、在全线扫描器落地 **`f_el is not None` 共享公式修复 + FP-13 整格量化过滤器**、将 `build_grand_trends_report_v3.py` 全部图表改为动态生成，并引入 **ORCID / OpenAlex ID 强制 PI 消歧**以彻底根除 18 组重名错并与中间作者连坐。

---

## 七、40 路独立红队分项报告索引

全部 40 路原始机读裁决（`verdicts.json` / `summary.json` / `redteam_report.md`）均完整归档于 `d:\coding\论文审查\reports\independent_redteam_audit\`：
- **未红队 714 篇 Excel 全量 8 分片**：`RT01`–`RT08`（[RT01](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT01_excel_shard1/redteam_report.md) ~ [RT08](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT08_excel_shard8/redteam_report.md)）
- **自评模态交叉盘问**：[RT09 Nature-27/Top-30](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT09_nature27_top30/redteam_report.md) · [RT10 Nature 旗舰 162](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT10_nature_flagships/redteam_report.md) · [RT11 视觉 42](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT11_visual_images42/redteam_report.md) · [RT12 BLAST 202](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT12_blast202/redteam_report.md) · [RT13 闭合公式 254](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT13_closedform254/redteam_report.md) · [RT14 Statcheck/矢量/60公告](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT14_statvec_notices60/redteam_report.md) · [RT15 全 1,539 API 卫生](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT15_full1539_hygiene_qualified/redteam_report.md)
- **宏观对照、洁净灯塔、源码与专项深挖**：[RT16 国际对照](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT16_intl_controls_bifurcation/redteam_report.md) · [RT17 洁净灯塔证伪](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT17_clean_lighthouses_fn/redteam_report.md) · [RT18 统计一致性](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT18_stats_consistency/redteam_report.md) · [RT19 源码捉虫](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT19_codebase_bughunt/redteam_report.md) · [RT20 组学 208](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT20_omics208_census/redteam_report.md) · [RT21 黄波 21 篇](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT21_bohuang21_stresstest/redteam_report.md) · [RT22 反向边界/L2](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT22_boundary_exclusions_l2/redteam_report.md)
- **第二波武器化猎手与红队自查仲裁**：[RT23 BUG-08 共享公式](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT23_shared_formula_fp_hunt/redteam_report.md) · [RT24 L2 泄漏/种子偏差](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT24_l2leaks_seedbias/redteam_report.md) · [RT25 假 DOI 普查](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT25_hallucinated_doi_census/redteam_report.md) · [RT26 简称 Nat31/ADV10-16](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT26_nat_abbrev_and_adv10_16/redteam_report.md) · [RT27 Top-100 #31-100](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT27_top100_rank31_100/redteam_report.md) · [RT28 五大热点原件](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT28_structural_hotspots_audit/redteam_report.md) · [RT29 PI 重名与公平归因](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT29_pi_attribution_fairness/redteam_report.md) · [RT30 Pillar 2 宏观撤稿](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT30_pillar2_macro_rw_audit/redteam_report.md) · [RT31 国际波次 M15-M32](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT31_intl_waves_m15_m32/redteam_report.md) · [RT32 Nature-27/C1-11 通讯仲裁](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT32_authorship_arbitration/redteam_report.md) · [RT33 跨服抢救](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT33_unverifiable_recovery/redteam_report.md) · [RT34 FP-13 中点整格猎手](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT34_midpoint_fp13_hunt/redteam_report.md) · [RT35 Ring-3 医院原件](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT35_ring3_hospitals_raw/redteam_report.md) · [RT36 M16-M35 时序专项](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT36_temporal_m16_m35/redteam_report.md) · [RT37 预剔除偏差/假阴性终审](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT37_presubtraction_audit/redteam_report.md) · [RT38 38 条错配 PMCID](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT38_corrupted_pmcid38_audit/redteam_report.md) · [RT39 校验集/GPU/17年曲线](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT39_benchmarks_gpu_17yr/redteam_report.md) · [RT40 RT-33 逐格仲裁](file:///d:/coding/论文审查/reports/independent_redteam_audit/RT40_rt33_cell_arbitration/redteam_report.md)
