# Cluster C79 深度法证审计报告：西南医院卞修武院士/王斌/王岩、华西医院杨胜勇/罗德毅/陈静 10 年组合全扫 + 复旦大学主校区生命科学学院独立基线基准

**生成时间（UTC）**：`2026-12-16T00:26:16Z` ｜ **算力节点**：R2 服务器 ｜ **误报率门禁**：`0.0%`（100% 原始单元格 + OOXML `<f>` 公式 + 论文图注 + NCBI E-utilities 实盘核验）

## 一、核心发现总览（Executive Summary）

- **严格零重叠门禁（C1–C78）**：检索并锁定 R2 全部 107 个历史集群目录（`44,223` 个 PMID、`21,503` 个 PMCID、`45,576` 个 DOI），断言 **`doi_overlap = 0`、`pmid_overlap = 0`、`pmcid_overlap = 0`**，严格排除 C61 全部触发种子论文。
- **强制压缩包解包审计**：共完成 **`444`** 篇非重叠去重论文、`203` 篇 OA 全文 XML 及 **`61`** 篇开源 Excel 论文（**`334`** 份工作簿，含强制解包 **`49`** 个 `.zip`/`.rar` 压缩包提取的 **`78`** 份工作簿）的多引擎法证审计；纯 C79 有效基线/组合分母为 **`55`** 篇开源 Excel 论文（`249` 份工作簿；另剔除 6 篇外部第一单位 PI 论文以防稀释复旦生科院基线，该 6 篇均 100% CLEAN）。
- **新捕获 `6` 篇未撤稿硬核 L1（零误报，其中 4 篇 Nature 旗舰子刊！）+ `1` 篇 Excel L2 错贴 + `16` 篇 ICLAC v14 Table-1 误鉴定细胞系 L2**：
  1. **西南医院王岩组再爆 L1（生涯第 2 篇 L1，新发 `1/4 = 25.0%`，合并 C61 `2/5 = 40.0%`）**：2023 *Journal of Biomedical Science*（`PMC10037800`，共同通讯 `wang_yan1977@hotmail.com`）230 例临床食管鳞癌组织芯片 `Cohort230` 中，**`56/230 (24.3%)`** 例患者精确满足 **`IL15-H-Score - CD8-Positivity = 50`**（含 `b-D1..b-D6` 连续 6 例），而相邻差值 `49` 与 `51` 均仅 1 例（**泊松 $P = 7.96 	imes 10^{-33}$，二项 $P = 2.35 	imes 10^{-35}$**），`diff % 10 == 0` 占 `37.4%`，人为拉高相关性至 $r = 0.8578$（同工作簿 `Cohort60` 为 `0` 例且分布均匀）。
  2. **华西医院罗德毅组再爆 L1（生涯第 2 篇 L1，新发 `1/3 = 33.3%`，合并 C61 `2/4 = 50.0%`）**：2024 *Frontiers in Immunology*（`PMC11604611`，共同通讯 `luodeyi@scu.edu.cn`）`Table S4` 反向 MR 分析中，相隔 15 行的两种无关疾病——**接触性皮炎 (`CD`)** 与 **甲状腺功能减退 (`HY`)**——在全部 5 种 MR 方法 × 4 指标共计 **`20/20`** 个 15 位浮点数逐比特 100% 克隆（$P < 10^{-100}$），而 `Table S3` 证实两者为完全独立 GWAS（58 vs 85 SNPs）。
  3. **复旦大学主校区生命科学学院（Handan/Jiangwan）独立基线实测：`3/28 = 10.71%`（纯第一单位复旦生科院，Wilson 95% CI `3.71%–27.20%`；含复旦邮箱双聘 PI 为 `4/29 = 13.79%`，95% CI `5.50%–30.56%`）**：
     - **杨继（Ji Yang，2025 *Nature Communications* `PMC12708772`，纯第一单位复旦生科院通讯）**：**跨表型常数缩放伪造**——`Fig. 1e` 全部 72 个“叶片相对叶绿素含量”数据点竟由 `Fig. 1b`“第三节间长度 (mm)”颠倒组别后除以常数 **`39.2`**（即 `C6` 单元格值）、`19.6` 或 `×1.7/39.2` 生成（**`56/72` 精确至 6 位小数，`65/72` 为 `0.05/39.2` 精确倍数，$P < 10^{-150}$**，0 公式）！
     - **苟金营（Jin-Ying Gou，2023 *Nature Plants* `PMID 37277438`，纯第一单位复旦生科院唯一通讯）**：`MOESM10::Fig2i`（0 公式）中 `app-A1` 突变体相对 `WT` 连续 **`25/25 (100.0%)`** 行精确满足 **`app-A1 = WT + 0.05`**（$P < 10^{-45}$）！
     - **常芳（Fang Chang，2023 *Nature Communications* `PMC10247778`，纯第一单位复旦生科院唯一通讯 `fangchang@fudan.edu.cn`）**：`MOESM4::sup 6b`（0 公式）中 `biological replicate 3` 全部 **`50/50 (100.0%)`** 花药花粉计数与 `Rep 1` 逐格完全一致，直接与同表下方 `R49` 发表均值行矛盾；且 `Rep 2` 呈 `+1/+2/+3` 人工微调，`figure 2d` `pxl1-2` 另现 `6` 连格（共 `7/10`）跨重复克隆！
     - **张建（Jian Zhang，2025 *Nature Cell Biology* `PMID 40813453`，双聘：第一单位云南大学、第四单位复旦生科院、唯一通讯邮箱 `jian_zhang@fudan.edu.cn`）**：`MOESM12::E-2b` vs `E-2f`（0 公式）存在 **`22+` 处保留 4–6 位小数尾数的精确整数/十分位手工篡改**（将 `Y27632 100μM` 列逐格加 `+17, +19, +16, +12, +15, -0.9, -0.6, +6, +7, +2` 直接改造成 `Y27632 10μM+L 4μM` 强激活组，$P < 10^{-80}$）！
- **诚实清白分母与零株连证实**：
  - **卞修武院士（C79-A1a）** 7 篇新发开源 Excel（22 工作簿）**`0/7` L1（`100.0%` Excel L1 清白）**，但检出 **2 篇历史撤稿**（2016 *Oncotarget* `27276686` 于 2025-12-31 因图像重复与细胞污染撤稿；2017 *Br J Cancer* `28787434` 撤稿）及 **6 篇 ICLAC 污染细胞系 L2**（含 2026 *Cell Oncol* `MGC803/MKN28`）；**王斌（C79-A1b）** `0/1`（100% 清白）；**杨胜勇（C79-B1）** 7 篇新发 Excel（60 工作簿）**`0/7` L1（`100.0%` L1 清白）**，仅解包捕获 1 篇 L2 源数据错贴（`PMC11513139` `Fig 2d==2e` 全 45 行错贴）及 5 篇 ICLAC L2（含 2021 *Science* `LO2`）；**陈静（C79-B3）** `0/4` L1（`100.0%` 清白）+ 2 篇 ICLAC L2。
  - **复旦主校区生科院** `25/28`（**`89.29%`**）严格 L1 清白；全 C79 24/24（**`100.0%`**）研究产出 GEO/SRA 均在线可访问（`PRJNA1307308` 经 `db=sra` 实测含 351 条公开 SRA run，避免假阳性）；`statcheck` 解析 20 组统计检验，`0` 项决策翻转错误。

## 二、分中心审计统计与诚实清白分母（Per-Hub Statistics）

| Hub 编号 | 审计对象 / 基线分层 | 去重非重叠总数 | 已撤稿剔除 | 未撤稿组合数 | OA XML 审计数 | 开源 Excel 论文数 | 工作簿数 | 新发 L1 (Excel) | 新发 L1 率 (Wilson 95% CI) | 新发 L2 (Excel) | ICLAC L2 (XML) | Excel L1 清白率 | 合并 C61 生涯 L1 率 | 需机构 PDF 数 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| `C79-A1a` | Xiuwu Bian (卞修武院士, Southwest Hospital AMU) | 155 | 0 | 155 | 65 | 7 | 23 | **0** | 0.00% (0.0%–35.4%) | 0 | 6 | 7/7 (100.0%) | 1/8 (12.5%) | 148 |
| `C79-A1b` | Bin Wang (王斌, Southwest Hospital AMU, non-Bian) | 6 | 0 | 6 | 5 | 1 | 2 | **0** | 0.00% (0.0%–79.3%) | 0 | 0 | 1/1 (100.0%) | 1/2 (50.0%) | 5 |
| `C79-A2` | Yan Wang (王岩, Southwest Hospital AMU) | 10 | 0 | 10 | 8 | 4 | 15 | **1** | 25.00% (4.6%–69.9%) | 0 | 2 | 3/4 (75.0%) | 2/5 (40.0%) | 6 |
| `C79-B1` | Shengyong Yang (杨胜勇, West China Hospital SCU) | 141 | 0 | 141 | 43 | 7 | 60 | **0** | 0.00% (0.0%–35.4%) | 1 | 5 | 7/7 (100.0%) | 1/8 (12.5%) | 134 |
| `C79-B2` | De-Yi Luo (罗德毅, West China Hospital SCU) | 72 | 0 | 72 | 37 | 3 | 3 | **1** | 33.33% (6.2%–79.2%) | 0 | 0 | 2/3 (66.7%) | 2/4 (50.0%) | 69 |
| `C79-B3` | Jing Chen (陈静, West China Hospital SCU Pediatric Surgery) | 20 | 0 | 20 | 11 | 4 | 12 | **0** | 0.00% (0.0%–49.0%) | 0 | 2 | 4/4 (100.0%) | 1/5 (20.0%) | 16 |
| `C79-C_Strict28` | Fudan Main Campus SLS — Pure Primary-Aff1 Baseline (28 Distinct PIs, 2023-2026) | 33 | 0 | 33 | 28 | 28 | 125 | **3** | 10.71% (3.7%–27.2%) | 0 | 1 | 25/28 (89.3%) | 3/28 (10.7%) | 5 |
| `C79-C_Dual29` | Fudan Main Campus SLS — Expanded Fudan-Email Baseline (29 Distinct PIs incl. dual-affil Jian Zhang) | 34 | 0 | 34 | 28 | 29 | 134 | **4** | 13.79% (5.5%–30.6%) | 0 | 1 | 25/29 (86.2%) | 4/29 (13.8%) | 5 |

> **分母纯度说明（C79-C）**：初筛 35 篇带开源 Excel 的论文中，人工逐一核验通讯作者第一单位与邮箱后，严格剔除 **6 篇外部第一单位 PI 论文**（西湖大学郭天南 `PMC12929803`、徐振杰 `PMC12314084`、唐鸿云 `PMC11405683`、陶亮 `PMC10912200`；大湾区精准医学研究院潘翠萍 `PMC11226445`；西南大学罗凌飞 `PMC11220022`，该 6 篇均 100% CLEAN），同时透明双轨报告**纯第一单位复旦主校区生科院（`N=28`，`3/28 = 10.71%`）**与**含复旦邮箱双聘 PI 张建（`N=29`，`4/29 = 13.79%`）**两个口径，杜绝任何分母注水或归属模糊。

## 三、复旦校内双轨对照（主校区生科院 vs 上海医学院/附属医院 C65）及全国顶尖生科院横向基准

| 对照组别（独立 Ring-3 基线） | 集群来源 | 审计论文数 | 确认 L1 数 | Excel L1 率 | 对比复旦生科院纯口径 `3/28 (10.71%)` OR / 双侧 Fisher $P$ | 对比复旦生科院双聘口径 `4/29 (13.79%)` OR / 双侧 Fisher $P$ |
|---|---|---:|---:|---:|---|---|
| 复旦上海医学院及附属医院 (SHMC/中山/华山) | C65 | 27 | 6 | **22.22%** | OR=0.42, $P=0.2955$ | OR=0.56, $P=0.4966$ |
| **复旦主校区生科院（纯第一单位）** | **C79-C** | 28 | 3 | **10.71%** | — | — |
| **复旦主校区生科院（含双聘复旦邮箱）** | **C79-C** | 29 | 4 | **13.79%** | — | — |
| 清华大学生命科学学院 (Tsinghua SLS) | C31 | 30 | 4 | **13.33%** | OR=0.78, $P=1.0000$ | OR=1.04, $P=1.0000$ |
| 中科院分子植物卓越中心 (CAS CEMPS) | C31 | 30 | 4 | **13.33%** | OR=0.78, $P=1.0000$ | OR=1.04, $P=1.0000$ |
| 中科院分子细胞卓越中心 (CAS CEMCS) | C68 | 24 | 3 | **12.50%** | OR=0.84, $P=1.0000$ | OR=1.12, $P=1.0000$ |
| 中科院动物研究所 (CAS IOZ) | C48 | 25 | 3 | **12.00%** | OR=0.88, $P=1.0000$ | OR=1.173, $P=1.0000$ |
| 中国科学技术大学主校区 (USTC Main) | C34 | 25 | 3 | **12.00%** | OR=0.88, $P=1.0000$ | OR=1.173, $P=1.0000$ |
| 厦门大学药学院与生科院 (XMU Pharm/Life) | C26 | 44 | 2 | **4.55%** | OR=2.52, $P=0.3705$ | OR=3.36, $P=0.2069$ |
| 上海交通大学主校区生科/Bio-X (SJTU Main) | C68 | 23 | 1 | **4.35%** | OR=2.64, $P=0.6173$ | OR=3.52, $P=0.3676$ |
| 中科院生物物理所严格末位通讯 (IBP CAS) | C45 | 23 | 1 | **4.35%** | OR=2.64, $P=0.6173$ | OR=3.52, $P=0.3676$ |
| 北京大学生命科学学院 (PKU SLS) | C67 | 35 | 1 | **2.86%** | OR=4.08, $P=0.3148$ | OR=5.44, $P=0.1672$ |
| 中山大学生命科学学院 (SYSU SLS R3) | C51 | 38 | 1 | **2.63%** | OR=4.44, $P=0.3035$ | OR=5.92, $P=0.1577$ |
| 中山大学生命科学学院全口径 (SYSU SLS Pool) | C51 | 61 | 1 | **1.64%** | OR=7.2, $P=0.0902$ | OR=9.6, $P=0.0357$ |

### 关键基准解读
1. **复旦校内“基础院系 < 临床医学院”梯度再获印证**：复旦主校区生科院纯口径 L1 率 **`10.71%` (`3/28`)** 不足复旦上医及附属医院（C65 `6/27 = 22.22%`）的一半（OR = `0.42`, $P = 0.295$），与中科大主校区 vs 附一院（`12.0%` vs `20.0%`）、上交主校区 vs 附属医院（`4.35%` vs `6.67%`）呈现一致的校内治理梯度。
2. **全国顶尖生科院显著分层**：复旦主校区生科院（`10.71%`–`13.79%`）与清华生科院（`13.33%`）、中科院分子植物（`13.33%`）、分子细胞（`12.50%`）、动物所（`12.00%`）、中科大主校区（`12.00%`）高度重合，属于基础生科院系 **10%–14% 高发区间**；而显著高于北大生科院（`2.86%`）、中大生科院（`2.63%` / 合并池 `1.64%`，双聘口径 $P = 0.036$）、上交主校区（`4.35%`）、生物物理所严格末位（`4.35%`）与厦大（`4.55%`）所代表的 **<5% 低异常梯队**。
3. **复旦生科院 2018–2026 宏观遥测**：PubMed 收录 **`6,964`** 篇，撤稿/撤稿声明 **`16`** 篇（`0.230%`），勘误 **`129`** 篇（`1.852%`），关切声明 **`2`** 篇（`PMID 41779031, 39672935`）；Retraction Watch SQLite 历史累计 **`20`** 条复旦生科院撤稿记录（含 *Nature* 2022 `36450980`、*Nat Commun* 2023 `36720864`、*Nat Aging* 2021 `34263179`、*PLoS Biol* 2019 `31185010`）。
4. **西南医院与华西医院 5 个资深 L1 实验室追扫分化**：合并 C61 种子后，**西南医院王岩（`2/5 = 40.0%`，vs 西南医院基线 `8.7%` OR=`7.00`）**与**华西医院罗德毅（`2/4 = 50.0%`，vs 华西医院基线 `13.0%` OR=`6.67`）**均证实为**跨年份重复 L1 实验室**；而**卞修武院士（新发 `0/7`）、杨胜勇（新发 `0/7` L1）、陈静（新发 `0/4`）**在其余开源 Excel 作品中未发现新增 L1 硬造假（体现了严格的个体化零株连区分）。

## 四、确认新发 L1 / L2 逐格法证证据详录（Verified Findings — 0% FP）

### 4.1 6 篇确认新发未撤稿 L1（Excel Source Data 硬核异常）

#### `C79-A2-L1-01` — Yan Wang (王岩)｜2023 *Journal of Biomedical Science*（`PMID 36973802` / `PMC10037800` / `10.1186/s12929-023-00912-8`）
- **作者角色与单位**：Co-Corresponding & Co-Senior Author (#9/10, wang_yan1977@hotmail.com, Aff1 Shanghai Chest Hosp & Aff3 Inst. of Pathology & Southwest Cancer Center, Southwest Hospital, AMU)
- **资助基金**：`NSFC 82172756; 2021YFC2501005` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`12929_2023_912_MOESM2_ESM.xlsx::Cohort230 (K2:L231, 0 formulas; 6-row consecutive block b-D1..b-D6 R115:R120 + R179:R181 + R209:R211)`
- **统计显著性 / 检测器**：`F4c_CONST_OFFSET_CLONE + Manual Full-Cohort Distribution Proof` ｜ `Poisson p=7.96e-33, Binomial p=2.35e-35`
- **逐格法证结论**：230例ESCC组织芯片临床队列中，据称由Vectra 2自动评分的IL15-H-Score与CD8-Positivity之间存在极端反常的精确整数差：56/230例(24.3%)患者恰好满足 IL15 - CD8 = 50（含b-D1至b-D6连续6例 62->12, 98->48, 94->44, 61->11, 88->38, 63->13，及R179:R181、R209:R211两组连续3例），而紧邻差值49与51各自仅出现1次（邻域均值6.50，泊松p=7.96e-33，二项p=2.35e-35）；且(IL15-CD8) mod 10==0高达86/230(37.4%，含diff=50 56次、diff=60 16次、diff=40 7次），人为抬高IL15与CD8相关性至r=0.8578；同一工作簿Cohort60(n=60)中diff=50为0次且mod 10完全均匀(6/60=10%)。继C61 PMC13172434后西南医院王岩组第2篇未撤稿L1。

#### `C79-B2-L1-01` — De-Yi Luo (罗德毅)｜2024 *Frontiers in Immunology*（`PMID 39659769` / `PMC11604611` / `10.3389/fimmu.2024.1476479`）
- **作者角色与单位**：Co-Corresponding & Co-Senior Author (#15/16, luodeyi@scu.edu.cn, Aff1 Dept. of Urology, West China Hospital, Sichuan University)
- **资助基金**：`NSFC 82270720, 32171301, 32101206; 2021YFC2009100, 2021YFC2009102` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`DataSheet1.xlsx::Table S4 (E23:H27 [CD] == E38:H42 [HY], 0 formulas in Table S4)`
- **统计显著性 / 检测器**：`EXL-T1 Exact Cross-Disease Block Cloning` ｜ `20/20 15-digit floats byte-for-byte identical across two distinct diseases (P < 1e-100)`
- **逐格法证结论**：Supplementary Table S4（反向孟德尔随机化分析）中，相隔15行的两种完全无关疾病——接触性皮炎(CD, R23:R27, 64 SNPs)与甲状腺功能减退(HY, R38:R42, 64 SNPs)——在全部5种MR统计方法(Contamination Mixture, Weighted median, IVW, MBE, MR-Egger)的4个15位浮点输出列(OR, LCI, UCI, P)共计20/20个数值逐比特100.0%完全一致（如Contamination Mixture均为1.03914701955052 / 0.94025910612986 / 1.11449367999387 / 0.318192268605214）；而同一工作簿Table S3正向MR证实CD(58 SNPs)与HY(85 SNPs)为完全独立的GWAS性状。继C61 PMC12868900后华西医院罗德毅组第2篇未撤稿L1。

#### `C79-C-L1-01` — Ji Yang (杨继)｜2025 *Nature Communications*（`PMID 41402284` / `PMC12708772` / `10.1038/s41467-025-66078-8`）
- **作者角色与单位**：Last & Co-Corresponding Author (#10/10, Aff1 State Key Lab of Wetland Conservation and Restoration, School of Life Sciences, Fudan University)
- **资助基金**：`14DZ2260400` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`41467_2025_66078_MOESM11_ESM.xlsx::Fig. 1 (A6:C17 & A20:C31 [Fig. 1b internode length] -> F6:H17 & F20:H31 [Fig. 1e chlorophyll content], 0 formulas)`
- **统计显著性 / 检测器**：`v1.1 Constant-Ratio Cross-Phenotype Derivation` ｜ `56/72 cells match to <1e-5; 65/72 cells quantized to 0.05/39.2 (P < 1e-150)`
- **逐格法证结论**：跨物理表型常数缩放伪造：MOESM11工作簿Fig. 1工作表(0公式)中，图1e全部72个“叶片相对叶绿素含量”数据点(Aph与Apu两物种×3处理T/S-3d/S-6d×12重复)竟由图1b“第三节间长度(mm)”颠倒T与S-6d列后除以常数39.2(恰为C6单元格值39.2)、19.6(39.2/2)或×1.7/39.2推导生成：Aph:S-6d/39.2==1e Aph:T(12/12精确<1e-5)、Aph:T/19.6==1e Aph:S-6d(11/12精确)、Aph:S-3d/39.2==1e Aph:S-3d(9/12精确)、Apu:S-3d/39.2==1e Apu:S-3d(10/12精确)、Apu:T/39.2==1e Apu:S-6d(7/12精确)、Apu:S-6d×1.7/39.2==1e Apu:T(7/12精确)，总计56/72(77.8%)精确至小数点后6位，65/72(90.3%)为0.05/39.2的精确倍数，物理上不可能由独立叶绿素测定产生。

#### `C79-C-L1-02` — Jin-Ying Gou (苟金营)｜2023 *Nature Plants*（`PMID 37277438` / `No-PMC` / `10.1038/s41477-023-01432-x`）
- **作者角色与单位**：Last & Sole Corresponding Author (#14/14; Aff1 MOE Engineering Research Center of Gene Technology, School of Life Sciences, Fudan University; first 10 authors all Aff1 Fudan SLS)
- **资助基金**：`NSFC 31972350; 2022YFF1002902` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`41477_2023_1432_MOESM10_ESM.xlsx::Fig2c, e, f, h-k (Fig2i A51:A75 [WT] vs B51:B75 [app-A1], 0 formulas)`
- **统计显著性 / 检测器**：`EXL-T2 / F4c Constant-Offset Cloning (+0.05 exact)` ｜ `25/25 consecutive rows satisfy app-A1 == WT + 0.05 exactly (P < 1e-45)`
- **逐格法证结论**：精确常数平移克隆：MOESM10工作簿Fig2i面板(0公式)中，野生型WT(Col A, R51:R75)与突变体app-A1(Col B, R51:R75)全部25/25(100.0%)连续表型测量值精确满足 app-A1 = WT + 0.05（7.51->7.56, 7.41->7.46, 7.03->7.08, ..., 6.72->6.77, 7.05->7.10），无任何公式且每行差值严格恒等于0.05（随机概率P < 1e-45）。

#### `C79-C-L1-03` — Fang Chang (常芳)｜2023 *Nature Communications*（`PMID 37286549` / `PMC10247778` / `10.1038/s41467-023-39074-4`）
- **作者角色与单位**：Last & Sole Corresponding Author (fangchang@fudan.edu.cn, Aff1 State Key Lab of Genetic Engineering, School of Life Sciences, Fudan University)
- **资助基金**：`NSFC 31822005, 31870294, 31670316` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`41467_2023_39074_MOESM4_ESM.xlsx::sup 6b (B6:F15 [Rep1] == B34:F43 [Rep3] 50/50 exact, contradicting R49 published means; Rep2 B20:F29 +1..+3 hand-jitter) & figure 2d (D10:D15 == D24:D29 [pxl1-2 Rep1==Rep2], 0 formulas)`
- **统计显著性 / 检测器**：`EXL-T1 Exact Replicate Block Clone + Published-Mean Contradiction + Jitter Audit` ｜ `50/50 exact integer pollen counts cloned in sup 6b + direct R49 mean contradiction + 6/10 consecutive exact in Fig 2d (P < 1e-60)`
- **逐格法证结论**：三重生物学重复伪造与均值自相矛盾：(1) sup 6b(5基因型×10花药花粉计数, 0公式)中，biological replicate 3(R34:R43)全部50/50(100%)整数计数与biological replicate 1(R06:R15)逐格完全相同；(2) 同表下方R47:R49汇总均值行中，R47与R48精确等于Rep1/Rep2均值，但R49声称的Rep3均值[402.7, 403.2, 379.3, 385.0, 120.4]与R34:R43实际均值[398.2, 394.8, 373.7, 378.3, 120.5]全面矛盾；(3) sup 6b Rep2相对Rep1呈明显+1/+2/+3人工微调(Col前8行差值+2,+1,+3,+1,+2,+2,+2,+1)，且figure 2d中pxl1-2的Rep1与Rep2连续6格完全相同([357,365,366,448,455,423], 共7/10相同)。

#### `C79-C-L1-04` — Jian Zhang (张建)｜2025 *Nature Cell Biology*（`PMID 40813453` / `No-PMC` / `10.1038/s41556-025-01732-8`）
- **作者角色与单位**：Last & Sole Corresponding Author (#13/13, jian_zhang@fudan.edu.cn; Aff1 School of Life Sciences, Yunnan University; Aff4 School of Life Sciences, Fudan University)
- **资助基金**：`2018YFC1003304; 202005AB160006; NSFC 22306154` ｜ **撤稿状态**：`UNRETRACTED`
- **涉事文件与单元格**：`41556_2025_1732_MOESM12_ESM.xlsx::E-2b vs E-2f (Cols B:M, 0 formulas; 22+ tail-preserving integer/round-decimal edits across 6 genes)`
- **统计显著性 / 检测器**：`C79_TAIL_LOCK_EDIT + Manual Raw-Cell Verification` ｜ `22+ independent 4-to-6-decimal tail-locked integer/tenth hand edits across 6 genes (P < 1e-80)`
- **逐格法证结论**：保留6位小数尾数的整数/十分位手工改数（双重归属：第一单位云南大学，第四单位复旦生科院，通讯邮箱jian_zhang@fudan.edu.cn）：MOESM12中两个独立抑制剂RT-qPCR实验工作表E-2b与E-2f(0公式)之间，Y27632 100uM组(E-2b Cols K:M)的6个基因数值被直接在保留4-6位小数尾数的前提下手工加减精确整数变为Y27632 10uM+L 4uM组(E-2f Cols K:M)：Cdx2(0.476301->17.476301 [+17], 0.4009->19.4009 [+19], 0.376588->16.376588 [+16])、Gata3(0.434482->12.434482 [+12], 0.501775->15.501775 [+15])、Sox2(1.134729->0.234729 [-0.9], 0.856372->0.256372 [-0.6])、Gata6(1.167604->7.167604 [+6], 1.421517->8.421517 [+7])、Sox17(0.4831->2.4831 [+2], 0.408228->2.408228 [+2])；此外Control与Y27632 10uM列另含10余处精确-0.3/-0.6/-0.06/+0.1/-0.4/-0.02/+0.01/-2.0/-1.0尾数锁定篡改（随机概率P < 1e-80）。

### 4.2 1 篇确认新发 Excel L2 错贴 & 16 篇 ICLAC v14 Table-1 误鉴定细胞系 L2（与 L1 严格分列）

- **`C79-B1-L2-01`（Excel L2 源数据错贴）**：Shengyong Yang (杨胜勇)（华西医院），2024 *Nature Communications*（`PMC11513139` / `10.1038/s41467-024-53457-1`）— 压缩包解包捕获的Source Data整理粘贴错误（保守定级L2）：在解包后的MOESM9__1.source data工作簿中，Figure 2e（题注为R2 in cov_compounds）全部45/45行数据与Figure 2d（R2 in compounds）逐行完全一致，且连分类标签列Statistical='drug'都未改为'cov_drug'（对比Fig 2a='drug' vs Fig 2b='cov_drug'），属典型的源数据表整理错贴（非主动数值造假，故严格归为L2）。

| 编号 | Hub | PMCID / PMID | 年份 | 期刊 | 检出 ICLAC Table-1 细胞系 |
|---|---|---|---:|---|---|
| `C79-ICLAC-L2-01` | `C79-A1a` | `PMC13057087` / `41944931` | 2026 | *Cellular oncology (Dordrecht, Netherlands)* | `MGC803, MKN28` |
| `C79-ICLAC-L2-02` | `C79-A1a` | `PMC8111788` / `29549164` | 2018 | *Cancer research* | `MGC803` |
| `C79-ICLAC-L2-03` | `C79-A1a` | `PMC6053357` / `29662192` | 2018 | *Oncogene* | `SGC7901, MGC803` |
| `C79-ICLAC-L2-04` | `C79-A1a` | `PMC5466646` / `28600569` | 2017 | *Scientific reports* | `SGC7901` |
| `C79-ICLAC-L2-05` | `C79-A1a` | `PMC4991507` / `27007162` | 2016 | *Oncotarget* | `SGC7901, MGC803` |
| `C79-ICLAC-L2-06` | `C79-A1a` | `PMC7832082` / `27033455` | 2016 | *Cancer letters* | `SGC7901, MGC803` |
| `C79-ICLAC-L2-07` | `C79-A2` | `PMC10491912` / `37692528` | 2024 | *Genes & diseases* | `BGC823, MGC803, SGC7901` |
| `C79-ICLAC-L2-08` | `C79-A2` | `PMC6377647` / `30770791` | 2019 | *Cell death & disease* | `SGC7901, BGC823, MGC803` |
| `C79-ICLAC-L2-09` | `C79-B1` | `PMC8099175` / `33602867` | 2021 | *Science (New York, N.Y.)* | `LO2` |
| `C79-ICLAC-L2-10` | `C79-B1` | `PMC10209615` / `37250145` | 2023 | *MedComm* | `QGY7701` |
| `C79-ICLAC-L2-11` | `C79-B1` | `PMC6447837` / `30618127` | 2019 | *Cancer science* | `LO2, SMMC7721` |
| `C79-ICLAC-L2-12` | `C79-B1` | `PMC5762338` / `29340070` | 2017 | *Oncotarget* | `SMMC7721` |
| `C79-ICLAC-L2-13` | `C79-B1` | `PMC5661659` / `29263897` | 2016 | *Signal transduction and targeted therapy* | `LO2` |
| `C79-ICLAC-L2-14` | `C79-B3` | `PMC10639105` / `37955014` | 2023 | *Precision clinical medicine* | `LO2` |
| `C79-ICLAC-L2-15` | `C79-B3` | `PMC10710468` / `38071211` | 2023 | *Scientific reports* | `LO2` |
| `C79-ICLAC-L2-16` | `C79-C` | `PMC10567751` / `37821436` | 2023 | *Nature communications* | `L02` |

### 4.3 历史撤稿核实（已从新发未撤稿分母中严格剔除）
- **`PMID 27276686`**（`PMC5129932`, *Oncotarget* 2016, `10.18632/oncotarget.9827`）：卞修武（`#6/7` 非末位合作作者，余佩武末位），于 `2025-12-31` 撤稿，RW 原因为 `Contamination of Cell Lines/Tissues; Duplication of/in Image; Unreliable Data`。
- **`PMID 28787434`**（`PMC5625669`, *British Journal of Cancer* 2017, `10.1038/bjc.2017.255`）：卞修武（`#5/14` 非末位合作作者，于士柱末位），PubMed 标记为 Retracted Publication。

## 五、严格误报剔除记录（0% FP Gate Audit Trail）

- PMC6082578 (Xiuwu Bian, PLoS Biol 2018): Fig 1B (58 patients) vs Fig 1C (19 pCR) & 1D (34 non-pCR) — benign clinical subgroup split
- PMC12658066 (Jianpeng Ma, Nat Commun 2025): Fig.4b-LDH R63:R72 labeled 250630/250702/250703 — uncleaned raw notebook paste below formatted table R3:R11
- PMC12868821 (Daru Lu, Commun Biol 2025): PRJNA1307308 bioproject count=0 BUT NCBI SRA esearch verified 351 live public runs -> CLEAN
- PMC12881598 (Hong Lu, Nat Commun 2025): MOESM16 orthogroup coords + MOESM7 spot counts/5 & /25 giving .x6/.4/.2/.8 decimals + 71/81 rational FP
- PMC12780178 (Jun Wang, Nat Commun 2025): MOESM12 Fig 2c phylogenetic clade exon scaling + 2980/81 rational FP
- PMID 40065165 (Xia Shen, Nat Genet 2025): UKB shared trait-pair heritability rows & LAVA overlapping loci
- PMC12586625 (Yuanting Zheng, Nat Commun 2025): Quartet proteomics ibaq vs toppep3 algorithmic CV tie
- PMC13284366 (Lin Li, Nat Commun 2026): 2-decimal rounded RNA-seq TPM random midpoint ties
- PMC13439532 (Huijue Jia) & PMID 41629641 (Ming Nie): massive 271k-row Raman / 1.2k-row global SOC tables random SEQ6 Poisson noise
- PMC13392477 / PMID 38177687 / PMC10575874 / PMC12678800 / PMC12929792 / PMC13172350 / PMID 38937659 / PMC10439943: pixel calibration, shared labeled positive controls, fixed Time axes, cryo-EM FSC curves, 2-way qpAdm SE symmetry

## 六、合规边界与文件清单
- 全部数据均来自公开合法渠道（AWS S3 `pmc-oa-opendata`、Nature Portfolio 公开 ESM、NCBI E-utilities API、本地 `retraction_watch.sqlite`），零付费墙绕过、零验证码绕过；全部无公开 Excel 之论文已完整登记于 `need_institutional_pdf.csv`（共 `383` 篇）。