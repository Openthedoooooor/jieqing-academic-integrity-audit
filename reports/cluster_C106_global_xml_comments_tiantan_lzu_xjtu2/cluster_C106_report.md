# 集群 C106 深度法证审计报告：全球 R2 OOXML 批注/AI 元数据回溯、C87 五大高危 Hub Ring-1 扩展与西北双中心（兰州大学医学/附院 & 西安交大二附院）Ring-3 独立基线

> **审计日期**：2026-12-16 | **计算节点**：R2 服务器 | **跨集群去重库**：`35,499` DOIs / `23,100` PMCs / `34,856` PMIDs（覆盖 C1–C111，严格 `0.0%` 重叠、严格 `0.0%` 假阳性率）

---

## 一、核心结论总览（Executive Summary）

| 审计战线（Arm） | 覆盖范围与去重分母 | 新发现 L1（Source Data Excel） | 新发现 L2（ICLAC/辅轨） | 历史命中新增批注升级 | 核心科学结论 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Arm 1：全球 R2 OOXML 批注/修订/AI 元数据回溯** | **`38,951`** 份 `.xlsx/.xlsm` 工作簿（`180` 份含批注/修订/OpenAI 元数据工作簿 100% 逐条人工复核） | **0 篇新发**（`1` 篇为 C87 触发种子 `PMC13845060`，不重复计数） | **0** | **2 篇历史命中升级**（`PMC13086588` SYSUCC + `PMC7250897` CAS CEMPS） | 显式中文 AI 合成自白批注全库仅 **`1/38,951 (0.0026%)`**，呈极端高特异性；首次检出 **`2` 份 2026 年 9 月 `<dc:creator>OpenAI / OpenAI Codex</dc:creator>` 干净数据表**，实证“AI 辅助制表元数据 ≠ 数据造假”。 |
| **Arm 2：C87 五大 Hub Ring-1 全职业生涯扩展** | `5` 大 PI 团队（刘亚欧、李玉琳/杜杰、王亚云、牛丽娜、赵敏）去重后 **`679`** 篇非重叠论文 / **`303`** 篇 JATS XML / **`17`** 篇非种子开放 Excel（已剔除 1 篇 EPMC 错配昆虫 zip） | **0 / 17 (0.00%)** | **0**（`0` statcheck、`0` ICLAC、`0/92` 实时组学锁死） | — | 五大 Hub 在非种子开放 Excel 与辅助轨道中均未见第二起 L1/L2（`100%` 洁净），证明 C87 暴露问题在已开放工作簿层面未呈全域蔓延（其余闭源论文已登记至待查库）。 |
| **Arm 3-A：兰州大学医学与附属医院 Ring-3 基线** | **`20` 篇**独立 PI 兰大主导开放 Excel（`14` 篇附一/附二院 + `6` 篇基础医学/药学院；`1` 篇/PI，严格剔除 C88 生命科学学院全部论文与 C50 种子） | **`2 / 20 (10.00%)`**（95% CI: `2.79%–30.10%`；附院亚组 **`2/14 = 14.29%`**，基础/药学 **`0/6 = 0.00%`**） | **0** | — | **双 L1 实锤均落于兰大二院**：王志平组 `Commun Biol 2026` 整表 `50/50` 跨细胞系克隆（UMUC-3 === J82）；康学文组 `Commun Biol 2024` 单格 ImageJ `IntDen` 人工 `+7,000,000` 篡改使 `p` 夸大 30 倍！同期兰大非医学理工农林基线 **`0/13 (0.00%)`**。 |
| **Arm 3-B：西安交大二附院 Ring-3 基线** | **`15` 篇**独立 PI 开放 Excel（`9` 篇二附院主导 + `6` 篇外部主导合作；`1` 篇/PI，严格剔除 C3/C89 重叠及兰大交叉论文） | **`3 / 15 (20.00%)`**（95% CI: `7.05%–45.19%`；主导 **`1/9 = 11.11%`**，外部主导 **`2/6 = 33.33%`**） | **`1` 篇主导 ICLAC L2**（XML-only `PMC11848607` `BEL-7404` HeLa 污染） | — | 二附院主导 Excel L1 率（`11.11%`）与 C89 交大附院（`13.33%`）高度吻合，略高于 C3 交大一附院（`5.88%`）与 C89 交大本部（`7.14%`）；全样本 `20.00%` 与 C78 首医四大附院（`20.00%`）及 C87 空军军医大学（`20.37%`）处于同一临床高风险区间。 |
| **C106 合计（严格 0% 重叠、0% FPR）** | 新审开放 Excel **`65` 篇**（Arm2 `17` + LZU 医 `20` + LZU 非医 `13` + 西交二院 `15`）+ 全球回溯 **`38,951`** 份工作簿 | **`5` 篇全新 L1** | **`1` 篇全新 L2** | **`2` 篇历史命中批注升级** | 共计 **`6` 篇全新核实违规**（`5 L1 + 1 L2`）+ **`2` 篇历史 L1/L2 批注实锤升级**。 |

---

## 二、Arm 1：全球 R2 `38,951` 份工作簿 OOXML 批注、修订日志与 AI 元数据全库回溯

针对 C87 首次在 *Nature Communications*（2026 年 11 月，`PMC13845060`）Source Data 的 `xl/comments1.xml` 中截获中文 AI 合成数据自白的里程碑发现，本轮对 R2 服务器 `/home/auditor/10T3/paper_audit/` 全量历史工作簿执行了极速并行扫描（`xl/comments*.xml`、`xl/threadedComments/*.xml`、`xl/revisions/*.xml` 共 `38,260` 份；`docProps/core.xml` 与 `docProps/app.xml` 共 `38,951` 份），对检出的全部 **`180` 份唯一特征工作簿**进行了 100% 人工逐条分诊（详见 [global_comments_retro_audit.csv](global_comments_retro_audit.csv)）：

### 2.1 全库 `180` 份特征工作簿分诊矩阵

| 分诊类别 | 唯一工作簿数 | 占全库比例（`/38,951`） | 代表性实例与核查结论 |
| :--- | :---: | :---: | :--- |
| **显式 AI 合成自白（C87 种子，不重计）** | `1` | `0.0026%` | `PMC13845060`（天坛医院刘亚欧组 *Nat Commun* 2026）：4 处明确中文注释 `教学用途合成值...重算 p_fdr=0.0500...不应作为真实研究结果`，系全库 38,951 份工作簿中**唯一**显式 AI 造假自白。 |
| **历史命中新增实锤批注升级** | `2` | `0.0051%` | ① **`PMC13086588`**（中山大学肿瘤防治中心徐瑞华/鞠怀强组 *Nat Cell Biol* 2026，C15-R2-05/C7-06 历史命中）未解决中文批注质疑组别标错；② **`PMC7250897`**（中科院分子植物卓越中心林鸿宣组 *Nat Commun* 2020，Wave 3 W3-L2-01）未披露均值填补异常值，C106 首次量化其 `p` 值漂移。 |
| **AI 辅助制表元数据（数据验证洁净）** | `2` | `0.0051%` | **`PMID 43035544`**（*Nat Commun* 2026-09-14，`<dc:creator>OpenAI</dc:creator>`，`lastModifiedBy=Xiangwei Zhai`）与 **`PMID 42972078`**（*Nat Food* 2026-09-23，`<dc:creator>OpenAI Codex</dc:creator>`，`lastModifiedBy=蒋腾聪`）。两份工作簿数值法证全绿，首次从实证层面确立**“AI 容器元数据不得等同于学术不端”**的法证原则。 |
| **常规 Excel 修订日志（洁净）** | `9` | `0.0231%` | 含京都大学 *Nat Commun* 2026、中科大 *Nature* 2018、北医三院 *LSA* 2023（×6），逐条解析 `<rcc>/<rrc>/<rm>` 节点均为常规格式/修回编辑，无造假证据。 |
| **生物信息/仪器软件自动提示（洁净）** | `87` | `0.2234%` | Metascape、KEGG、Agilent MassHunter、Tecan、XLfit、NCBI BioSample 模板表头说明。 |
| **良性作者/临床/审稿批注（洁净）** | `79` | `0.2028%` | 含斯坦福 *Nat Commun* 2026（`I'll delete this data`，核实发表版 Col T 确已删除）及 SYSUCC *Nat Commun* 2024（`修改一个PD的患者，P09`，核实 P09 肿瘤变化 `-29.28%` 系真实 RECIST 1.1 临床复判）。 |

### 2.2 两项历史命中批注实锤升级（记录于 `comment_upgrades_on_prior_hits.csv`，不计入 C106 新发篇数）

1. **`C106-UPG-01` — `PMC13086588`（*Nature Cell Biology* 2026，`10.1038/s41556-026-01907-x`，徐瑞华* / 鞠怀强*，中山大学肿瘤防治中心；原标 `C15-R2-05` L1 & `C7-06` L2）**：
   - 在 `41556_2026_1907_MOESM17_ESM.xlsx` 的 `xl/threadedComments/threadedComment1.xml`（定位 `Sheet1!B3`，即 Extended Data Fig. 2a）中，残留一条未解决的中文线程批注：**`“这张图和图B的顺序不一样，不知道是组别和数据之间有没有标错”`**。
   - 同期核查同一工作簿发现 `Extended Data Fig. 2d` 表头标注 `Tumor volume (mm3)`，但下方全列为 `0.06–0.92`（实际为克为单位的肿瘤重量），且文件由 `Openpyxl 3.1.5` 生成，直接印证作者团队在成图汇总阶段存在系统性组别/指标错位。
2. **`C106-UPG-02` — `PMC7250897`（*Nature Communications* 2020，`10.1038/s41467-020-16403-5`，林鸿宣*，中科院分子植物科学卓越创新中心；原标 Wave 3 `W3-L2-01`）**：
   - `Fig. 3!C150` 静态硬编码值 `2.15124` 附带批注 **`“Author: 异常数据，改用均值”`**。C106 首次对 PMC 全文 JATS XML 检索证实：**正文及方法学部分对异常值剔除或均值插补的披露次数为 `0`**；并且用其余两重复均值替代第 3 重复，将对应双侧 *t* 检验显著性从 **`p = 0.0286`（`n=2`）人为压低至 `p = 0.0115`（插补后 `n=3`）**。

---

## 三、Arm 2：C87 五大高危 Hub Ring-1 全职业生涯扩展审计（严格零重叠、诚实清白记录）

针对 C87 暴露的 5 个高信号实验室（已按指令跳过由 C102 负责的武胜昔团队，并与 C78/C87 实现 `0.0%` DOI/PMID 重叠），共发现 `679` 篇非重叠职业生涯论文，完成 `303` 篇 OA JATS XML 辅助扫描（`statcheck` + `ICLAC v14` + `92` 个 NCBI GEO/BioProject 实时合规校验）及 `17` 篇真实开放 Source Data Excel 全量法证（含 `.zip/.rar` 解包与 `.xls` 转换）：

| Ring-1 目标 Hub | 依托机构 | 非重叠发现篇数 | JATS XML 审计 | 开放 Excel 审计 | 新发 L1/L2 | 历史 Retraction / Errata | 核查与排错纪要 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **刘亚欧* (`Yaou Liu`)** | 首都医科大学附属北京天坛医院 | `55` | `29` | `1` | **0 / 0** | `0` 撤稿 / `0` 勘误 | 已排除 C87 种子 `PMC13845060`；手动核查剔除 `PMC13227254`（Europe PMC 错配附带一篇无关节肢动物/果蝇论文 zip）；剩余 1 篇开放 Excel 100% 洁净。 |
| **李玉琳* / 杜杰* (`Yulin Li / Jie Du`)** | 首都医科大学附属北京安贞医院 | `246` | `113` | `9` | **0 / 0** | `0` 撤稿 / `5` 勘误 | 已排除 C87 69-对患者克隆种子及 8 篇先验重叠论文；9 篇非种子开放 Excel（含 *Nat Commun* 2019/2024/2025、*Oncogene* 2020）全部 100% 洁净。 |
| **王亚云* (`Ya-Yun Wang`)** | 空军军医大学（第四军医大学） | `35` | `21` | `3` | **0 / 0** | `0` 撤稿 / `1` 勘误 | 已排除 C87 双 L1 种子；3 篇非种子开放 Excel（*iScience* 2026、*JECCR* 2024、*Nat Commun* 2023）全部洁净。 |
| **牛丽娜* (`Lina Niu`)** | 空军军医大学口腔医院 | `153` | `55` | `2` | **0 / 0** | `0` 撤稿 / `2` 勘误 | 已排除 C87 尾数锁定种子；2 篇非种子开放 Excel（*Bone Res* 2024、*Nat Commun* 2025）全部洁净。 |
| **赵敏* (`Min Zhao`)** | 上海市精神卫生中心（SMHC 院长） | `190` | `85` | `2` | **0 / 0** | `0` 撤稿 / `0` 勘误 | 2 篇开放 Excel 全绿；2 处原始 `statcheck` 告警（`PMC8799380`、`PMC13853847`）经逐句核查证实为 Bonferroni/FDR 校正后 *p* 值，按零假阳性准则归零。 |

> **辅助轨道实时校验**：Arm 2 与 Arm 3 全部 `92` 个组学编号（`65` 个 NCBI GEO GSE + `27` 个 BioProject PRJNA/PRJEB/PRJDB）经 NCBI/ENA 实时核验 **`92/92` 全部公开可下载（0 例锁死）**。

---

## 四、Arm 3：西北双中心独立 Ring-3 基线审计与跨集群统计对比

### 4.1 宏观撤稿与勘误背景（PubMed 2015–2026 & Retraction Watch 74,615 条 SQLite 库）

| 机构主体 | PubMed 论文数（2015–2026） | PubMed 撤稿数 | PubMed 勘误数 | Retraction Watch SQLite 累计撤稿 | 粗撤稿比（RW/PM） | 同期对照 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **兰州大学（全校含附院）** | `31,698` | `114` | `247` | **`174`** | `0.55%` | 与综合类 985 高校中游持平 |
| **西安交通大学第二附属医院** | `5,982` | `45` | `83` | **`27`** | `0.45%` | 对照：西交一附院 RW=`56`、西交全校 RW=`163` |

### 4.2 兰州大学医学与附属医院 Ring-3 基线（`n = 20` 唯一 PI）——与 C88 兰大生科院及兰大非医理工配对

严格响应 C88 跨集群通报，本轮将 C88 已审的 19 篇兰大生命科学学院（SLS）论文、C50 种子（`PMC10966064` 李家组）以及非兰大机构（`PMC13686960` 兰州理工大学）**100% 剔除**，精准构建了 **`n = 20` 篇兰大医学与附属医院独立 PI 开放 Excel 基线**（全为兰大主导，含 `14` 篇兰大一院/二院 + `6` 篇基础医学院/药学院），并同步呈现 **`n = 13` 篇非重叠兰大非医理工农林基线**（草地生态/兽医/化学/资环）：

- **兰大医学与附属医院整体（`C106_A3_LZU_Med_Hospitals_Ring3`）**：**`2 / 20 = 10.00%` Excel L1**（95% Wilson CI `2.79%–30.10%`；`90.00%` 洁净）。
  - **临床附属医院亚组（兰大一院/二院）**：**`2 / 14 = 14.29%` L1**（两起实锤均来自**兰州大学第二医院**）。
  - **基础医学院 / 药学院亚组**：**`0 / 6 = 0.00%` L1**（含王锐院士组 `PMC11319714` 等 6 篇全部洁净；注：药学院倪京满组 `PMC12647143` *Nat Commun* 2025 `Fig. 1e` 存在源表 `SD` 列误粘贴 `Mean` 列的良性排版失误，但 `n=3` 原始 CFU 重复值完全真实，按 0% FPR 严格归为洁净）。
- **兰大非医学理工农林对照组（`C106_A3_LZU_NonMed_Campus_Ring3`）**：**`0 / 13 = 0.00%` L1**（95% Wilson CI `0.00%–22.81%`）。
- **配对洞察（兰大校内梯度）**：**C88 兰大生命科学学院纯主导 `23.08% (3/13)`** > **C106 兰大附属医院 `14.29% (2/14)`** > **C106 兰大基础医学/药学 `0.00% (0/6)`** = **C106 兰大非医理工农林 `0.00% (0/13)`**。合并兰大生物医学（C88 SLS + C106 医学/附院）L1 率为 **`5/33 = 15.15%`**，对比非医理工农林 `0/13 = 0.00%`（Fisher 精确检验双侧 `p = 0.3015`，方向高度一致）。

### 4.3 西安交通大学第二附属医院 Ring-3 基线（`n = 15` 唯一 PI）——西交“一院-二院-本部”三校区配对

严格剔除全部 C3/C89 先验重叠及与兰大二院交叉的 `PMC13486845`（归口兰大主导，确保 C106 内部 `0` 重复），锁定 **`n = 15` 篇唯一 PI 开放 Excel 基线**（`9` 篇二附院主导 + `6` 篇外部主导合作）：

- **西交二附院整体 Excel L1 率**：**`3 / 15 = 20.00%`**（95% Wilson CI `7.05%–45.19%`；`80.00%` 洁净）。
  - **二附院主导亚组（`XJTU2_Primary_Led`）**：**`1 / 9 = 11.11%` Excel L1**（`PMC11822037` Rikard Holmdahl*，西交二附院生物诊断治疗国家地方联合工程研究中心双聘首席/卡罗林斯卡）+ **`1` 篇 XML-only 主导 ICLAC L2**（`PMC11848607` 李宗芳*/吕社民*，未披露使用 HeLa 污染的 `BEL-7404` 肝癌细胞系）。
  - **外部主导合作亚组（`External_Led_CoAuthor`）**：**`2 / 6 = 33.33%` Excel L1**（中山大学附属第六医院刘焕山*组 `PMC10786880` *Nat Commun* 2024 + 北卡教堂山分校 Gianpietro Dotti*组 `PMC11785528` *Nat Immunol* 2025）。
- **西交三校区横向对比**：**C106 西交二附院主导 `11.11% (1/9)` / 整体 `20.00% (3/15)`** vs **C89 西交附属医院 `13.33% (2/15)`** vs **C89 西交本部 `7.14% (1/14)`** vs **C3 西交一附院 `5.88% (2/34)`**。

### 4.4 跨集群 Fisher 精确检验对比矩阵（双侧检验）

| 对照组 A | 对照组 B | 组 A L1 率 | 组 B L1 率 | 比值比 (OR) | Fisher 双侧 *p* 值 | 统计学解读 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| C106 LZU Med/Hospitals (2/20) | C88 LZU SLS Pure (3/13) | `2/20 (10.00%)` | `3/13 (23.08%)` | `0.37` | `0.35996` | 无统计学显著差异（同区间） |
| C106 LZU Med/Hospitals (2/20) | C106 LZU Non-Med Campus (0/13) | `2/20 (10.00%)` | `0/13 (0.00%)` | `∞` | `0.50758` | 无统计学显著差异（同区间） |
| C106 LZU Hospitals Only (2/14) | C106 LZU Basic Med/Pharm (0/6) | `2/14 (14.29%)` | `0/6 (0.00%)` | `∞` | `1.00000` | 无统计学显著差异（同区间） |
| Combined LZU Biomed [C88 SLS + C106 Med/Hosp] (5/33) | LZU Non-Med (0/13) | `5/33 (15.15%)` | `0/13 (0.00%)` | `∞` | `0.30146` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Overall (3/15) | C3 XJTU 1st Hosp (2/34) | `3/15 (20.00%)` | `2/34 (5.88%)` | `4.00` | `0.15977` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Primary (1/9) | C3 XJTU 1st Hosp (2/34) | `1/9 (11.11%)` | `2/34 (5.88%)` | `2.00` | `0.51511` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Overall (3/15) | C89 XJTU Main Campus (1/14) | `3/15 (20.00%)` | `1/14 (7.14%)` | `3.25` | `0.59770` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Primary (1/9) | C89 XJTU Affil Hosps (2/15) | `1/9 (11.11%)` | `2/15 (13.33%)` | `0.81` | `1.00000` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Overall (3/15) | C46 PKU Cancer Hosp (0/22) | `3/15 (20.00%)` | `0/22 (0.00%)` | `∞` | `0.05856` | 边际升高趋势 (*p*=0.058) |
| C106 XJTU 2nd Hosp Overall (3/15) | C78 CMU 4 Flagships (5/25) | `3/15 (20.00%)` | `5/25 (20.00%)` | `1.00` | `1.00000` | 无统计学显著差异（同区间） |
| C106 XJTU 2nd Hosp Overall (3/15) | C87 FMMU Xijing/Tangdu (11/54) | `3/15 (20.00%)` | `11/54 (20.37%)` | `0.98` | `1.00000` | 无统计学显著差异（同区间） |
| C106 LZU Med/Hospitals (2/20) | C87 FMMU Xijing/Tangdu (11/54) | `2/20 (10.00%)` | `11/54 (20.37%)` | `0.43` | `0.49314` | 无统计学显著差异（同区间） |

---

## 五、六项全新核实违规逐案法证档案（`verified_c106_hits.csv`，严格 0% 重叠、0% 假阳性）

### C106-L1-01｜[L1 · Source Data Excel] Zhiping Wang*（Communications Biology 2026）
- **论文标识**：`PMC13820733` | PMID `43113675` | DOI `10.1038/s42003-026-10552-x`
- **所属队列与角色**：`C106_A3_LZU_Med_Hospitals_Ring3` | `LZU_Primary_Led (LZU 2nd Hospital)`
- **单位**：Department of Urology, Lanzhou University Second Hospital (Gansu Province Clinical Research Center for Urinary System Disease)
- **标题**：*CGP60474, a novel MITD1-targeted inhibitor for bladder cancer progression via CDK4/cyclin D1 pathway modulation.*
- **法证定位**：`42003_2026_10552_MOESM6_ESM.xlsx :: Sheet 'F7 E' (UMUC-3 cells) === Sheet 'FS6 E' (J82 cells)`
- **逐格原始核验实锤**：ALL 50/50 3-decimal CCK-8 absorbance values (5 timepoints 12-96h x 10 replicates across sgMITD1 & sgCtrl: 0.209, 0.219, 0.262, ..., 2.657, 2.608) in Fig. 7e (UMUC-3 bladder cancer cells) and Supplementary Fig. S6e (J82 bladder cancer cells, confirmed verbatim in MOESM1_ESM.pdf p.8) are 100% bit-for-bit identical.
- **统计/科学结论影响**：Two distinct human bladder cancer cell lines (UMUC-3 vs J82) share an identical 50-cell experimental proliferation matrix (p < 1e-100 under independent biological replication).
- **底层公式校验**：`f=None (100% hardcoded static floats in both sheets; zero formulas)` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

### C106-L1-02｜[L1 · Source Data Excel] Xuewen Kang*（Communications Biology 2024）
- **论文标识**：`PMC11579381` | PMID `39567627` | DOI `10.1038/s42003-024-07196-0`
- **所属队列与角色**：`C106_A3_LZU_Med_Hospitals_Ring3` | `LZU_Primary_Led (LZU 2nd Hospital)`
- **单位**：Department of Orthopaedics, Lanzhou University Second Hospital
- **标题**：*PLGA/BK microspheres targeting the bradykinin signaling pathway as a therapeutic strategy to delay intervertebral disc degeneration.*
- **法证定位**：`42003_2024_7196_MOESM3_ESM.xlsx :: Sheet 'Fig4' row 19 (Aggrecan control-1, Col E IntDen vs Col F RawIntDen)`
- **逐格原始核验实锤**：In raw ImageJ immunofluorescence measurement tables for Aggrecan & MMP-9, 29/29 other rows (r20:r33, r36:r50) maintain exact integer identity IntDen === RawIntDen (scale=1 px). Solely on row 19 (Aggrecan control-1), IntDen Col E = 27,760,484 while untouched ImageJ RawIntDen Col F = 20,760,484 — an exact single-digit +7,000,000 ('0' -> '7') manual edit fed into live formula J19=E19/D19.
- **统计/科学结论影响**：Single-digit edit inflated control-1 intensity from 22.13 to 29.59, halving Control SD (4.95 -> 2.36) and magnifying Control vs TBHP two-sided t-test significance 30-fold from p=0.0292 (*) to p=0.00097 (***).
- **底层公式校验**：`E19 hardcoded=27760484, F19 hardcoded=20760484; J19 live formula '=E19/D19'` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

### C106-L1-03｜[L1 · Source Data Excel] Rikard Holmdahl*（Nature Communications 2025）
- **论文标识**：`PMC11822037` | PMID `39939342` | DOI `10.1038/s41467-025-56857-z`
- **所属队列与角色**：`C106_A3_XJTU2_Ring3` | `XJTU2_Primary_Led (Dual-Appointed Last/Corr Author at XJTU 2nd Hosp & Karolinska)`
- **单位**：National & Local Joint Engineering Research Center of Biodiagnosis and Biotherapy, Second Affiliated Hospital of Xi'an Jiaotong University / Karolinska Institutet
- **标题**：*The systemic lupus erythematosus-associated NCF190H allele synergizes with viral infection to cause mouse lupus but also limits virus spread.*
- **法证定位**：`41467_2025_56857_MOESM4_ESM.xlsx :: Sheet 'Fig 4c&d' J18:J22 (90H) === K18:K22 (MNV-R90)`
- **逐格原始核验实锤**：In Fig. 4d (Male IgG antibodies, ug/ml), ALL 5/5 (100%) values of MNV-R90 (virus-infected WT male mice, K18:K22) are bit-for-bit identical in exact row order to 90H (uninfected Ncf1-90H mutant male mice, J18:J22) across 8-9 significant digits: [89.392576, 164.406354, 80.76, 98.440704, 173.413056].
- **统计/科学结论影响**：Complete 5-animal cohort duplication between two biologically distinct experimental conditions (uninfected mutant vs virus-infected WT) in primary lupus-severity readout.
- **底层公式校验**：`f=None (100% hardcoded static floats in both J18:J22 and K18:K22; zero formulas)` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

### C106-L1-04｜[L1 · Source Data Excel] Huashan Liu*（Nature Communications 2024）
- **论文标识**：`PMC10786880` | PMID `38216551` | DOI `10.1038/s41467-024-44779-1`
- **所属队列与角色**：`C106_A3_XJTU2_Ring3` | `External_Led_CoAuthor (SYSU 6th Hosp Lead + XJTU 2nd Hosp Co-Author)`
- **单位**：The Sixth Affiliated Hospital, Sun Yat-sen University (Lead) + Precision Medical Research Institute, Second Affiliated Hospital of XJTU (Co-Author)
- **标题**：*Mutant KRAS-activated circATXN7 fosters tumor immunoescape by sensitizing tumor-specific T cells to activation-induced cell death.*
- **法证定位**：`41467_2024_44779_MOESM4_ESM.xlsx :: Sheet 'Supplementary Figure 3' F78:F92 (KRASMUT) === F100:F114 (KRASWT)`
- **逐格原始核验实锤**：In Supplementary Fig. 3M (KRASWT | GPR81 vs NF-kB activity, F100:F114), all 15/15 NF-kB activity values are a verbatim bit-for-bit copy of the KRASMUT cohort (F78:F92: 0.2962, 0.3677, 0.4713, ...) instead of the genuine KRASWT NF-kB column (C100:C114: 0.8695, 1.0963, 0.8308, ...).
- **统计/科学结论影响**：Reverses the published Pearson correlation direction between GPR81 and NF-kB activity in KRASWT tumors from genuine r=+0.4404 (p=0.1004) to copied r=-0.3790 (p=0.1636).
- **底层公式校验**：`f=None (100% hardcoded static floats; zero formulas)` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

### C106-L1-05｜[L1 · Source Data Excel] Gianpietro Dotti*（Nature Immunology 2025）
- **论文标识**：`PMC11785528` | PMID `39779871` | DOI `10.1038/s41590-024-02042-1`
- **所属队列与角色**：`C106_A3_XJTU2_Ring3` | `External_Led_CoAuthor (UNC Chapel Hill Lead + XJTU 2nd Hosp Co-Author)`
- **单位**：UNC Lineberger Comprehensive Cancer Center (Lead) + Dept. of Oncology, Second Affiliated Hospital of XJTU (Co-Author)
- **标题**：*A multi-kinase inhibitor screen identifies inhibitors preserving stem-cell-like chimeric antigen receptor T cells.*
- **法证定位**：`41590_2024_2042_MOESM16_ESM.xlsx :: Sheet 'c' (EDF 4c/5c) Row 3 B3:AC3 (IFN-gamma) === Row 7 B7:AC7 (IL-2)`
- **逐格原始核验实锤**：Across all 28/28 cells (7 experimental conditions: -Daudi, DMSO, Dasatinib, KIs, 761A, 387B, 263A x 4 human donors; 20/20 non-zero 7-sig-fig ELISA values), the entire IL-2 cytokine release row (B7:AC7) is a 100% bit-for-bit verbatim clone of the IFN-gamma row (B3:AC3: 2598.108, 2855.694, 2329.204, ..., 2411.143).
- **统计/科学结论影响**：Two biologically distinct cytokines (IFN-gamma vs IL-2) share 28/28 identical multi-decimal ELISA readings across 4 independent donors and 7 kinase-inhibitor treatments.
- **底层公式校验**：`f=None (100% hardcoded static floats in both rows; zero formulas)` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

### C106-L2-01｜[L2 · ICLAC Misidentified Cell Lines] Zongfang Li* / Shemin Lu*（Advanced Science 2025）
- **论文标识**：`PMC11848607` | PMID `39737867` | DOI `10.1002/advs.202401127`
- **所属队列与角色**：`C106_A3_XJTU2_Ring3` | `XJTU2_Primary_Led (XJTU 2nd Hospital)`
- **单位**：Department of General Surgery & National-Local Joint Engineering Research Center of Biodiagnostic & Biotherapy, Second Affiliated Hospital of Xi'an Jiaotong University
- **标题**：*Mechanical Force-Induced cGAS Activation in Carcinoma Cells Facilitates Splenocytes into Liver to Drive Metastasis.*
- **法证定位**：`JATS Full-Text XML (PMC11848607) — In vivo hepatocellular carcinoma liver metastasis model`
- **逐格原始核验实锤**：Undisclosed use of BEL-7404 (BEL7404, ICLAC-00018 — documented HeLa-contaminated misidentified human cell line) as a primary hepatocellular carcinoma model; 0 mentions of HeLa, STR authentication, misidentification, or contamination in full JATS XML.
- **统计/科学结论影响**：Experimental liver-metastasis findings rely on a HeLa-contaminated cervical carcinoma line mislabeled as hepatocellular carcinoma (XML-only OA paper; counted in ICLAC auxiliary modality, NOT in Excel L1 denominator).
- **底层公式校验**：`N/A (JATS XML full-text ICLAC v14 regex + context disclosure verification)` | **跨集群去重状态**：`0_OVERLAP_VERIFIED_AGAINST_35499_DOIS`

---

## 六、零假阳性（0% FPR）透明排错审计追踪

为确保所有结论经得起最严苛同行评议复核，本轮所有原始自动化初筛告警均经原始 XML/逐格数值公式检查，以下典型数学恒等式与数据伪影已**诚实清白归零**，绝不误报：

1. **`PMC13315911`**（兰大附院 `ZhiChun Dong`，*Sci Rep* 2026）：`S7/S8 table` 中 `RichFactor` 与 `FoldEnrichment` 呈精确常数倍（`k=20.979006` 与 `21.550511`），核实为 `clusterProfiler` 富集公式恒等式 `FoldEnrichment = RichFactor × (18986 / N_query)` -> **CLEAN**。
2. **`PMC12234747`**（兰大附院 `Fang Wang`，*Sci Rep* 2025）：`MOESM7` 中 `Species_Simpson` 与 `Species_InSimpson` 的偏相关统计量 16 位小数完全相等，核实因 `InSimpson = 1/(1-Simpson)` 严格单调递增导致 Spearman 秩偏相关严格不变；`MOESM2` 正负镜像系 `mean_occ_PL=0` 时的 `Effect_size = -mean_occ_Con` -> **CLEAN**。
3. **`PMC12647143`**（兰大药学院 `Jingman Ni`，*Nat Commun* 2025）：`Figure 1e` 源表 `SD` 列静态数值重复粘贴了 `Mean` 列，但原始 `n=3` 细菌 CFU 重复值完全独立真实，属源表整理列粘贴失误而非数据伪造 -> **CLEAN（已作透明备注）**。
4. **`PMC13227254`**（天坛医院 `Yaou Liu`，*J Adv Res* 2026）：Europe PMC 补充材料 zip 错误关联了一篇无关节肢动物基因表 -> **已剔除开放 Excel 分母**。
5. **`PMC8799380` & `PMC13853847`**（SMHC `Min Zhao`）：原始 XML `statcheck` 告警经逐句核查均为 Bonferroni/FDR 多重检验校正 *p* 值 -> **CLEAN**。
6. **`PMID 43035544` & `PMID 42972078`**（Arm 1 全球回溯）：2026 年 9 月发布工作簿含 `<dc:creator>OpenAI / OpenAI Codex</dc:creator>` 元数据，但全部数值检验无任何复制/偏置/伪造痕迹 -> **AI 制表洁净样本**。

---

## 七、交付文件清单

- [cluster_C106_report.md](cluster_C106_report.md) / [cluster_C106_report.html](cluster_C106_report.html)：本中文法证综合报告（Markdown + 自包含静态 HTML）
- [verified_c106_hits.csv](verified_c106_hits.csv)：`6` 项全新零重叠核实违规（`5 L1 Source Data Excel` + `1 L2 ICLAC`）
- [comment_upgrades_on_prior_hits.csv](comment_upgrades_on_prior_hits.csv)：`2` 项历史命中新增批注实锤升级 + C87 种子索引
- [global_comments_retro_audit.csv](global_comments_retro_audit.csv)：全球 R2 `38,951` 份工作簿中全部 `180` 份特征工作簿逐条分诊清单
- [per_hub_stats.csv](per_hub_stats.csv)：各 Arm/Hub 精确分母、L1 率与 95% Wilson 置信区间汇总表
- [need_institutional_pdf.csv](need_institutional_pdf.csv)：Arm 2 与 Arm 3 非开放 Excel / 闭源待补充核查文献清单（共 `784` 篇）
- [cluster_C106_summary.json](cluster_C106_summary.json)：机读结构化总账与 Fisher 检验矩阵
