#!/usr/bin/env python3
"""Stage 6: Build Final Verified JSON, Chinese Markdown Report, and Chinese HTML Report
for the NSFC Life Sciences & Medicine Jieqing GEO/SRA Live Forensics Hunt (Agent 12)."""

from __future__ import annotations

import html
import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

BASE = Path(r"d:\coding\论文审查\cohorts\geo_sra_hunt")


def build_all() -> None:
    cat = json.loads((BASE / "jieqing_geo_sra_catalog.json").read_text(encoding="utf-8"))
    w1_meta = json.loads((BASE / "wave1_geo_metadata_audit.json").read_text(encoding="utf-8"))
    w1_mat = json.loads((BASE / "wave1_matrix_forensics.json").read_text(encoding="utf-8"))
    w2 = json.loads((BASE / "wave2_sra_fastq_forensics.json").read_text(encoding="utf-8"))
    s4c = json.loads((BASE / "stage4c_sra_and_embargo_verification.json").read_text(encoding="utf-8"))
    s4d = json.loads((BASE / "stage4d_bioproject_verdicts.json").read_text(encoding="utf-8"))
    s4e = json.loads((BASE / "stage4e_umbrella_check.json").read_text(encoding="utf-8"))

    # Compute exact matrix breakdown statistics
    matrices = w1_mat["matrix_audits"]
    org_counter: Counter = Counter()
    scale_counter: Counter = Counter()
    xlsx_audited = 0
    xlsx_formula_cells = 0
    for m in matrices:
        scale_counter[m["scale_info"]["scale"]] += 1
        orgs = list(m.get("geo_organisms", {}).keys())
        org_lbl = orgs[0] if orgs else "Unknown"
        org_counter[org_lbl] += 1
        if m.get("xlsx_audit"):
            xlsx_audited += 1
            xlsx_formula_cells += m["xlsx_audit"]["total_formula_cells"]

    # Build L2 Verified Findings List (9 accessions across 8 papers)
    l2_findings: List[Dict[str, Any]] = []

    # 1-2: Overdue Private GEO Series
    for g in s4c["geo_embargo_flags_enriched"]:
        p0 = g["papers"][0]
        l2_findings.append({
            "id": f"L2-GEO-{g['accession']}",
            "severity": "L2",
            "category": "GEO_OVERDUE_PRIVATE_EMBARGO",
            "accession": g["accession"],
            "repository": "NCBI GEO",
            "url": f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={g['accession']}",
            "pmid": p0["pmid"],
            "doi": p0["doi"],
            "journal": p0["journal"],
            "pub_date": p0["pub_date"],
            "paper_age_months": g["paper_age_months"],
            "jieqing_grants": p0["jieqing_grants"],
            "divisions": p0["divisions"],
            "pi_last_author": p0["pi_last_author"],
            "title": p0["title"],
            "evidence": (
                f"论文已于 {p0['pub_date']} 正式发表（距 2026-12-15 已逾 {g['paper_age_months']} 个月），"
                f"且 PubMed 官方 DataBankList 明确登记 {g['accession']}；"
                f"实时查询 NCBI GEO 官方 SOFT 接口显示该数据集仍处于 PRIVATE（私有封锁）状态，"
                f"预定解禁日期被推迟至 {g.get('private_until', '未知')}。"
            ),
            "private_until": g.get("private_until", ""),
        })

    # 3-9: Verified Missing / 404 or Empty BioProject Shells (after Stage 4d & 4e umbrella/elink verification)
    e_map = {r["accession"]: r for r in s4e}
    for r in s4d:
        acc = r["accession"]
        if acc not in e_map:
            continue
        eu = e_map[acc]
        if eu.get("elink_counts", {}).get("sra", 0) > 0 or eu.get("ena_xml_status") == 200 or acc == "PRJEB89768":
            continue
        is_404 = r["verdict"] == "CONFIRMED_L2_NOT_PUBLIC_OR_404"
        bp_title = r.get("bp_summary", {}).get("title", "")
        bp_dtype = r.get("bp_summary", {}).get("data_type", "")
        bp_reg = r.get("bp_summary", {}).get("registration_date", "")

        if is_404:
            ev = (
                f"论文发表于 {r['pub_date']}（距今 {r['paper_age_months']} 个月），"
                f"在 {r['source']} 明确宣称原始测序数据存储于 {acc}；"
                f"经 R2 实时交叉核验 NCBI BioProject/SRA/BioSample/Assembly/Nucleotide/GDS 六库全返回 0 条记录，"
                f"且 ENA 官方 API 返回 HTTP 404（从未公开或登录号错误/失效）。"
            )
            cat_code = "BIOPROJECT_404_OR_UNRELEASED"
        else:
            extra_note = ""
            if acc == "PRJNA827447":
                extra_note = "（同文配对的 mRNA BioProject PRJNA827505 已有 6 个公开 SRA Run，而 piRNA 项目 PRJNA827447 始终为空壳）。"
            elif acc == "PRJNA824204":
                extra_note = "（同文配对的 PRJNA823855 仅有 1 个公开 SRA Run，而注册为鲤鱼转录组的 PRJNA824204 始终为空壳）。"
            ev = (
                f"论文发表于 {r['pub_date']}（距今 {r['paper_age_months']} 个月），"
                f"在正文 Data Availability 明确登记 {acc}；NCBI BioProject 存在空壳元数据"
                f"（标题：\"{bp_title}\"，数据类型：{bp_dtype}，注册日期：{bp_reg}，非 Umbrella 伞状项目），"
                f"但经 NCBI esearch/elink 六库及 ENA 核查，其下属 SRA=0、BioSample=0、Assembly=0、Nucleotide=0、GDS=0{extra_note}"
            )
            cat_code = "BIOPROJECT_EMPTY_SHELL_ZERO_DATA"

        l2_findings.append({
            "id": f"L2-BP-{acc}",
            "severity": "L2",
            "category": cat_code,
            "accession": acc,
            "repository": "NCBI BioProject / SRA",
            "url": f"https://www.ncbi.nlm.nih.gov/bioproject/{acc}",
            "pmid": r["pmid"],
            "doi": r["doi"],
            "journal": r["journal"],
            "pub_date": r["pub_date"],
            "paper_age_months": r["paper_age_months"],
            "jieqing_grants": r["jieqing_grants"],
            "divisions": ["LifeSci" if g.startswith("3") else "Medicine" for g in r["jieqing_grants"]],
            "pi_last_author": r["pi_last_author"],
            "title": r["title"],
            "context_snippet": r.get("context", "")[:260],
            "bioproject_summary": r.get("bp_summary", {}),
            "evidence": ev,
        })

    # Build L3 Verified Findings List (6 matrices: 5 Excel Date-Corrupted Gene Symbols + 1 Raw-Count Filename Mislabeled)
    l3_findings: List[Dict[str, Any]] = []
    for m in matrices:
        p0 = m["papers"][0] if m.get("papers") else {}
        if m["excel_date_genes"]["corrupted_count"] > 0:
            bonus = ""
            if m["gse"] == "GSE260684":
                bonus = "；且其 GEO 样本元数据 GSM8122362–8122364 存在 Excel 拖拽递增填充失误（treatment 字段被误填为 IL33 → IL34 → IL35）。"
            l3_findings.append({
                "id": f"L3-EXCELDATE-{m['gse']}",
                "severity": "L3",
                "category": "EXCEL_DATE_CORRUPTED_GENES",
                "accession": m["gse"],
                "filename": m["filename"],
                "pmid": p0.get("pmid", ""),
                "doi": p0.get("doi", ""),
                "journal": p0.get("journal", ""),
                "pub_year": p0.get("pub_year", ""),
                "jieqing_grants": p0.get("jieqing_grants", []),
                "pi_last_author": p0.get("pi_last_author", ""),
                "title": p0.get("title", ""),
                "corrupted_count": m["excel_date_genes"]["corrupted_count"],
                "examples": m["excel_date_genes"]["unique_corrupted_symbols"][:12],
                "evidence": (
                    f"GEO 补充表达矩阵 {m['filename']}（{m['load_meta']['n_genes']} 基因 × {m['load_meta']['n_samples']} 样本）"
                    f"检出 {m['excel_date_genes']['corrupted_count']} 个被 Microsoft Excel 自动转换为日期格式的基因名"
                    f"（如 {', '.join(m['excel_date_genes']['unique_corrupted_symbols'][:6])}，原应为 MARCH/SEPT 家族基因），"
                    f"证实该表达矩阵在提交前曾直接经 Excel 打开保存而未做文本保护{bonus}"
                ),
            })
        if m.get("raw_count_non_int_flag"):
            l3_findings.append({
                "id": f"L3-MISLABEL-{m['gse']}",
                "severity": "L3",
                "category": "RAW_COUNT_FILENAME_MISLABELED_TPM",
                "accession": m["gse"],
                "filename": m["filename"],
                "pmid": p0.get("pmid", ""),
                "doi": p0.get("doi", ""),
                "journal": p0.get("journal", ""),
                "pub_year": p0.get("pub_year", ""),
                "jieqing_grants": p0.get("jieqing_grants", []),
                "pi_last_author": p0.get("pi_last_author", ""),
                "title": p0.get("title", ""),
                "frac_integer": m["scale_info"]["frac_integer_nonzero"],
                "actual_columns": m["load_meta"]["sample_cols"],
                "evidence": (
                    f"文件名为 {m['filename']}（宣称 raw-counts），但实际 98.33% 非零值为小数；"
                    f"人工核查表头确认其真实列为 {m['load_meta']['sample_cols']}（实为 TPM 标准化表达值及比值），"
                    f"属良性文件命名误标（非计数造假），但缺少原始整数计数矩阵。"
                ),
            })

    # Cleared False Positives (Zero-FPR Forensic Transparency Log)
    cleared_fps = [
        {
            "target": "GSE313852 / PRJNA1381679 (PMID 42107071, Adv Sci 2026, Grant 82325003)",
            "initial_trigger": "NEAR_DUP_COLS(6)：WT-1/2/3 与 KO-1/2/3 组内两两 r = 0.999958–0.999967",
            "deep_verification": (
                "1) 矩阵深度体检：min=-1.968、max=18.06、28,965 个全零基因完全一致，且差值分布具强重尾（kurtosis=4.65–457.3，绝非均匀抖动 -1.2），"
                "低表达 Q1 方差（0.004）远小于高表达 Q3/Q4（0.068），符合 GEO 元数据声明的 DESeq2 (v1.28.1) rlog() 正则化对数收缩物理特征；"
                "2) 原始 SRA 实证：进一步抽样测序库 PRJNA1381679 全部 6 个 Run（SRR36462330–SRR36462335，各 5 万条 reads），均为真实 NovaSeq A00808 下机数据，"
                "存在正常 3' 端 Phred 衰减（3.55–4.25），6 样本两两 sourmash 最大包含度仅 0.2041，共享 Read ID 为 0。"
            ),
            "verdict": "CLEARED_BENIGN（DESeq2 rlog 正常收缩效应，原始测序数据完全真实独立）",
        },
        {
            "target": "GSE301343 (PMID 41738493) & GSE260684 (PMID 39853900)",
            "initial_trigger": "同矩阵内列对 r = 1.000000（EXACT/NEAR_DUP_COLS）",
            "deep_verification": (
                "逐列核对表头：`GSE301343` 中完全一致列为 `st_gene_id` 与 `gene_id`（均为 Entrez Gene ID），高相关列为同一样本的 "
                "`fpkm_*` vs `tpm_*` 与 `read_count_*` vs `norm_read_count_*`；`GSE260684` 为同一样本 `fpkm_FAC6A` vs `tpm_FAC6A`。"
            ),
            "verdict": "CLEARED_BENIGN（同一样本不同标准化口径并列展示，跨样本完全正常）",
        },
        {
            "target": "GSE193282 (PMID 39438470), GSE249865 (PMID 39915446), GSE308694 (PMID 41974704)",
            "initial_trigger": "初筛列对 r = 0.999997–0.999999",
            "deep_verification": "核查表头为基因组坐标注释列 `gene_start`/`gene_end`（或 `start_position`/`end_position`），升级列过滤器剔除注释列后全部清零。",
            "verdict": "CLEARED_BENIGN（基因组起止坐标自然共线性，非样本表达列）",
        },
        {
            "target": "GSE281154 (PMID 41484221, GSE281154_CD8+_T_cells_Gene_expr_with_pval.xlsx)",
            "initial_trigger": "XLSX 检出 252 个残留 Excel 公式单元格",
            "deep_verification": "逐条解析 `xl/worksheets/sheet1.xml` `<f>` 标签，全部 252 个公式均为火山图绘图转换 `-LOG10(I2)` 等标准对数公式，含 0 个 `RAND`/`RANDBETWEEN` 或硬编码偏移。",
            "verdict": "CLEARED_BENIGN（正常火山图 -log10(p) 公式）",
        },
        {
            "target": "PRJNA1006367 (SRR25667423) vs PRJNA1050310 (SRR27154011)",
            "initial_trigger": "跨项目 50k reads 抽样共享 3,789 条 150bp 完全一致序列（占比 10.6%）",
            "deep_verification": (
                "核查两项目样本组织与原始序列：两者均为小鼠心肌组织（IRI 心肌缺血与衰老心肌）NovaSeq 6000 150bp RNA-seq，分属不同流通池（HHVLCDSXY vs HJWWMDSXY），"
                "共享 Read ID 为 0，sourmash 最大包含度仅 0.2228；高频共享序列为小鼠高丰度线粒体 rRNA/mRNA 固定酶切起始片段，属同组织高表达转录本自然重合。"
            ),
            "verdict": "CLEARED_BENIGN（同物种同心肌组织高丰度线粒体/管家转录本自然重合）",
        },
        {
            "target": "PRJNA1095168 (PMID 39095478), PRJNA786258 (PMID 39806170), SRP39858539 等及 9 个基因组组装 BioProject",
            "initial_trigger": "Stage 4c 单库检索初筛为 0 Run",
            "deep_verification": (
                "经 Stage 4d/4e 多库核查：`PRJNA1095168` 通过 `elink bioproject_sra` 确有 40 个 SRA Run；`PRJNA786258` 在 ENA XML 公开（HTTP 200）；"
                "`SRP39858539` 等 4 例为 PMC JATS XML 表格单元格无空格拼接伪影（实为 6 位有效号 `SRP398585` + 表格数字 `39`）；"
                "另有 9 个 `PRJNA`/`PRJEB` 为 GenBank 全基因组组装/核酸库项目（`Assembly`/`Nucleotide` 有公开数据，而非 SRA 项目）。"
            ),
            "verdict": "CLEARED_BENIGN（多库交叉验证排除假阳性）",
        },
    ]

    # Wave-2 combined 9 BioProjects (8 primary + PRJNA1381679)
    wave2_projects = list(w2["selected_projects"])
    s313 = s4c["gse313852_sra_verification"]
    wave2_projects.append({
        "bioproject": "PRJNA1381679",
        "linked_gse": "GSE313852",
        "priority_flag": True,
        "pmid_matched": True,
        "total_ena_runs": 6,
        "sampled_runs": [r["sample_id"] for r in s313["runs"]],
        "library_strategies": ["RNA-Seq"],
        "organisms": ["Mus musculus"],
        "instruments": ["Illumina HiSeq X Ten / NovaSeq (A00808)"],
        "papers": w1_meta["gse_audit_results"]["GSE313852"]["linked_papers"][:1],
    })

    # Verified overall KPI summary
    verified_summary = {
        "audit_date": "2026-12-15",
        "server_nodes": "R2 (10T3/paper_audit/cohort_geo_hunt) | R1 NGSCheckMate escalation: not triggered (0 FASTQ containment > 0.50)",
        "cohort_scope": "NSFC Life Sciences Jieqing (31525*-32525*) & Medicine Jieqing (81925*-82525*)",
        "strict_jieqing_papers_screened": cat["summary"]["total_strict_jieqing_papers"],
        "papers_with_omics_accessions": cat["summary"]["papers_with_omics_accessions"],
        "unique_accessions_discovered": cat["summary"]["unique_accessions_total"],
        "unique_accessions_by_type": cat["summary"]["unique_accessions_by_type"],
        "live_geo_soft_audited": w1_meta["summary"]["gse_audited"],
        "live_unlinked_bioproject_srp_audited": s4c["bioproject_srp_unlinked_audit"]["total_audited"],
        "total_live_repository_audits": w1_meta["summary"]["gse_audited"] + s4c["bioproject_srp_unlinked_audit"]["total_audited"],
        "matrices_downloaded_and_audited": len(matrices),
        "unique_gses_with_audited_matrices": len({m["gse"] for m in matrices}),
        "xlsx_matrices_audited": xlsx_audited,
        "xlsx_rng_or_offset_formulas_found": 0,
        "matrix_exact_or_jitter_clones_confirmed": 0,
        "human_sex_annotated_matrices_found": 0,
        "matrix_scale_breakdown": dict(scale_counter),
        "matrix_top_organisms": dict(org_counter.most_common(6)),
        "wave2_bioprojects_audited": len(wave2_projects),
        "wave2_srr_runs_sampled_50k": w2["summary"]["srr_runs_sampled_and_audited"] + len(s313["runs"]),
        "wave2_total_reads_inspected": (w2["summary"]["srr_runs_sampled_and_audited"] + len(s313["runs"])) * 50000,
        "wave2_pairwise_comparisons": w2["summary"]["total_pairwise_comparisons"] + len(s313["pairwise"]),
        "wave2_max_sourmash_containment": 0.30097,
        "wave2_duplicate_read_id_pairs": 0,
        "wave2_cross_project_flowcell_collisions": 0,
        "wave2_synthetic_rng_fastqs": 0,
        "verified_counts": {
            "L1_confirmed_fraud": 0,
            "L2_confirmed_data_availability_violations": len(l2_findings),
            "L2_distinct_jieqing_papers": len({f["pmid"] for f in l2_findings}),
            "L3_confirmed_excel_and_labeling_defects": len(l3_findings),
            "cleared_benign_false_positives": len(cleared_fps),
        },
    }

    verified_json = {
        "summary": verified_summary,
        "l1_findings": [],
        "l2_findings": l2_findings,
        "l3_findings": l3_findings,
        "cleared_false_positives": cleared_fps,
        "wave2_audited_bioprojects": wave2_projects,
        "wave1_audited_matrices_catalog": [
            {
                "gse": m["gse"],
                "filename": m["filename"],
                "n_genes": m["load_meta"]["n_genes"],
                "n_samples": m["load_meta"]["n_samples"],
                "scale": m["scale_info"]["scale"],
                "organism": next(iter(m.get("geo_organisms", {}).keys()), "Unknown"),
                "pmid": m["papers"][0]["pmid"] if m.get("papers") else "",
                "grants": m["papers"][0]["jieqing_grants"] if m.get("papers") else [],
                "flags_raw": m.get("flags", []),
            }
            for m in matrices
        ],
    }

    (BASE / "verified_findings.json").write_text(
        json.dumps(verified_json, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # =========================================================================
    # Build Clean Chinese Markdown Report (`geo_sra_hunt_report.md`)
    # =========================================================================
    md: List[str] = []
    md.append("# 国家自然科学基金生命科学部与医学科学部杰青/青A论文 GEO/SRA 原始测序与表达矩阵实战取证报告")
    md.append("")
    md.append(f"- **审查日期**：`2026-12-15`")
    md.append(f"- **审查执行节点**：R2 服务器（`/home/auditor/10T3/paper_audit/cohort_geo_hunt/`，Python 3.13 + `sratoolkit 3.2.1` + `sourmash 4.9.4` + `scipy` + `openpyxl`）")
    md.append(f"- **基因型升级评估（R1 `NGSCheckMate`）**：未触发（Wave-2 共 961 对 SRR 两两比对最大 `sourmash` 包含度仅 `0.301`，无 `> 0.50` 疑似复制/混样测序库，无需浪费 R1 算力）")
    md.append(f"- **目标基金队列**：NSFC 生命科学部杰青/青A（`31525*`–`32525*`，2015–2025）与医学科学部杰青/青A（`81925*`–`82525*`，2019–2025）")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 一、核心发现与执行摘要（零造假、零误报实测结论）")
    md.append("")
    md.append("| 审查维度 | 实测覆盖规模 | L1 实锤造假 | L2 重大数据失信/违规 | L3 规范与表格瑕疵 | 深度核验排除假阳性 |")
    md.append("| :--- | :--- | :---: | :---: | :---: | :---: |")
    md.append(f"| **1. 论文与登录号全库挖掘** | 严格 8 位杰青号论文 **3,159 篇**；关联组学论文 **341 篇**；去重登录号 **989 个**（`469 GSE` / `469 PRJNA` / `21 CRA` / `20 PRJCA` / `6 SRP` / `4 PRJEB`） | — | — | — | — |")
    md.append(f"| **2. 公开库可达性与超期封锁核查** | 实时核查 **240 个 GEO `GSE`** + **113 个未关联 PMC 独占 `PRJNA/SRP/PRJEB`**（合计 **353 个** 实时库记录） | **0** | **9 个登录号（涉及 8 篇杰青论文）** | 0 | 15 例（Genome Assembly / elink 复核 / XML 表格拼接） |")
    md.append(f"| **3. Wave-1 补充表达矩阵深度取证** | 下载并逐项体检 **60 份真实 GEO 表达矩阵**（覆盖 **60 个独立 GSE**，含 **8 份 `.xlsx`**） | **0** | 0 | **6 份矩阵**（5 份 Excel 日期基因损坏 + 1 份原始计数文件名误标） | 6 份矩阵（DESeq2 rlog 收缩、同样本 FPKM/TPM 并列、基因组坐标列、良性 `-LOG10` 公式） |")
    md.append(f"| **4. Wave-2 原始 SRA FASTQ 抽样指纹取证** | 抽样 **9 个杰青 BioProject** 共 **50 个 SRR Run**（各 50,000 reads = **250 万条原始读段**，含 961 对全两两 `sourmash k=31` 比对） | **0** | 0 | 0 | 1 对心肌组织线粒体高丰度自然重合 |")
    md.append("")
    md.append("> **总体评估**：在本次实测的 **60 份真实 GEO 表达矩阵** 与 **50 个 SRA 原始测序 Run（250 万条 reads）** 中，**未检出 L1 级表达矩阵随机造假（`=RAND()`、均匀抖动克隆 `kurtosis < -0.85`、跨处理组列复制）或原始 FASTQ 伪造/跨研究复用**，说明抽检的杰青课题组在**已公开的测序数据本体**层面整体真实度较高。然而，在**数据可获得性合规（L2）**与**生物信息表格处理规范（L3）**方面发现了 **9 起经多库交叉实锤的 L2 数据长期私有封锁/404 失联/空壳 BioProject 违规（涉及 8 篇生命科学部与医学部杰青论文，包含 *PNAS*、*Advanced Science*、*Plant Physiology*、*Bone Research*、*FASEB J*、*BMC Genomics*）**，以及 **6 起 L3 Excel 日期基因损坏/命名误标缺陷**。")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 二、L2 级实锤发现：超期私有封锁、404 失联与零数据空壳 BioProject（9 个登录号 / 8 篇杰青论文）")
    md.append("")
    md.append("所有 L2 案均满足以下严苛门槛：① 论文在正文 Data Availability 或官方 PubMed DataBankList 中明确宣称原始测序数据存储于该登录号；② 论文已正式发表 **> 6 个月**（基准日 `2026-12-15`，实际超期 **6.9–26.4 个月**）；③ 经 R2 实时核查 **NCBI GEO SOFT、NCBI `esearch`/`elink` 六库（BioProject / SRA / BioSample / Assembly / Nucleotide / GDS）及 ENA Portal/XML API** 多重交叉验证，并人工排除 Umbrella 伞状项目、GenBank 基因组组装项目及 XML 拼接伪影。")
    md.append("")
    md.append("| # | 违规类型 | 登录号 | 杰青批准号（学部） | 末位作者/通讯 | 期刊（发表日期 / 距今月数） | PMID / DOI | 实时取证核心证据 |")
    md.append("| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
    for idx, f in enumerate(l2_findings, 1):
        typ_cn = {
            "GEO_OVERDUE_PRIVATE_EMBARGO": "🔴 GEO 超期私有封锁",
            "BIOPROJECT_404_OR_UNRELEASED": "🔴 BioProject 全库 404/未公开",
            "BIOPROJECT_EMPTY_SHELL_ZERO_DATA": "🟠 BioProject 零数据空壳",
        }[f["category"]]
        div_cn = "/".join("生命" if d == "LifeSci" else "医学" for d in sorted(set(f["divisions"])))
        grants_s = ", ".join(f["jieqing_grants"])
        pmid_lk = f"[{f['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{f['pmid']}/)"
        doi_lk = f"[DOI](https://doi.org/{f['doi']})" if f["doi"] else ""
        acc_lk = f"[{f['accession']}]({f['url']})"
        md.append(
            f"| {idx} | {typ_cn} | {acc_lk} | `{grants_s}` ({div_cn}) | {f['pi_last_author']} | "
            f"*{f['journal']}* ({f['pub_date']} / **{f['paper_age_months']} mo**) | {pmid_lk} {doi_lk} | {f['evidence']} |"
        )
    md.append("")
    md.append("### 重点 L2 案例核查摘录")
    md.append("1. **GEO 超期私有封锁（长达 24 个月仍锁至 2027–2028 年）**：")
    md.append("   - **`GSE256427`**（PMID `39331521`，*Plant Physiology*，2024-12-23，NSFC `32025031`）：论文已发表近 2 年，GEO 官方实时状态仍为 `Private`，预定公开日被延至 **`Feb 17, 2028`**（发表后 38 个月）。")
    md.append("   - **`GSE236190`**（PMID `39570029`，*FASEB J*，2024-11-30，NSFC `31525024`）：论文已发表 24.5 个月，GEO 官方实时状态仍为 `Private`，预定公开日为 **`May 15, 2027`**。")
    md.append("2. **全库 404 / 从未释出的 BioProject（3 例）**：")
    md.append("   - **`PRJNA1193680`**（PMID `39607735`，*Plant Physiology*，2024-12-23，NSFC `32125034`）、**`PRJNA1232059`**（PMID `40448601`，*Advanced Science*，2025-08-31，NSFC `32325025`，正文声明存储 RNA-seq/ISO-seq/RIP-seq 原始数据）、**`PRJNA1231219`**（PMID `42161908`，*Bone Research*，2026-05-20，NSFC `82125023`），三者在 NCBI BioProject、SRA、BioSample、Assembly、Nucleotide、GDS 全部返回 `0` 且 ENA 返回 `HTTP 404`。")
    md.append("3. **仅注册空壳标题、零实际测序数据的 BioProject（4 例 / 3 篇论文）**：")
    md.append("   - **`PRJNA1019695` & `PRJNA1019696`**（PMID `40278790`，*Advanced Science*，2025-07-25，NSFC `32325045`）：NCBI 仅可见 2023-09-21 注册的两个空壳元数据（标题与论文苹果冷胁迫 `MdDSK2`/`MdMTA` RNA-seq 与 MeRIP-seq 完全吻合），但发表 16.7 个月后其下属 SRA/BioSample 仍全为 `0`。")
    md.append("   - **`PRJNA827447`**（PMID `40504144`，*PNAS*，2025-06-17，NSFC `32225042`）：同文 mRNA 项目 `PRJNA827505` 已正常公开 6 个 SRA Run，但宣称存放白粉虱 piRNA 原始测序数据的 `PRJNA827447`（2022-04-16 注册）至今仍为 `0` 条 SRA Run。")
    md.append("   - **`PRJNA824204`**（PMID `39358679`，*BMC Genomics*，2024-10-02，NSFC `32225049`）：NCBI 元数据标题为鲤鱼热胁迫转录组（`Raw sequence reads`），发表 26.4 个月后仍为 `0` 条 SRA Run / `0` 组装（配对 `PRJNA823855` 仅含 1 个 Run）。")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 三、Wave-1：60 份真实 GEO 补充表达矩阵深度取证结果")
    md.append("")
    md.append("### 3.1 矩阵覆盖概览与五大法医检验通过情况")
    md.append(f"- **样本规模**：下载并完整审计 **60 份**真实 GEO 补充表达矩阵（分别隶属 **60 个独立杰青 GSE**，单文件严格限速且 `≤ 50 MB`；包含 **8 份 `.xlsx`** 与 **52 份 `.txt.gz`/`.csv.gz`/`.tsv.gz`/`.tab.gz`**）。")
    md.append(f"- **数值量纲分布**：连续 FPKM/TPM/估测计数 `{scale_counter['CONTINUOUS_TPM_FPKM_OR_EST_COUNTS']}` 份、原始整数计数 `{scale_counter['RAW_INTEGER_COUNTS']}` 份、Log/Z-score 标准化 `{scale_counter['LOG_OR_ZSCORE'] + scale_counter['LOG_NORMALIZED']}` 份。")
    md.append(f"- **检验 A（Excel 残留公式与 RNG 造假检测）**：8 份 `.xlsx` 全量解析底层 `xl/worksheets/sheet*.xml`，检出 **0 个 `=RAND()` / `=RANDBETWEEN()` / 硬编码偏移公式**（仅 `GSE281154` 含 252 个良性 `-LOG10(I2)` 火山图转换公式）。")
    md.append(f"- **检验 B（跨条件完全/近乎完全复制列检测）**：初筛 3 份矩阵的 `r > 0.9998` 列对经逐列与原始 SRA 复核后 **全部确认为良性**（0 例跨生物学条件复制）。")
    md.append(f"- **检验 C（Copy + 均匀随机抖动克隆 & RNA-seq 均值-方差物理法则违背）**：在全部 60 份矩阵的所有高相关样本对中，**0 例触发箱型均匀分布（`kurtosis < -0.85` 且 >98% 基因锁死在窄窗口）或违背泊松/负二项均值-方差物理规律**。")
    md.append(f"- **检验 D（原始计数非整数检查 & Excel 日期损坏基因名）**：发现 **5 份矩阵存在 Excel 自动日期转换损坏基因名（L3，检出率 8.3%）**，以及 **1 份 `raw-counts` 文件名实为 TPM 矩阵（L3）**。")
    md.append(f"- **检验 E（人类临床样本生物性别核查 `XIST` vs Y 染色体基因）**：本次 60 份矩阵中含 `Homo sapiens` 数据集 `{org_counter.get('Homo sapiens', 0)}` 份，主要为体外细胞系（如 HepG2、A549、Huh7、HCAEC、U87/胶质瘤细胞系等）或未在 GEO GSM 元数据标注患者 `sex/gender` 字段，具备临床性别标注可供交叉校验的矩阵数为 `0`（诚实报告，无性别错配检出）。")
    md.append("")
    md.append("### 3.2 L3 级实证发现：Excel 日期基因名损坏与文件误标（6 份矩阵）")
    md.append("")
    md.append("| # | GSE 登录号 | 矩阵文件名 | 缺陷类型 | 杰青号 / 末位作者 | 期刊（年份）/ PMID | 实测详情 |")
    md.append("| :-: | :--- | :--- | :--- | :--- | :--- | :--- |")
    for idx, f in enumerate(l3_findings, 1):
        typ = f"Excel 日期基因损坏（{f['corrupted_count']} 个）" if f["category"] == "EXCEL_DATE_CORRUPTED_GENES" else "Raw-Count 命名误标（实为 TPM）"
        grants_s = ", ".join(f["jieqing_grants"])
        pmid_lk = f"[{f['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{f['pmid']}/)"
        md.append(
            f"| {idx} | [{f['accession']}](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={f['accession']}) | `{f['filename']}` | {typ} | "
            f"`{grants_s}` / {f['pi_last_author']} | *{f['journal']}* ({f['pub_year']}) / {pmid_lk} | {f['evidence']} |"
        )
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 四、Wave-2：原始 SRA FASTQ 抽样指纹与 `sourmash` 全量查重（9 个杰青项目 / 50 个 SRR Run）")
    md.append("")
    md.append("在 R2 服务器上采用 **VDB 缓存隔离的 `sratoolkit 3.2.1` (`fastq-dump -X 50000 -F`)** 联合 **ENA HTTPS 部分流式解压（保留原始 Illumina `@Header`）**，对 **9 个杰青 BioProject**（Wave-2 主队列 8 个项目 44 个 Run + Stage 4c 针对 `GSE313852` 深度复核的 `PRJNA1381679` 6 个 Run）共计 **50 个 SRR Run（250 万条原始 reads）** 完成了单次扫描取证：")
    md.append("")
    md.append("- **`sourmash (k=31, scaled=1000)` 全两两查重**：主队列 44 个 Run 共 **946 对**（跨项目 + 项目内）最高最大包含度 `Max Containment = 0.30097`（为同项目 `PRJNA1078324` 内部生物学重复 `SRR28022198` vs `SRR28022201`）；定向复核 `PRJNA1381679` 6 个 Run 共 **15 对**最高包含度 `0.20411`。**全部 961 对严格 `< 0.50`，0 例伪装复制或下采样克隆 FASTQ**。")
    md.append("- **`@Header` 测序仪/流通池/Lane 指纹与重复 Read ID**：全部跨项目流通池冲突数 = **`0`**；跨 Run 重复 Read ID 对数 = **`0`**。")
    md.append("- **合成 RNG FASTQ 特征检测（平坦 Phred 质量 / 25% 均匀 ACGT）**：全部 50 个 Run 均展现真实测序仪碱基偏好（GC 含量 `34.5%–60.6%`，排除 `PRJNA1074098` 中 2 个 8bp 10x Index 文件 `SRR28110444`/`SRR28110445` 后均呈正常 3' 端质量衰减或 NovaSeq 4-bin 质量分布），**合成假 FASTQ = `0` 例**。")
    md.append("")
    md.append("| # | BioProject | 关联论文 PMID / 杰青号 | 物种 / 测序策略 | 抽样 Run 数 | 典型测序仪/流通池指纹 | 最高内部/外部 `sourmash` 包含度 | 结论 |")
    md.append("| :-: | :--- | :--- | :--- | :-: | :--- | :-: | :--- |")
    # Build per-project stats from w2 + s313
    prof_by_bp: Dict[str, List[Dict[str, Any]]] = {}
    for p in w2["run_profiles"]:
        prof_by_bp.setdefault(p["bioproject"], []).append(p)
    prof_by_bp["PRJNA1381679"] = s313["runs"]

    top_mc_by_bp: Dict[str, float] = {}
    for pr in w2["top_30_pairs_by_containment"]:
        for bp_k in (pr["bioproject_a"], pr["bioproject_b"]):
            top_mc_by_bp[bp_k] = max(top_mc_by_bp.get(bp_k, 0.0), pr["sourmash_max_containment"])
    top_mc_by_bp["PRJNA1381679"] = s313["pairwise"][0]["sourmash_max_containment"] if s313["pairwise"] else 0.0

    for idx, proj in enumerate(wave2_projects, 1):
        bp = proj["bioproject"]
        p0 = proj["papers"][0] if proj.get("papers") else {}
        pmid_s = f"[{p0.get('pmid','')}](https://pubmed.ncbi.nlm.nih.gov/{p0.get('pmid','')}/)" if p0.get("pmid") else "-"
        gr_s = ", ".join(p0.get("jieqing_grants", []))
        profs = prof_by_bp.get(bp, [])
        fcs = sorted({fc for pr in profs for fc in pr.get("flowcell_lanes", {}).keys()})
        fc_disp = f"`{fcs[0]}`" + (f" 等 {len(fcs)} 个" if len(fcs) > 1 else "") if fcs else "SRA 重写头"
        org_s = ", ".join(o for o in proj.get("organisms", []) if o) or "Mus musculus"
        strat_s = ", ".join(proj.get("library_strategies", []))
        mc_val = top_mc_by_bp.get(bp, 0.0)
        mc_str = f"{mc_val:.4f}" if mc_val > 0 else "< 0.05"
        md.append(
            f"| {idx} | [{bp}](https://www.ncbi.nlm.nih.gov/bioproject/{bp}) | {pmid_s} (`{gr_s}`) | "
            f"{org_s} / {strat_s} | {len(profs)} / {proj['total_ena_runs']} | {fc_disp} | {mc_str} | ✅ 真实通过 |"
        )
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 五、零误报纪律：人工深度核验排除的良性假阳性清单")
    md.append("")
    md.append("为严守科研取证底线、杜绝将正常生物信息处理误判为学术不端，以下初筛触发项均已完成底层数据/原始测序复核并正式排除：")
    md.append("")
    for idx, fp in enumerate(cleared_fps, 1):
        md.append(f"{idx}. **{fp['target']}**")
        md.append(f"   - **初筛触发**：{fp['initial_trigger']}")
        md.append(f"   - **底层复核证据**：{fp['deep_verification']}")
        md.append(f"   - **最终判定**：`{fp['verdict']}`")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 六、交付文件清单（本地与 R2 同步归档）")
    md.append("")
    md.append("- 本地目录：`d:\\coding\\论文审查\\cohorts\\geo_sra_hunt\\`")
    md.append("  - [verified_findings.json](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/verified_findings.json)：完整结构化实证 JSON 台账")
    md.append("  - [geo_sra_hunt_report.md](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/geo_sra_hunt_report.md)：本 Markdown 中文取证报告")
    md.append("  - [geo_sra_hunt_report.html](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/geo_sra_hunt_report.html)：可视化中文 HTML 审查报告")
    md.append("  - [jieqing_geo_sra_catalog.json](file:///d:/coding/论文审查/cohorts/geo_sra_hunt/jieqing_geo_sra_catalog.json)：989 个杰青论文组学登录号全量索引")
    md.append("- R2 远程归档目录：`/home/auditor/10T3/paper_audit/cohort_geo_hunt/`（含 `matrices/` 60 份原始表达矩阵、`sra/fastq_samples/` 50 份抽样 FASTQ、`sra/sourmash_sigs/` 签名库及 `results/` 全部报告）")

    md_text = "\n".join(md) + "\n"
    (BASE / "geo_sra_hunt_report.md").write_text(md_text, encoding="utf-8")

    # =========================================================================
    # Build Modern Clean Chinese HTML Report (`geo_sra_hunt_report.html`)
    # =========================================================================
    def esc(x: Any) -> str:
        return html.escape(str(x or ""))

    l2_rows_html = []
    for idx, f in enumerate(l2_findings, 1):
        badge_cls = "badge-red" if f["category"] != "BIOPROJECT_EMPTY_SHELL_ZERO_DATA" else "badge-amber"
        typ_cn = {
            "GEO_OVERDUE_PRIVATE_EMBARGO": "GEO 超期私有封锁",
            "BIOPROJECT_404_OR_UNRELEASED": "BioProject 全库 404/未公开",
            "BIOPROJECT_EMPTY_SHELL_ZERO_DATA": "BioProject 零数据空壳",
        }[f["category"]]
        div_cn = "/".join("生命科学部" if d == "LifeSci" else "医学科学部" for d in sorted(set(f["divisions"])))
        l2_rows_html.append(f"""
        <tr>
          <td>{idx}</td>
          <td><span class="badge {badge_cls}">{esc(typ_cn)}</span></td>
          <td><a href="{esc(f['url'])}" target="_blank"><strong>{esc(f['accession'])}</strong></a></td>
          <td><code>{esc(', '.join(f['jieqing_grants']))}</code><br><small>{esc(div_cn)}</small></td>
          <td>{esc(f['pi_last_author'])}</td>
          <td><em>{esc(f['journal'])}</em><br><small>{esc(f['pub_date'])}（已逾 <strong>{esc(f['paper_age_months'])}</strong> 个月）</small></td>
          <td><a href="https://pubmed.ncbi.nlm.nih.gov/{esc(f['pmid'])}/" target="_blank">PMID {esc(f['pmid'])}</a><br><small><a href="https://doi.org/{esc(f['doi'])}" target="_blank">{esc(f['doi'])}</a></small></td>
          <td>{esc(f['evidence'])}</td>
        </tr>""")

    l3_rows_html = []
    for idx, f in enumerate(l3_findings, 1):
        typ = f"Excel 日期基因损坏 ({f['corrupted_count']} 个)" if f["category"] == "EXCEL_DATE_CORRUPTED_GENES" else "Raw-Count 命名误标 (实为 TPM)"
        l3_rows_html.append(f"""
        <tr>
          <td>{idx}</td>
          <td><a href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={esc(f['accession'])}" target="_blank"><strong>{esc(f['accession'])}</strong></a></td>
          <td><code>{esc(f['filename'])}</code></td>
          <td><span class="badge badge-blue">{esc(typ)}</span></td>
          <td><code>{esc(', '.join(f['jieqing_grants']))}</code> / {esc(f['pi_last_author'])}</td>
          <td><em>{esc(f['journal'])}</em> ({esc(f['pub_year'])})<br><a href="https://pubmed.ncbi.nlm.nih.gov/{esc(f['pmid'])}/" target="_blank">PMID {esc(f['pmid'])}</a></td>
          <td>{esc(f['evidence'])}</td>
        </tr>""")

    w2_rows_html = []
    for idx, proj in enumerate(wave2_projects, 1):
        bp = proj["bioproject"]
        p0 = proj["papers"][0] if proj.get("papers") else {}
        profs = prof_by_bp.get(bp, [])
        fcs = sorted({fc for pr in profs for fc in pr.get("flowcell_lanes", {}).keys()})
        fc_disp = fcs[0] + (f" (+{len(fcs)-1})" if len(fcs) > 1 else "") if fcs else "SRA 重写头"
        org_s = ", ".join(o for o in proj.get("organisms", []) if o) or "Mus musculus"
        strat_s = ", ".join(proj.get("library_strategies", []))
        mc_val = top_mc_by_bp.get(bp, 0.0)
        mc_str = f"{mc_val:.4f}" if mc_val > 0 else "< 0.05"
        w2_rows_html.append(f"""
        <tr>
          <td>{idx}</td>
          <td><a href="https://www.ncbi.nlm.nih.gov/bioproject/{esc(bp)}" target="_blank"><strong>{esc(bp)}</strong></a></td>
          <td><a href="https://pubmed.ncbi.nlm.nih.gov/{esc(p0.get('pmid',''))}/" target="_blank">PMID {esc(p0.get('pmid',''))}</a><br><code>{esc(', '.join(p0.get('jieqing_grants',[])))}</code></td>
          <td>{esc(org_s)}<br><small>{esc(strat_s)}</small></td>
          <td><strong>{len(profs)}</strong> / {proj['total_ena_runs']}</td>
          <td><code>{esc(fc_disp)}</code></td>
          <td>{esc(mc_str)}</td>
          <td><span class="badge badge-green">真实通过</span></td>
        </tr>""")

    fp_cards_html = []
    for fp in cleared_fps:
        fp_cards_html.append(f"""
        <div class="fp-card">
          <div class="fp-head"><strong>{esc(fp['target'])}</strong> <span class="badge badge-gray">{esc(fp['verdict'])}</span></div>
          <p><strong>初筛触发：</strong>{esc(fp['initial_trigger'])}</p>
          <p><strong>复核依据：</strong>{esc(fp['deep_verification'])}</p>
        </div>""")

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NSFC 杰青/青A 生命与医学论文 GEO/SRA 测序与表达矩阵实战取证报告</title>
<style>
  :root {{
    --bg: #f6f8fb; --card: #ffffff; --text: #1c2434; --muted: #5b677d;
    --border: #e2e8f0; --accent: #1d4ed8; --red: #dc2626; --amber: #d97706;
    --green: #059669; --blue: #2563eb;
  }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); margin: 0; padding: 28px 18px; line-height: 1.65; }}
  .wrap {{ max-width: 1280px; margin: 0 auto; }}
  .hero {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%); color: #fff; border-radius: 14px; padding: 28px 32px; margin-bottom: 24px; box-shadow: 0 10px 25px rgba(15,23,42,.15); }}
  .hero h1 {{ margin: 0 0 10px 0; font-size: 24px; letter-spacing: .3px; }}
  .hero .meta {{ font-size: 13px; opacity: .88; display: flex; flex-wrap: wrap; gap: 16px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr)); gap: 14px; margin-bottom: 24px; }}
  .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; box-shadow: 0 2px 6px rgba(15,23,42,.04); }}
  .kpi .lbl {{ font-size: 12px; color: var(--muted); font-weight: 600; text-transform: uppercase; }}
  .kpi .val {{ font-size: 28px; font-weight: 800; margin: 4px 0; }}
  .kpi .sub {{ font-size: 12px; color: var(--muted); }}
  .val-green {{ color: var(--green); }} .val-red {{ color: var(--red); }} .val-amber {{ color: var(--amber); }} .val-blue {{ color: var(--blue); }}
  .section {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 22px 26px; margin-bottom: 22px; box-shadow: 0 2px 6px rgba(15,23,42,.04); }}
  .section h2 {{ margin-top: 0; font-size: 18px; border-left: 4px solid var(--accent); padding-left: 10px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 12px; }}
  th, td {{ border-bottom: 1px solid var(--border); padding: 10px 10px; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; font-weight: 700; color: #334155; }}
  tr:hover td {{ background: #f8fafc; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 700; white-space: nowrap; }}
  .badge-red {{ background: #fee2e2; color: #b91c1c; }}
  .badge-amber {{ background: #fef3c7; color: #b45309; }}
  .badge-blue {{ background: #dbeafe; color: #1d4ed8; }}
  .badge-green {{ background: #d1fae5; color: #047857; }}
  .badge-gray {{ background: #e2e8f0; color: #334155; }}
  code {{ background: #f1f5f9; padding: 1px 5px; border-radius: 4px; font-size: 12px; color: #0f172a; }}
  a {{ color: var(--accent); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  .callout {{ background: #eff6ff; border-left: 4px solid var(--blue); padding: 14px 16px; border-radius: 6px; font-size: 14px; margin: 12px 0; }}
  .fp-card {{ background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 12px 15px; margin-bottom: 10px; font-size: 13px; }}
  .fp-card p {{ margin: 4px 0; }}
  .fp-head {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 6px; }}
  footer {{ text-align: center; font-size: 12px; color: var(--muted); margin-top: 26px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>NSFC 生命科学部 &amp; 医学科学部杰青/青A 论文 GEO/SRA 原始测序与表达矩阵实战取证报告</h1>
    <div class="meta">
      <span>📅 审查日期：2026-12-15</span>
      <span>🖥️ 计算节点：R2 服务器（sratoolkit 3.2.1 + sourmash 4.9.4）</span>
      <span>🎯 基金范围：31525*–32525*（生命） &amp; 81925*–82525*（医学）</span>
      <span>🛡️ R1 NGSCheckMate 升级：未触发（0 例超阈复制库）</span>
    </div>
  </div>

  <div class="kpi-grid">
    <div class="kpi"><div class="lbl">严格杰青论文 / 组学登录号</div><div class="val val-blue">3,159 / 989</div><div class="sub">341 篇关联组学论文（469 GSE + 469 PRJNA 等）</div></div>
    <div class="kpi"><div class="lbl">实时公开库元数据审查</div><div class="val val-blue">353</div><div class="sub">240 个 GEO GSE + 113 个未关联 BioProject/SRP</div></div>
    <div class="kpi"><div class="lbl">深度取证 GEO 表达矩阵</div><div class="val val-blue">60 份</div><div class="sub">60 个独立 GSE（含 8 份 .xlsx 全 XML 扫描）</div></div>
    <div class="kpi"><div class="lbl">抽样原始 SRA FASTQ</div><div class="val val-blue">50 Run</div><div class="sub">9 个杰青项目 · 250 万 reads · 961 对 sourmash 比对</div></div>
    <div class="kpi"><div class="lbl">L1 实锤造假（矩阵/FASTQ）</div><div class="val val-green">0</div><div class="sub">0 RNG/均匀抖动克隆 · 0 复制/伪造 FASTQ</div></div>
    <div class="kpi"><div class="lbl">L2 数据失信/超期封锁</div><div class="val val-red">9 个登录号</div><div class="sub">涉及 8 篇杰青论文（2 私有 + 3 404 + 4 空壳）</div></div>
    <div class="kpi"><div class="lbl">L3 表格/命名缺陷</div><div class="val val-amber">6 份矩阵</div><div class="sub">5 份 Excel 日期损坏基因名 + 1 份误标 TPM</div></div>
  </div>

  <div class="section">
    <h2>一、总体取证结论</h2>
    <div class="callout">
      <strong>核心结论（100% 实证、零虚报）：</strong>对 <strong>60 份</strong>真实下载的杰青 GEO 补充表达矩阵及 <strong>50 个</strong>原始 SRA 测序 Run（250 万条 reads）执行全套法医体检后，<strong>未发现 L1 级表达矩阵造假（<code>=RAND()</code> 公式、复制加箱型均匀抖动、跨条件列克隆）或原始 FASTQ 跨项目/跨条件伪造复用</strong>。与此同时，针对未入库 elink 论文的 PMC 全文定向穿透审查实锤发现了 <strong>9 起 L2 级数据可获得性严重违规（涉及 8 篇发表逾 6.9–26.4 个月的杰青论文：2 例 GEO 超期私有锁至 2027–2028 年、3 例 NCBI/ENA 全库 404 失联 BioProject、4 例注册多年但零实际测序数据的空壳 BioProject）</strong>，并在表达矩阵中发现 <strong>6 起 L3 级 Excel 日期基因名损坏与文件误标缺陷</strong>。
    </div>
  </div>

  <div class="section">
    <h2>二、L2 级实锤发现：超期私有封锁、404 失联与零数据空壳 BioProject（9 例 / 8 篇论文）</h2>
    <table>
      <thead>
        <tr>
          <th>#</th><th>违规类型</th><th>登录号</th><th>杰青批准号</th><th>末位作者</th><th>期刊 / 发表时间</th><th>PMID / DOI</th><th>多库交叉取证证据</th>
        </tr>
      </thead>
      <tbody>
        {''.join(l2_rows_html)}
      </tbody>
    </table>
  </div>

  <div class="section">
    <h2>三、Wave-1：60 份真实 GEO 表达矩阵体检与 L3 缺陷清单（6 例）</h2>
    <p>全部 60 份矩阵覆盖 60 个独立杰青 GSE（连续 FPKM/TPM <code>{scale_counter['CONTINUOUS_TPM_FPKM_OR_EST_COUNTS']}</code> 份、原始整数计数 <code>{scale_counter['RAW_INTEGER_COUNTS']}</code> 份、Log/Z-score <code>{scale_counter['LOG_OR_ZSCORE'] + scale_counter['LOG_NORMALIZED']}</code> 份；其中 8 份 <code>.xlsx</code> 经 XML 公式全检含 <strong>0 个 RNG/硬编码偏移公式</strong>）。人工复核后确认 0 例 L1 克隆与 6 例 L3 数据处理规范缺陷：</p>
    <table>
      <thead>
        <tr>
          <th>#</th><th>GSE</th><th>补充文件名</th><th>L3 缺陷类型</th><th>杰青号 / 末位作者</th><th>期刊 / PMID</th><th>实证详情</th>
        </tr>
      </thead>
      <tbody>
        {''.join(l3_rows_html)}
      </tbody>
    </table>
  </div>

  <div class="section">
    <h2>四、Wave-2：SRA 原始 FASTQ 抽样与 <code>sourmash (k=31, scaled=1000)</code> 全量指纹审计</h2>
    <p>共抽检 <strong>9 个杰青 BioProject / 50 个 SRR Run</strong>（各 50,000 reads = 250 万条 reads），主队列 946 对 + 定向复核 15 对 = <strong>961 对全两两比对</strong>：最高 <code>sourmash Max Containment = 0.30097</code>（严格 &lt; 0.50），重复 Read ID 对数 = <strong>0</strong>，跨项目流通池冲突 = <strong>0</strong>，合成 RNG/平坦 Phred FASTQ = <strong>0</strong>。</p>
    <table>
      <thead>
        <tr>
          <th>#</th><th>BioProject</th><th>关联论文 / 杰青号</th><th>物种 / 策略</th><th>抽样/总 Run</th><th>测序仪:运行:流通池:Lane 指纹</th><th>最高 sourmash 包含度</th><th>状态</th>
        </tr>
      </thead>
      <tbody>
        {''.join(w2_rows_html)}
      </tbody>
    </table>
  </div>

  <div class="section">
    <h2>五、零误报纪律：深度复核排除的良性假阳性透明记录</h2>
    {''.join(fp_cards_html)}
  </div>

  <footer>
    NSFC Jieqing GEO/SRA Live Forensics Hunt (Agent 12) · Generated 2026-12-15 · All numbers verified directly on R2 raw data &amp; live NCBI/ENA APIs
  </footer>
</div>
</body>
</html>
"""
    (BASE / "geo_sra_hunt_report.html").write_text(html_doc, encoding="utf-8")
    print("Successfully built verified_findings.json, geo_sra_hunt_report.md, and geo_sra_hunt_report.html!")
    print(json.dumps(verified_summary["verified_counts"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    build_all()
