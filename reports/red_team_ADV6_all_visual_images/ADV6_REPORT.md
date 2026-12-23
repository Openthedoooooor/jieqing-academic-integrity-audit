# Red-Team ADV-6：全部 39 篇视觉图像重复 L1 论文对抗性红队复核报告

> **数据源**：`ledger/macro_analysis/live_unique_l1_papers_master.csv`（筛选 `l1_modalities` 含 `Image Forensics (CV / GPU)`，共 **39 篇**；**39/39 全部具备本地证据图**）
> **核查手段**：R1 实时 Crossref + PubMed E-utilities + PMC XML + 出版社勘误全文核验 **+** 全部 39 篇本地拼版证据图逐张人工/视觉复核 **+** 关键页原版 PDF 交叉检验（`23250412_p03.jpg` / `p06.jpg`）。

## 一、核心裁决汇总

| 裁决等级 | 篇数 | 占比 | 含义 |
|---|---:|---:|---|
| 🔴 `PRIORITY_CONFIRMED_IMAGE_DUP` | **31** | 79.5% | 跨实验条件/处理组/物种/蛋白/相反标志物明确重叠，标签核验准确且未被对应勘误/撤稿修复（含 8 篇「半修补勘误」） |
| 🟠 `QUALIFIED_WEAK_OR_SHARED_CONTROL` | **6** | 15.4% | 视觉重合真实存在，但属极小单克隆视野或同名对照（`NC`/`WT on SS`/`Ctrl`/`control`）复用，保守降级待原始高分图核查 |
| 🔵 `ALREADY_CORRECTED_EOC_OR_RETRACTED` | **2** | 5.1% | 期刊已发表针对性更正或编辑部关注声明（EoC），移出新发现未处理计数 |
| ❌ `RETRACT_CLAIM_FP` | **0** | 0.0% | 假阳性（未发现任何同视野多通道荧光、显式披露共享对照、合法放大插图或视觉匹配失败） |
| **合计 / 未处理存活率** | **39** | **94.9%** | `🔴+🟠 = 37/39 (94.9%)`；严格 `🔴 = 31/39 (79.5%)`；真假阳性率 `0/39 (0.0%)` |

## 二、关键红队拦截与标签修正清单

### 1. ❌ 撤销假阳性（`RETRACT_CLAIM_FP`）：**0 篇**

全部 39 篇证据图均经逐张目视核验，**无一例**为同视野多通道荧光误报、显式披露共享对照、合法局部放大插图或视觉失配。

### 2. 🔵 已有期刊正式处理（`ALREADY_CORRECTED_EOC_OR_RETRACTED`）：**2 篇**

- **`#27` `10.1038/s41419-019-1437-0`**（*Cell Death Dis* 2019, PMID `30792382`）：期刊于 2019-11-12 发表勘误 `10.1038/s41419-019-2096-x`（PMID `31719521`），明确替换修正了 **Figure 4**（与本发现 `Fig. 2b vs Fig. 4b` 重叠直接相关），保守归为 `🔵`。
- **`#39` `10.1038/ncomms2282`**（*Nat Commun* 2012, PMID `23250412`）：期刊已于 2025-08-15 发表 **Editorial Expression of Concern**（`10.1038/s41467-025-62941-1`, PMID `40817264`）。**同时抓获 1 处子图标签错误**（见下）。

### 3. 🏷️ 子图标签修正：**1 篇**

- **`#39` `10.1038/ncomms2282`**（PMID `23250412`）：旧证据图文件名及横幅误写为 `Fig. 1e vs Fig. 5a`。经核查原版 PDF 第 3 页（`23250412_p03.jpg`）与第 6 页（`23250412_p06.jpg`），实为 **`Fig. 1f Control` vs `Fig. 5a Control`**。

### 4. 🟠 保守降级（`QUALIFIED_WEAK_OR_SHARED_CONTROL`）：**6 篇**

- **`#07` `10.2337/db24-0701`**（*Diabetes* 2025, PMID `39854218`）：Fig.4K NC vs Fig.5H NC mimics (管形成图像) — 两图文字标签均为阴性对照(NC / NC mimics)，存在未披露共享对照可能；但柱图定量(~55 vs ~22 mm/mm², ~48 vs ~180 tubes)矛盾，保守降级为🟠待原始数据核查
- **`#09` `10.7554/elife.104028`**（*eLife* 2025, PMID `41042602`）：Fig.3G WT on SS (n=77) vs Fig.6C WT on SS (n=94, 偏黄白平衡) — 确为同一线虫明场图像(380内点)并带黄色色偏，但两图标签均为同一条件WT on SS；属未披露同条件代表图复用/批次n不一致，保守降级为🟠
- **`#12` `10.1002/hep.32538`**（*Hepatology* 2023, PMID `35460276`）：Fig.5B Fabp1^ΔIE (15周HFD, n=7-8) vs Fig.6A Fabp1^ΔIE Vehicle (16周HFD, n=5) — 确为同一Oil Red O视野(317内点, ECC NCC=0.953)，但因两组均属Fabp1^ΔIE HFD无药物干预对照，保守降级为🟠待原始数据核查
- **`#23` `10.1038/s41423-019-0313-2`**（*Cellular & Molecular Immunology* 2020, PMID `31649305`）：Fig.6i Day 1 Col 1 (Con) vs Col 4 (IgG) 单细胞克隆球 — 虽边缘光环及纹理匹配高(66内点, NCC=0.986)，但属低纹理极小单克隆视野且为Con vs IgG，维持独立复核建议降级为🟠
- **`#25` `10.1016/j.apsb.2018.11.004`**（*Acta Pharmaceutica Sinica B* 2019, PMID `31193776`）：Fig.3A Ctrl vs Fig.5F Ctrl (肝切片TUNEL染色) — 确为同一肝组织切片视野且比例尺一致，但两图标签均为Ctrl（同模型对照组），属未披露共享对照可能，保守降级为🟠
- **`#36` `10.18632/oncotarget.9709`**（*Oncotarget* 2016, PMID `27270316`）：Fig.1A T/H/H-B16F0 control vs Fig.7D uninoculated control (旋转270°) — 确为同一肺H&E切片旋转270°(349内点)，虽涉及旋转且名义对照不同(T/H/H-B16F0 vs uninoculated)，仍属control标签范畴，保守标🟠

### 5. 📌 核验确认的 8 篇「半修补/无关勘误」（保留 🔴）

- **`#08` `10.1167/iovs.66.4.26`**：`PMC12155654 (fixed Fig.1B DAPI only; missed Fig.2C cross-paper dup)`
- **`#11` `10.1111/cpr.13474`**：`PMC12336448 (fixed Fig.6H only; missed Fig.1I Alp vs Bmp2)`
- **`#13` `10.1371/journal.ppat.1011789`**：`PMC12321135 (Funding statement only; missed Fig.2G vs Fig.3C WB)`
- **`#16` `10.1038/s41392-023-01634-x`**：`10.1038/s41392-023-01698-9 (fixed Fig.5f/7e only; missed Fig.1 VB vs Fig.5)`
- **`#19` `10.1002/advs.202101957`**：`PMC9069187 (fixed Fig.4g Imatinib only; missed Fig.1e vs Fig.1f)`
- **`#28` `10.1038/s41419-019-1631-0`**：`10.1038/s41419-019-1865-x (fixed Fig.6H only; missed Fig.3C/3D FACS)`
- **`#30` `10.1186/s13046-018-1003-0`**：`10.1186/s13046-019-1168-1 (author order/affiliation only; missed Fig.4/5)`
- **`#31` `10.7150/thno.30726`**：`PMC10334840 (fixed Fig.6A Ki67 only; missed Fig.6A PCNA)`

## 三、全部 39 篇视觉图像 L1 逐篇裁决总表

| # | DOI | PMID | 期刊 | 年份 | 期刊状态 | 裁决 | 核验后图号 | 证据图 | 核心依据 |
|---:|---|---|---|---:|---|---|---|---|---|
| 1 | `10.5114/aoms.2020.98425` | `42305299` | Archives of Medical Sc | 2026 | CLEAN | 🔴 | Fig.11 PI3K (siLINC+EGFR) vs Fig.12 AKT (NC); Fig.14 MMP-2 (siLINC) vs Fig.15 MMP-9 (siLINC); Fig.12 NC vs BL; Fig.14 BL vs NC | YES | 无损PDF证实6处IHC局部重叠；含同蛋白内不同处理组(NC vs BL)重叠(145/146, 80/84内点)，排除单纯连续切片解释，期刊无勘误/撤稿 |
| 2 | `10.3324/haematol.2025.287676` | `40820810` | Haematologica | 2026 | CLEAN | 🔴 | Fig.5D vs Fig.6D DMOG+Vehicle (1.102x重裁+#重标); Fig.5F DMOG+mKLF4 vs Fig.6F DMOG+Pravastatin KM曲线 | YES | 虽Fig.5D/6D均为DMOG+Vehicle，但存在1.102倍重裁及#号重标；更关键的是Fig.5F与6F两种完全不同疗法(质粒vs普伐他汀)的KM生存曲线100%阶梯重合 |
| 3 | `10.1038/s41388-026-03753-5` | `41946996` | Oncogene | 2026 | CLEAN | 🔴 | Fig.7H (MCF7) vs Fig.7I (BT-474) 全部6条Co-IP/Input WB条带 | YES | 作者官方MOESM1_ESM.docx原始扫描证实BT-474位于第5-8泳道且条带明显不同，但正式发表Fig.7I误贴了Fig.7H MCF7第1-4泳道 |
| 4 | `10.1073/pnas.2504976123` | `41984833` | Proc Natl Acad Sci U S | 2026 | CLEAN | 🔴 | Fig.1P N/P 10:1 vs 5:1 (eGFP荧光视野) | YES | 79.7%视野平移重叠(184/192内点, Raw-NCC=0.940)并伴1.44倍亮度增益及比例尺偏移，图1Q/R却据此宣称****P<0.0001 |
| 5 | `10.1016/j.redox.2026.104250` | `42251786` | Redox Biology | 2026 | CLEAN | 🔴 | Fig.4G Fenofibrate 0 μM vs 5 μM (转置荧光视野) | YES | 不同药物浓度组经转置复用同一荧光视野(164/172内点, 误差0.48px, Green-NCC=0.9573)，右侧柱图宣称***差异 |
| 6 | `10.1038/s41392-026-02641-4` | `42045172` | Signal Transduction an | 2026 | CLEAN | 🔴 | Fig.7d 第7列第2行 (GPR34a+Surufatinib Last test) vs 第8列第1行 (GPR34a+Chemo+Surufatinib Day 0) | YES | 正交胰腺肿瘤超声图像在不同治疗组与不同时间点像素级重合，叠加图肿瘤边界及周围解剖完全一致 |
| 7 | `10.2337/db24-0701` | `39854218` | Diabetes | 2025 | CLEAN | 🟠 | Fig.4K NC vs Fig.5H NC mimics (管形成图像) | YES | 两图文字标签均为阴性对照(NC / NC mimics)，存在未披露共享对照可能；但柱图定量(~55 vs ~22 mm/mm², ~48 vs ~180 tubes)矛盾，保守降级为🟠待原始数据核查 |
| 8 | `10.1167/iovs.66.4.26` | `40214644` | Investigative Ophthalm | 2025 | CORRECTION | 🔴 | Fig.2C Scr siRNA (IOVS 2025) vs Fig.7F M3 OE (MedComm 2024) | YES | 跨论文将主动过表达组(M3 OE)荧光视野复用为阴性对照(Scr siRNA)；2025勘误PMC12155654仅修正Fig.1B DAPI，未修复Fig.2C（半修补勘误） |
| 9 | `10.7554/elife.104028` | `41042602` | eLife | 2025 | CLEAN | 🟠 | Fig.3G WT on SS (n=77) vs Fig.6C WT on SS (n=94, 偏黄白平衡) | YES | 确为同一线虫明场图像(380内点)并带黄色色偏，但两图标签均为同一条件WT on SS；属未披露同条件代表图复用/批次n不一致，保守降级为🟠 |
| 10 | `10.1002/mco2.728` | `39372388` | MedComm | 2024 | CLEAN | 🔴 | Fig.7F M3 OE (MedComm 2024) vs Fig.2C Scr siRNA (IOVS 2025) | YES | 跨论文配对确认：约40-50个细胞核EdU/DAPI位置完全重合(Bio-HP-NCC=0.9282, Scale=1.79x)，MedComm本身无勘误 |
| 11 | `10.1111/cpr.13474` | `37051760` | Cell Proliferation | 2023 | CORRECTION | 🔴 | Fig.1I Alp vs Bmp2 (5/6柱高与误差棒像素一致) | YES | 300-DPI无损PDF证实两独立基因柱状图5/6柱完全一致；2025勘误PMC12336448仅修正Fig.6H，未涉及Fig.1I（半修补勘误） |
| 12 | `10.1002/hep.32538` | `35460276` | Hepatology | 2023 | CLEAN | 🟠 | Fig.5B Fabp1^ΔIE (15周HFD, n=7-8) vs Fig.6A Fabp1^ΔIE Vehicle (16周HFD, n=5) | YES | 确为同一Oil Red O视野(317内点, ECC NCC=0.953)，但因两组均属Fabp1^ΔIE HFD无药物干预对照，保守降级为🟠待原始数据核查 |
| 13 | `10.1371/journal.ppat.1011789` | `37948454` | PLoS Pathog | 2023 | CORRECTION | 🔴 | Fig.2G (Spike WT/R685A) vs Fig.3C (siCONTROL/siFURIN) | YES | 同一4泳道WB条带及背景污迹跨遗传突变与siRNA敲低复用(248内点, NCC=0.9817)；2025更正PMC12321135仅补基金号，未修正图片 |
| 14 | `10.1016/j.redox.2023.102952` | `37944384` | Redox Biology | 2023 | CLEAN | 🔴 | Fig.4C (TAM sgRelB+TAM) vs Fig.6C (TAM SN52+TAM) 三通道转置 | YES | CRISPR敲除与肽抑制剂两个独立实验组三通道完全转置重合，且两图50 μm比例尺均呈直立放置 |
| 15 | `10.1038/s41392-023-01313-x` | `36907919` | Signal Transduction an | 2023 | CLEAN | 🔴 | Fig.1b (2K1C+HHcy+RTX) vs Fig.7b (2K1C+HHcy+Fer-1) | YES | 全部5组30个小鼠散点、柱高与误差棒像素级一致(190/246内点, 误差0.20px)，仅x轴标签RTX改为Fer-1，期刊无勘误 |
| 16 | `10.1038/s41392-023-01634-x` | `37816708` | Signal Transduction an | 2023 | CORRECTION | 🔴 | Fig.1 VB (Control) vs Fig.5 (anti-IL5/depletion) 肺组织切片 | YES | 198内点(99.0%)肺泡结构像素级重合；2023勘误10.1038/s41392-023-01698-9仅修Fig.5f与Fig.7e框线，未修复此pair（半修补勘误） |
| 17 | `10.1016/j.aninu.2021.05.004` | `34977370` | Animal Nutrition | 2022 | CLEAN | 🔴 | Fig.5D 6×6免疫荧光网格内两处跨蛋白/跨处理组图像克隆 | YES | 100%像素级重复(Raw-NCC=0.9993)跨越不同目标蛋白及不同药物处理组，期刊无勘误 |
| 18 | `10.1038/s41421-022-00409-y` | `35487885` | Cell Discovery | 2022 | CLEAN | 🔴 | Fig.1f (MASCp6) vs Fig.4i (MASCp6+saline) | YES | 169内点(99%)、约1.2倍裁切放大但两图却标注物理矛盾的相同200 μm比例尺，期刊无勘误 |
| 19 | `10.1002/advs.202101957` | `34310076` | Advanced Science | 2021 | CORRECTION | 🔴 | Fig.1e (ChIP) vs Fig.1f (Re-ChIP) 全部12柱与48散点 | YES | 缩放0.926倍后全部48个随机抖动散点完全重合(465/720内点)；2022勘误PMC9069187仅修Fig.4g Imatinib，未涉及Fig.1e/1f（半修补勘误） |
| 20 | `10.3389/fonc.2021.630706` | `33968730` | Frontiers in Oncology | 2021 | CLEAN | 🔴 | Fig.3A (双基因风险模型OS, p=5.64e-14) vs Fig.6A下图 (声称GEPIA2 HCST DFS) | YES | 原封不动复制KM曲线及22个风险表计数，仅将Y轴Survival probability改为Survival rate，期刊无勘误 |
| 21 | `10.3389/fphar.2021.642480` | `33967776` | Frontiers in Pharmacol | 2021 | CLEAN | 🔴 | Fig.3B (肝脏面积 % of control) vs Fig.3C (GFP荧光强度 % of control) | YES | 300-DPI原始PDF实测5/5柱高及5/5 SD误差棒Δ=0 px(Raw-NCC=0.99024)，两项物理独立指标完全像素级复制，期刊无勘误 |
| 22 | `10.1038/s41467-021-23560-8` | `34140474` | Nature Communications | 2021 | CLEAN | 🔴 | Fig.7a 猫(深红)与狗(橙色)21个箱线图一致; 大鼠与兔20/20 n数一致 | YES | 官方Figure 7.xlsx Source Data数学证伪猫/狗分布迥异及兔真实n完全不同，属明确视觉-数据不符，期刊无勘误 |
| 23 | `10.1038/s41423-019-0313-2` | `31649305` | Cellular & Molecular I | 2020 | CLEAN | 🟠 | Fig.6i Day 1 Col 1 (Con) vs Col 4 (IgG) 单细胞克隆球 | YES | 虽边缘光环及纹理匹配高(66内点, NCC=0.986)，但属低纹理极小单克隆视野且为Con vs IgG，维持独立复核建议降级为🟠 |
| 24 | `10.7150/thno.45434` | `32685014` | Theranostics | 2020 | CLEAN | 🔴 | Fig.6D 上行iNOS/DAPI (MSCs CM) vs 下行CD206/DAPI (PF CM) | YES | 相反M1/M2极化标志物且不同处理组，但DAPI与绿色通道均像素级重合(DAPI NCC=0.9910, Green NCC=0.9802) |
| 25 | `10.1016/j.apsb.2018.11.004` | `31193776` | Acta Pharmaceutica Sin | 2019 | CLEAN | 🟠 | Fig.3A Ctrl vs Fig.5F Ctrl (肝切片TUNEL染色) | YES | 确为同一肝组织切片视野且比例尺一致，但两图标签均为Ctrl（同模型对照组），属未披露共享对照可能，保守降级为🟠 |
| 26 | `10.18632/aging.102240` | `31503007` | Aging (Albany NY) | 2019 | CLEAN | 🔴 | Fig.4I HepG2 vs 补图 SMMC-7721 (另含p20G vs p24G等) | YES | 跨不同细胞系(HepG2 vs SMMC-7721)复用同一细胞染色视野，叠加图细胞分布逐点一致，期刊无勘误 |
| 27 | `10.1038/s41419-019-1437-0` | `30792382` | Cell Death & Disease | 2019 | CORRECTION | 🔵 | Fig.2b (control inhibitor) vs Fig.4b (transwell, 转置) | YES | 虽图像转置复用清晰，但期刊已发表勘误10.1038/s41419-019-2096-x (PMID 31719521)明确替换修正Fig. 4，按红队准则归为🔵 |
| 28 | `10.1038/s41419-019-1631-0` | `31165722` | Cell Death & Disease | 2019 | CORRECTION | 🔴 | Fig.3C (Control) vs Fig.3D (pre-NC+anti-NC) FACS散点图 | YES | FACS散点云及四个象限百分比(8.9%/16.2%/62.2%/19.7%)100%重合；2019勘误10.1038/s41419-019-1865-x仅修Fig.6H，未修Fig.3（半修补勘误） |
| 29 | `10.1038/s41419-019-1519-z` | `30911072` | Cell Death Dis | 2019 | CLEAN | 🔴 | Fig.2C (A549 shNC) vs Fig.6C (A549 d:shTAZ-pEX3-AREG) Transwell | YES | 同一A549迁移视野平移约60%重叠(159内点)且独立贴上两个直立200 μm比例尺，期刊无勘误 |
| 30 | `10.1186/s13046-018-1003-0` | `30616627` | Journal of Experimenta | 2019 | CORRECTION | 🔴 | Fig.4 TANs vs TANs+IgG (62°, 224内点); Fig.4 MKN45 vs MKN74 (96内点); Fig.4 TANs+IgG vs Fig.5 TANs+DMSO (25°) | YES | 3处跨细胞系/跨处理组结晶紫旋转/平移重叠无可争议；2019更正10.1186/s13046-019-1168-1仅改作者顺序与单位，未修图 |
| 31 | `10.7150/thno.30726` | `31149039` | Theranostics | 2019 | CORRECTION | 🔴 | Fig.6A PCNA行 (XAV939 vs LL-37+XAV939) | YES | 局部角落明确重叠(46内点=97.9%, OV-NCC=0.956)；2023勘误PMC10334840仅修正Ki67行，漏修PCNA行（半修补勘误） |
| 32 | `10.1038/s41419-018-0860-y` | `30158642` | Cell Death Dis | 2018 | CLEAN | 🔴 | Fig.1d 人类房颤心房 vs Fig.3a 兔ATG7过表达心房 (ATG7 IHC) | YES | 跨物种(人vs兔)复用同一心脏ATG7 IHC切片平移重叠(140内点, NCC=0.8715)，期刊无勘误 |
| 33 | `10.2147/jir.s179814` | `30519072` | Journal of Inflammatio | 2018 | CLEAN | 🔴 | Fig.5C (TNF-α, B group) vs Fig.6C (CD36, B group, 1.195x放大) | YES | 跨蛋白重染色/缩放复用(45内点)，且Fig.6D图注自身笔误写为"CD36 in Figure 5C"形成佐证，期刊无勘误 |
| 34 | `10.1155/2017/9692546` | `29230270` | Oxid Med Cell Longev | 2017 | CLEAN | 🔴 | Fig.2a (NLRP3 KO+BSA, n=5) vs Fig.5c (WT AGEs+NAC, n=6) TUNEL | YES | 跨基因型与处理组复用同一胰岛DAPI/TUNEL视野(380内点覆盖100+细胞核)，期刊无勘误 |
| 35 | `10.7150/thno.19680` | `28819454` | Theranostics | 2017 | CLEAN | 🔴 | Fig.3C 2(Self-assembled) vs 3(Re-dissolved) TEM胶束图像 | YES | 平移并1.17倍放大同一TEM显微图(169内点, Raw=0.9054)，与正文宣称冻干复溶后独立表征相悖，期刊无勘误 |
| 36 | `10.18632/oncotarget.9709` | `27270316` | Oncotarget | 2016 | CLEAN | 🟠 | Fig.1A T/H/H-B16F0 control vs Fig.7D uninoculated control (旋转270°) | YES | 确为同一肺H&E切片旋转270°(349内点)，虽涉及旋转且名义对照不同(T/H/H-B16F0 vs uninoculated)，仍属control标签范畴，保守标🟠 |
| 37 | `10.1111/cas.12632` | `25683165` | Cancer Science | 2015 | CLEAN | 🔴 | Fig.1a Control (左上) vs T/H/H (右上) SA-β-gal染色 | YES | 对照组与实验组旋转180°复用同一视野(316内点, NCC=0.797)，相邻柱图却宣称Control ~3% vs T/H/H ~6% (*P<0.05) |
| 38 | `10.1038/ncomms3508` | `24149070` | Nature Communications | 2013 | CLEAN | 🔴 | Fig.1c PEPCK(-), PEPCK(+), G6Pase(-) 及 Fig.2c 11β-HSD1 四向IHC复用 | YES | 4向平移复用跨越Fasting(-/+)及3种不同蛋白(382内点, 154内点)，期刊无勘误/撤稿 |
| 39 | `10.1038/ncomms2282` | `23250412` | Nature Communications | 2012 | EOC | 🔵 | Fig.1f (Control) vs Fig.5a (Control) 【子图标签已修正: 1e→1f】 | YES | 原PDF p.3/p.6人工核验确认实为Fig.1f Control(非旧报告所写Fig.1e)与Fig.5a Control重叠；且期刊已于2025-08-15发表EoC (10.1038/s41467-025-62941-1) |
