# 杰青学术不端审查（Scientific Data Integrity Audit & 40-Agent Red Team Verification）

本仓库归档“生命科学科研诚信全栈取证审计”项目的全部核心源码、台账数据、分析队列、各集群与方法学波次报告、黄波 21 篇独立复核证据包（不含原论文 PDF）以及 **40 路独立外部红队全栈对抗复核终局报告**。

> **隐私与版权说明**：本仓库已通过 `.gitignore` 严格排除全部原始论文 PDF/补充材料 PDF、原始下载视频与大体积压缩包、GPU 原始页面图像缓存及 Python 虚拟环境，仅保留可复现审计代码、结构化台账、统计报告与精选证据图版。

## 核心入口导航

- **40 路独立外部红队终局裁决报告**：[`reports/independent_redteam_audit/INDEPENDENT_REDTEAM_FINAL_REPORT.md`](reports/independent_redteam_audit/INDEPENDENT_REDTEAM_FINAL_REPORT.md)
  - 1,539 篇主总账逐篇红队最终裁决表：[`reports/independent_redteam_audit/master_redteam_reconciled_1539.csv`](reports/independent_redteam_audit/master_redteam_reconciled_1539.csv)
  - 可执行清理/降级/隔离补丁清单：[`reports/independent_redteam_audit/redteam_actionable_patch_manifest.json`](reports/independent_redteam_audit/redteam_actionable_patch_manifest.json)
  - 40 路红队汇总统计 JSON：[`reports/independent_redteam_audit/master_redteam_summary.json`](reports/independent_redteam_audit/master_redteam_summary.json)
- **原审查 AI 综合总报告 v3**：[`reports/grand_synthesis/scientific_integrity_grand_trends_report_v3.html`](reports/grand_synthesis/scientific_integrity_grand_trends_report_v3.html)
- **主总账与宏微观元分析**：[`ledger/macro_analysis/live_unique_l1_papers_master.csv`](ledger/macro_analysis/live_unique_l1_papers_master.csv) · [`ledger/macro_analysis/live_interim_synthesis_report.md`](ledger/macro_analysis/live_interim_synthesis_report.md)
- **黄波 25 年生涯与 21 篇证据包**：[`黄波全部造假证据包_独立AI复核/00_对抗复核修订说明_v2.md`](黄波全部造假证据包_独立AI复核/00_对抗复核修订说明_v2.md) · [`reports/bohuang_complete_25yr_forensic_dossier/bohuang_complete_dossier.md`](reports/bohuang_complete_25yr_forensic_dossier/bohuang_complete_dossier.md)
- **核心取证与统计代码**：[`src/`](src/) · [`cohorts/`](cohorts/) · [`benchmarks/`](benchmarks/) · [`docs/`](docs/)
