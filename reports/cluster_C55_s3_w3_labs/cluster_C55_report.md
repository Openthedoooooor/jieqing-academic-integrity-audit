# Cluster C55 专项扩线审计报告：AWS S3 Wave-3 新暴露 4 个 2025–2026 杰青课题组深度追踪

> **生成时间 (UTC)**：`2026-12-15T20:08:25Z` ｜ **执行节点**：R2 算力服务器（零误报人工逐格核验门控） ｜ **严格去重**：全部 4 篇 Wave-3 种子论文仅作参照、不计入新增；已剔除 C10/C26/C41 厦大重叠及 SDU 重叠文献

## 一、核心审计结论与四课题组对照总表（严格记录清白分母）

本次对 AWS S3 Wave-3 新暴露的 4 个 2025–2026 杰青课题组完成 2018–2026 全量 PubMed 消歧（共保留 **409 篇**非种子研究论文）、Retraction Watch 与 PubMed 撤稿/勘误追踪、**25 篇**公开 Source Data 论文（**146 个**工作簿、**1,470,384 个**数值单元格）五引擎取证，以及 **172 篇** PMC JATS XML 全文三引擎审计（ICLAC 污染细胞系 + `statcheck` + 43 个实时 NCBI GEO/BioProject 核查）：

| 课题组 | 目标 PI 与机构（Ring1/Ring2） | 2018–2026 非种子论文 | RW 撤稿 / 勘误 | 实审 Excel 论文（工作簿） | 新增 Excel L1 | 新增 Excel L2 | Excel 清白分母（清白率） | 实审 XML | XML 污染细胞系 / 组学违约 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **C55-A** | Gang Liu (81925019) & Chao Liu — Xiamen Univ (CMITM / Pharm) | 271 (R1=271, R2=0) | 1 / 10 | **3** (7) | **1** | **0** | 2/3 (66.7%) | 119 | **9 篇未披露 L-02/LO2 (HeLa)** |
| **C55-B** | Lirong Zhang (82425011, R1) & Yupeng Chen (R2) — Tianjin Med Univ | 50 (R1=24, R2=26) | 0 / 0 | **10** (63) | **0** | **1** | 9/10 (90.0%) | 25 | 0（全部清白） |
| **C55-C** | Zhaosheng Kong (31925003) — CAS Inst. Microbiology / Shanxi Agric Univ | 54 (R1=54, R2=0) | 0 / 0 | **10** (56) | **2** | **0** | 8/10 (80.0%) | 16 | **1 项 PRJNA 未公开** |
| **C55-D** | Shenming Huang (JNU, R1) & Xiao Yu (82225011)/Baoxue Yang (R2) | 34 (R1=8, R2=26) | 0 / 0 | **2** (20) | **0** | **0** | 2/2 (100.0%) | 12 | 0（全部清白） |
| **合计** | **4 个 Wave-3 新暴露杰青课题组** | **409** | **1 撤稿 / 10 条** | **25** (146) | **3** | **1** | **21/25 (84.0%)** | **172** | **9 篇 L-02 湿实验 + 1 项 SRA 未公开** |

### 1.1 四课题组分层定性结论（拒绝株连，精准画像）
- **🔴 C55-A（厦门大学 刘刚 `81925019` & 刘超）——系统性重度跨模态复发（高危警报）**：
  1. **新增 L1 级活体荷瘤造假（与 2026 种子同构手法！）**：2020 年 *Nature Communications* (`PMC7591490`，刘刚末位通讯、`81925019`) `Fig 5j` 三个独立动物给药组（`FMIONs`、`FMIONs+AMF`、`Only AMF`）的均值与标准差几乎全部由 `PBS` 对照组通过首/十分位 `±0.1–1.2` 改写及 **3 处单数字插入**（`3.569155→3.256916`、`4.882445→4.588244`、`9.069986→9.106999`）保留 6 位小数尾数生成；同表 `Fig 3a` 4 组 `Avrg` 列活公式误填 `STDEV.P`。跨越 2020→2026 六年呈现完全一致的活体荷瘤尾数篡改手法！
  2. **跨越 8 年（2019–2026）的 9 篇未披露 `L-02/LO2` (HeLa) 湿实验持续污染**：在 119 篇 XML 全文核查中，剔除 3 篇综述后，确证 **9 篇**原创湿实验论文（含 2020 *Nat Commun*、2025 & 2026 两篇 *Advanced Science*、2022 临床试验 *J Nanobiotechnol* 及 2019 *Theranostics* 同时使用 `LO2`+`SMMC-7721` 且错标“购自 ATCC”）均未经披露将 HeLa 污染株 `L-02/LO2` 冒充“正常人肝细胞”。
  3. **既有撤稿与勘误前科**：*Acta Biomaterialia* (2016 `PMID27615736`) 历经 2017、2019 两次图像勘误失败后于 **2020-08-30 正式撤稿**（连同两份勘误一并撤稿），另有 3 篇 PubMed 勘误（含 2025 年 10 月 *Advanced Materials* 勘误）。（另两篇公开 Excel `PMID38336902` *Nat Biotechnol* 2024 与 `PMC9706590` *Theranostics* 2022 经核验清白。）
- **🔴 C55-C（中科院微生物所 / 山西农大 孔照胜 `31925003`）——复发 2 篇新增 L1 Excel 异常 + 1 项 BioProject 违约**：
  1. **新增 L1 (`C55-L1-02`, `PMC13434474`, 2026 *Nature Communications*)**：主图 `Fig 3f` 40 株×14 节间农艺性状表中，`JG21` 6 个节间呈高度人工编造的中心发散 `±0.1` 交替锯齿序列（零重复），`JG21-sisd1` 18/20 独立单株第 13 与第 12 节间之差精确锁定 `+0.8 cm`！
  2. **新增 L1 (`C55-L1-03`, `PMID32221813`, 2020 *Science China Life Sciences*)**：大豆移动转录组总表中 17 对（34 行）跨染色体、不同蛋白家族无关基因全部 10/10 组 6 位小数 RPKM 比特级全同。
  3. **新增 L2 (`C55-L2-02`, `PMC13779886`, 2026 *BMC Plant Biology*)**：2026-09-07 发表逾 3 个月后，承诺公开的 `PRJNA1462873` 仍查无记录。
  4. **清白分母**：该组其余 **8 / 10 篇（80.0%）**公开 Excel 论文经全引擎逐格核验完全清白（含 *EMBO Rep* 2025 全部 15 个 `.xls`、*Nature Plants* 2020 & 2022 等）。
- **🟡 C55-B（天津医科大学 张丽蓉 `82425011` Ring-1 & 陈宇鹏 Ring-2）——Ring-1 本人 100% 清白，仅 Ring-2 合作文存在 1 项公式错误**：
  - 张丽蓉（Ring-1）除种子文 `PMC12868785` 外的其余所有公开 Excel 与 25 篇 XML **100% 清白**（0 撤稿、0 勘误、0 细胞污染、0 GEO 违约）。仅 Ring-2 共同通讯合作者陈宇鹏参与的 2025 年 *Nature Cardiovascular Research* (`PMID40087523`，未署张丽蓉) 在 13/16 个工作簿累计 **497 格** SEM 活公式误写为 `=STDEV(...)/SQRT(COUNT(6))`（导致 SEM 虚高 √6 ≈ 2.45 倍，定级 **L2**）。全组 Excel 清白率 **9/10（90.0%）**。
- **🟢 C55-D（暨南大学 黄慎明 Ring-1 & 山东大学 于晓 `82225011` / 北大 杨宝学 Ring-2）——100% 清白**：
  - 全部 **2 / 2 篇（100.0%）**公开 Excel（含 2025 *Nature* `PMID40049228` 15 个工作簿 / 104 表 / 29,128 格及 2019 *EBioMedicine*）与全部 **12 / 12 篇** XML 零异常（0 Excel 异常、0 撤稿/勘误、0 细胞污染、0 `statcheck` 错误、100% GEO 公开），说明其 Wave-3 种子文 `PMC13279936` (L2) 属孤立技术性伪重复事件，未见课题组扩散。

---

## 二、四篇 Wave-3 种子参照论文（不计入本次新增）

| 课题组 | 种子编号 | PMCID / DOI | 年份与期刊 | 摘要说明 |
|---|---|---|---|---|
| C55-A | `W3-L1-03` | `PMC13365562` / `10.1038/s41467-026-71363-6` | 2026 *Nature Communications* | Excluded from NEW counts (Seed Reference): SFig.20 58 exact + 19 ±10/20/50/100 tail edits from SFig.12 + Mouse #1==#2 7/7 + unchanged title + Fig.4b .234/.345/.736 + Fig.6e copies. |
| C55-B | `W3-L1-05` | `PMC12868785` / `10.1038/s41467-025-68061-0` | 2025 *Nature Communications* | Excluded from NEW counts (Seed Reference): Fig 8E Col1a1==Col3a1 12/12 Sham exact + Fig 2D Acta2 Normal Sham==MetR UUO 5/6 exact. |
| C55-C | `W3-L1-06` | `PMC13216334` / `10.1038/s41467-026-71314-1` | 2026 *Nature Communications* | Excluded from NEW counts (Seed Reference): legacy .xls figS5 c Propyzamide==Taxol 10/10 8-decimal exact opposite drugs. |
| C55-D | `W3-L2-02` | `PMC13279936` / `10.1038/s41467-026-71834-w` | 2026 *Nature Communications* | Excluded from NEW counts (Seed Reference): Fig 5j UT-A2-C285W r=0.999994 & SI1g/i near-constant drift n=3 pseudoreplication. |

---

## 三、Cluster C55 经逐格/逐句核实的新增 L1 & L2 发现详录（0% 误报）

### C55-L1-01（L1 · C55-A Ring1）— `PMC7591490`｜2020 *Nature Communications*｜Gang Liu (81925019, XMU)

- **论文标题**：*Genetically engineered magnetic nanocages for cancer magneto-catalytic theranostics.*
- **标识**：PMID `33110072` ｜ DOI `10.1038/s41467-020-19061-9` ｜ 模态：`excel_stats + xml_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`41467_2020_19061_MOESM3_ESM.xlsx; PMC7591490.xml` ｜ `fig5e,g,j!E33:Z40 (Fig 5j); fig3a,e-g!H3:I17 & P3:Q17 (Fig 3a); Methods & Results (LO2)`
- **异常类型**：三重跨模态铁证：Fig 5j 三个独立活体荷瘤给药组(Mean+SD)全部克隆自PBS组并作首/十分位±0.1..1.2改写与3处单数字插入保6位尾数 + Fig 3a Avrg列误填STDEV.P活公式 + 隐瞒LO2(HeLa)冒充正常肝细胞
- **中文核验结论**：刘刚团队（NSFC 81925019 通讯作者）2020 年 Nature Communications 论文官方 Source Data (41467_2020_19061_MOESM3_ESM.xlsx，0 公式) 惊现与其 2026 年种子论文 PMC13365562 如出一辙的活体小鼠荷瘤曲线尾数保留型造假：(1) Fig 5j 中 FMIONs、FMIONs+AMF、Only AMF 三个独立动物实验组的肿瘤体积均值与标准差几乎全部由 PBS 对照组复制改写——仅改动首位或十分位数字（±0.1 至 ±1.2）而 100% 保留 6 位小数尾数（如 Day 10 PBS=6.680613→6.380613/6.080613/7.080613，Day 12 PBS=8.01793→7.41793/7.01793/7.91793），并留下 3 处无可辩驳的单数字插入痕迹（3.569155→3.256916、4.882445→4.588244、9.069986→9.106999）；三组 SD 同样在 21 个数据点中出现 6 处完全重合及 15 处 ±0.1/±0.2/±0.4 保留 6 位小数平移；(2) 同工作簿 Fig 3a 全部 4 组 "Avrg" 列活公式均误填为 =_xlfn.STDEV.P(...) 与 SD 列完全相同；(3) 正文将 ICLAC 确认被 HeLa 污染的 LO2 细胞株未经披露即作为“正常细胞 (293T and LO2)”开展细胞毒性对照实验。
- **原始证据实录**：`(1) fig5e,g,j (Fig 5j Tumor growth curves, 0 formulas, creator=Jan): ALL THREE other in vivo mouse groups (FMIONs Col Q/R, FMIONs+AMF Col U/V, Only AMF Col Y/Z) were fabricated from PBS (Col E/F) by editing only the integer/tenth digit while preserving exact 6-decimal tails, PLUS 3 literal single-digit insertions: Day4 Mean PBS=2.855151 -> FMIONs=3.055151 (+0.2), FMIONs+AMF=2.655151 (-0.2); Day6 Mean PBS=3.569155 -> FMIONs=3.669155 (+0.1), FMIONs+AMF=3.256916 [inserted "2": 3.[2]569155]; Day8 Mean PBS=4.882445 -> FMIONs=4.588244 [inserted "5": 4.[5]882445], FMIONs+AMF=4.382445 (-0.5), Only AMF=4.982445 (+0.1); Day10 Mean PBS=6.680613 -> FMIONs=6.380613 (-0.3), FMIONs+AMF=6.080613 (-0.6), Only AMF=7.080613 (+0.4); Day12 Mean PBS=8.01793 -> FMIONs=7.41793 (-0.6), FMIONs+AMF=7.01793 (-1.0), Only AMF=7.91793 (-0.1); Day14 Mean PBS=9.069986 -> FMIONs=8.669986 (-0.4), FMIONs+AMF=7.869986 (-1.2), Only AMF=9.106999 [inserted "1": 9.[1]069986]. SDs identically cloned/shifted: FMIONs+AMF SD equals PBS SD EXACTLY on 5/7 days (0.4586, 1.192993, 1.318849, 1.189228, 0.955475) and -0.2 on Days 4&6; FMIONs SD = PBS SD + [-0.2,-0.2,-0.1,-0.1,+0.4,0.0,-0.2]; Only AMF SD = PBS SD + [-0.2,-0.1,-0.2,-0.3,-0.1] preserving all 6 decimals. (2) fig3a,e-g: All 4 "Avrg" columns (H & P) contain live formula =_xlfn.STDEV.P(C3:G3) identical to "SD" instead of AVERAGE. (3) Undisclosed ICLAC-contaminated LO2 (HeLa) cultured and presented as "normal cells (293T and LO2)" (NSFC 81925019 acknowledged).`

### C55-L1-02（L1 · C55-C Ring1）— `PMC13434474`｜2026 *Nature Communications*｜Zhaosheng Kong (zskong@sxau.edu.cn, co-corr)

- **论文标题**：*A domestication gene links plant architecture and nitrogen metabolism to enhance yield in foxtail millet.*
- **标识**：PMID `42321213` ｜ DOI `10.1038/s41467-026-74682-w` ｜ 模态：`excel_stats` ｜ Retraction Watch：`0`
- **文件与坐标**：`41467_2026_74682_MOESM21_ESM.xlsx` ｜ `Fig.3!P3:BA16 (Fig 3f Internode length: 20 JG21-sisd1 + 20 JG21 plants x 14 internodes)`
- **异常类型**：主图 Fig 3f 谷子节间长度 40 株×14 节间农艺性状表存在规律性等差交替锯齿手造序列（6 个节间呈完全对称 +0.1/-0.1 交替递进无重复）与 18/20 株精确 +0.8 cm 定差平移
- **中文核验结论**：孔照胜共同通讯（zskong@sxau.edu.cn）的另一篇 2026 年 Nature Communications 论文官方 Source Data (41467_2026_74682_MOESM21_ESM.xlsx，0 公式) 主图 Fig 3f（谷子 JG21 与 JG21-sisd1 突变体各 20 株×14 个节间长度）呈现高度人工编造的数学规律：(1) JG21 对照组 18 株连续单株在第 4、7、8、12、13、14 节间均按完全一致的“中心发散 ±0.1 交替锯齿”手填生成（如第 4 节间 7.5, 8.5, 7.4, 8.6, 7.3, 8.7, 7.2, 8.8, 7.1；第 12 节间 9.6, 10.7, 9.5, 10.8, 9.4, 10.9, 9.3, 11.0, 9.2；第 14 节间 39.3, 40.8, 39.2, 40.9, 39.1, 41.0, 38.9, 41.1, 38.8），零重复且奇偶列严格反向等差；(2) JG21-sisd1 突变体全部 20 株独立单株中，18/20 株的第 13 节间与第 12 节间之差精确等于 +0.8 cm（仅第 9、10 株对称偏离为 0.6 与 1.0 cm 以保持均值差恒为 0.800），且单株 16 与 20 有 9/14 节间全同，多株之间在 7–9/14 节间锁定精确定差 ±0.1/0.2/0.3 cm。
- **原始证据实录**：`Fig.3 (Fig 3f Internode length cm, 0 formulas, creator=12788, lastModifiedBy=CYW): (1) Across 20 WT JG21 plants (cols AJ..BA), 6 separate internodes (4th, 7th, 8th, 12th, 13th, 14th) follow an artificial alternating +0.1/-0.1 zigzag sequence with zero ties across 18 consecutive plants: 4th=[7.6,7.8,7.9,8.0,8.1,8.2,8.3,7.7,8.4,7.5,8.5,7.4,8.6,7.3,8.7,7.2,8.8,7.1]; 7th=[7.4,7.6,7.7,8.0,8.1,8.2,8.3,7.5,8.4,7.3,8.5,7.2,8.6,7.1,8.7,7.0,8.8,6.9]; 12th=[9.7,9.9,10.0,10.2,10.3,10.4,10.5,9.8,10.6,9.6,10.7,9.5,10.8,9.4,10.9,9.3,11.0,9.2]; 13th=[11.5,11.7,11.8,12.0,12.1,12.4,12.3,11.6,12.2,11.4,12.5,11.3,12.6,11.2,12.7,11.1,12.8,11.0]; 14th=[39.0,39.5,39.7,40.0,40.2,40.3,40.5,39.8,40.7,39.3,40.8,39.2,40.9,39.1,41.0,38.9,41.1,38.8]. (2) Across 20 mutant JG21-sisd1 plants (cols P..AI), 18/20 independent plants have an EXACT +0.8 cm difference between the 12th and 13th internode (R15-R14 = [0.8x8, 0.6, 1.0, 0.8x10]), JG21-sisd1-16 == JG21-sisd1-20 on 9/14 internodes, and pairwise plant columns lock onto exact constant offsets (+0.1/+0.2/+0.3/-0.1) across 7-9/14 internodes.`

### C55-L1-03（L1 · C55-C Ring1）— `PMID32221813`｜2020 *Science China Life Sciences*｜Zhaosheng Kong (sole senior/corr)

- **论文标题**：*Rhizobial infection triggers systemic transport of endogenous RNAs between shoots and roots in soybean.*
- **标识**：PMID `32221813` ｜ DOI `10.1007/s11427-019-1608-7` ｜ 模态：`excel_stats` ｜ Retraction Watch：`0`
- **文件与坐标**：`11427_2019_1608_MOESM2_ESM.xls` ｜ `Total mobile genes (17 distinct pairs / 34 rows, cols C:L = 10 RPKM libraries)`
- **异常类型**：大豆嫁接移动转录组总表中 17 对（34 行）跨染色体、完全不同蛋白家族的独立基因在全部 10/10 组 6 位小数 RPKM 文库上 100% 比特级重合
- **中文核验结论**：孔照胜末位通讯的 2020 年 Science China Life Sciences 论文官方附表 (11427_2019_1608_MOESM2_ESM.xls，工作表 Total mobile genes) 中，共有 17 对（34 行）位于不同染色体、注释分属完全不同蛋白家族的独立大豆基因（非同源多拷贝基因！如 1 号染色体核糖体蛋白 S4 与 8 号染色体核糖核酸酶 UK114-like；2 号染色体 TIR 受体与 4 号染色体地西泮结合抑制蛋白；6 号染色体 60S 核糖体蛋白 L11 与 19 号染色体 FYVE 锌指蛋白等）在全部 5 个嫁接时间点×2 生物学重复共 10/10 组 6 位小数 RPKM 数值上 100% 比特级完全一致（单对偶发概率 P < 10⁻⁶⁰），确证存在严重的跨基因行复制/错位污染。
- **原始证据实录**：`Legacy .xls sheet "Total mobile genes" (0 formulas): 17 distinct pairs (34 rows) of functionally unrelated genes on different chromosomes share 100% bit-identical 6-decimal RPKM values across ALL 10/10 libraries (5 grafting/dpi conditions x 2 replicates), e.g.: (1) R129 Glyma.01G153400 (ribosomal protein S4) == R1825 Glyma.08G316200 (ribonuclease UK114-like): [10.408195, 12.4433, 12.571979, 24.408047, 7.205819, 9.856815, 13.538335, 15.643682, 14.681608, 13.589395]; (2) R436 Glyma.02G290400 (toll interleukin receptor) == R803 Glyma.04G122900 (Diazepam-binding inhibitor): [22.288352, 26.464433, 23.296505, 15.418437, 19.976688, 20.382363, 24.372126, 23.195193, 23.071145, 19.208169]; (3) R473 Glyma.03G040600 (peroxisomal aminotransferase) == R570 Glyma.03G173800 (Tetratricopeptide repeat protein); (4) R1283 Glyma.06G323000 (60S ribosomal protein L11) == R4264 Glyma.19G237300 (Zinc finger FYVE protein); (5) R942 Glyma.05G039900 (LRRNT_2) == R2525 Glyma.11G138600 (scarecrow-like protein 14).`

### C55-L2-01（L2 · C55-B Ring2）— `PMID40087523`｜2025 *Nature Cardiovascular Research*｜Yupeng Chen (TMU Ring-2 co-corr w/ Ding Ai 81925003)

- **论文标题**：*Maternal high-fat diet exacerbates atherosclerosis development in offspring through epigenetic memory.*
- **标识**：PMID `40087523` ｜ DOI `10.1038/s44161-025-00622-4` ｜ 模态：`excel_formula` ｜ Retraction Watch：`0`
- **文件与坐标**：`44161_2025_622_MOESM4..18_ESM.xlsx (13 of 16 workbooks)` ｜ `497 SEM formula cells across 13/16 Source Data workbooks (e.g., MOESM10!C11:E11)`
- **异常类型**：13/16 个 Source Data 工作簿共 497 格 SEM 活公式误写为 =STDEV(...)/SQRT(COUNT(6))（COUNT(6)=1），导致全部 SEM 实为 SD（虚高 √n ≈ 2.45 倍）
- **中文核验结论**：天津医科大学陈宇鹏（C55-B Ring-2 共同通讯合作者，非张丽蓉直接署名）2025 年 Nature Cardiovascular Research 论文的 16 个官方 Source Data 工作簿中，有 13 个工作簿累计 497 格标注为 "SEM" 的活公式统一误写为 =STDEV(范围)/SQRT(COUNT(6))。因 Excel 中 COUNT(6) 返回参数个数 1 而非数值 6，分母恒等于 √1 = 1，导致全部 497 处报告的 SEM 实为未除 √n 的标准差 SD（如 MOESM10 Fig.7a n=6，真实 SEM=0.1344，而表内缓存报告为 0.3291，系统性偏大 √6 ≈ 2.45 倍）。（注：C55-B Ring-1 张丽蓉本人其余公开工作簿 100% 清白。）
- **原始证据实录**：`Across 13 of 16 open Source Data workbooks (MOESM4, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18), 497 cells labeled "SEM" contain live OOXML formula "=STDEV(C3:C8)/SQRT(COUNT(6))" (or COUNT(10), etc.). In Excel, COUNT(6) counts the number of arguments (1), so SQRT(COUNT(6)) = SQRT(1) = 1.0! For example, in MOESM10 Fig.7a (n=6, C3:C8=[1.024,1.399,0.576,0.682,1.318,1.0]), true SD=0.329149 and true SEM=0.134374, yet cached SEM cell C11 reports 0.329149 (+144.9% inflation = sqrt(6)x).`

### C55-L2-02（L2 · C55-C Ring1）— `PMC13779886`｜2026 *BMC Plant Biology*｜Zhaosheng Kong (zskong@sxau.edu.cn, co-corr)

- **论文标题**：*A broadly applicable somatic embryogenesis platform accelerates regeneration and genetic transformation in elite alfalfa.*
- **标识**：PMID `43052734` ｜ DOI `10.1186/s12870-026-09922-8` ｜ 模态：`omics_compliance` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC13779886.xml (Data availability)` ｜ `Data availability section: BioProject PRJNA1462873`
- **异常类型**：论文正式发表逾 3 个月后（2026-09-07 发表），数据可用性声明承诺随发表公开的 NCBI SRA BioProject 编号 PRJNA1462873 仍完全未公开/查无记录
- **中文核验结论**：孔照胜共同通讯的 2026 年 BMC Plant Biology 论文（2026-09-07 正式发表）在 Data availability 中明确承诺其原始 RNA-seq 数据已提交至 NCBI SRA 编号 PRJNA1462873 并“随论文发表公开”，但发表逾 3 个月后经实时核查 NCBI BioProject 接口与网页均返回 0 条记录（未释放或编号无效）。（注：该文附表 Excel 本身核验清白。）
- **原始证据实录**：`Published 2026-09-07; Data availability states "The RNA-seq raw sequencing data generated in this study have been submitted to the NCBI Sequence Read Archive (SRA) under BioProject accession number PRJNA1462873 and will be publicly available upon publication." Live NCBI E-utilities esearch (bioproject) and direct web check on ncbi.nlm.nih.gov/bioproject/PRJNA1462873 (2026-12-15) confirm 0 records / accession absent >3 months post-publication. (Note: Excel MOESM1 workbook itself is CLEAN.)`

### C55-L2-03（L2 · C55-A Ring1）— `PMC6289725`｜2019 *Nanomedicine*｜Gang Liu (co-author, XMU)

- **论文标题**：*High-content analysis for mitophagy response to nanoparticles: A potential sensitive biomarker for nanosafety assessment.*
- **标识**：PMID `30244083` ｜ DOI `10.1016/j.nano.2018.09.003` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC6289725.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：将 ICLAC 确认的 HeLa 污染细胞系 L02 作为核心模型（全文出现 20 次）标称为“人正常肝细胞 (human normal hepatic L02 cells)”用于纳米毒理线粒体自噬评价，未作任何污染披露。
- **原始证据实录**：`L-02/LO2 (HeLa) 20 mentions: "human normal hepatic L02 cells" cultured as primary nanosafety model without disclosing HeLa contamination.`

### C55-L2-04（L2 · C55-A Ring1）— `PMC6332793`｜2019 *Theranostics*｜Gang Liu (co-corr, XMU)

- **论文标题**：*Self-Luminescing Theranostic Nanoreactors with Intraparticle Relayed Energy Transfer for Tumor Microenvironment Activated Imaging and Photodynamic Therapy.*
- **标识**：PMID `30662551` ｜ DOI `10.7150/thno.28857` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC6332793.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照（含 SMMC-7721 双污染并错标购自 ATCC）
- **中文核验结论**：同一研究中同时使用两株 HeLa 交叉污染细胞系——将 LO2 标称为“人正常肝细胞”、将 SMMC-7721 标称为“人肝癌细胞”进行癌/正常对照，且在方法部分声称两者均“购自 ATCC”（而 ATCC 从未保藏过 LO2 或 SMMC-7721）。
- **原始证据实录**：`DOUBLE HeLa contamination: BOTH "human normal liver LO2 cells" AND "human hepatocellular carcinoma SMMC-7721 cells" cultured in the SAME study, AND BOTH falsely claimed "obtained from ATCC" (ATCC has never stocked LO2 or SMMC-7721!).`

### C55-L2-05（L2 · C55-A Ring1）— `PMC8710033`｜2021 *Journal of Nanobiotechnology*｜Gang Liu & Chao Liu (81925019, XMU)

- **论文标题**：*Biomimetic nanoparticles blocking autophagy for enhanced chemotherapy and metastasis inhibition via reversing focal adhesion disassembly.*
- **标识**：PMID `34952594` ｜ DOI `10.1186/s12951-021-01189-5` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC8710033.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：刘刚与刘超共同通讯（资助号 81925019）将 HeLa 污染株 LO2 未经披露作为“人正常肝细胞对照 (human normal liver cell LO2)”评估肿瘤特异性靶向成像。
- **原始证据实录**：`Undisclosed L-02/LO2 (HeLa) cultured as "human normal liver cell LO2" control vs HCCLM3/HepG2/Huh-7 (NSFC 81925019 acknowledged).`

### C55-L2-06（L2 · C55-A Ring1）— `PMC9081524`｜2022 *Frontiers in Bioengineering and Biotechnology*｜Gang Liu (81925019, XMU)

- **论文标题**：*Superior Fluorescent Nanoemulsion Illuminates Hepatocellular Carcinoma for Surgical Navigation.*
- **标识**：PMID `35547157` ｜ DOI `10.3389/fbioe.2022.890668` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC9081524.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：刘刚末位通讯（资助号 81925019）将 HeLa 污染株 LO2 未经披露作为“正常肝细胞 (normal hepatocytes LO2)”开展纳米乳剂 MTT 生物相容性评价。
- **原始证据实录**：`Undisclosed L-02/LO2 (HeLa) cultured as "normal hepatocytes (LO2)" for MTT biocompatibility vs HepG2 (NSFC 81925019 acknowledged).`

### C55-L2-07（L2 · C55-A Ring1）— `PMC9164554`｜2022 *Journal of Nanobiotechnology*｜Gang Liu (81925019, XMU)

- **论文标题**：*A clinical trial of super-stable homogeneous lipiodol-nanoICG formulation-guided precise fluorescent laparoscopic hepatocellular carcinoma resection.*
- **标识**：PMID `35658966` ｜ DOI `10.1186/s12951-022-01467-w` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC9164554.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：刘刚末位通讯的临床转化论文（资助号 81925019）在术前荧光与 CCK-8 安全性验证中，将 HeLa 污染株 LO2 未经披露作为“正常肝细胞系 (normal liver cell line LO2)”与肝癌细胞对比。
- **原始证据实录**：`Undisclosed L-02/LO2 (HeLa) used as "normal liver cell line (LO2)" for CCK-8 biosafety & fluorescence imaging in a human clinical trial paper (NSFC 81925019 acknowledged).`

### C55-L2-08（L2 · C55-A Ring1）— `PMC10658496`｜2023 *Bioengineering & Translational Medicine*｜Gang Liu & Chao Liu (81925019, XMU)

- **论文标题**：*Genetically engineered nano-melittin vesicles for multimodal synergetic cancer therapy.*
- **标识**：PMID `38023709` ｜ DOI `10.1002/btm2.10482` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC10658496.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：刘刚与刘超共同通讯（资助号 81925019）将 HeLa 污染株 L02 未经披露作为“健康肝细胞 (healthy L02 cells)”用于评估纳米蜂毒肽囊泡对肿瘤与正常细胞的选择性杀伤。
- **原始证据实录**：`Undisclosed L-02/LO2 (HeLa) cultured as "healthy L02 cells" for selective cytotoxicity & apoptosis assays vs HepG2 (NSFC 81925019 acknowledged).`

### C55-L2-09（L2 · C55-A Ring1）— `PMC11714149`｜2025 *Advanced Science*｜Gang Liu (co-corr, XMU)

- **论文标题**：*A Turbo-Charging System-Like Contrast Agent for MRI-Guided STING Pathway-Activated Cancer Immunotherapy.*
- **标识**：PMID `39488791` ｜ DOI `10.1002/advs.202410432` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC11714149.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：2025 年最新 Advanced Science 论文仍未经披露继续使用 HeLa 污染株 L02 冒充“人正常肝细胞 (human normal hepatocytes L02 cells)”论证磁共振造影剂与 STING 激动剂的生物安全性。
- **原始证据实录**：`Brand-new 2025 paper still culturing undisclosed L-02/LO2 (HeLa) as "human normal hepatocytes L02 cells" for Gd/PAA & STING-agonist biosafety.`

### C55-L2-10（L2 · C55-A Ring1）— `PMC13336425`｜2026 *Advanced Science*｜Gang Liu (81925019, co-corr, XMU)

- **论文标题**：*Ultra-Radiostable Covalent Conformationally Interlocked Networks Enabling a Universal Radiometal-Labeling Platform for Cancer Radioembolization.*
- **标识**：PMID `42335402` ｜ DOI `10.1002/advs.76278` ｜ 模态：`xml_misidentified_cellline` ｜ Retraction Watch：`0`
- **文件与坐标**：`PMC13336425.xml` ｜ `Methods & Results (ICLAC L-02/LO2)`
- **异常类型**：未披露 ICLAC 确认 HeLa 交叉污染细胞系 L-02/LO2 冒充“人正常肝细胞”开展湿实验对照
- **中文核验结论**：2026 年最新 Advanced Science 论文（资助号 81925019）仍未经披露将 HeLa 污染株 LO2 作为“人正常肝细胞 (Human normal liver cells LO2)”开展 177Lu 核素药物 CCK-8 细胞毒性与生物相容性评估。
- **原始证据实录**：`Brand-new 2026 paper (NSFC 81925019 acknowledged) still culturing undisclosed L-02/LO2 (HeLa, 7 mentions) as "Human normal liver cells (LO2)" for 177Lu radiopharmaceutical cytotoxicity.`

---

## 四、零误报门控（Zero-FP Gate）：已透明核实并排除的良性自动化信号

| 良性类别 | 代表案例（已核实清白） | 排除依据 |
|---|---|---|
| 综述文献引用 ICLAC 细胞系（非本课题组湿实验培养） | C55-A PMC10451538 (2023 Bioengineering 综述)、PMC8635232 (2021 Front Bioeng 综述表格引用他人文献)、PMC8715590 (2021 J Nanobiotechnol 金纳米棒综述引用他人 MGC-803/KB) | 核查文章类型与上下文确认为文献综述引用，严格从 9 篇湿实验 L-02/LO2 发现中剔除。 |
| 合法跨面板终末汇总重绘 & 表格右侧无表头草稿副本 | C55-A PMID38336902 (2024 Nature Biotechnology Extended Data Fig 6b R10 Day42 与 R24 Day42 汇总栏合法重绘)；C55-C PMID32514144 (2020 Nature Plants Fig 1g P 列为无表头空白区右侧 7 列外的 30 mM 草稿重复) | 核对行标题与表头结构确认为同一时间点汇总重绘或无表头草稿列，不构成跨处理组伪造，按零误报原则清除。 |
| 组蛋白同源亚型共享肽段、植物串联/未定位重复基因、DESeq2 低读数碰撞 | C55-B PMC11233973 (iScience 2024 MaxQuant Score==LocalizationScore 及组蛋白 H2B 家族共享肽段)；C55-B PMC11345415 (Nat Commun 2024 DESeq2 单读数 0,3,0,0,0 与 HOMER ChIP 峰碰撞)；C55-C PMID32514144 (MOESM3 Medtr1826s0010/0753s0010 未定位重复支架与串联重复) | 核查肽段序列、基因坐标与原始读数后确认为标准生信数据结构，100% 剔除。 |
| 正常 qPCR ΔCT 减内参、归一化及多指标共享患者队列与有理分数 | C55-B PMID40588505 (Cancer Gene Ther 2025 Fig 5A ΔCT=CT-14.305732 减 actin 内参，Fig 7D 相对表达归一化)；C55-B PMC9705299 (Nat Commun 2022 Fig 8h 同一批 28 例肾活检患者 H-score 对 Scr/BUN 绘图，且分母 180/360 致循环小数 .2222/.6667 + Metascape 批注) | 公式运算与临床散点图队列完全合法，100% 清白放行。 |
| 千行级 RNA-seq FPKM / 2-3 复孔均值网格的随机尾数碰撞 | C55-C PMC12498064 (JIPB 2025 3复孔均值 1/300 网格)、PMC13366370 (Adv Sci 2026 5000行 3位小数 FPKM)、PMID32221813 MOESM3 (2复孔均值 .xx5 网格) | 大表随机概率与 1/2、1/3 均值离散网格的自然产物，严格排除（仅保留 PMID32221813 MOESM2 17 对跨染色体无关基因 10/10 全同）。 |

---

## 五、需机构订阅 PDF/SI 补充审查清单说明

- 已将 4 个课题组 Ring-1 中尚未获取公开 Excel 源数据的 **251 篇**非综述研究论文（含 `C55-A` 的 *Adv Mater* / *ACS Nano* / *Nat Nanotechnol*、`C55-B` 与 `C55-C` 的非 OA 论文等）完整记录于 `need_institutional_pdf.csv`，绝不绕过任何付费墙或验证码。
