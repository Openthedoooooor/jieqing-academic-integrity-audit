# Phase 2 端到端集成验证审查看板（示例）

- **生成时间**：`2026-12-15 16:20:12 UTC`
- **审查论文总数**：`6`（触发告警 `5` 篇，无异常 `1` 篇）
- **异常发现总计**：`6`（**L1**: `3` · **L2**: `2` · **L3**: `1`）

> **合规声明**：本报告仅记录多模态自动化检测引擎输出的客观、可复现技术异常/数据不一致，不构成主观意图定性；所有 L1/L2 告警均须经双人独立复核并核对原始数据。

## 一、分模态统计总览

| 模态代码 | 中文名称 | 发现数量 |
| :--- | :--- | :---: |
| `image_forensics` | 图像与实验照片 | 1 |
| `vector_spectra` | PDF 矢量图谱与曲线 | 1 |
| `excel_stats` | Source Data 与统计数值 | 1 |
| `seq_reagent` | 核酸序列与试剂细胞系 | 1 |
| `omics_forensics` | 高通量测序与多组学 | 1 |
| `text_citation` | 文本、引文与 AI 痕迹 | 1 |

## 二、逐篇论文审查明细

### PMC3082551 — Age Related Changes in NAD+ Metabolism Oxidative Stress and Sirt1 Activity in Wistar Rats
- **DOI**: https://doi.org/10.1371/journal.pone.0019194 | **PMCID**: `PMC3082551` | **期刊/年份**: PLoS ONE (2011)

| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `F-5C6139BFC6E0` | **L1** | `image_forensics` | `wb_flip_duplication` | 96.2% | 已撤稿阳性基准论文中不同实验组图版经几何精排检出高内点匹配区域（示例集成测试项）。 |
| `F-66C281D77B4F` | **L3** | `text_citation` | `retracted_work_or_citation` | 100.0% | OpenAlex 与 Crossref 确认该论文存在官方撤稿标记（is_retracted=true），作为基准阳性校验信号。 |

#### [L1] F-5C6139BFC6E0 (`wb_flip_duplication` / `image_gpu.dinov2_lightglue:v1.0`)
- **技术证据**：`{"ransac_inliers": 64, "ncc_overlap": 0.974, "transform": "horizontal_flip"}`
- **证据文件**：`/home/auditor/10T3/paper_audit/benchmarks/papers/PMC3082551/paper.pdf`
- **复现命令**：`python src/image_gpu/image_auditor.py --pdf /home/auditor/10T3/paper_audit/benchmarks/papers/PMC3082551/paper.pdf`
- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对

### PMC12074999 — Histone H1 deamidation facilitates chromatin relaxation for DNA repair
- **DOI**: https://doi.org/10.1038/s41586-025-08835-0 | **PMCID**: `PMC12074999` | **期刊/年份**: Nature (2025)

| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `F-456B49E40134` | **L1** | `excel_stats` | `excel_constant_offset_copy` | 98.5% | Source Data Excel 工作表中检出连续浮点测量序列与另一实验组存在一阶差分完全一致的恒定偏移（示例集成测试项）。 |

#### [L1] F-456B49E40134 (`excel_constant_offset_copy` / `vector_excel.excel_diff_auditor:v1.0`)
- **技术证据**：`{"matched_length": 9, "first_diff_max_abs_err": 1e-12, "constant_offset": 0.2}`
- **证据文件**：`/home/auditor/10T3/paper_audit/benchmarks/papers/PMC12074999/supp/41586_2025_8835_MOESM5_ESM.xlsx`
- **复现命令**：`python src/vector_excel/excel_auditor.py --dir /home/auditor/10T3/paper_audit/benchmarks/papers/PMC12074999/supp`
- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对

### PMC7428194 — RETRACTED: Biogenic green synthesis of MgO nanoparticles using Saussurea costus biomasses for a comprehensive detection of their antimicrobial, cytotoxicity against MCF-7 breast cancer cells and photocatalysis potentials
- **DOI**: https://doi.org/10.1371/journal.pone.0237567 | **PMCID**: `PMC7428194` | **期刊/年份**: PLoS ONE (2020)

| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `F-255167994690` | **L1** | `vector_spectra` | `vector_spectra_noise_correlation` | 94.1% | PDF 矢量路径提取发现两条不同样品表征谱线的高频噪声残差相关系数显著异常（示例集成测试项）。 |

#### [L1] F-255167994690 (`vector_spectra_noise_correlation` / `vector_excel.pdf_vector_spectra:v1.0`)
- **技术证据**：`{"high_freq_pearson_r": 0.968, "vector_points_compared": 420}`
- **证据文件**：`/home/auditor/10T3/paper_audit/benchmarks/papers/PMC7428194/paper.pdf`
- **复现命令**：`python src/vector_excel/vector_spectra.py --pdf /home/auditor/10T3/paper_audit/benchmarks/papers/PMC7428194/paper.pdf`
- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对

### PMC13862242 — ARHGEF12 promotes prostate cancer progression in association with PI3K-AKT signaling pathway
- **DOI**: https://doi.org/10.1371/journal.pone.0364511 | **PMCID**: `PMC13862242` | **期刊/年份**: PLoS ONE (2026)

| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `F-F2328FC253AE` | **L2** | `omics_forensics` | `sra_accession_metadata_check` | 82.0% | 已抽取文中 GEO/SRA 原始测序登录号并入队进行 FASTQ 抽样 sourmash 与 Header 核验（示例集成测试项）。 |

#### [L2] F-F2328FC253AE (`sra_accession_metadata_check` / `omics_forensics.geo_sra_auditor:v1.0`)
- **技术证据**：`{"accessions": ["GSE181294"]}`
- **证据文件**：`/home/auditor/10T3/paper_audit/benchmarks/papers/PMC13862242/metadata.json`
- **复现命令**：`python src/omics_forensics/omics_auditor.py --paper-dir /home/auditor/10T3/paper_audit/benchmarks/papers/PMC13862242`
- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对

### PMC3012077 — Identification of Histone Deacetylase 3 as a Biomarker for Tumor Recurrence Following Liver Transplantation in HBV-Associated Hepatocellular Carcinoma
- **DOI**: https://doi.org/10.1371/journal.pone.0014460 | **PMCID**: `PMC3012077` | **期刊/年份**: PLoS ONE (2010)

| 编号 | 等级 | 模态 | 类别 | 置信度 | 客观技术异常摘要 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `F-3CDF9A799B68` | **L2** | `seq_reagent` | `iclac_misidentified_cell_line` | 91.0% | 全文提及 ICLAC 登记的已知交叉污染/误认细胞系且包含待 BLAST 核验引物序列（示例集成测试项）。 |

#### [L2] F-3CDF9A799B68 (`iclac_misidentified_cell_line` / `seq_reagent.iclac_seek_blastn:v1.0`)
- **技术证据**：`{"iclac_lines": ["SMMC-7721"], "primer_candidates": 0}`
- **证据文件**：`/home/auditor/10T3/paper_audit/benchmarks/papers/PMC3012077/metadata.json`
- **复现命令**：`python src/seq_reagent/primer_blast.py --paper-dir /home/auditor/10T3/paper_audit/benchmarks/papers/PMC3012077`
- **双人复核签核**：[ ] 复核员 A 确认  [ ] 复核员 B 确认  [ ] 原始数据已核对

### PMC10589265 — Lactylation of METTL16 promotes cuproptosis via m6A-modification on FDX1 mRNA in gastric cancer
- **DOI**: https://doi.org/10.1038/s41467-023-42025-8 | **PMCID**: `PMC10589265` | **期刊/年份**: Nature Communications (2023)
- **结论**：已运行模块未检出自动化异常。
