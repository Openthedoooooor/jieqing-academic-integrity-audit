#!/usr/bin/env python3
"""Unified High-Throughput Sequencing & Multi-Omics Forensics Orchestrator CLI.

Orchestrates (or aggregates pre-computed outputs from) all four Phase 2 omics forensics modules:
  1. accession_auditor   (R2): GEO/SRA/ENA/PRIDE/GSA/MTBLS live API verification
  2. fastq_forensics     (R2): Bandwidth-smart SRA sampling, Header fingerprints, sourmash MinHash
  3. ngscheckmate_runner (R1): Alignment-free human SNP genotype matching & sample-swap detection
  4. matrix_forensics    (R2): Raw-count integrity, duplicate/shifted columns, sex inference, TCGA sanity

Generates both a unified structured JSON report and a self-contained Chinese HTML forensic report.
"""

from __future__ import annotations

import argparse
import html
import json
import platform
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

try:
    from . import SEVERITY_LABELS_ZH, __version__, sort_findings, utc_now_iso
    from . import accession_auditor, fastq_forensics, matrix_forensics, ngscheckmate_runner
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from __init__ import SEVERITY_LABELS_ZH, __version__, sort_findings, utc_now_iso  # type: ignore
    import accession_auditor  # type: ignore
    import fastq_forensics  # type: ignore
    import matrix_forensics  # type: ignore
    import ngscheckmate_runner  # type: ignore


def _esc(val: Any) -> str:
    if val is None:
        return "-"
    return html.escape(str(val))


def compute_overall_verdict(findings: List[Dict[str, Any]]) -> Dict[str, Any]:
    l1 = sum(1 for f in findings if f.get("severity") == "L1")
    l2 = sum(1 for f in findings if f.get("severity") == "L2")
    l3 = sum(1 for f in findings if f.get("severity") == "L3")
    info = sum(1 for f in findings if f.get("severity") == "INFO")

    if l1 > 0:
        tier = "HIGH_RISK_L1"
        label_zh = f"高风险（检出 {l1} 项 L1 高确定性客观异常，须优先人工复核）"
        color = "#dc2626"
    elif l2 >= 2:
        tier = "MODERATE_HIGH_RISK_L2"
        label_zh = f"中高风险（检出 {l2} 项 L2 可疑技术异常，建议核查原始数据）"
        color = "#d97706"
    elif l2 == 1:
        tier = "MODERATE_RISK_L2"
        label_zh = "中等风险（检出 1 项 L2 待核查异常）"
        color = "#d97706"
    elif l3 > 0:
        tier = "LOW_RISK_L3"
        label_zh = f"低风险提示（仅 {l3} 项 L3 预警信号）"
        color = "#2563eb"
    else:
        tier = "CLEAN"
        label_zh = "未检出异常（已核查项均通过一致性校验）"
        color = "#16a34a"

    return {
        "risk_tier": tier,
        "verdict_zh": label_zh,
        "badge_color": color,
        "counts": {"L1": l1, "L2": l2, "L3": l3, "INFO": info, "total": len(findings)},
    }


def build_unified_report(
    paper_id: str,
    accession_res: Optional[Dict[str, Any]] = None,
    fastq_res: Optional[Dict[str, Any]] = None,
    ncm_res: Optional[Dict[str, Any]] = None,
    matrix_res: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Combine module outputs into a single canonical JSON report."""
    modules = {
        "accession_auditor": accession_res,
        "fastq_forensics": fastq_res,
        "ngscheckmate_runner": ncm_res,
        "matrix_forensics": matrix_res,
    }
    all_findings: List[Dict[str, Any]] = []
    executed_modules: List[str] = []
    for name, res in modules.items():
        if res:
            executed_modules.append(name)
            all_findings.extend(res.get("findings", []))

    sorted_findings = sort_findings(all_findings)
    verdict = compute_overall_verdict(sorted_findings)

    return {
        "schema_version": "1.0",
        "toolkit_version": __version__,
        "generated_at": utc_now_iso(),
        "paper_id": paper_id,
        "host": platform.node(),
        "executed_modules": executed_modules,
        "summary": verdict,
        "findings": sorted_findings,
        "module_results": {k: v for k, v in modules.items() if v is not None},
    }


def _severity_badge(sev: str) -> str:
    colors = {
        "L1": ("#fef2f2", "#b91c1c", "#fca5a5"),
        "L2": ("#fffbeb", "#b45309", "#fcd34d"),
        "L3": ("#eff6ff", "#1d4ed8", "#93c5fd"),
        "INFO": ("#f3f4f6", "#374151", "#d1d5db"),
    }
    bg, fg, bd = colors.get(sev, colors["INFO"])
    return (
        f'<span style="display:inline-block;padding:2px 8px;border-radius:12px;'
        f'font-weight:700;font-size:12px;background:{bg};color:{fg};border:1px solid {bd};">{_esc(sev)}</span>'
    )


def _render_heatmap_table(matrix: Dict[str, Dict[str, float]], title: str) -> str:
    if not matrix:
        return ""
    samples = list(matrix.keys())
    header_cells = "".join(f"<th>{_esc(s)}</th>" for s in samples)
    rows_html = []
    for s1 in samples:
        cells = [f"<td><strong>{_esc(s1)}</strong></td>"]
        for s2 in samples:
            val = float(matrix.get(s1, {}).get(s2, 0.0))
            if s1 == s2:
                bg = "#e5e7eb"
                fg = "#6b7280"
            elif val >= 0.80:
                bg = "#fecaca"
                fg = "#991b1b"
            elif val >= 0.40:
                bg = "#fde68a"
                fg = "#92400e"
            else:
                bg = "#f8fafc"
                fg = "#334155"
            cells.append(f'<td style="background:{bg};color:{fg};text-align:center;font-family:monospace;">{val:.3f}</td>')
        rows_html.append("<tr>" + "".join(cells) + "</tr>")
    return (
        f"<h4>{_esc(title)}</h4>"
        f'<div class="table-wrap"><table><thead><tr><th>Sample</th>{header_cells}</tr></thead>'
        f"<tbody>{''.join(rows_html)}</tbody></table></div>"
    )


def render_chinese_html_report(report: Dict[str, Any]) -> str:
    """Render a self-contained Chinese HTML forensic audit report."""
    summary = report["summary"]
    counts = summary["counts"]
    findings = report.get("findings", [])
    mods = report.get("module_results", {})

    # Findings table rows
    if findings:
        f_rows = []
        for f in findings:
            ev_json = json.dumps(f.get("evidence", {}), ensure_ascii=False)
            if len(ev_json) > 360:
                ev_json = ev_json[:360] + " ..."
            f_rows.append(
                "<tr>"
                f"<td>{_severity_badge(f.get('severity', 'INFO'))}</td>"
                f"<td><code>{_esc(f.get('finding_id'))}</code></td>"
                f"<td>{_esc(f.get('module'))}</td>"
                f"<td><strong>{_esc(f.get('title_zh'))}</strong><div class='sub'>{_esc(f.get('detail_zh'))}</div></td>"
                f"<td><code class='ev'>{_esc(ev_json)}</code></td>"
                "</tr>"
            )
        findings_section = (
            '<div class="table-wrap"><table><thead><tr>'
            "<th>证据等级</th><th>编号</th><th>模块</th><th>客观异常描述</th><th>机器取证摘要</th>"
            f"</tr></thead><tbody>{''.join(f_rows)}</tbody></table></div>"
        )
    else:
        findings_section = '<p class="ok-box">本次多组学核查未发现 L1/L2/L3 级技术异常。</p>'

    # Module 1: Accession Auditor
    acc_html = ""
    if "accession_auditor" in mods:
        ar = mods["accession_auditor"]
        rows = []
        for rec in ar.get("records", []):
            st = rec.get("status", "")
            st_cls = "badge-ok" if st.startswith("public") else ("badge-err" if st == "not_found" else "badge-warn")
            rows.append(
                "<tr>"
                f"<td><code>{_esc(rec.get('accession'))}</code></td>"
                f"<td>{_esc(rec.get('repository_type'))}</td>"
                f'<td><span class="{st_cls}">{_esc(st)}</span></td>'
                f"<td>{_esc(rec.get('sample_count'))} (Runs: {_esc(rec.get('run_count'))})</td>"
                f"<td>{_esc(', '.join(rec.get('organisms', [])[:3]) or '-')}</td>"
                f"<td>{_esc(', '.join(rec.get('library_strategies', [])[:3]) or '-')}</td>"
                f"<td>{_esc(', '.join(rec.get('instrument_models', [])[:3]) or '-')}</td>"
                f"<td>{_esc(rec.get('release_date'))}</td>"
                f"<td>{_esc((rec.get('title') or '-')[:90])}</td>"
                "</tr>"
            )
        acc_html = (
            '<section class="card"><h2>二、公共组学数据库登录号与元数据核验（accession_auditor）</h2>'
            '<div class="table-wrap"><table><thead><tr>'
            "<th>登录号</th><th>库类型</th><th>公开状态</th><th>样本 / Run 数</th><th>实测物种</th>"
            "<th>建库策略</th><th>仪器型号</th><th>公开日期</th><th>官方项目标题</th>"
            f"</tr></thead><tbody>{''.join(rows) or '<tr><td colspan=9>无登录号记录</td></tr>'}</tbody></table></div></section>"
        )

    # Module 2: FASTQ Forensics
    fq_html = ""
    if "fastq_forensics" in mods:
        fr = mods["fastq_forensics"]
        p_rows = []
        for sid, prof in fr.get("sample_profiles", {}).items():
            fcs = ", ".join(list(prof.get("flowcell_lanes", {}).keys())[:3]) or "-"
            p_rows.append(
                "<tr>"
                f"<td><strong>{_esc(sid)}</strong></td>"
                f"<td>{_esc(prof.get('reads_analyzed'))}</td>"
                f"<td>{_esc(prof.get('mean_read_length'))} bp</td>"
                f"<td><code>{_esc(fcs)}</code></td>"
                f"<td>{_esc(prof.get('stripped_or_other_fraction'))}</td>"
                f"<td>{_esc(prof.get('sourmash_num_hashes'))}</td>"
                "</tr>"
            )
        heatmap = _render_heatmap_table(
            fr.get("sourmash_containment_matrix", {}),
            "sourmash MinHash Max Containment 相似度矩阵（k=31, scaled=1000；红色 ≥0.80 为 L1 高度重复）",
        )
        fq_html = (
            '<section class="card"><h2>三、FASTQ 仪器指纹与 sourmash MinHash 查重（fastq_forensics）</h2>'
            '<div class="table-wrap"><table><thead><tr>'
            "<th>样本 ID</th><th>分析 Reads 数</th><th>平均读长</th><th>测序仪/Flowcell/Lane 指纹</th>"
            "<th>异常 Header 占比</th><th>MinHash 哈希数</th>"
            f"</tr></thead><tbody>{''.join(p_rows)}</tbody></table></div>"
            f"{heatmap}</section>"
        )

    # Module 3: NGSCheckMate
    ncm_html = ""
    if "ngscheckmate_runner" in mods:
        nr = mods["ngscheckmate_runner"]
        n_rows = []
        for p in nr.get("pair_results", []):
            ev = p.get("evaluation", "")
            ev_cls = "badge-err" if ev.startswith("L1") else ("badge-ok" if ev.startswith("expected") else "badge-warn")
            n_rows.append(
                "<tr>"
                f"<td>{_esc(p.get('sample_a'))} ({_esc(p.get('donor_a'))})</td>"
                f"<td>{_esc(p.get('sample_b'))} ({_esc(p.get('donor_b'))})</td>"
                f"<td><strong>{_esc(p.get('ncm_call'))}</strong></td>"
                f"<td><code>{p.get('vaf_correlation', 0):.4f}</code></td>"
                f"<td>{p.get('min_depth', 0):.2f}</td>"
                f'<td><span class="{ev_cls}">{_esc(ev)}</span></td>'
                "</tr>"
            )
        ncm_html = (
            '<section class="card"><h2>四、NGSCheckMate 免比对人类 SNP 基因型核验（ngscheckmate_runner / R1）</h2>'
            '<div class="table-wrap"><table><thead><tr>'
            "<th>样本 A (宣称供体)</th><th>样本 B (宣称供体)</th><th>基因型判定</th>"
            "<th>VAF 相关系数 r</th><th>最小平均深度</th><th>一致性结论</th>"
            f"</tr></thead><tbody>{''.join(n_rows) or '<tr><td colspan=6>无样本对记录</td></tr>'}</tbody></table></div></section>"
        )

    # Module 4: Matrix Forensics
    mat_html = ""
    if "matrix_forensics" in mods:
        mr = mods["matrix_forensics"]
        parts = []
        raw_c = mr.get("raw_count_integrity") or {}
        if raw_c:
            parts.append(
                f"<p><strong>原始计数矩阵核验（类型：{_esc(raw_c.get('matrix_type_claimed'))}）：</strong>"
                f"非整数单元格 <code>{_esc(raw_c.get('non_integer_cell_count'))}</code> "
                f"（占比 {_esc(raw_c.get('non_integer_ratio'))}），负值单元格 <code>{_esc(raw_c.get('negative_cell_count'))}</code>。</p>"
            )
        dup_c = mr.get("column_duplication") or {}
        if dup_c.get("suspicious_pairs"):
            d_rows = []
            for p in dup_c["suspicious_pairs"]:
                d_rows.append(
                    "<tr>"
                    f"<td>{_esc(p.get('sample_a'))}</td>"
                    f"<td>{_esc(p.get('sample_b'))}</td>"
                    f"<td><span class='badge-err'>{_esc(p.get('anomaly_type'))}</span></td>"
                    f"<td><code>{_esc(p.get('pearson_r'))}</code></td>"
                    f"<td><code>{_esc(json.dumps({k: v for k, v in p.items() if k not in ('sample_a','sample_b','anomaly_type','pearson_r')}, ensure_ascii=False))}</code></td>"
                    "</tr>"
                )
            parts.append(
                "<h4>异常重复 / 恒定偏移 / 线性变换样本列</h4>"
                '<div class="table-wrap"><table><thead><tr>'
                "<th>样本 A</th><th>样本 B</th><th>异常类型</th><th>Pearson r</th><th>变换参数</th>"
                f"</tr></thead><tbody>{''.join(d_rows)}</tbody></table></div>"
            )
        sex_c = mr.get("biological_sex_check") or {}
        if sex_c.get("samples"):
            s_rows = []
            for sid, sr in sex_c["samples"].items():
                cls = "badge-err" if sr.get("mismatch") else "badge-ok"
                s_rows.append(
                    "<tr>"
                    f"<td>{_esc(sid)}</td>"
                    f"<td>{_esc(sr.get('claimed_sex'))}</td>"
                    f"<td>{_esc(sr.get('inferred_sex'))} ({_esc(sr.get('confidence'))})</td>"
                    f"<td><code>{_esc(sr.get('xist_log2'))}</code></td>"
                    f"<td><code>{_esc(sr.get('y_mean_log2'))}</code></td>"
                    f'<td><span class="{cls}">{"性别矛盾 L1" if sr.get("mismatch") else "一致/无冲突"}</span></td>'
                    "</tr>"
                )
            parts.append(
                "<h4>转录组生物性别（XIST vs Y 染色体标志基因）与临床表核验</h4>"
                '<div class="table-wrap"><table><thead><tr>'
                "<th>样本 ID</th><th>临床标注性别</th><th>推断生物性别</th><th>XIST (log2)</th><th>Y 标志均值 (log2)</th><th>核验结果</th>"
                f"</tr></thead><tbody>{''.join(s_rows)}</tbody></table></div>"
            )
        tcga_c = mr.get("tcga_cohort_sanity") or {}
        if tcga_c.get("details"):
            t_rows = []
            for d in tcga_c["details"]:
                ref = d.get("official_reference") or {}
                cl = d.get("claim") or {}
                cls = "badge-ok" if d.get("status") == "consistent" else "badge-err"
                t_rows.append(
                    "<tr>"
                    f"<td><strong>TCGA-{_esc(d.get('cancer_type'))}</strong></td>"
                    f"<td>Tumor={_esc(cl.get('claimed_tumor'))}, Normal={_esc(cl.get('claimed_normal'))}</td>"
                    f"<td>RNA-Seq Tumor={_esc(ref.get('rnaseq_tumor'))}, Normal={_esc(ref.get('rnaseq_normal'))}, MaxCases={_esc(ref.get('total_cases_max'))}</td>"
                    f'<td><span class="{cls}">{_esc(d.get("status"))}</span></td>'
                    "</tr>"
                )
            parts.append(
                "<h4>TCGA 官方 33 癌种样本量基准核验</h4>"
                '<div class="table-wrap"><table><thead><tr>'
                "<th>TCGA 癌种</th><th>论文声称样本数</th><th>GDC 官方基准参考</th><th>核验结论</th>"
                f"</tr></thead><tbody>{''.join(t_rows)}</tbody></table></div>"
            )
        mat_html = (
            '<section class="card"><h2>五、基因表达与蛋白矩阵取证分析（matrix_forensics）</h2>'
            + ("".join(parts) or "<p>无矩阵分析明细。</p>")
            + "</section>"
        )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>高通量测序与多组学数据取证审查报告 - {_esc(report.get('paper_id'))}</title>
<style>
  :root {{ --bg:#f8fafc; --card:#ffffff; --ink:#0f172a; --muted:#475569; --border:#e2e8f0; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:24px; background:var(--bg); color:var(--ink); font-family:"Microsoft YaHei","PingFang SC",-apple-system,sans-serif; line-height:1.6; }}
  .container {{ max-width:1280px; margin:0 auto; }}
  header {{ background:linear-gradient(135deg,#0f172a,#1e3a5f); color:#fff; padding:24px 28px; border-radius:14px; margin-bottom:18px; }}
  header h1 {{ margin:0 0 6px; font-size:22px; }}
  header .meta {{ font-size:13px; color:#cbd5e1; }}
  .verdict {{ display:inline-block; margin-top:12px; padding:6px 14px; border-radius:999px; font-weight:700; font-size:14px; background:{summary['badge_color']}; color:#fff; }}
  .notice {{ background:#eff6ff; border-left:4px solid #2563eb; padding:12px 16px; border-radius:8px; margin-bottom:18px; font-size:13px; color:#1e3a8a; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; margin-bottom:18px; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:14px 16px; }}
  .kpi .num {{ font-size:28px; font-weight:800; }}
  .kpi .lbl {{ font-size:12px; color:var(--muted); }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:18px 20px; margin-bottom:16px; }}
  .card h2 {{ margin:0 0 12px; font-size:17px; border-bottom:1px solid var(--border); padding-bottom:8px; }}
  .card h4 {{ margin:14px 0 8px; font-size:14px; color:#1e293b; }}
  .table-wrap {{ overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th, td {{ border:1px solid var(--border); padding:8px 10px; text-align:left; vertical-align:top; }}
  th {{ background:#f1f5f9; font-weight:700; white-space:nowrap; }}
  .sub {{ color:var(--muted); font-size:12px; margin-top:4px; }}
  code {{ background:#f1f5f9; padding:1px 5px; border-radius:4px; font-size:12px; }}
  code.ev {{ display:block; max-width:340px; word-break:break-all; white-space:pre-wrap; }}
  .badge-ok {{ background:#dcfce7; color:#166534; padding:2px 8px; border-radius:10px; font-weight:600; font-size:12px; }}
  .badge-warn {{ background:#fef3c7; color:#92400e; padding:2px 8px; border-radius:10px; font-weight:600; font-size:12px; }}
  .badge-err {{ background:#fee2e2; color:#991b1b; padding:2px 8px; border-radius:10px; font-weight:700; font-size:12px; }}
  .ok-box {{ background:#f0fdf4; border:1px solid #bbf7d0; color:#166534; padding:12px 14px; border-radius:8px; }}
  footer {{ text-align:center; font-size:12px; color:var(--muted); margin-top:20px; }}
</style>
</head>
<body>
<div class="container">
  <header>
    <h1>高通量测序与多组学数据完整性取证报告</h1>
    <div class="meta">
      审查对象：<strong>{_esc(report.get('paper_id'))}</strong> &nbsp;|&nbsp;
      生成时间：{_esc(report.get('generated_at'))} &nbsp;|&nbsp;
      执行模块：{_esc(', '.join(report.get('executed_modules', [])) or '-')} &nbsp;|&nbsp;
      工具版本：v{_esc(report.get('toolkit_version'))}
    </div>
    <div class="verdict">{_esc(summary['verdict_zh'])}</div>
  </header>

  <div class="notice">
    <strong>客观合规声明：</strong>本报告由自动化多组学取证引擎生成，严格记录可复现的客观技术异常与数据不一致（L1/L2/L3 分级），不直接对研究者的主观意图作出学术不端定性。所有 L1/L2 告警均须结合原始测序数据、实验记录与独立人工复核最终确认。
  </div>

  <div class="kpi-grid">
    <div class="kpi"><div class="num" style="color:#dc2626;">{counts['L1']}</div><div class="lbl">{_esc(SEVERITY_LABELS_ZH['L1'])}</div></div>
    <div class="kpi"><div class="num" style="color:#d97706;">{counts['L2']}</div><div class="lbl">{_esc(SEVERITY_LABELS_ZH['L2'])}</div></div>
    <div class="kpi"><div class="num" style="color:#2563eb;">{counts['L3']}</div><div class="lbl">{_esc(SEVERITY_LABELS_ZH['L3'])}</div></div>
    <div class="kpi"><div class="num" style="color:#0f172a;">{len(report.get('executed_modules', []))}</div><div class="lbl">已执行取证子模块数</div></div>
  </div>

  <section class="card">
    <h2>一、多组学取证风险发现总览</h2>
    {findings_section}
  </section>

  {acc_html}
  {fq_html}
  {ncm_html}
  {mat_html}

  <footer>Paper Data Integrity Audit &mdash; Phase 2 High-Throughput Sequencing &amp; Multi-Omics Forensics Engine</footer>
</div>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Unified Multi-Omics Forensics Orchestrator CLI -> Structured JSON + Chinese HTML Report."
    )
    parser.add_argument("--paper-id", type=str, required=True, help="Paper identifier (DOI / PMID / custom ID).")
    # Accession module inputs
    parser.add_argument("--text-file", type=str, help="Manuscript text/XML file for accession & TCGA claim extraction.")
    parser.add_argument("--accessions", nargs="*", default=[], help="Explicit omics accession IDs.")
    parser.add_argument("--claims-json", type=str, help="Paper metadata claims JSON for accession verification.")
    parser.add_argument("--accession-json", type=str, help="Pre-computed accession_auditor JSON output.")
    # FASTQ module inputs
    parser.add_argument("--fastq-dir", type=str, help="Directory of FASTQ files for fastq_forensics.")
    parser.add_argument("--fastq-manifest", type=str, help="Manifest JSON for fastq_forensics.")
    parser.add_argument("--srr-list", nargs="*", default=[], help="SRR/ERR/DRR accessions to sample & audit.")
    parser.add_argument("--max-reads", type=int, default=50000)
    parser.add_argument("--sig-index-dir", type=str, default=fastq_forensics.DEFAULT_SIG_INDEX_DIR)
    parser.add_argument("--fastq-json", type=str, help="Pre-computed fastq_forensics JSON output.")
    # NGSCheckMate module inputs
    parser.add_argument("--ncm-json", type=str, help="Pre-computed R1 ngscheckmate_runner JSON output.")
    parser.add_argument("--ncm-manifest", type=str, help="Run NGSCheckMate locally (on R1) with manifest JSON.")
    parser.add_argument("--ncm-out-dir", type=str, default=f"{ngscheckmate_runner.DEFAULT_R1_WORKDIR}/runs/orchestrator")
    # Matrix module inputs
    parser.add_argument("--matrix", type=str, help="Expression/proteomics matrix file path.")
    parser.add_argument("--matrix-type", default="auto")
    parser.add_argument("--clinical", type=str, help="Clinical metadata JSON/CSV/TSV for sex verification.")
    parser.add_argument("--tcga-claims", type=str, help="TCGA claimed cohorts JSON.")
    parser.add_argument("--matrix-json", type=str, help="Pre-computed matrix_forensics JSON output.")
    # Outputs
    parser.add_argument("--out-json", type=str, required=True, help="Output unified JSON report path.")
    parser.add_argument("--out-html", type=str, required=True, help="Output Chinese HTML report path.")
    args = parser.parse_args()

    acc_res = json.loads(Path(args.accession_json).read_text(encoding="utf-8")) if args.accession_json else None
    fq_res = json.loads(Path(args.fastq_json).read_text(encoding="utf-8")) if args.fastq_json else None
    ncm_res = json.loads(Path(args.ncm_json).read_text(encoding="utf-8")) if args.ncm_json else None
    mat_res = json.loads(Path(args.matrix_json).read_text(encoding="utf-8")) if args.matrix_json else None

    paper_text = ""
    if args.text_file:
        paper_text = accession_auditor.extract_text_from_file(Path(args.text_file))

    # 1) Accession Auditor
    if acc_res is None and (args.accessions or paper_text):
        extracted = accession_auditor.extract_accessions(paper_text) if paper_text else []
        acc_list = list(args.accessions) + [e["accession"] for e in extracted]
        if acc_list:
            claims = json.loads(Path(args.claims_json).read_text(encoding="utf-8")) if args.claims_json else {}
            auditor = accession_auditor.AccessionAuditor()
            acc_res = auditor.audit_many(acc_list, claimed_metadata=claims)
            acc_res["extracted_mentions"] = extracted

    # 2) FASTQ Forensics
    if fq_res is None and (args.fastq_dir or args.fastq_manifest or args.srr_list):
        samples: List[Dict[str, Any]] = []
        if args.fastq_manifest:
            samples.extend(json.loads(Path(args.fastq_manifest).read_text(encoding="utf-8")))
        if args.fastq_dir:
            samples.extend(fastq_forensics._discover_fastqs_in_dir(Path(args.fastq_dir)))
        sra_logs = []
        for srr in args.srr_list:
            srec = fastq_forensics.sample_sra_run(
                srr, Path(fastq_forensics.DEFAULT_TMP_DIR) / "sra_samples", max_reads=args.max_reads
            )
            sra_logs.append(srec)
            samples.append({"sample_id": srec["accession"], "fastq_path": srec["output_fastq"]})
        fq_res = fastq_forensics.audit_fastq_cohort(
            samples=samples,
            study_id=args.paper_id,
            max_reads=args.max_reads,
            sig_index_dir=Path(args.sig_index_dir) if args.sig_index_dir else None,
        )
        if sra_logs:
            fq_res["sra_sampling_logs"] = sra_logs

    # 3) NGSCheckMate (if executed directly on R1)
    if ncm_res is None and args.ncm_manifest:
        ncm_samples = json.loads(Path(args.ncm_manifest).read_text(encoding="utf-8"))
        ncm_res = ngscheckmate_runner.run_ngscheckmate_fastq(
            samples=ncm_samples, out_dir=Path(args.ncm_out_dir), prefix=args.paper_id.replace("/", "_")
        )

    # 4) Matrix Forensics
    if mat_res is None and (args.matrix or args.tcga_claims or paper_text):
        df = matrix_forensics.load_expression_matrix(Path(args.matrix)) if args.matrix else None
        clin = matrix_forensics._load_clinical_sex_file(Path(args.clinical)) if args.clinical else None
        tcga_claims: List[Dict[str, Any]] = []
        if args.tcga_claims:
            tcga_claims.extend(json.loads(Path(args.tcga_claims).read_text(encoding="utf-8")))
        if paper_text:
            tcga_claims.extend(matrix_forensics.extract_tcga_claims_from_text(paper_text))
        if df is not None or tcga_claims:
            mat_res = matrix_forensics.audit_expression_matrix(
                df=df,
                matrix_type=args.matrix_type,
                clinical_sex_map=clin,
                tcga_claims=tcga_claims or None,
            )

    unified = build_unified_report(
        paper_id=args.paper_id,
        accession_res=acc_res,
        fastq_res=fq_res,
        ncm_res=ncm_res,
        matrix_res=mat_res,
    )

    out_json = Path(args.out_json)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(unified, ensure_ascii=False, indent=2), encoding="utf-8")

    out_html = Path(args.out_html)
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(render_chinese_html_report(unified), encoding="utf-8")
    print(f"Unified JSON written: {out_json}")
    print(f"Chinese HTML written: {out_html}")
    print(f"Verdict: {unified['summary']['verdict_zh']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
