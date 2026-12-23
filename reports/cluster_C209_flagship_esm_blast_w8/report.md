# Cluster C209: High-Impact Chinese Flagship ESM-BLAST Primer Wave-8 (2024–2026)

## 1. 审计规模与纯净分母
- **执行服务器**: R1（48 CPUs，本地 Human+Mouse RefSeq RNA DB `hm_refseq_rna`，`blastn-short` 16 线程）
- **去重排除库**: 60,094 DOIs / 53,220 PMIDs / 30,688 PMCIDs（严格排除 M10/M19/M20/M25/BH-1..12 及历史旗舰波次，零重叠）
- **`papers_audited`**: **120**（13 本顶刊 2024–2026 中国通讯作者 OA 论文）
- **`papers_with_primers`**: **51**（含任一引物/寡核苷酸表论文；其中可检验转录本寡核苷酸论文 **47** 篇）
- **提取寡核苷酸总单元**: **7,928**（`qPCR`: 7,757, `sgRNA`: 71, `siRNA`: 36, `shRNA`: 7, `ChIP`: 32, `cloning`: 2, `genomic_other`: 23）
- **`total_oligo_pairs_verified`**: **7,800**（独立序列 **7,828** 条，比对实例 **8,011** 次）
- **原始候选**: 12 → **严格过滤假阳性**: 11
- **`L1_papers`**: **1**（占含引物论文 1/51 = 1.96%，占总审计 1/120 = 0.83%）
- **`L2_papers`**: **0**

## 2. 经核实的 L1 确诊序列错配论文（0.0% FP）

### L1-1: `PMC12484660` — *Signal Transduction and Targeted Therapy* (2025)
- **标题**: Inhibition of long interspersed nuclear element-1 by nucleoside reverse transcriptase inhibitors attenuates vascular calcification
- **DOI / PMID / PMCID**: `10.1038/s41392-025-02396-4` / `41027876` / `PMC12484660`
- **通讯作者**: Tingting Zhang（https://ror.org/0064kty71grid.12981.330000 0001 2360 039XCardiology Department, the Eighth Affiliated Hospital, Joint Laboratory of Guangdong-Hong Kong-Macao Universities for Nutritional Metabolism and Precise Prevention）
- **原始来源**: `41392_2025_2396_MOESM1_ESM.pdf` 第 20 页 `Table S4. Primers for q-PCR`
- **宣称靶基因**: `NF-κB`
  - Forward: `ATGTCCGCGTCCCACTAGCA` (20 nt)
  - Reverse: `GCCCCACGCCCTGTTTCTTT` (20 nt)
- **BLAST 实证（完整 20-nt `blastn-short`）**:
  - 精确匹配 **Human `TWIST1`**（`NM_000474`, transcript variant 1, mRNA）：F **0 mm** (`plus`, 907–926) + R **0 mm** (`minus`, 1106–1087) → **200 bp 标准扩增子**
  - 高度匹配 **Mouse `Twist1`**（`NM_011658`）：F **0 mm** (`plus`, 911–930) + R **2 mm** (`minus`, 1109–1091) → **199 bp 扩增子**
  - 对所有 `NFKB1`/`NFKB2`/`RELA`/`RELB`/`REL` 亚基及其小鼠同源基因：**0 命中（<=4 mm）**
- **正文核查**: 全文 XML 中 `TWIST1`/`Twist1` 出现 **0 次**，`NF-κB` 出现 **9 次**
- **勘误/撤稿核查**: PubMed 核验无勘误、无更正、无撤稿（2026-12-21）
- **判定**: **L1 Confirmed Wrong-Gene Primer Pair (`NF-κB` → `TWIST1`, 0/0 mm)**

## 3. 分期刊统计（`per_hub_stats.csv`）

| Journal | Papers Audited | With Primers | Testable Papers | Extracted Units | Verified Pairs | Raw Cands | FP Filtered | L1 | L2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cell Discov | 27 | 14 | 12 | 3238 | 3188 | 4 | 4 | 0 | 0 |
| STTT | 23 | 13 | 13 | 420 | 389 | 2 | 1 | 1 | 0 |
| Cell Rep | 12 | 1 | 1 | 15 | 15 | 0 | 0 | 0 | 0 |
| Sci Adv | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nature | 10 | 5 | 4 | 123 | 105 | 0 | 0 | 0 | 0 |
| Nat Cell Biol | 8 | 4 | 4 | 160 | 136 | 3 | 3 | 0 | 0 |
| EMBO J | 7 | 7 | 6 | 177 | 172 | 1 | 1 | 0 | 0 |
| JCI | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nat Med | 6 | 1 | 1 | 54 | 54 | 0 | 0 | 0 | 0 |
| Nat Metab | 3 | 3 | 3 | 140 | 140 | 0 | 0 | 0 | 0 |
| Nat Biomed Eng | 2 | 1 | 1 | 3567 | 3567 | 0 | 0 | 0 | 0 |
| Nat Immunol | 2 | 1 | 1 | 16 | 16 | 2 | 2 | 0 | 0 |
| Nat Cancer | 1 | 1 | 1 | 18 | 18 | 0 | 0 | 0 | 0 |

## 4. 11 条被严格过滤的假阳性明细（保障 0.0% FP）
1. **解析器截断尾数字（4 条）**: `Ifi44`→`IFI4` (`PMC13792943`), `Stat1`→`STAT` (`PMC13792943`), `Adam10`→`ADAM1` (`PMC12508477`), `Gata4`→`GATA` (`PMC13212969`) — 均 0/0 mm 精确匹配各自宣称基因。
2. **生物学正式别名（2 条）**: `sST2`→`IL1RL1`/`IL33R` (`PMC13212969`, mouse & human) — soluble ST2 即 `IL1RL1`/`IL33R`。
3. **shRNA 标签解析错位（1 条）**: `sh2`→`CREB1` (`PMC13212969`) — 原始 `MOESM1_ESM.pdf` Supplementary Fig. S4c 明确标注 `sh2` 为靶向 `Creb1` 的第 2 条 shRNA。
4. **非人/鼠模式生物（4 条）**: `asp-1`, `asp-8`, `hlh-30`（*C. elegans*，`PMC12270918`，*Nat Cell Biol* 2025）与 `ef1a`（植物，`PMC13324008`，*EMBO J* 2026）— 超出 Human+Mouse RefSeq DB 覆盖范围。
