# 武汉大学公共卫生学院 缪小平 & 田剑波 课题组三圈层聚类扩展法医审计报告（Team C1）

> **审计时间**：2026-12-16 01:16 ｜ **执行节点**：R2 服务器（只读复用 `retraction_watch.sqlite` 与 `vector_excel`） ｜ **协议**：`cluster_expansion_protocol.json` 三圈层零连坐聚类扩展协议

## 一、核心结论摘要（Executive Summary）

以已验证的 **2 篇 L1 种子论文**（未撤稿 *Nature Communications* 2026 `10.1038/s41467-026-70222-8` 及已撤稿 *Nature Cancer* 2025 `10.1038/s43018-025-01031-z`）为触发点，本团队对 **Ring 1（种子 PI 2016–2026 全履历）**、**Ring 2（核心合作者/校友 2018–2026 独立论文）** 及 **Ring 3（武汉大学公共卫生学院同学院其他课题组 2019–2026 基线）** 实施了严格消歧、全量开放 Source Data 抓取、多模态 Excel/OOXML 法医扫描与**逐单元格人工原始数值核验**，共审阅消歧后研究论文 **2,562 篇**、深度审计开放 Excel 工作簿 **302 个（60 篇论文，含 2 篇种子）** 及 PMC 全文 XML **165 篇**（其中非种子 164 篇）。

### 核心发现（零虚构、零假阳性、零连坐）
1. **Ring 1（缪小平 & 田剑波课题组）新发现 6 篇未撤稿 L1 异常论文（其中 5 篇为缪小平/田剑波通讯作者主导，1 篇为缪小平中间合著）**：
   - 叠加 2 篇种子论文，该课题组 2023–2026 年间具备开放 Source Data 的 **8 篇 Nature 系列 + *Genome Medicine* 主导论文中，高达 7 篇（87.5%！）检出逐格核实 L1 级 Source Data 异常**（仅 `10.1038/s41467-023-43771-5` 通过清洁审查）。
   - **极其震撼的重复手法（同一套“人工整十/整百/小数尾数平移”作案指纹贯穿 4 篇顶刊！）**：
     - **C1-NEW-L1-01（*Nature Immunology* 2024 `10.1038/s41590-024-01945-3`，未撤稿，2026-07-06 勘误后仍残留大量铁证！）**：即便在编辑部 2026 年 7 月发布 Author Correction 修补了 `Fig.7h`/`Fig.7o` 部分数据后，更新后的 `MOESM5_ESM.xlsx` 中 `Fig.7h`（无 IgG，第 7/14/21/28 天）与 `Fig.7m`/`Fig.7l`（+IgG，第 7/13/21 天）之间仍存在 **23 处跨天/跨组完全相同肿瘤体积**（如 Day 14→Day 13、Day 28→Day 21），更在 Day 21 出现 **保留 2–3 位小数尾数的精确整数平移**（`-200`, `+20`, `+300`, `-500`, `+200`）；且 `Fig.7o` 内仍残留 `anti-CCL2`→`RS102895` 的精确 `-3.00000` / `+2.000000` 六位小数平移及 `anti-PD-L1+anti-CCL2`→`anti-PD-L1+RS102895` 的 `+10.000` 平移与完全复制！
     - **C1-NEW-L1-02（*Nature Communications* 2023 `10.1038/s41467-023-41690-z`，未撤稿）**：`Fig.S10e` 双荧光素酶实验第 3 次重复中，原始海肾荧光素酶读数（Renilla）从 `[T] forward NC` (`440773, 405826, 420212`) 到 `[C] reverse NC` (`540773, 605826, 520212`) 被**精确人工叠加 `+100,000` / `+200,000` / `+100,000`（后 5 位数字完全不变！）**，同时跨质粒整块复制 12 格 Firefly 与 9 格 Renilla 六位整数；`Fig.5e` HCT116 组 `CSE1L` 9 格 15 位小数原始 Ct 值被直接粘贴为内参 `GAPDH` 的 Ct 值（且与左侧归一化值完全矛盾）；`Fig.3j` 整张表完全复制 `Fig.3h`。
     - **C1-NEW-L1-03（*Genome Medicine* 2025 `10.1186/s13073-025-01578-7`，未撤稿）**：`Table S20`（MRlap 320 行）存在 **20 对（40 行）完全不同疾病与完全不同代谢物之间的 9–16 位小数整行复制**（如腹主动脉瘤 `AAA|Omega-6-by-Omega-6` 与肝癌 `Liver_cancer|M-VLDL-P` 完全一致），并伴随 210/320 行 `corrected_p == observed_p` 的数学矛盾；且 `Table S23`（全模型）与 `Table S24`（10 折交叉验证）中 **24/28 种疾病 AUC 及 95%CI 精确至 15 位小数完全一致**。
     - **C1-NEW-L1-04（*Nature Communications* 2025 `10.1038/s41467-025-67238-x`，未撤稿）**：`Supplementary Data 14` 中**克罗恩病（Crohn）全部 46/46 行（9 列，15 位小数 Beta/Se/OR/FDR）与溃疡性结肠炎（UC）全部 46 行逐字节 100% 雷同**。
     - **C1-NEW-L1-05（*Nature Communications* 2025 `10.1038/s41467-025-62826-3`，未撤稿）**：`Supplementary Data 15`（`MOESM17`）在全部 **15/15 个脊柱骨髓脂肪部位**中，`LDL_C` 与 `BMI`（15 对）、`WBC` 与 `Hb`（15 对）共计 **30 对（60/215 行 = 27.9%）**的 15 位小数 P 值、OR 与 95%CI 逐字节完全雷同。
     - **C1-NEW-L1-06（*Cell Death & Differentiation* 2026 `10.1038/s41418-026-01838-y`，未撤稿；注：缪小平为中间合作作者，非通讯作者）**：`MOESM6` 中实时细胞增殖曲线（xCELLigence RTCA）包含 **49 段错落起止的硬编码等差直线填充**（最长连续 **70 小时**每小时精确递增 `+0.0234`，方差=0；同板不同孔起止时间各不相同），另存在跨图对照组（`Figs.5/7`、`Figs.S7/S8`）完全复用。
2. **Ring 2（核心合作者/校友独立论文）100% 清洁（0/15 L1）**：排除同名干扰（如武大生科院病毒学朱应、同济医院中西医结合龚静）后，华科同济公卫及武大合作者（邬堂春、何美安、钟荣、常江、朱颖等）独立于缪/田发表的 **15 篇（59 个工作簿）**开放 Excel 论文中 **L1 = 0、L2 = 0，跨论文 Excel 复制块 = 0**，证明问题**高度局限于缪小平/田剑波课题组内部，未向外部合作团队扩散**。
3. **Ring 3（武汉大学公共卫生学院其他课题组基线）L1 检出率 0.0%（0/23 独立课题组）**：严格排除 557 篇“武汉科技大学（WUST）”子串误匹配论文后，武大公卫学院其他课题组 2019–2026 年共 **1,865 篇研究论文**，覆盖 **23 个独立通讯课题组的 23 篇（106 个工作簿）**开放 Excel 论文中 **L1 = 0/23（0.0%）**，仅检出 1 篇 L2 附件误传（*Scientific Reports* 2021 `10.1038/s41598-021-01850-x`，5 个附件误传同一张 GO 富集表）。
4. **统计学聚类检验（Fisher 精确检验）**：
   - Ring 1 非种子新发 L1（**6/20 = 30.0%**） vs Ring 3 同学院基线（**0/23 = 0.0%**）：**p = 0.00636**；
   - Ring 1 仅缪/田通讯主导非种子（**5/19 = 26.3%**） vs Ring 3 基线（**0/23 = 0.0%**）：**p = 0.01367**；
   - Ring 1 含种子全集（**8/22 = 36.4%**） vs Ring 3 基线（**0/23 = 0.0%**）：**p = 0.00148**；
   - Ring 1 非种子（**6/20**） vs Ring 2 + Ring 3 合并基线（**0/38 = 0.0%**）：**p = 0.00096**；
   - Ring 1 2023–2026 缪/田主导 Nature+*Genome Medicine*（**7/8 = 87.5%**） vs Ring 3 基线（**0/23 = 0.0%**）：**p = 3.04e-06**。

---

## 二、三圈层全景统计与清洁分母对照表

| 圈层 | 范围定义（严格消歧后） | 文献总数（研究论文） | RW/PubMed 撤稿 | PubMed 勘误 | 审计 Excel 论文数（工作簿） | **核实 L1 论文** | 核实 L2 论文 | **清洁分母（Excel）** | Excel L1 异常率 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Ring1_SeedPI_NonSeed** | Xiaoping Miao & Jianbo Tian (2016-2026, excl. 2 known seeds & 1 homonym) | 192 | 0 | 6 | 20 (120) | **6** | 0 | 14 / 20 | **30.0%** |
| **Ring1_SeedPI_Full_InclSeeds** | Xiaoping Miao & Jianbo Tian Full Portfolio (2016-2026, incl. 2 proven seeds) | 194 | 1 | 6 | 22 (137) | **8** | 0 | 14 / 22 | **36.36%** |
| **Ring2_CoreCollaborators** | 8 Disambiguated Core Collaborators/Alumni (2018-2026, excl. Miao/Tian & homonyms) | 503 | 0 | 6 | 15 (59) | **0** | 0 | 15 / 15 | **0.0%** |
| **Ring3_SameSchool_OtherLabs** | TRUE Wuhan University School of Public Health Other Labs (2019-2026, excl. Ring1, Ring2 & 557 WUST) | 1865 | 2 | 34 | 23 (106) | **0** | 1 | 22 / 23 | **0.0%** |

> **严谨消歧与排除说明**：
> - **Ring 1**：原始 PubMed 检索 756 篇，剔除 557 篇非公卫/非流行病学同名学者论文 + 1 篇华科生科院生物物理同名 Jianbo Tian（`PMID:26876731`, *Sci Rep* 2016），留存 198 条记录（194 篇研究论文 + 1 撤稿声明 + 3 勘误声明），其中武大/过渡期 73 篇、纯华科同济期 121 篇。
> - **Ring 2**：排除 172 篇非公卫同名干扰（含武大生科院病毒学朱应教授 110 篇、同济医院中西医结合龚静 43 篇等），保留 8 位核心合作者（钟荣、常江、朱颖、邬堂春、何美安、杨汉东、蔡逸旻、胡乃凡）独立发表的 503 篇研究论文。
> - **Ring 3**：严格排除 557 篇被 PubMed 子串误匹配的“武汉科技大学（Wuhan University of Science and Technology）”论文，确保同学院基线 100% 属于**武汉大学公共卫生学院**（1,865 篇研究论文，23 个不同通讯作者课题组的 23 篇开放 Excel 论文）。
> - **附带范围外发现（不计入武大分母）**：在排除的武汉科技大学/华中师范大学合作论文 *Nature Communications* 2023 `10.1038/s41467-023-41765-x`（`MOESM4_ESM.xlsx::Fig. 4b`）中，偶发检出 `MOF-808-Al` 与 `MOF-808` 两组 7,261 行光谱数据逐格完全相同；因其所属院校非武汉大学，按零连坐原则严格剔除出 Ring 3 统计。

---

## 三、逐单元格核实的新发现详细证据档案（Zero-FP Verified）

### C1-NEW-L1-01｜[L1] Nature Immunology (2024) — `10.1038/s41590-024-01945-3`
- **论文标题**：An atlas of genetic effects on cellular composition of the tumor microenvironment
- **作者与定位**：Yimin Cai ... Jianbo Tian*, Xiaoping Miao*（**Miao & Tian Corresponding Authors (WHU + HUST)**）｜**出版状态**：`UNRETRACTED (Author Correction 2026-07-06 failed to resolve these anomalies)` ｜ **PMID**：`39223350`
- **涉事文件与工作表**：`41590_2024_1945_MOESM5_ESM.xlsx` → `Fig.7h; Fig.7l; Fig.7m; Fig.7o`
- **异常类型**：**Cross-Day/Cross-Group Tumor Volume Duplication + Exact Round-Integer Offset Fabrication (-200/+20/+300/-500/-3/+2/+10) Surviving July 2026 Correction**
- **精确单元格坐标**：`Fig.7h!C4:F19 vs Fig.7m!B3:P10 & Fig.7l!B6:O10; Fig.7o!L3:M3 vs V3:W3 & R5,U5 vs AB5,AE5`
- **原始数值逐格核验**：Even in the 2026-06-29 patched workbook: (1) 23 exact cross-panel tumor volume matches across DIFFERENT treatments & DIFFERENT days: Fig.7h Control Day 7 (85.425,90.3375,99.54,100.62,120.4) == Fig.7m Control+IgG Day 7 permuted; Fig.7h Control Day 14 (449.616,516.375,577.269,908.685) == Fig.7m Control+IgG Day 13; Fig.7h shControl Day 28 F16 (2765.38) == Fig.7l shControl+IgG Day 21 B10 (2765.38); Fig.7h Control Day 28 F6 (2784.301) == Fig.7h shControl Day 28 F17 (2784.301). (2) Exact manual round-integer offsets preserving 2-3 decimal tails on Day 21: Fig.7h!E4 (1460.672) -> Fig.7m!E10 (1260.672, exact -200); Fig.7h!E6 (1773.78) -> Fig.7m!F10 (1793.78, exact +20); Fig.7h!E8 (1974.048) -> Fig.7m!B10 (2274.048, exact +300); Fig.7h!E9 (2285.276) -> Fig.7m!P10 & T10 (1785.276, exact -500, and P10==T10 across CCL2+IgG vs CCL2+anti-PD-L1!); Fig.7h!E19 (573.362) -> Fig.7l!O10 (773.362, exact +200). (3) Unpatched offsets inside Fig.7o: L3 (18.91812) -> V3 (15.91812, exact -3.00000); M3 (8.501376) -> W3 (10.501376, exact +2.000000); R5 (79.365) -> AB5 (89.365, exact +10.000); U5 (149.058) == AE5 (149.058).

### C1-NEW-L1-02｜[L1] Nature Communications (2023) — `10.1038/s41467-023-41690-z`
- **论文标题**：Genome-wide enhancer-gene regulatory maps link causal variants to target genes underlying human cancer risk
- **作者与定位**：Pingting Ying ... Jianbo Tian*, Xiaoping Miao*（**Miao & Tian Corresponding Authors (WHU + HUST)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`37749139`
- **涉事文件与工作表**：`41467_2023_41690_MOESM11_ESM.xlsx` → `Fig.S10e; Fig.5e; Fig.3h & Fig.3j`
- **异常类型**：**Raw Luminometer +100,000/+200,000 Digit-Offset Fabrication + Cross-Plasmid Exact Duplication + qPCR GAPDH-in-CSE1L Ct Overwrite + Duplicated Fig.3h/3j Sheet**
- **精确单元格坐标**：`Fig.S10e!H38:H40 vs L38:L40, D25:D27 vs L25:L27, I25:K27 vs M25:O27, I38:K40 vs M38:O40, I12:K14 vs M12:O14; Fig.5e!AB21:AB29 vs AN21:AN29; Fig.3h!C6:G12 vs Fig.3j!C6:G12`
- **原始数值逐格核验**：(1) Fig.S10e Exp 3 Renilla raw counts: [T] forward NC H38:H40 (440773, 405826, 420212) -> [C] reverse NC L38:L40 (540773, 605826, 520212): exact +100,000, +200,000, +100,000 preserving all 5 trailing digits! Plus ALL 9 Firefly counts I25:K27 == M25:O27 (193123,150616,126113...), ALL 3 Firefly NC counts D25:D27 == L25:L27 (212945,221452,205816), ALL 9 Renilla counts I38:K40 == M38:O40, and ALL 9 normalized ratios I12:K14 == M12:O14 (1.2263133925873042,1.2264794081774857,1.341248109919366...). (2) Fig.5e HCT116 qPCR raw Ct: CSE1L|NC|TT AB21:AB29 (16.527929306030273, 16.35238265991211, 16.666128158569336...) == GAPDH|NC|TT AN21:AN29 across all 9 replicates (15-digit IEEE match), contradicting normalized col I21:I29 (0.2010777488680364, 0.1545078239943492, 0.22946235955626437...). (3) Fig.3j!C6:G12 (28 fifteen-digit enrichment stats) is 100% verbatim copy of Fig.3h!C6:G12.

### C1-NEW-L1-03｜[L1] Genome Medicine (2025) — `10.1186/s13073-025-01578-7`
- **论文标题**：Genetic atlas of plasma metabolome across 40 human common diseases: mapping causal metabolites to disease risk
- **作者与定位**：Yanmin Li ... Jianbo Tian*, Xiaoping Miao*（**Miao & Tian Corresponding Authors (WHU + HUST)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`41402904`
- **涉事文件与工作表**：`13073_2025_1578_MOESM2_ESM.xlsx` → `Table S20; Table S23 & Table S24`
- **异常类型**：**20 Cross-Disease/Cross-Metabolite Exact 9-to-16-Digit Row Duplications + Mathematically Impossible SE/P-Value Invariance + 24/28 Identical Full-Model vs 10-Fold CV AUCs**
- **精确单元格坐标**：`Table S20!C5:I5 vs C168:I168 (and 19 other pairs across R3:R322); Table S23!G3:I30 vs Table S24!B3:D30`
- **原始数值逐格核验**：(1) Table S20 (MRlap, 320 rows): 20 distinct pairs (40 rows) of completely unrelated diseases & metabolites share identical 9-to-16-digit MRlap statistics (e.g. R5 AAA|Omega-6-by-Omega-6 [obs=-0.029251653, se=0.010068257, cor=-0.042955574] == R168 Liver_cancer|M-VLDL-P [obs=-0.0292516529202549, se=0.0100682567004922, cor=-0.0429555739668481]; R257 Renal_disease|M-VLDL-CE == R264 Renal_disease|XS-VLDL-CE-pct; plus AAA/Kidney_cancer, Asthma/Dementia, Breast_cancer/Stomach_cancer, Cervix_cancer/Thyroid_cancer, etc.), with systematic 9-digit vs 16-digit copy asymmetry. Furthermore, 210/320 rows have corrected_p == observed_p & corrected_se == observed_se despite large shifts in beta (e.g. R257 beta 0.8423 -> 7.3015) and 168/320 rows have p_difference=0.999. (2) Table S23 (Full PRS) vs Table S24 (10-Fold CV): 24/28 diseases have 15-digit identical AUC & 95% CI (e.g. AAA 0.500273428165183 == 0.500273428165183; Asthma 0.605630057849331 == 0.605630057849331).

### C1-NEW-L1-04｜[L1] Nature Communications (2025) — `10.1038/s41467-025-67238-x`
- **论文标题**：Genetic profiling of the circulating proteome in common diseases suggests causal proteins and improves risk prediction
- **作者与定位**：Qianying Ma ... Jianbo Tian*, Xiaoping Miao*（**Miao & Tian Corresponding Authors (WHU + HUST)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`41402344`
- **涉事文件与工作表**：`41467_2025_67238_MOESM16_ESM.xlsx` → `Supplementary Data 14`
- **异常类型**：**Wholesale 46/46-Row (100%) Bit-for-Bit Duplication of Ulcerative Colitis MR Results into Crohn's Disease**
- **精确单元格坐标**：`Supplementary Data 14!C362:K407 (UC) == C413:K458 (Crohn)`
- **原始数值逐格核验**：All 46 rows of Crohn's disease (R413:R458) are 100% bit-for-bit identical across all 9 columns (Protein, UniProt, Method, Nsnp, 15-digit Beta, Se, OR, 95%CI, FDR) to all 46 rows of Ulcerative Colitis (UC, R362:R407): First row R362 (UC|ADAM15|Beta=0.130078363933509|FDR=2.26618502428965e-06) == R413 (Crohn|ADAM15|Beta=0.130078363933509|FDR=2.26618502428965e-06); Last row R407 (UC|TNFSF11|Beta=-0.796072726000339|FDR=0.000123739376263139) == R458 (Crohn|TNFSF11|Beta=-0.796072726000339|FDR=0.000123739376263139).

### C1-NEW-L1-05｜[L1] Nature Communications (2025) — `10.1038/s41467-025-62826-3`
- **论文标题**：Genetic architecture of bone marrow fat fraction implies its involvement in osteoporosis risk
- **作者与定位**：Zuyou Wu ... Jianbo Tian*, Xiaoping Miao*（**Miao & Tian Corresponding Authors (WHU + HUST)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`40796547`
- **涉事文件与工作表**：`41467_2025_62826_MOESM17_ESM.xlsx` → `Sheet 1 (Supplementary Data 15)`
- **异常类型**：**Systematic 15/15-Region Verbatim Trait Duplication (LDL_C == BMI & WBC == Hb; 60/215 Rows = 27.9%)**
- **精确单元格坐标**：`Sheet 1!C5:F5 vs C11:F11 (Th8 BMI==LDL_C), C12:F12 vs C14:F14 (Th8 Hb==WBC), repeating across all 15 BMFF regions (30 pairs / 60 rows)`
- **原始数值逐格核验**：Across ALL 15/15 skeletal BMFF phenotypes (Th8..Th12, Th, L1..L5, L, etc.), LDL_C is 100% 15-digit identical to BMI (15/15 pairs) and WBC is 100% 15-digit identical to Hb (15/15 pairs) — 30 exact pairs (60/215 rows = 27.9%): e.g. Th8 R5 (Th8|BMI|P=2.94670913732396e-243|OR=4.81329301580049) == R11 (Th8|LDL_C|P=2.94670913732396e-243|OR=4.81329301580049); Th8 R12 (Hb|OR=5.79960932190014) == R14 (WBC|OR=5.79960932190014); L1 R89 (BMI|OR=6.30812810406542) == R95 (LDL_C|OR=6.30812810406542).

### C1-NEW-L1-06｜[L1] Cell Death and Differentiation (2026) — `10.1038/s41418-026-01838-y`
- **论文标题**：The RAB32-USP13 axis facilitates TOM40 mitochondrial localization to promote non-small cell lung cancer progression
- **作者与定位**：Hong-Xu Li ... Xiaoping Miao, Bo Zhong*, Dandan Lin*（**Xiaoping Miao Middle Co-Author (Non-Corresponding; Corr: Bo Zhong & Dandan Lin, WHU)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`42560065`
- **涉事文件与工作表**：`41418_2026_1838_MOESM6_ESM.xlsx` → `Figs.S2; Figs.S7; Figs.S8; Figs.7; Figs.3; Figs.1; Figs.5`
- **异常类型**：**49 Staggered Hardcoded Constant-Step Linear Progressions (up to 70 Consecutive Hours, Zero Variance) in xCELLigence RTCA Proliferation Curves + Cross-Figure Control Reuse**
- **精确单元格坐标**：`Figs.S2!AW9:AW78 (70h step=+0.0234), AO24:AO77 (54h step=+0.0077), AJ29:AJ77 (49h step=+0.0047); Figs.S7!V13:V53 (41h step=+0.0314); Figs.S8!I10:I45 (36h step=+0.0390), B6:B10 (step=+0.0931), C6:C10 (step=+0.1180); Figs.7!B49:B67 (19h step=+0.0150)`
- **原始数值逐格核验**：Hardcoded literal numbers (zero formulas) in xCELLigence RTCA curves show 49 staggered exact constant-step linear progressions starting/ending at DIFFERENT hours across replicate wells on the same plate: Figs.S2!AW9:AW78 increases by EXACTLY +0.0234 every single hour for 70 straight hours (0.0612, 0.0846, 0.108, 0.1314 ... 1.629, 1.6524, 1.6758), while neighboring wells AX9:AX11 == AY9:AY11 (0.0714, 0.0957, 0.1199) then diverge into different linear steps at different rows; Figs.S8!B6:B10 exact +0.0931 (0.3252, 0.4183, 0.5114, 0.6045, 0.6976) & C6:C10 exact +0.1180 (0.3086, 0.4266, 0.5446, 0.6626, 0.7806). Note: Xiaoping Miao is middle co-author (not corresponding; core.xml creator='李洪旭'). Also exact Seahorse/RTCA/JC-1 control reuse between Figs.5/7 and Figs.S7/S8.

### C1-R3-L2-01｜[L2] Scientific Reports (2021) — `10.1038/s41598-021-01850-x`
- **论文标题**：An age stratified analysis of the biomarkers in patients with colorectal cancer
- **作者与定位**：Hui Yao, Chengjie Li, Xiaodong Tan*（**Other Lab in WHU School of Public Health (Xiaodong Tan; Unrelated to Miao/Tian)**）｜**出版状态**：`UNRETRACTED` ｜ **PMID**：`34795382`
- **涉事文件与工作表**：`41598_2021_1850_MOESM{1,3,5,6,8}_ESM.xls` → `Sheet1 (across 5 separate ESM files)`
- **异常类型**：**L2 Editorial/Upload Packaging Defect: 5 Distinct Supplementary .xls Files Contain Identical 125-Row GO Enrichment Table Under Different Legend Headers**
- **精确单元格坐标**：`MOESM1, MOESM3, MOESM5, MOESM6, MOESM8 :: Sheet1!A2:J125 (body MD5=7449101485a6)`
- **原始数值逐格核验**：Five separate supplementary Excel files labeled in Row 1 as completely different analyses (MOESM1: 'Patients in the old and yong group'; MOESM3: 'DEGs between young and old groups'; MOESM5: 'PPI network among age-related DEGs'; MOESM6: 'GO enrichment analysis results'; MOESM8: 'GSEA of all genes between high- and low-risk groups') contain the exact same 125-row GO enrichment table (identical body MD5 7449101485a6). Classified as L2 supplementary packaging/upload error (not L1 numeric fabrication).

---

## 四、被核实为“清洁（CLEAN）”的分母论文清单（零连坐原则）

### 4.1 Ring 1 非种子清洁 Excel 论文（14 / 20 篇未检出 L1/L2 异常）
| 年份 | DOI | 期刊 | 工作簿数 | 核验结论 |
|---:|---|---|---:|---|
| 2025 | `10.1158/0008-5472.can-24-5018` | Cancer research | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2025 | `10.1002/advs.202502008` | Advanced science (Weinheim, Baden-Wurttemberg, Germany) | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2024 | `10.7554/elife.98238` | eLife | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2024 | `10.1097/cm9.0000000000002845` | Chinese medical journal | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2024 | `10.1016/s2666-5247(23)00396-8` | The Lancet. Microbe | 2 | CLEAN（无 L1/L2 Excel 异常） |
| 2024 | `10.1186/s12916-024-03682-8` | BMC medicine | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2024 | `10.1186/s40779-024-00539-2` | Military Medical Research | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2023 | `10.3389/fpubh.2023.1163965` | Frontiers in public health | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2023 | `10.1038/s41467-023-43771-5` | Nature communications | 24 | CLEAN（无 L1/L2 Excel 异常） |
| 2022 | `10.1093/nar/gkab851` | Nucleic acids research | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2022 | `10.1097/cm9.0000000000002180` | Chinese medical journal | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2019 | `10.1093/nar/gky821` | Nucleic acids research | 1 | CLEAN（无 L1/L2 Excel 异常） |
| 2017 | `10.1038/bjc.2016.457` | British journal of cancer | 4 | CLEAN（无 L1/L2 Excel 异常） |
| 2016 | `10.1038/ng.3568` | Nature genetics | 3 | CLEAN（无 L1/L2 Excel 异常） |

### 4.2 Ring 2 核心合作者独立清洁 Excel 论文（15 / 15 篇，100% CLEAN）
| 年份 | DOI | 期刊 | 核心合作者 | 末位作者 | 工作簿数 | 核验结论 |
|---:|---|---|---|---|---:|---|
| 2026 | `10.1038/s41467-026-72578-3` | Nature communications | Tangchun Wu | Haotian Wu | 6 | CLEAN |
| 2025 | `10.1186/s13287-025-04385-4` | Stem cell research & therapy | Rong Zhong | Lijian Shao | 1 | CLEAN |
| 2025 | `10.1007/s10522-025-10372-2` | Biogerontology | Ying Zhu | Bo Li | 1 | CLEAN |
| 2024 | `10.1038/s41388-024-02988-4` | Oncogene | Rong Zhong | Xia Sheng | 1 | CLEAN |
| 2024 | `10.1038/s41467-024-51751-6` | Nature communications | Meian He, Tangchun Wu | Tangchun Wu | 1 | CLEAN |
| 2023 | `10.1038/s41467-023-38196-z` | Nature communications | Tangchun Wu | Qing Lan | 10 | CLEAN |
| 2022 | `10.1038/s41597-022-01679-7` | Scientific data | Ying Zhu | Wei Liu | 1 | CLEAN |
| 2021 | `10.1038/s10038-020-0821-z` | Journal of human genetics | Meian He | Wen-Hua Wei | 1 | CLEAN |
| 2021 | `10.1038/s41380-020-0719-3` | Molecular psychiatry | Meian He, Tangchun Wu | Myriam Fornage | 1 | CLEAN |
| 2021 | `10.1038/s41467-021-24482-1` | Nature communications | Tangchun Wu | Gang Chen | 10 | CLEAN |
| 2020 | `10.1007/s10654-020-00638-z` | European journal of epidemiology | Meian He, Tangchun Wu | Lu Qi | 1 | CLEAN |
| 2019 | `10.1038/s41598-019-44469-9` | Scientific reports | Ying Zhu | Juxiang Yuan | 1 | CLEAN |
| 2019 | `10.1038/s41467-018-08008-w` | Nature communications | Meian He, Tangchun Wu | Ruth J F Loos | 10 | CLEAN |
| 2019 | `10.1038/s41467-019-12958-0` | Nature communications | Meian He, Tangchun Wu | Susan Redline | 12 | CLEAN |
| 2019 | `10.1038/s41588-019-0378-y` | Nature genetics | Meian He, Tangchun Wu | L Adrienne Cupples | 2 | CLEAN |

### 4.3 Ring 3 武汉大学公共卫生学院其他课题组基线 Excel 论文（23 个不同通讯作者课题组，0 篇 L1，1 篇 L2 误传，22 篇完全 CLEAN）
| 年份 | DOI | 期刊 | 末位作者 | 工作簿数 | 核验结论 |
|---:|---|---|---|---:|---|
| 2026 | `10.1038/s41591-025-04042-6` | Nature medicine | Chuansheng Zheng | 3 | CLEAN |
| 2026 | `10.1038/s41598-026-39299-5` | Scientific reports | Jian Xu | 2 | CLEAN |
| 2026 | `10.1038/s41565-026-02266-2` | Nature nanotechnology | Xue Zhou | 5 | CLEAN |
| 2026 | `10.1038/s41467-026-73577-0` | Nature communications | Qian Gao | 3 | CLEAN |
| 2026 | `10.1038/s41421-026-00930-4` | Cell discovery | Xiaocheng Weng | 1 | CLEAN |
| 2026 | `10.1038/s41467-026-76551-y` | Nature communications | Ding-Sheng Jiang | 1 | CLEAN |
| 2026 | `10.1038/s42003-026-10711-0` | Communications biology | Liang-Jun Chen | 7 | CLEAN |
| 2026 | `10.1038/s41380-026-03853-4` | Molecular psychiatry | Ming Li | 1 | CLEAN |
| 2026 | `10.1038/s44161-026-00865-9` | Nature cardiovascular research | Minxian Wang | 10 | CLEAN |
| 2025 | `10.1038/s41467-024-55579-y` | Nature communications | Lan Ye | 16 | CLEAN |
| 2025 | `10.1038/s41467-025-59421-x` | Nature communications | Caoqi Lei | 1 | CLEAN |
| 2025 | `10.1038/s41467-025-58782-7` | Nature communications | Xingjie Hao | 10 | CLEAN |
| 2024 | `10.1038/s41564-024-01801-y` | Nature microbiology | Wei Liu | 10 | CLEAN |
| 2023 | `10.1038/s41589-023-01267-9` | Nature chemical biology | Yugang Wang | 4 | CLEAN |
| 2023 | `10.1038/s41467-023-38617-z` | Nature communications | Xuefeng Chen | 2 | CLEAN |
| 2023 | `10.1038/s41467-023-35947-w` | Nature communications | Jin Liu | 8 | CLEAN |
| 2022 | `10.1038/s41598-022-16682-6` | Scientific reports | Yi Guo | 1 | CLEAN |
| 2021 | `10.1038/s41467-021-25120-6` | Nature communications | Chinese Centers for Disease Control and Prevention (CDC) Etiology of Respiratory Infection Surveillance Study Team | 1 | CLEAN |
| 2021 | `10.1038/s41598-021-92702-1` | Scientific reports | Bo Hang | 2 | CLEAN |
| 2021 | `10.1038/s41467-021-22551-z` | Nature communications | Chinese Centers for Disease Control and Prevention (CDC) Etiology of Diarrhea Surveillance Study Team | 1 | CLEAN |
| 2021 | `10.1038/s41598-021-01850-x` | Scientific reports | Xiaodong Tan | 9 | L2（5 份附件误传同一 GO 表，非数据伪造） |
| 2021 | `10.1038/s41388-021-01976-2` | Oncogene | Jiafu Ji | 1 | CLEAN |
| 2021 | `10.1038/s41598-020-79538-x` | Scientific reports | H Chang | 7 | CLEAN |

---

## 五、PMC 全文统计与组学数据共享合规审计 & 需机构订阅 PDF 清单
- **PMC 全文审计**：共提取并扫描 **164 篇非种子 PMC 全文 XML**（Ring 1: 72, Ring 2: 35, Ring 3: 57；含种子共 165 篇）。
  - 生物医学/遗传流行病学论文未采用心理学 APA `t(df)=..., p=...` 格式，标准 `statcheck` 决策错误 = 0；
  - 公开组学/GWAS 登录号（GEO/SRA/NGDC GSA/dbGaP）合规：Ring 1 有 17 篇提供公开登录号，仅 2 篇提及测序/GWAS 但声明“upon reasonable request”无公开登录号（*Gut* 2017 `10.1136/gutjnl-2015-310612`、*Front Mol Biosci* 2021 `10.3389/fmolb.2021.685410`）；Ring 2 有 1 篇（*CMLS* 2026 `10.1007/s00018-026-06391-y`）；Ring 3 为 0 篇。
- **非 OA 付费墙清单**：已生成 `need_institutional_pdf.csv`（共 **327 篇**，含 Ring 1 无开放 XML/Excel 的 101 篇论文及 Ring 2 核心高影响付费墙论文 226 篇），供后续机构权限补充获取 PDF 与图像查重。
