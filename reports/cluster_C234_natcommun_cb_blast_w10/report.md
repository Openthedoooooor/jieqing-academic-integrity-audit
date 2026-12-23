# Cluster C234 审计报告：2025–2026 *Nature Communications* / *Communications Biology* 中国通讯 ESM-BLAST 引物审计 (Wave-10)

## 1. 审计概况与零重叠屏障
- **计算节点**：远程服务器 **R1** (`Lu-1`, 48 CPUs, 250G RAM)
- **BLAST 数据库**：复用 `~/audit_M10_blast_w7/db/hm_refseq_rna` + NCBI `Homo_sapiens.gene_info.gz` / `Mus_musculus.gene_info.gz`
- **排除屏障 (`global_exclusion_c234.json`)**：汇集 `M10`、`M19`、`M20`、`M25`、`C209`、`C210`、`C215`、`C221`、`BH-1..12` 等既往队列，共排除 **60,458 DOIs / 53,585 PMIDs / 31,003 PMCIDs**。经 `assert` 校验，本轮 120 篇论文 **0 重叠**。

## 2. 精确分母统计

| 期刊 | `papers_audited` | `papers_with_primers` | 覆盖率 | 提取单元数 | 提取寡核苷酸数 | `L1_papers` | `L2_papers` | 撤稿 | 勘误 (`Erratum in`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| *Nature Communications* | 80 | 44 | 55.00% | 974 | 1,347 | 0 | 0 | 0 | 3 |
| *Communications Biology* | 40 | 22 | 55.00% | 336 | 382 | 0 | 0 | 0 | 0 |
| **合计** | **120** | **66** | **55.00%** | **1,310** | **1,729** | **0** | **0** | **0** | **3** |

- **MOESM 补充文件解析与下载**：从 PMC XML `<media xlink:href="...MOESM...">` 节点提取到 **119/120 篇**含有效 MOESM 链接（已过滤 Transparent Peer Review / Reporting Summary PDF），共 **589** 个链接；实际下载 `.xlsx`/`.docx` **259/259** (100%)、`.pdf` **138/139** (99.3%)。
- **提取渠道分布 (`1,310` 单元)**：`ESM_pdf_layout` 545、`ESM_xlsx` 540、`PMC_XML` 167、`ESM_docx` 56、`PMC_XML_TEXT` 2。
- **检测类型分布 (`1,310` 单元)**：`qPCR` 1,215、`siRNA` 42、`sgRNA` 34、`cloning` 7、`mutagenesis` 7、`bisulfite` 2、`genomic_other` 2、`ChIP` 1。
- **BLAST 比对覆盖**：可测单元 **1,257**（跳过 53 个特殊/基因组实验），`blastn-short`（16 线程）比对 **1,612** 条唯一 oligo（**1,668** 次实例），其中 **1,376/1,612** 返回 RefSeq 命中。

## 3. 核心结论：0 L1 / 0 L2（0.0% 假阳性）
- 本轮 **120 篇** 2025–2026 年中国通讯 *Nature Communications* / *Communications Biology* OA 论文中，**未发现**确认的 **L1** 或 **L2** 引物/siRNA/sgRNA 错靶、错种、嵌合配对或 `F == R` 序列缺陷（`L1_papers = 0`, `L2_papers = 0`）。
- 独立盲扫校验：
  - `F == R` 完全相同引物对：**0**
  - 跨物种错配 (`0 mm` 错误物种，无目标物种 `<=2 mm` 命中)：**0**
  - 嵌合跨基因配对 (`F` 命中 A，`R` 命中不相关 B)：**0**

## 4. 全部 11 条自动化候选的 0.0% FP 人工级排伪记录
| 来源 | 候选数 | 论文/基因 | 排伪原因 |
| :--- | ---: | :--- | :--- |
| `04_blast_and_verify.py` | 5 | `PMC13396667` (`FKBP5`), `PMC13547381` (`RAB28`×2, `CD200`×2) | 脚本 `gene_norm` 正则误删末尾数字（如 `FKBP5→FKBP`）；实际均为 `mm=0/0` 精确命中目标基因 |
| `04_blast_and_verify.py` | 2 | `PMC13547381` (`C1ORF43`×2 → `LTAP1`) | NCBI `Homo_sapiens.gene_info.gz` 确认 `C1orf43` 为 `LTAP1` (`GeneID=25912`) 官方别名，`NM_001098616` `mm=0/0` |
| `04_blast_and_verify.py` | 1 | `PMC13246753` (mouse `MARCH2` → `Marchf2`) | NCBI `Mus_musculus.gene_info.gz` 确认 `March2` 为 `Marchf2` (`GeneID=224703`) 官方更名符号，`NM_145486` `mm=0/0` |
| 独立盲扫 | 1 | `PMC13444121` (`Il1 β` → `IL1B`) | 希腊字母 `β` 解析差异，实际精确命中 `IL1B` |
| 独立盲扫 | 1 | `PMC12824270` (`fgf20 siRNA` → `FGF9`) | **非人/非鼠模式生物**：研究对象为壁虎 (*Gekko japonicus*)，命中人/鼠库属 FGF9/FGF20 亚家族保守基序 |
| 独立盲扫 | 1 | `PMC13066215` (`ACTB`) | 盲扫正则漏匹配 `(ACTB), mRNA`；原始 BLAST 显示双端均 `22/22` (`mm=0/0`) 精确命中 `NM_001101` (`ACTB`) |

## 5. PubMed 撤稿与勘误核查
- 核查 **120/120** 个 PMID：
  - **撤稿 (`retracted`)**：**0**
  - **勘误 (`Erratum in`)**：**3**（`PMID 42020402`、`41813687`、`41587979`，均无引物/oligo 缺陷）
