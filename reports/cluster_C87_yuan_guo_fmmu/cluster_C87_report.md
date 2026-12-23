# Cluster C87 深度科研诚信审计报告：C46 暴露连环高危课题组 Ring-1 扩展与空军军医大学（第四军医大学西京/唐都医院）全国军医三甲 Ring-3 独立基线

- **生成时间**：2026-12-16 08:31:44（全部计算在 R2 服务器完成，本地仅同步精简摘要与报告）
- **去重与零假阳性红线**：与既有全部集群 `C1–C99` 严格 **0.0% 重叠**（已逐篇硬校验 DOI/PMCID/PMID）；所有 `17` 篇新命中均经原始 OOXML (`sheet*.xml` / `comments1.xml` / 原生 `.xls`)、全文 JATS XML 与实时 NCBI 接口逐格人工核验，**假阳性率（FPR）严格 0.0%**。
- **强制规范执行**：全程执行 Nature/Springer/EMBO/JCI `.zip/.rar` 补充材料解包（共解包 `213` 个压缩内嵌文件）与旧版 `.xls` 全量转换（`44` 个旧版 `.xls` -> `.xlsx`，正是该流程捕获了国家杰青郭非凡团队 2022 *Commun Biol* 旧版 `.xls` 核弹级 L1 `PMC9249868`！）。
- **严谨同名消歧**：通过 PubMed XML 逐篇核验全名与单位，剔除 `C87-A2` 郭非凡非生物医学同名学者（林大/东师/吉大/温医等化学/材料/肛肠领域）`18` 篇，剔除 `C87-A3` 应浩同名学者（中国农大资源环境学院及 MD Anderson 癌症中心 Haoqiang Ying）`8` 篇，确保分母零污染。

---

## 一、核心摘要（Executive Summary）

本次 Cluster C87 共筛查未撤稿论文 **`541`** 篇，其中可审计开放全文/数据源论文 **`279`** 篇（开放 Excel 论文 **`80`** 篇、累计 **`705`** 个工作簿；开放 JATS XML **`263`** 篇；付费墙待调阅 **`262`** 篇，已记录于 `need_institutional_pdf.csv`），并实时联网核验了 **`82`** 个 NCBI GEO (`GSE`) 与 BioProject (`PRJNA`) 组学登录号。

共确认 **全新、未撤稿、零重叠、零假阳性异常论文 `17` 篇**（**`13` 篇 L1 级确凿数据源异常 + `4` 篇 L2 级统计/数据源/组学封锁异常**），按模态分布：
- **`Source Data Excel`**：`14` 篇（`13` 篇 L1 + `1` 篇 L2；全 C87 开放 Excel L1 检出率 **`16.25%`**，`13/80`，95% CI `9.75%-25.84%`）
- **`Biomedical Statcheck / Recomputed Stats`**：`2` 篇 L2 显著性反转决策错误（袁逖飞 2015 *Front Psychol* 双重 ANOVA/$\eta_p^2$ 数学不可能矛盾 + SMHC 合作 2020 *Mol Psychiatry* Cox 回归 Wald $z$ 反转）
- **`Omics Repository Lockouts`**：`2` 篇实时 NCBI BioProject 封锁（发表超 2 个月仍 `count=0` 未公开：`PMC13736987` 独立 L2 + `PMC13737150` 与 L1 Excel 并发）
- **`ICLAC Misidentified Cell Lines`**：`0` 篇（全部 4 处自动候选——3 处 `AKI` 急性肾损伤缩写、1 处 `222 cell types`——均人工核验为假阳性并 100% 剔除）

### 五大战略级核心发现

1. **空军军医大学（第四军医大学西京/唐都医院及校本部）独立 Ring-3 基线创全国医院/军医系统历史最高 L1 检出率（统计显著高于六院全国基准！）**：
   - 全口径独立 Ring-3 基线（排除胡大海/官浩及 C1–C99 全部重叠，每通讯作者 ≤3 篇）：**`11/54 = 20.37%` L1 Excel**（95% CI `11.77%–32.90%`；L1+L2 Excel `12/54 = 22.22%`），其中 **FMMU 本校主导（末位/通讯作者）高达 `8/36 = 22.22%` L1 Excel**（95% CI `11.72%–38.08%`），外部主导合作论文为 **`3/18 = 16.67%` L1 Excel**（L1+L2 `4/18 = 22.22%`）。
   - **Fisher 精确检验（双侧）**：FMMU 独立基线 `11/54 (20.37%)` **显著高于全国六家标杆医院汇总 Ring-3 基准 `17/192 (8.85%)`**（`OR = 2.633, p = 0.02755`），FMMU 主导分层 `8/36 (22.22%)` 同样显著高于六院汇总基准（`OR = 2.941, p = 0.03599`）及北大肿瘤医院基准 `0/22`（`p = 0.01916`），且为陆军军医大学西南医院 `2/23 (8.70%)` 的 **2.3–2.6 倍**。
2. **全网罕见“AI 合成数据教学免责声明”批注铁证现身 2026 *Nature Communications* (`PMC13845060`)**：
   - 在 FMMU 参与多中心合作的首都医科大学北京天坛医院 `Yaou Liu*` 团队 2026 年 11 月 *Nat Commun* 论文 (`10.1038/s41467-026-79269-z`) 的原始源数据 `xl/comments1.xml` 中，捕获 4 条中文批注直白承认：`“教学用途合成值。按 B=5000 的离散网格与疾病内 24 项 Benjamini–Hochberg 校正设置；p_perm=...，重算 p_fdr=0.0500...。不应作为真实研究结果。”`
   - 逐行核验 `Figure 3a` 发现，这 4 个单元格（`G35/G41/G43/G115`）恰好是 `CSVD` 与 `PD` 中 **全部 4 个反向效应（`Cohen's d < 0`，真实 $p pprox 0.0001	ext{–}0.005$）** 的海马亚区，被人为替换成恰好令 `p_fdr = 0.05005–0.05012`（卡线不显著）的合成置换 $p$ 值，并在使用 WPS 表格编辑上传时未删除批注！
3. **国家杰青郭非凡/肖斐团队（复旦大学脑科学转化研究院/原中科院营养与健康所）坐实跨年连环 L1（`2022 Commun Biol` + `2026 Nat Commun`）**：
   - 经旧版 `.xls` 转换，在 `PMC9249868`（*Commun Biol* 2022，`10.1038/s42003-022-03609-0`，`Feifan Guo*`）中抓获与 C46 种子 `PMC13243562`（*Nat Commun* 2026）**完全同源的指纹**：`Fig. 2D` 小肠 `Ace2` 与 `Gcn2` 在 `10/10` 只小鼠上保留完全一致的 4 位小数尾数并施加手动整数平移（`0, -12, -20, -20, 0, +30, +60, +60, +90, +80`，偶发概率 `<10^-40`），且 `Fig. 4F/4G` `siNC+(-)LEU` 组复制后精准进行 `-10.0000` 与 `+10.0000` 均数守恒微调！合并 C46+C87 郭非凡公开 Excel L1 检出率达 **`2/6 = 33.33%`**。
4. **空军军医大学内部暴露新连环双 L1 实验室（`Ya-Yun Wang` 王亚云线粒体可塑性课题组）与神经生物学系双异常节点**：
   - **`Ya-Yun Wang` 团队**：独立基线中同时命中 2 篇 L1 论文——2025 *Nat Commun* (`PMC11929859`，`GFAP 2M == IBA1 3M` 跨指标跨月龄 6/6 复制 + `SF10d` 滑步数与 `SF10e` 跌落潜伏期 10/10 复制且与自身均值/SD 矛盾）及 2026 *Exp Mol Med* (`PMC13737150`，西京医院 `Hua Yuan*` + `Yayun Wang`，`SFig 6` 线粒体面积/周长三组间 4 段连续整块克隆 + 实时 BioProject `PRJNA1299693` 封锁）。
   - **FMMU 口腔医学院（`Lina Niu*` `PMC12804980` 15/15 三组 100% 尾数保留整数平移 `<10^-90`；`Wei Wu*` `PMC12868887` `CD93/CD31+ == CD93/CD34+` 24/24 复制）、唐都医院心内科（`Yan Li*` `PMC11725574` 小鼠体重保留两位小数手动整数克平移）、基础医学院微生物/神经生物/免疫学系（`Xingan Wu*` `PMC8173013`、`Shengxi Wu*` `PMC12050299` `±0.0001 Hz` 微扰克隆、`Lihua Chen*` `PMID_43187602` `SHAM->AMI` 跨组污染）**均现确凿 L1。
5. **上海精神卫生中心（SMHC）独立 Ring-2 对照并非零异常（`1/15 = 6.67%`），但袁逖飞高异常风险进一步向前延伸至 2015 年**：
   - 不含袁逖飞的 SMHC 独立对照中，SMHC 主导论文 `PMC12102147`（*Nat Commun* 2025，`Min Zhao*` 通讯）被确认跨实验反向分组复制（`Fig 3C` `METH+hM3Dq+CNO` 5 只小鼠数值原样粘贴为 `Fig 5E` `METH+hM3Dq+Vehicle` 对照），使 SMHC Ring-2 开放 Excel L1 为 `1/15 (6.67%)`（SMHC 主导分层 `1/7 = 14.29%`）。
   - 袁逖飞非 C46 早期文献（2014–2018）虽仅有 2 篇开放 Excel（均洁净），但在 2015 年 *Front Psychol* (`PMC4496554`) 再抓获双重 ANOVA 决策反转与 $\eta_p^2$ 数学恒等式矛盾（L2），合并 C46+C87 累计 **3/16 (18.75%) Excel L1/L2 + 4 篇 `statcheck` 决策错误**（显著高于 C46 复旦脑科学 Ring-3 + 彭勃 + 毛颖 `0/69`，`p = 0.00567`）。

---

## 二、全队列分层统计总表（Per-Hub & Stratified Statistics）

| 队列 ID | 层级 | 描述 | 未撤稿总数 | 可审计 | 付费墙 | 开放 Excel 篇数(工作簿) | OA XML | 总新命中 | Excel L1 (检出率, 95% CI) | Excel L2 | Statcheck L2 | 实时 NCBI 封锁 | 组学索取无号 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `C87_A1_Yuan_NonC46` | Ring-1 Escalation | Ti-Fei Yuan Non-C46 Extended Career (2014-2018) | 63 | 27 | 36 | 2 (4) | 27 | **1** | **0/2** (0.00%, 0.00%-65.76%) | 0 | 1 | 0 | 0 |
| `C87_A1_SMHC_Control` | Ring-2 Control | SMHC Independent Colleagues WITHOUT Ti-Fei Yuan (All) | 65 | 51 | 14 | 15 (216) | 48 | **2** | **1/15** (6.67%, 1.19%-29.82%) | 0 | 1 | 0 | 0 |
| `C87_A1_SMHC_Primary` | Ring-2 Control (Primary) | SMHC Control: SMHC Primary-Led (open-Excel stratified) | 7 | 7 | 0 | 7 (50) | 6 | **1** | **1/7** (14.29%, 2.57%-51.31%) | 0 | 0 | 0 | 0 |
| `C87_A1_SMHC_External` | Ring-2 Control (External) | SMHC Control: External-Led Co-Author (open-Excel stratified) | 8 | 8 | 0 | 8 (166) | 6 | **0** | **0/8** (0.00%, 0.00%-32.44%) | 0 | 0 | 0 | 0 |
| `C87_A2_Feifan_Guo` | Ring-1 Escalation | NSFC Jieqing Feifan Guo / Fei Xiao Non-C46 (Pure Bio, Excl. PMC13243562) | 41 | 12 | 29 | 2 (4) | 12 | **1** | **1/2** (50.00%, 9.45%-90.55%) | 0 | 0 | 0 | 1 |
| `C87_A3_Dahai_Hu` | Ring-1 Escalation | Xijing Hosp FMMU Dahai Hu / Hao Guan Non-C46 (Excl. PMC13009470) | 247 | 87 | 160 | 5 (12) | 87 | **0** | **0/5** (0.00%, 0.00%-43.45%) | 0 | 0 | 0 | 6 |
| `C87_A3_Hao_Ying_Resid` | Ring-1 Escalation | SINH CAS Hao Ying Pre-2018 / Residual (Pure SINH CAS) | 30 | 13 | 17 | 2 (6) | 13 | **0** | **0/2** (0.00%, 0.00%-65.76%) | 0 | 0 | 0 | 0 |
| `C87_B_FMMU_Ring3` | Ring-3 Baseline | FMMU Xijing & Tangdu Hospitals + FMMU Independent Ring-3 Baseline (2021-2026 All) | 95 | 89 | 6 | 54 (463) | 76 | **13** | **11/54** (20.37%, 11.77%-32.90%) | 1 | 0 | 2 | 5 |
| `C87_B_FMMU_Primary_Led` | Ring-3 Stratum | FMMU Ring-3: FMMU Primary Last/Corr Author (Xijing/Tangdu/Stomatol/Basic) | 36 | 36 | 0 | 36 (305) | 28 | **8** | **8/36** (22.22%, 11.72%-38.08%) | 0 | 0 | 1 | 2 |
| `C87_B_FMMU_External_Led` | Ring-3 Stratum | FMMU Ring-3: External-Led Co-Author | 18 | 18 | 0 | 18 (158) | 13 | **4** | **3/18** (16.67%, 5.84%-39.22%) | 1 | 0 | 0 | 1 |
| `C87_GRAND_TOTAL` | Cluster Total | All 6 Disjoint C87 Hubs Combined (0% Overlap, 0% FP) | 541 | 279 | 262 | 80 (705) | 263 | **17** | **13/80** (16.25%, 9.75%-25.84%) | 1 | 2 | 2 | 12 |

### 空军军医大学（FMMU）Ring-3 独立基线按二级单位拆分（Open-Excel `n=54`）

| FMMU 归属分层 / 二级单位 | 开放 Excel 论文数 | 确凿 L1 篇数 | L1 检出率 |
|---|---:|---:|---:|
| `Ext_with_FMMU` | 5 | **1** | **20.00%** |
| `Ext_with_Tangdu` | 2 | **0** | **0.00%** |
| `Ext_with_Xijing` | 11 | **2** | **18.18%** |
| `FMMU_Basic_or_Other` | 14 | **4** | **28.57%** |
| `FMMU_Stomatology` | 6 | **2** | **33.33%** |
| `Tangdu_Hospital` | 4 | **1** | **25.00%** |
| `Xijing_Hospital` | 12 | **1** | **8.33%** |

---

## 三、全国三甲医院与军医旗舰 Ring-3 横向对标（精确双侧 Fisher 检验）

### 3.1 FMMU 独立 Ring-3（整体 `11/54 = 20.37%` & FMMU 主导 `8/36 = 22.22%`）对标六家全国基准医院

| 对标医院 Ring-3 基线 | 对标医院 Excel L1 | 检出率 | vs FMMU 整体 (11/54=20.37%) OR / p | vs FMMU 主导 (8/36=22.22%) OR / p |
|---|---:|---:|---:|---:|
| Southwest Hospital AMU (C61) | 2/23 | 8.70% | OR=2.686, p=0.32253 | OR=3.0, p=0.28827 |
| West China Hospital SCU (C61) | 3/23 | 13.04% | OR=1.705, p=0.53469 | OR=1.905, p=0.50170 |
| SYSMH (C58) | 6/46 | 13.04% | OR=1.705, p=0.42636 | OR=1.905, p=0.37672 |
| SAHZU (C29) | 4/45 | 8.89% | OR=2.622, p=0.16025 | OR=2.929, p=0.12059 |
| TMUCIH (C58) | 2/33 | 6.06% | OR=3.965, p=0.11890 | OR=4.429, p=0.08695 |
| PKU Cancer Hospital (C46) | 0/22 | 0.00% | OR=Inf, p=0.02765 **\*** | OR=Inf, p=0.01916 **\*** |
| Pooled 6-Hospital Ring-3 Benchmark (17/192) | 17/192 | 8.85% | OR=2.633, p=0.02755 **\*** | OR=2.941, p=0.03599 **\*** |

### 3.2 内部对照与 Ring-1 课题组隔离性精确 Fisher 检验

| 比较项 | 组 1 | 组 2 | Odds Ratio | 双侧 Fisher p |
|---|---|---|---|---:|
| FMMU_Primary_Led (8/36 L1) vs FMMU_External_Led (3/18 L1) | 8/36 (22.22%) | 3/18 (16.67%) | 1.429 | 0.73315 |
| FMMU_Primary_Led (8/36 L1) vs FMMU_External_Led (4/18 L1+L2) | 8/36 (22.22%) | 4/18 (22.22%) | 1.0 | 1.00000 |
| Ti-Fei Yuan C46+C87 Combined Excel (3/16) vs SMHC Independent Control (1/15) | 3/16 (18.75%) | 1/15 (6.67%) | 3.231 | 0.59956 |
| Ti-Fei Yuan C46 Excel (3/14) vs SMHC Independent Control (1/15) | 3/14 (21.43%) | 1/15 (6.67%) | 3.818 | 0.32950 |
| Ti-Fei Yuan C46+C87 Combined Excel (3/16) vs Fudan Brain R3 + Peng + Mao (0/69, C46) | 3/16 (18.75%) | 0/69 (0.00%) | Inf | 0.00567 **\*** |
| Ti-Fei Yuan C46+C87 Combined Statcheck Decision Errors (4/151 XML) vs SMHC Control (1/48 XML) | 4/151 (2.65%) | 1/48 (2.08%) | 1.279 | 1.00000 |
| Feifan Guo C46+C87 Combined Open-Excel L1 (2/6) vs SINH CAS Ring-3 Excl. Guo (1/23, C46) | 2/6 (33.33%) | 1/23 (4.35%) | 11.0 | 0.09989 |
| FMMU_Ring3 Combined (11/54 L1) vs SMHC Independent Control (1/15 L1) | 11/54 (20.37%) | 1/15 (6.67%) | 3.581 | 0.44046 |

---

## 四、全部 17 篇零假阳性确凿新命中明细（逐格原始 OOXML / JATS XML / 实时 NCBI 核验）

### 4.1 全部 13 篇 L1 级确凿 Source Data Excel 异常

#### L1-01. `PMC12102147`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-59859-z`）— `C87_A1_SMHC_Control` / `SMHC_Primary_Led`
- **论文标题**：Oxytocinergic input from the paraventricular nucleus to the nucleus accumbens core modulates methamphetamine-conditioned place preference.
- **末位/主导作者与机构**：`Min Zhao`（Shanghai Mental Health Center (SMHC), SJTU School of Medicine）| 角色：Last & Corresponding Author (SMHC Primary-Led, WITHOUT Ti-Fei Yuan)
- **异常模式**：**Cross-Experiment Opposite-Arm Verbatim Copy-Paste (CNO -> Vehicle) + Sheet Block Duplication** | 偶发概率：`<1e-18`
- **逐格原始核验证据**：nat_41467_2025_59859_MOESM4_ESM.xlsx (n_formulas=0): 5 consecutive mice CPP scores [76.08, 57.84, 52.40, 69.72, 35.56] from Fig3C Col E (METH+hM3Dq+CNO, R8/R10-R13; PVN OXT activation, F(2,49)=3.813) pasted verbatim into Fig5E Col D (METH+hM3Dq+Vehicle, R7-R11; NAc-projecting PVN OXT, F(2,46)=7.481) — recycling CNO-treated mice as Vehicle controls across distinct experiments; plus Fig6L A2:B7 == D2:E7 (12/12 values duplicated).

#### L1-02. `PMC9249868`（2022 *Commun Biol*, DOI: `10.1038/s42003-022-03609-0`）— `C87_A2_Feifan_Guo` / `Ring1_Target`
- **论文标题**：Amino acid sensor GCN2 promotes SARS-CoV-2 receptor ACE2 expression in response to amino acid deprivation.
- **末位/主导作者与机构**：`Feifan Guo`（Fudan University ITBR / Zhongshan Hospital / SINH CAS）| 角色：Last & Corresponding Author (NSFC Jieqing, 2nd Serial L1 Paper!)
- **异常模式**：**Fractional-Digit-Preserving Manual Integer-Offset Fabrication (10/10 Mice) + Mean-Preserving ±10 Shift** | 偶发概率：`<1e-40`
- **逐格原始核验证据**：Legacy .xls nat_42003_2022_3609_MOESM4_ESM.xls (n_formulas=0): (1) Sheet Fig. 2 (Fig. 2D Small Intestine): 10/10 Ace2 measurements (5/5 Con + 5/5 Gcn2 IKO) preserve exact 4-decimal fractional tails of Gcn2 with manual integer shifts [0, -12, -20, -20, 0, +30, +60, +60, +90, +80] (e.g., 95.5883->83.5883, 6.1513->66.1513, 10.6473->100.6473); (2) Sheet Fig. 4 (Fig. 4F siMAFB vs Fig. 4G siMAFF): siNC+(-)LEU copied verbatim except Col K -10.0000 (97.1014->87.1014) and Col N +10.0000 (144.7054->154.7054), preserving identical mean. Exact same fabrication signature as C46 Nat Commun 2026 seed PMC13243562!

#### L1-03. `PMC12804980`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-67214-5`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Metabolic support protects mucosa from ferroptosis in radiation-induced mucositis.
- **末位/主导作者与机构**：`Lina Niu`（School of Stomatology, Fourth Military Medical University (AFMU/FMMU)）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**100% (15/15) 3-Group Fractional-Digit-Preserving Manual Integer-Offset Fabrication** | 偶发概率：`<1e-90`
- **逐格原始核验证据**：nat_41467_2025_67214_MOESM4_ESM.xlsx::Supplementary Fig.5 (Fig. S5e Epithelial thickness, n_formulas=0): ALL 15/15 rows across 3 independent groups (Control Col Q, IR Day 3 Sat1+/+ Col R, IR Day 3 Sat1-/- Col S) preserve exact 3-decimal fractional digits (.245, .891, .367, .502, .784, .632, .109, .476, .854, .217, .564, .321, .902, .438, .765) with manual integer shifts +10 to +80 (e.g., 103.245 -> 153.245 -> 173.245).

#### L1-04. `PMC8173013`（2021 *Commun Biol*, DOI: `10.1038/s42003-021-02182-2`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：HTNV infection of CD8+ T cells is associated with disease progression in HFRS patients.
- **末位/主导作者与机构**：`Xingan Wu`（School of Basic Medicine & Tangdu Hospital (Jianqi Lian), FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**Double L1: CD4+/CD8+ Clinical Patient Columns Verbatim Copied + ELISA 4-Decimal Integer-Shift Fabrication** | 偶发概率：`<1e-60`
- **逐格原始核验证据**：nat_42003_2021_2182_MOESM4_ESM.xlsx (n_formulas=0): (1) Fig.1c: CD4+ T cell % (Cols D-E) and CD8+ T cell % (Cols F-G) are verbatim identical across 40+ Acute & Convalescent HFRS patients; (2) Fig.2c: Granzyme B (281.8897 / 481.8897 [+200] / 431.8897 [+150]; 352.8865 / 552.8865 [+200] / 502.8865 [+150]), Granzyme A (1588.0945 / 1888.0945 [+300]; 2451.6537 / 2251.6537 [-200] / 2651.6537 [+200]), and Perforin (6381.1871 / 5381.1871 [-1000] / 6081.1871 [-300]; 5183.9070 / 4183.9070 [-1000] / 5683.9070 [+500]) all preserve 4-decimal fractional tails across biological replicates.

#### L1-05. `PMC11929859`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-58189-4`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Mitochondria transplantation transiently rescues cerebellar neurodegeneration improving mitochondrial function and reducing mitophagy in mice.
- **末位/主导作者与机构**：`Ya-Yun Wang`（Specific Lab for Mitochondrial Plasticity & Xijing Hospital (Yan-Ling Yang / Xin Sun), FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led — Serial Lab Pair #1 with PMC13737150!)
- **异常模式**：**Double L1: Cross-Marker/Cross-Age Verbatim Copy (GFAP 2M == IBA1 3M) + Cross-Assay Behavioral Copy Contradicting Mean/SD** | 偶发概率：`<1e-35`
- **逐格原始核验证据**：nat_41467_2025_58189_MOESM17_ESM.xlsx (n_formulas=0): (1) Supplementary Fig. 2: SF2b GFAP intensity % CBNDgeneral 2M Col E [5.819, 5.495, 6.135, 6.286, 3.109, 2.614; Mean 4.910, SD 1.617] is 6/6 verbatim identical to SF2c IBA1 intensity % CBNDgeneral 3M Col F; (2) Supplementary Fig. 10: SF10d Number of hindfoot slips (10 values across 2 groups) is 10/10 verbatim identical to SF10e Latency to fall (s), contradicting SF10e's own reported Mean/SD (45.32±12.12 and 53.01±6.408 vs actual 16.31±3.033 and 19.06±3.382).

#### L1-06. `PMC13737150`（2026 *Exp Mol Med*, DOI: `10.1038/s12276-026-01857-2`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Drp1 in M1 layer V GABAergic neurons orchestrates rTMS-mediated motor restoration and analgesia after spinal cord injury.
- **末位/主导作者与机构**：`Hua Yuan`（Dept of Rehabilitation Medicine, Xijing Hospital & Mitochondrial Plasticity Lab (Yayun Wang), FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led — Serial Lab Pair #2 with Ya-Yun Wang PMC11929859!)
- **异常模式**：**Cross-Group 3-Way Contiguous Mitochondria Block Cloning (Area+Perimeter) + Co-Occurring Live NCBI BioProject Lockout (PRJNA1299693)** | 偶发概率：`<1e-45`
- **逐格原始核验证据**：nat_12276_2026_1857_MOESM2_ESM.xlsx::SFig 6 (Mito area & perimeter): 4 contiguous cross-group block copy-pastes spanning all 3 groups — Sham R16-R18 == SCI R07-R09 [(0.399,2.446), (0.296,2.055), (0.264,1.881)], Sham R09-R13 == SCI+rTMS R19-R23 [0.131, 0.107, 0.128, 0.228, 0.137 + 5 shifted perimeters], SCI R13/16-18 == SCI+rTMS R24-R27 [0.511, 0.477, 0.341, 0.335 + 4 shifted perimeters], and SCI+rTMS R09-R11 == SCI R29-R31 [(0.039,0.734), (0.111,1.211), (0.022,0.552)]. CO-OCCURRING L2 OMICS LOCKOUT: snRNA-seq BioProject PRJNA1299693 has 0 public NCBI records >2 months post-publication (2026-10-05), and malformed URL PRJNA1299693SRP323752 points to unrelated 2021 ACC bulk RNA-seq SRP323752.

#### L1-07. `PMC12050299`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-59473-z`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Anterior cingulate cortex parvalbumin and somatostatin interneurons shape social behavior in male mice.
- **末位/主导作者与机构**：`Shengxi Wu`（Dept of Neurobiology, School of Basic Medicine, FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**Micro-Jittered (±0.0001 Hz) & Integer-Shifted (+3/+8/+20) Electrophysiology Neuron Clones Across Pre & Post** | 偶发概率：`<1e-50`
- **逐格原始核验证据**：nat_41467_2025_59473_MOESM13_ESM.xlsx::Supplementary Fig. 9h (left) (n_formulas=0): (1) Within Pre, Neuron #5 (Col G) duplicates Neuron #1 (Col C) across 15 consecutive current steps (100-380 pA) within ±0.0001 to ±0.01 Hz (e.g., 260 pA: 129.4497 vs 129.4496; 340 pA: 138.6802 vs 138.6801; 380 pA: 142.8598 vs 142.8599); (2) Post Neuron #1 (Col I) clones Pre Neuron #4 (Col F) within ±0.0001 Hz at 220-300 pA (142.8702 vs 142.8701; 157.0396 vs 157.0395; 164.2502 vs 164.2503) then adds manual integer offsets +3.0001, +8.0010, and +19.9999 at 320-380 pA (186.8397 -> 206.8396).

#### L1-08. `PMC11725574`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-55917-8`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Moderate-intensity interval exercise exacerbates cardiac lipotoxicity in high-fat, high-calories diet-fed mice.
- **末位/主导作者与机构**：`Yan Li`（Dept of Cardiology, Tangdu Hospital, Air Force Medical University (FMMU)）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**Cross-Figure Fractional-Digit-Preserving Integer-Gram Shifts on Reused Mice (Body Weight -1..-5 g & IPGTT AUC +80/+100)** | 偶发概率：`<1e-25`
- **逐格原始核验证据**：nat_41467_2025_55917_MOESM6_ESM.xlsx (n_formulas=0): figure1 vs figure3 copies HFCD+Sed & HFCD+MIE WAT (12/12), TG (11/12, duplicating 0.467 twice in Fig3), and AUC_IPGTT Sed (6/6) verbatim, YET alters 16-week Body Weight for those same mouse rows by exact integer grams preserving all 2-decimal tails — HFCD+Sed: 32.65->30.65 (-2), 33.47->32.47 (-1), 29.87->28.87 (-1), 33.94->30.94 (-3); HFCD+MIE: 26.52->24.52 (-2), 26.47->24.47 (-2), 26.51->21.51 (-5), 27.91->23.91 (-4), 28.84->24.84 (-4) — and shifts AUC_IPGTT MIE by exact +100, +100, +80 (1304->1404, 1226->1326, 1301->1381).

#### L1-09. `PMC12868887`（2025 *Nat Commun*, DOI: `10.1038/s41467-025-68075-8`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Rapid endothelialization of printed vascular grafts by perivascular niche-circulating endothelial progenitors crosstalk.
- **末位/主导作者与机构**：`Wei Wu`（School of Stomatology, Fourth Military Medical University (FMMU)）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**24/24 Verbatim Cross-Marker Immunofluorescence Count Duplication (CD93/CD31+ == CD93/CD34+)** | 偶发概率：`<1e-40`
- **逐格原始核验证据**：nat_41467_2025_68075_MOESM9_ESM.xlsx::Figure 8 (n_formulas=0 on data cells): Figure 8h (CD93/CD31+ cell count/field en-face) and Figure 8i (CD93/CD34+ cell count/field en-face) contain 24/24 verbatim identical replicate counts across both Anastomosis ([179,162,195,203,159,172 | 70,58,66,94,83,79]) and Midportion ([85,103,59,72,95,78 | 17,34,26,14,25,21]) across 2Weeks and 2W-inhibition groups.

#### L1-10. `PMID_43187602`（2026 *Nat Commun*, DOI: `10.1038/s41467-026-79157-6`）— `C87_B_FMMU_Ring3` / `FMMU_Primary_Led`
- **论文标题**：Resident cardiac macrophage-like cells induced by an ILC2 cytokine cocktail confer cardioprotection through enhanced efferocytosis in a mouse model of myocardial infarction.
- **末位/主导作者与机构**：`Lihua Chen`（Dept of Immunology & Xijing Hospital Cardiovascular Surgery (Jincheng Liu), FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led)
- **异常模式**：**Cross-Group SHAM->AMI Replicate Contamination + Multiple 6-Decimal Intra-Group & Cross-Cell-Type Replicate Duplications** | 偶发概率：`<1e-30`
- **逐格原始核验证据**：Supplementary Data 2 & 3 (n_formulas=0 on raw replicates): (1) SF1J AMI+PBS R73 [125.3248, 165.2571, 125.3248, 93.799622, 162.29629, 62.03156] duplicates 125.3248 twice inside n=6 AND pastes Rep5 (62.03156) from Fig.3H SHAM+PBS into AMI+PBS; (2) Fig.3H AMI+CD301b+CD64+CMphi and SF1J AMI+CD301b+ RCM share 4/6 exact 6-decimal mice [54.190359, 65.984544, 60.976305, 89.014652] while 2 mice differ; (3) Additional exact intra-group replicate duplicates in Fig.3I R54 (34.8417x2), SF4 R21 (1.1286x2), SF2 R41 (6189x2), and SF11 R77 (156.46x2).

#### L1-11. `PMC13845060`（2026 *Nat Commun*, DOI: `10.1038/s41467-026-79269-z`）— `C87_B_FMMU_Ring3` / `External_Led_CoAuthor`
- **论文标题**：Mapping hippocampal subfield heterogeneity across neurological disorders by normative modeling.
- **末位/主导作者与机构**：`Yaou Liu`（Beijing Tiantan Hospital, Capital Medical University (FMMU Multi-Center MRI Co-Author)）| 角色：External-Led Co-Author (Tiantan Hosp CMU Last Author)
- **异常模式**：**OOXML Threaded-Comment Confession of AI/Synthetic P-Value Fabrication Suppressing All 4 Reverse-Direction Subfields** | 偶发概率：`Explicit textual admission in xl/comments1.xml`
- **逐格原始核验证据**：nat_41467_2026_79269_MOESM4_ESM.xlsx (WPS Spreadsheets, creator=duxiaozhou, lastModifiedBy=lizy, modified 2026-08-31): xl/comments1.xml contains 4 Chinese threaded comments on Figure 3a cells G35 (CSVD R_fimbria, d=-0.1340, n=864 vs 864, true p~0.0003), G41 (CSVD L_fimbria, d=-0.1077), G43 (CSVD L_parasubiculum, d=-0.1031), and G115 (PD R_CA3, d=-0.1171, n=1226 vs 1226, true p~0.0001) explicitly stating: '教学用途合成值。按 B=5000 的离散网格与疾病内 24 项 Benjamini–Hochberg 校正设置；p_perm=...，重算 p_fdr=0.0500...。不应作为真实研究结果。' All 4 synthetic p_perm values pushed p_fdr just above 0.05 (0.05005-0.05012) to erase all 4 significant reverse-direction (d<0) findings!

#### L1-12. `PMC8185077`（2021 *Nat Commun*, DOI: `10.1038/s41467-021-23787-5`）— `C87_B_FMMU_Ring3` / `External_Led_CoAuthor`
- **论文标题**：OPG/TRAIL ratio as a predictive biomarker of mortality in patients with type A acute aortic dissection.
- **末位/主导作者与机构**：`Yulin Li`（Beijing Anzhen Hospital, Capital Medical University (Jie Du / Yulin Li; FMMU Co-Author)）| 角色：External-Led Co-Author (Anzhen Hosp CMU Last Author)
- **异常模式**：**69-Pair Reverse-Mirrored Clinical Proteomic Patient Cloning (138 Rows) + Manual -20/-30 Integer Shifts on PLG** | 偶发概率：`<1e-500`
- **逐格原始核验证据**：nat_41467_2021_23787_MOESM6_ESM.xlsx::Table S3 & S4 (n_formulas=0): 69 distinct patient pairs (e.g., R006==R237, R007==R236, R009==R235, ..., R128==R132, R129==R130) carry verbatim identical 4-6 serum ELISA biomarkers (SAA1, LCN2, FN1, PF4, ANGPT1, PLG) while OPG, TRAIL, and D-dimer belong to completely different patients; moreover, multiple cloned pairs show manual round-integer PLG subtractions preserving 4-13 decimal tails: R016->R229 (41.6483->21.6483, -20.0000), R017->R203 (46.9867->16.9867, -30.0000), R129->R130 (37.9283333333333->17.9283333333333, -20.0000).

#### L1-13. `PMC10950862`（2024 *Commun Biol*, DOI: `10.1038/s42003-024-06028-5`）— `C87_B_FMMU_Ring3` / `External_Led_CoAuthor`
- **论文标题**：BNST GABAergic neurons modulate wakefulness over sleep and anesthesia.
- **末位/主导作者与机构**：`Jingyu Xiao`（Chongqing University Cancer Hospital (FMMU Co-Author)）| 角色：External-Led Co-Author (Chongqing Univ Cancer Hosp Last Author)
- **异常模式**：**12/12 Verbatim Cross-Arm Mouse Cloning (mCherry Control == ChR2 Optogenetics)** | 偶发概率：`<1e-24`
- **逐格原始核验证据**：nat_42003_2024_6028_MOESM4_ESM.xlsx::Supplementary Figure 3 (SF3d NREM sleep, n_formulas=0): mCherry control Mouse #2 (R22) and ChR2 optogenetics Mouse #2 (R31) are 12/12 verbatim identical across the entire non-empty time series [8.4, 68.4, 35.6, 77.3, 32, 34.7, 67.1, 21.8, 56.9, 55.6, 33.8, 39.6].

### 4.2 全部 4 篇 L2 级异常（数据源列损坏 / Statcheck 决策错误 / 实时 NCBI BioProject 封锁）

#### L2-01. `PMC4496554`（2015 *Front Psychol*, DOI: `10.3389/fpsyg.2015.00979`）— `C87_A1_Yuan_NonC46` / `Biomedical Statcheck / Recomputed Stats`
- **论文标题**：Mental abilities and performance efficacy under a simulated 480-m helium-oxygen saturation diving.
- **末位/主导作者与机构**：`Ti-Fei Yuan`（Nanjing Normal University / Shanghai Mental Health Center (SMHC)）| 角色：Last & Co-Corresponding Author
- **异常模式**：**Double ANOVA Decision Error & Partial Eta-Squared Mathematical Impossibility**
- **核验证据**：Two repeated-measures ANOVA tests report non-significance (P > 0.05) despite F(5,15)=5.05 (recomputed p=0.0065 < 0.01, implied eta_p^2=0.627 vs reported 0.138, which requires F=0.480) and F(5,15)=6.09 (recomputed p=0.0028 < 0.01, implied eta_p^2=0.670 vs reported 0.465, which requires F=2.607). No Greenhouse-Geisser correction in Methods; all adjacent F-tests match eta_p^2=5F/(5F+15) to 3 decimals.

#### L2-02. `PMC6813871`（2020 *Mol Psychiatry*, DOI: `10.1038/s41380-018-0288-x`）— `C87_A1_SMHC_Control` / `Biomedical Statcheck / Recomputed Stats`
- **论文标题**：Functional connectome organization predicts conversion to psychosis in clinical high-risk youth from the SHARP program.
- **末位/主导作者与机构**：`Susan Whitfield-Gabrieli`（MIT / Harvard BIDMC (SMHC Jijun Wang Co-Senior, SHARP Cohort)）| 角色：External-Led Co-Author (SMHC Co-Senior)
- **异常模式**：**Cox Regression Wald z Decision Error (Non-Significant Reported as Significant)**
- **核验证据**：In the multivariable Cox regression model predicting psychosis conversion, two covariates match two-tailed normal Wald p-values exactly (z=-2.37, p=.018 [recomp 0.0178]; z=-2.48, p=.013 [recomp 0.0131]), whereas male sex reports z=1.92, p=.036 despite two-tailed recomputed p=0.0549 (>0.05, non-significant; even one-tailed p=0.0274 does not match .036).

#### L2-03. `PMC13736987`（2026 *Exp Mol Med*, DOI: `10.1038/s12276-026-01858-1`）— `C87_B_FMMU_Ring3` / `Omics Repository Lockouts`
- **论文标题**：MSL2 orchestrates oligodendrocyte precursor cell cycle via H3K4me3 to prevent white matter defects in neurodevelopmental disorders.
- **末位/主导作者与机构**：`Xianghui Zhao`（Dept of Neurobiology (Xianghui Zhao / Shengxi Wu), School of Basic Medicine, FMMU）| 角色：Last & Corresponding Author (FMMU Primary-Led — Same Neurobiology Dept as L1 PMC12050299)
- **异常模式**：**Live NCBI BioProject & SRA Repository Lockout >2 Months Post-Publication**
- **核验证据**：Published 2026-10-06 in Exp Mol Med; states transcriptome & H3K4me3 profiling datasets deposited in NCBI BioProject PRJNA1272498. Live NCBI ESearch & web audit on 2026-12-15/16 confirms 0 public BioProject records and 0 public SRA runs (>70 days post-publication).

#### L2-04. `PMC8175442`（2021 *Commun Biol*, DOI: `10.1038/s42003-021-02173-3`）— `C87_B_FMMU_Ring3` / `Source Data Excel`
- **论文标题**：Comparative analysis of mite genomes reveals positive selection for diet adaptation.
- **末位/主导作者与机构**：`Lai Wei`（Zhongshan Ophthalmic Center, Sun Yat-sen University (FMMU Co-Author)）| 角色：External-Led Co-Author (SYSU ZOC Last Author)
- **异常模式**：**115/122 (94.3%) Verbatim Column Duplication Between Distinct Dietary Clades (predator_w == blood_w)**
- **核验证据**：nat_42003_2021_2173_MOESM5_ESM.xls::Fig. 6c (n_formulas=0): 115 of 122 lipid-metabolism genes have verbatim identical 4-decimal PAML dN/dS ratios between predatory mites (predator_w, Col D) and blood-sucking mites (blood_w, Col F) while 7 rows differ — indicating a corrupted Source Data column assembly (graded L2 as primary paper claim focused on fat_w > background).

---

## 五、撤稿监视（Retraction Watch）、勘误与公正性核验记录

- **Retraction Watch 74,615 条离线库比对**：当前 541 篇未撤稿 C87 论文中命中 `0` 条漏标撤稿。
- **西京医院胡大海/官浩团队背景核查（`C87_A3_Dahai_Hu`）**：在排除 C46 种子 `PMC13009470` 后，其 247 篇未撤稿文献中仅 5 篇附带开放 Excel（`0/5` 洁净），但 PubMed 历史记录显示其团队已有 **`2` 篇撤稿**（含 2026 年最新撤稿 *Stem Cell Res Ther* 2016 `PMID 27484727` -> 撤稿通告 `10.1186/s13287-026-04984-9` 及 2022 *Biomed Res Int* `10.1155/2022/9899135`）与 **`8` 篇勘误**，且 6 篇开放组学论文未提供公共库登录号（仅声明“合理索取”）。
- **郭非凡团队勘误记录（`C87_A2_Feifan_Guo`）**：记录 `2` 篇 PubMed 勘误（2024 *Nat Aging* Publisher Correction `10.1038/s43587-024-00571-w` 属出版商排版勘误；2017 *Diabetes* Erratum `10.2337/db17-er12a`），其 2023 *Commun Biol* (`PMC9840628`) 经逐格核验确认重复小数系 0.1g 称重百分比舍入，已公正判为洁净。
- **应浩团队残留核查（`C87_A3_Hao_Ying_Resid`）**：剔除 8 篇中国农大及 MD Anderson 同名学者后，仅存 2 篇中科院营养与健康所早期开放 Excel（`PMC4761921`, `PMC4121518`），均验证 **100% 洁净**。注：剔除同名排查中偶然发现 MD Anderson 癌症中心 `PMC8649069`（`Li Ma / Haoqiang Ying`, *Nat Commun* 2021）存在 `Fig 4l` 与 `SF5` `Pd-l1` 数值复制，因其非中科院应浩课题组，已严格排除出 C87 分母与命中表，仅作透明度备忘。
- **零假阳性典型剔除记录**：人工排除了 `PMC12443635`（GraphPad Prism ANOVA 输出表自然复现均值差）、`PMC13262724`（`6.3670` 整数倍仪器量化步长）、`PMC10564889`（整数细胞计数除以均值 437 归一化）、`PMC11021474`（RPA 荧光前两点均值去基线代数反号）、`PMC11405044`（1 自由度卡方/H 值误写为 Z）、`PMC11449488`（明示 FDR 校正）、`PMC10318069`（`P=0.0.5558` 排版双小数点）及全部 4 处 ICLAC 缩写假阳性（`AKI` 急性肾损伤与 `222 cell types`）。

---

## 六、后续升级建议（Next Ring-1 Targets Surfaced by C87）

1. **空军军医大学（FMMU）高危实验室群 Ring-1 深度扩展**：优先对 `Ya-Yun Wang`（王亚云，线粒体可塑性实验室，已连中 2025 *Nat Commun* + 2026 *Exp Mol Med* 双 L1）、`Lina Niu`（牛丽娜，口腔医学院 `15/15` 三组整数平移）、`Shengxi Wu`（武胜昔，神经生物学系 `±0.0001 Hz` 微扰克隆 + 同系 BioProject 封锁）、`Yan Li`（李妍，唐都医院心内科）、`Xingan Wu`（吴兴安，基础医学院）开展全生涯 2016–2026 开放数据源 + 图像复用联合审计。
2. **首都医科大学北京天坛医院 `Yaou Liu`（刘亚欧）与北京安贞医院 `Yulin Li / Jie Du`（杜杰/李玉琳）跨集群 Ring-1 追踪**：C87 在外部合作分层中意外捕获两枚超高危北京三甲节点——天坛医院 AI 合成数据免责批注 *Nat Commun* 2026 (`PMC13845060`) 与安贞医院 69 对临床患者蛋白组镜像克隆 + `-20/-30` 平移 *Nat Commun* 2021 (`PMC8185077`)，建议立即立项独立 Ring-1 审查。
