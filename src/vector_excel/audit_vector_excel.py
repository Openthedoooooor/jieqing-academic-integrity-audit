"""
Unified Phase 2 CLI & Forensic Report Generator for:
- Source Data Excel & CSV Forensics (excel_forensics.py)
- PDF Vector Graphics Spectral & Scatter Forensics (pdf_vector_spectra.py)
- Statistical & Numerical Integrity Forensics (stat_forensics.py)

Outputs standardized L1/L2/L3 JSON and a self-contained Chinese HTML forensic report
with embedded base64 evidence overlay plots.
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore[no-redef]

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "vector_excel"

from .excel_forensics import audit_excel_files
from .pdf_vector_spectra import audit_pdf_vectors
from .schema import (
    SCHEMA_VERSION,
    ForensicFinding,
    dump_json,
    sort_findings,
    summarize_findings,
    utc_now_iso,
)
from .stat_forensics import audit_statistics

ENGINE_VERSIONS = {
    "schema_version": SCHEMA_VERSION,
    "excel_forensics": "1.0.0",
    "pdf_vector_spectra": "1.0.0",
    "stat_forensics": "1.0.0",
}


def _extract_pdf_text(pdf_paths: Sequence[Path]) -> str:
    chunks: List[str] = []
    for fp in pdf_paths:
        if not fp.exists():
            continue
        try:
            doc = pymupdf.open(str(fp))
            for page in doc:
                chunks.append(page.get_text("text"))
            doc.close()
        except Exception:
            continue
    return "\n".join(chunks)


def _encode_png_b64(img_path: Optional[str]) -> Optional[str]:
    if not img_path:
        return None
    p = Path(img_path)
    if not p.exists() or not p.is_file():
        return None
    data = p.read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


def _esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def render_chinese_html_report(report: Dict[str, Any]) -> str:
    """Render a clean, self-contained Chinese forensic HTML report."""
    paper_id = report.get("paper_id", "UNKNOWN")
    ts = report.get("timestamp_utc", "")
    summary = report.get("summary", {})
    counts = summary.get("counts_by_tier", {"L1": 0, "L2": 0, "L3": 0})
    risk = summary.get("overall_risk_level", "CLEAN")

    risk_map = {
        "HIGH_L1": ("高优先复核（检出 L1 级客观异常）", "#b91c1c", "#fef2f2"),
        "MEDIUM_L2": ("中度关注（检出 L2 级待核查项）", "#b45309", "#fffbeb"),
        "LOW_L3_TRIAGE": ("低风险分诊提示（仅 L3 统计分布预警）", "#1d4ed8", "#eff6ff"),
        "CLEAN": ("未检出自动化异常", "#15803d", "#f0fdf4"),
    }
    risk_label, risk_fg, risk_bg = risk_map.get(risk, ("未知状态", "#374151", "#f3f4f6"))

    details = report.get("engine_details", {})
    excel_det = details.get("excel_forensics") or {}
    vec_det = details.get("pdf_vector_spectra") or {}
    stat_det = details.get("stat_forensics") or {}

    n_excel_files = len(excel_det.get("files_audited", []))
    n_excel_segs = excel_det.get("numeric_segments_scanned", 0)
    n_curves = len(vec_det.get("curve_inventory", []))
    n_scatters = len(vec_det.get("scatter_inventory", []))
    n_statchecks = len(stat_det.get("statcheck_results", []))

    findings: List[Dict[str, Any]] = report.get("findings", [])
    tier_sections = [
        ("L1", "L1 级：高确定性客观技术异常（须优先进入双人独立人工复核）", "#dc2626", "#fef2f2"),
        ("L2", "L2 级：中高度可疑项（须交叉核对原始实验记录与原始数据）", "#d97706", "#fffbeb"),
        ("L3", "L3 级：统计分布与元数据预警（仅作队列优先级分诊，绝不单独定性）", "#2563eb", "#eff6ff"),
    ]

    engine_zh = {
        "excel_forensics": "Source Data Excel / CSV 审计",
        "pdf_vector_spectra": "PDF 矢量图谱与散点取证",
        "stat_forensics": "统计与数值一致性校验",
    }

    findings_html_parts: List[str] = []
    for tier_code, tier_heading, accent, bg in tier_sections:
        tier_items = [f for f in findings if f.get("tier") == tier_code]
        if not tier_items:
            continue
        cards_html: List[str] = []
        for f in tier_items:
            fid = _esc(f.get("finding_id", ""))
            eng = _esc(engine_zh.get(f.get("engine", ""), f.get("engine", "")))
            cat = _esc(f.get("category", ""))
            title = _esc(f.get("title", ""))
            summary_zh = _esc(f.get("summary_zh", ""))

            # Compact metrics grid
            metrics = f.get("metrics") or {}
            metric_rows = []
            for mk, mv in list(metrics.items())[:10]:
                if isinstance(mv, (dict, list)) and len(str(mv)) > 120:
                    continue
                metric_rows.append(
                    f"<tr><td class='kv-k'>{_esc(mk)}</td><td class='kv-v'>{_esc(mv)}</td></tr>"
                )
            metrics_tbl = (
                f"<table class='kv-table'><thead><tr><th>核心指标</th><th>实测值</th></tr></thead>"
                f"<tbody>{''.join(metric_rows)}</tbody></table>"
                if metric_rows
                else ""
            )

            # Location block
            loc = f.get("location") or {}
            loc_str = _esc(json.dumps(loc, ensure_ascii=False))

            # Optional raw value comparison for Excel hits
            ev = f.get("evidence") or {}
            ev_html = ""
            if "raw_values_a" in ev and "raw_values_b" in ev:
                va = ev["raw_values_a"]
                vb = ev["raw_values_b"]
                deltas = ev.get("pointwise_deltas")
                rows_ev = []
                for idx_r in range(min(len(va), len(vb), 10)):
                    d_col = f"<td>{_esc(deltas[idx_r])}</td>" if deltas and idx_r < len(deltas) else ""
                    rows_ev.append(
                        f"<tr><td>#{idx_r+1}</td><td><code>{_esc(va[idx_r])}</code></td>"
                        f"<td><code>{_esc(vb[idx_r])}</code></td>{d_col}</tr>"
                    )
                d_hdr = "<th>逐点差值 (B-A)</th>" if deltas else ""
                ev_html = (
                    "<div class='ev-box'><div class='ev-title'>XML 原始 IEEE-754 数值逐点比对（前10点）</div>"
                    f"<table class='data-table'><thead><tr><th>序号</th><th>序列 A 原始串</th><th>序列 B 原始串</th>{d_hdr}</tr></thead>"
                    f"<tbody>{''.join(rows_ev)}</tbody></table></div>"
                )

            # Embedded base64 PNG plot
            b64_uri = _encode_png_b64(f.get("evidence_plot"))
            plot_html = ""
            if b64_uri:
                plot_html = (
                    f"<div class='plot-box'><img src='{b64_uri}' alt='Forensic plot {fid}' />"
                    f"<div class='plot-cap'>证据图文件：<code>{_esc(f.get('evidence_plot'))}</code></div></div>"
                )

            cards_html.append(
                f"""
                <div class="finding-card" style="border-left: 5px solid {accent};">
                  <div class="card-head">
                    <span class="badge" style="background:{accent};color:#fff;">{tier_code}</span>
                    <span class="badge badge-eng">{eng}</span>
                    <span class="badge badge-cat">{cat}</span>
                    <span class="fid">{fid}</span>
                  </div>
                  <h3 class="card-title">{title}</h3>
                  <p class="card-zh">{summary_zh}</p>
                  <div class="loc-line"><strong>定位坐标：</strong><code>{loc_str}</code></div>
                  {metrics_tbl}
                  {ev_html}
                  {plot_html}
                </div>
                """
            )

        findings_html_parts.append(
            f"""
            <section class="tier-section">
              <h2 class="tier-heading" style="color:{accent};background:{bg};border-left:5px solid {accent};">
                {tier_heading}（{len(tier_items)} 项）
              </h2>
              {''.join(cards_html)}
            </section>
            """
        )

    if not findings_html_parts:
        findings_html_parts.append(
            "<section class='clean-box'><h3>未检测到 L1 / L2 / L3 级自动化异常</h3>"
            "<p>全部已扫描的 Excel 原始数据列、PDF 矢量曲线/散点及统计检验表达式均通过自动化一致性核查。</p></section>"
        )

    # Appendix 1: Excel metadata & sheets
    excel_app_html = ""
    wb_sums = excel_det.get("workbook_summaries") or []
    if wb_sums:
        rows_wb = []
        for wb in wb_sums:
            cm = wb.get("core_metadata") or {}
            sheets_desc = ", ".join(
                f"{s['name']}({s['state']}, {s['numeric_cells']}数/{s['formula_cells']}公式)"
                for s in wb.get("sheets", [])
            )
            rows_wb.append(
                f"<tr><td>{_esc(wb.get('file_name'))}</td>"
                f"<td>{_esc(cm.get('creator', '-'))} / {_esc(cm.get('lastModifiedBy', '-'))}</td>"
                f"<td>{_esc(cm.get('created', '-'))}<br/>{_esc(cm.get('modified', '-'))}</td>"
                f"<td>{_esc(sheets_desc)}</td></tr>"
            )
        excel_app_html = (
            "<section class='appendix'><h2>附录 A：Source Data Excel / CSV 文件元数据与结构盘点</h2>"
            "<table class='data-table'><thead><tr><th>文件名</th><th>创建者 / 最后修改者</th>"
            "<th>创建 / 修改时间</th><th>工作表结构摘要</th></tr></thead>"
            f"<tbody>{''.join(rows_wb)}</tbody></table></section>"
        )

    # Appendix 2: Vector curves & scatter inventory
    vec_app_html = ""
    c_inv = vec_det.get("curve_inventory") or []
    s_inv = vec_det.get("scatter_inventory") or []
    if c_inv or s_inv:
        rows_c = [
            f"<tr><td>{_esc(c['curve_id'])}</td><td>{_esc(c['pdf'])}</td><td>P.{c['page']}</td>"
            f"<td><span class='swatch' style='background:{_esc(c['color'])}'></span>{_esc(c['color'])}</td>"
            f"<td>{c['n_vertices']}</td><td>{c['x_span_pt']} × {c['y_span_pt']} pt</td></tr>"
            for c in c_inv[:80]
        ]
        vec_app_html = (
            "<section class='appendix'><h2>附录 B：PDF 矢量图谱与散点分组盘点</h2>"
            f"<p>共提取矢量曲线 {len(c_inv)} 条、矢量散点分组 {len(s_inv)} 组。</p>"
            + (
                "<table class='data-table'><thead><tr><th>曲线 ID</th><th>PDF</th><th>页码</th>"
                "<th>颜色</th><th>顶点数</th><th>包围盒尺寸</th></tr></thead>"
                f"<tbody>{''.join(rows_c)}</tbody></table>"
                if rows_c
                else ""
            )
            + "</section>"
        )

    # Appendix 3: statcheck table
    stat_app_html = ""
    sc_list = stat_det.get("statcheck_results") or []
    if sc_list:
        rows_sc = []
        for sc in sc_list[:100]:
            st_lbl = (
                "<span style='color:#dc2626;font-weight:700;'>决策反转</span>"
                if sc["decision_error"]
                else (
                    "<span style='color:#d97706;font-weight:700;'>算术不符</span>"
                    if not sc["consistent"]
                    else "<span style='color:#15803d;'>一致</span>"
                )
            )
            rows_sc.append(
                f"<tr><td><code>{_esc(sc['raw_match'])}</code></td><td>{_esc(sc['test_type'])}</td>"
                f"<td>{_esc(sc['p_operator'])} {sc['p_reported']}</td>"
                f"<td>{sc['p_recomputed']:.5f}</td><td>{st_lbl}</td></tr>"
            )
        stat_app_html = (
            "<section class='appendix'><h2>附录 C：正文统计检验表达式（statcheck）全量重算清单</h2>"
            "<table class='data-table'><thead><tr><th>原文表达式</th><th>检验类型</th>"
            "<th>报告 p 值</th><th>重算双尾 p 值</th><th>一致性判定</th></tr></thead>"
            f"<tbody>{''.join(rows_sc)}</tbody></table></section>"
        )

    inputs_str = _esc(json.dumps(report.get("inputs", {}), ensure_ascii=False))

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>论文数据完整性取证报告 — {_esc(paper_id)}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
    margin: 0; padding: 24px; background: #f8fafc; color: #0f172a; line-height: 1.6;
  }}
  .container {{ max-width: 1180px; margin: 0 auto; }}
  .header {{
    background: #0f172a; color: #f8fafc; padding: 24px 28px; border-radius: 12px;
    margin-bottom: 18px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;
  }}
  .header h1 {{ margin: 0 0 6px 0; font-size: 22px; }}
  .header .sub {{ font-size: 13px; color: #cbd5e1; }}
  .risk-pill {{
    padding: 10px 16px; border-radius: 8px; font-weight: 700; font-size: 14px;
    color: {risk_fg}; background: {risk_bg}; border: 1px solid {risk_fg};
  }}
  .disclaimer {{
    background: #fefce8; border: 1px solid #facc15; border-left: 5px solid #ca8a04;
    padding: 12px 16px; border-radius: 8px; font-size: 13.5px; color: #713f12; margin-bottom: 18px;
  }}
  .kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 14px; margin-bottom: 22px;
  }}
  .kpi {{
    background: #fff; border-radius: 10px; padding: 16px 18px;
    box-shadow: 0 1px 3px rgba(15,23,42,0.08); border-top: 4px solid #cbd5e1;
  }}
  .kpi .num {{ font-size: 28px; font-weight: 800; margin: 4px 0; }}
  .kpi .lbl {{ font-size: 13px; color: #475569; }}
  .tier-section {{ margin-bottom: 26px; }}
  .tier-heading {{
    font-size: 16px; padding: 10px 14px; border-radius: 8px; margin: 0 0 12px 0;
  }}
  .finding-card {{
    background: #fff; border-radius: 10px; padding: 16px 20px; margin-bottom: 14px;
    box-shadow: 0 1px 4px rgba(15,23,42,0.08);
  }}
  .card-head {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 6px; }}
  .badge {{ font-size: 11.5px; font-weight: 700; padding: 2px 8px; border-radius: 999px; }}
  .badge-eng {{ background: #e2e8f0; color: #1e293b; }}
  .badge-cat {{ background: #f1f5f9; color: #475569; font-family: monospace; }}
  .fid {{ margin-left: auto; font-family: monospace; font-size: 12px; color: #64748b; }}
  .card-title {{ margin: 4px 0 6px 0; font-size: 15.5px; color: #0f172a; }}
  .card-zh {{ margin: 0 0 10px 0; font-size: 14px; color: #1e293b; }}
  .loc-line {{ font-size: 12.5px; color: #475569; margin-bottom: 10px; word-break: break-all; }}
  .kv-table, .data-table {{
    width: 100%; border-collapse: collapse; font-size: 12.5px; margin: 8px 0 10px 0;
  }}
  .kv-table th, .kv-table td, .data-table th, .data-table td {{
    border: 1px solid #e2e8f0; padding: 6px 8px; text-align: left;
  }}
  .kv-table th, .data-table th {{ background: #f8fafc; font-weight: 600; color: #334155; }}
  .kv-k {{ width: 32%; font-family: monospace; color: #334155; }}
  .ev-box {{ margin-top: 10px; }}
  .ev-title {{ font-size: 12.5px; font-weight: 700; color: #334155; margin-bottom: 4px; }}
  .plot-box {{ margin-top: 12px; text-align: center; background: #f8fafc; padding: 10px; border-radius: 8px; border: 1px solid #e2e8f0; }}
  .plot-box img {{ max-width: 100%; height: auto; border-radius: 4px; }}
  .plot-cap {{ font-size: 11.5px; color: #64748b; margin-top: 6px; }}
  .appendix {{
    background: #fff; border-radius: 10px; padding: 18px 20px; margin-top: 18px;
    box-shadow: 0 1px 3px rgba(15,23,42,0.08);
  }}
  .appendix h2 {{ margin-top: 0; font-size: 16px; color: #0f172a; }}
  .swatch {{ display: inline-block; width: 12px; height: 12px; border-radius: 2px; margin-right: 6px; vertical-align: middle; border: 1px solid #94a3b8; }}
  .clean-box {{ background: #f0fdf4; border: 1px solid #86efac; border-radius: 10px; padding: 20px; color: #166534; }}
  code {{ background: #f1f5f9; padding: 1px 4px; border-radius: 4px; font-size: 12px; }}
  .footer {{ text-align: center; font-size: 12px; color: #64748b; margin-top: 28px; }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <div>
      <h1>论文矢量图谱、Source Data Excel 与统计取证报告</h1>
      <div class="sub">论文编号：<strong>{_esc(paper_id)}</strong> &nbsp;|&nbsp; 审计时间（UTC）：{_esc(ts)} &nbsp;|&nbsp; Schema v{SCHEMA_VERSION}</div>
      <div class="sub" style="margin-top:4px;">输入文件：{inputs_str}</div>
    </div>
    <div class="risk-pill">{risk_label}</div>
  </div>

  <div class="disclaimer">
    <strong>合规与复核声明：</strong>本报告由自动化多模态取证引擎（PDF 矢量路径解析 + Excel 原始 XML 三层查重 + 统计一致性重算）生成，
    输出内容均为<strong>可独立复现的客观技术异常或数据不一致线索</strong>，不代表对主观学术不端的定性结论。
    所有 L1 / L2 级异常须经人工双人独立复核并与原始实验记录交叉验证；L3 级指标仅用于队列筛查优先级排序（Triage）。
  </div>

  <div class="kpi-grid">
    <div class="kpi" style="border-top-color:#dc2626;">
      <div class="lbl">L1 高确定性客观异常</div>
      <div class="num" style="color:#dc2626;">{counts.get('L1', 0)}</div>
      <div class="lbl">高频噪声复用 / 偏移复制 / 重大决策反转</div>
    </div>
    <div class="kpi" style="border-top-color:#d97706;">
      <div class="lbl">L2 中高度可疑待核查</div>
      <div class="num" style="color:#d97706;">{counts.get('L2', 0)}</div>
      <div class="lbl">隐藏表/行列 / 公式覆写 / GRIM 矛盾</div>
    </div>
    <div class="kpi" style="border-top-color:#2563eb;">
      <div class="lbl">L3 统计分布分诊信号</div>
      <div class="num" style="color:#2563eb;">{counts.get('L3', 0)}</div>
      <div class="lbl">末位数字 / 恒定 CV / 元数据预警</div>
    </div>
    <div class="kpi" style="border-top-color:#0f766e;">
      <div class="lbl">已扫描对象盘点</div>
      <div class="num" style="color:#0f766e;font-size:20px;padding-top:6px;">
        {n_excel_files} 表 · {n_curves} 曲线 · {n_statchecks} 统计式
      </div>
      <div class="lbl">数值段 {n_excel_segs} 个 · 散点组 {n_scatters} 组</div>
    </div>
  </div>

  {''.join(findings_html_parts)}
  {excel_app_html}
  {vec_app_html}
  {stat_app_html}

  <div class="footer">
    Paper Data Integrity Audit System — Phase 2 Vector / Source Data Excel / Statistical Forensics Engine (R2 Deployment)
  </div>
</div>
</body>
</html>
"""


def run_unified_audit(
    paper_id: str,
    out_dir: str | Path,
    pdf_paths: Optional[Sequence[str | Path]] = None,
    excel_paths: Optional[Sequence[str | Path]] = None,
    submission_date: Optional[str] = None,
    stat_config: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Run all 3 forensic engines and write standardized JSON + Chinese HTML report."""
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    plots_dir = out_path / "plots"

    pdfs = [Path(p) for p in (pdf_paths or [])]
    excels = [Path(p) for p in (excel_paths or [])]

    all_findings: List[ForensicFinding] = []
    engine_details: Dict[str, Any] = {}

    # 1. Source Data Excel & CSV Forensics
    raw_nums_from_excel: List[str] = []
    if excels:
        excel_res = audit_excel_files(excels, submission_date=submission_date)
        all_findings.extend(excel_res.pop("_finding_objects", []))
        raw_nums_from_excel = excel_res.pop("non_benign_raw_numbers_sample", [])
        engine_details["excel_forensics"] = excel_res

    # 2. PDF Vector Graphics Spectral & Scatter Forensics
    pdf_text = ""
    if pdfs:
        vec_res = audit_pdf_vectors(pdfs, plots_dir=plots_dir)
        all_findings.extend(vec_res.pop("_finding_objects", []))
        engine_details["pdf_vector_spectra"] = vec_res
        pdf_text = _extract_pdf_text(pdfs)

    # 3. Statistical & Numerical Integrity Suite
    sc = stat_config or {}
    combined_text = "\n".join(x for x in (pdf_text, sc.get("extra_text", "")) if x)
    raw_nums_all = list(sc.get("raw_number_strings") or []) + raw_nums_from_excel
    if (
        combined_text
        or sc.get("grim_cases")
        or sc.get("grimmer_cases")
        or sc.get("debit_cases")
        or sc.get("table1_variables")
        or raw_nums_all
        or sc.get("mean_sd_pairs")
    ):
        stat_res = audit_statistics(
            text=combined_text or None,
            grim_cases=sc.get("grim_cases"),
            grimmer_cases=sc.get("grimmer_cases"),
            debit_cases=sc.get("debit_cases"),
            table1_variables=sc.get("table1_variables"),
            raw_number_strings=raw_nums_all or None,
            mean_sd_pairs=sc.get("mean_sd_pairs"),
        )
        all_findings.extend(stat_res.pop("_finding_objects", []))
        engine_details["stat_forensics"] = stat_res

    sorted_findings = sort_findings(all_findings)
    summary = summarize_findings(sorted_findings)

    report: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "paper_id": paper_id,
        "timestamp_utc": utc_now_iso(),
        "engine_versions": ENGINE_VERSIONS,
        "inputs": {
            "pdfs": [str(p) for p in pdfs],
            "excels": [str(p) for p in excels],
            "submission_date": submission_date,
        },
        "summary": summary,
        "findings": [f.to_dict() for f in sorted_findings],
        "engine_details": engine_details,
    }

    safe_id = "".join(ch if ch.isalnum() or ch in ("-", "_", ".") else "_" for ch in paper_id)
    json_path = out_path / f"{safe_id}_audit.json"
    html_path = out_path / f"{safe_id}_report.html"

    dump_json(report, json_path)
    html_str = render_chinese_html_report(report)
    html_path.write_text(html_str, encoding="utf-8")

    report["outputs"] = {
        "json_report": str(json_path),
        "html_report": str(html_path),
        "plots_dir": str(plots_dir),
    }
    return report


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Unified Phase 2 Forensic Audit CLI (PDF Vector + Source Data Excel + Statistical Suite)"
    )
    parser.add_argument("--paper-id", required=True, help="Unique paper identifier (e.g. DOI or PMID)")
    parser.add_argument("--pdf", nargs="*", default=[], help="Paper PDF file(s)")
    parser.add_argument("--excel", nargs="*", default=[], help="Supplementary Source Data Excel/CSV file(s)")
    parser.add_argument("--out-dir", required=True, help="Output directory for JSON, HTML report, and PNG plots")
    parser.add_argument("--submission-date", default=None, help="Optional submission date YYYY-MM-DD for metadata audit")
    parser.add_argument(
        "--stat-config-json",
        default=None,
        help="Optional JSON file containing grim_cases, grimmer_cases, debit_cases, table1_variables, extra_text",
    )
    args = parser.parse_args(argv)

    if not args.pdf and not args.excel and not args.stat_config_json:
        parser.error("Provide at least one of --pdf, --excel, or --stat-config-json")

    stat_cfg = None
    if args.stat_config_json:
        stat_cfg = json.loads(Path(args.stat_config_json).read_text(encoding="utf-8"))

    report = run_unified_audit(
        paper_id=args.paper_id,
        out_dir=args.out_dir,
        pdf_paths=args.pdf,
        excel_paths=args.excel,
        submission_date=args.submission_date,
        stat_config=stat_cfg,
    )
    print(
        json.dumps(
            {
                "paper_id": report["paper_id"],
                "summary": report["summary"],
                "outputs": report["outputs"],
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
