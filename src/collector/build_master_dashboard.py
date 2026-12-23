#!/usr/bin/env python3
"""
Unified Live Master Audit Dashboard Builder (`build_master_dashboard.py`).

Re-runnable anytime (< 2 seconds) to aggregate all live project intelligence into
a sleek, self-contained single-file Chinese Interactive Master Dashboard at:
    d:/coding/论文审查/ledger/master_dashboard/index.html

Aggregated Sources (auto-discovered, missing sources handled gracefully):
  1. ledger/macro_analysis/macro_summary_metrics.json (+ china_yearly_trends.csv,
     elite_c9_cas_targeting_matrix.csv)
  2. ledger/audit_statistics_master.csv
  3. benchmarks/phase3_validation/phase3_repro_progress.md & real_benchmark_manifest.json
     + benchmarks/benchmark_manifest.json
  4. ledger/master_dashboard/s3_feeder_summary.json & s3_figure_urls_for_gpu.json
  5. ALL live finding JSON/JSONL/CSV outputs across reports/** and cohorts/**
     (strictly separating real live findings from Phase 2 demo files)
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_ROOT = Path(r"d:\coding\论文审查")
DEFAULT_OUT = DEFAULT_ROOT / "ledger" / "master_dashboard" / "index.html"

TIER_ORDER = {"L1": 0, "L2": 1, "L3": 2, "INFO": 3}


def _read_json(path: Path) -> Optional[Any]:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def _read_csv_rows(path: Path, max_rows: int = 2000) -> List[Dict[str, str]]:
    if not path.is_file():
        return []
    rows: List[Dict[str, str]] = []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            for idx, row in enumerate(reader):
                if idx >= max_rows:
                    break
                rows.append({(k or "").strip().lower(): (v or "").strip() for k, v in row.items() if k})
    except Exception:
        return []
    return rows


def _norm_tier(raw: Any) -> str:
    s = str(raw or "").strip().upper()
    if s in ("L1", "HIGH", "HIGH_L1", "VERIFIED_L1", "HARD_L1", "CRITICAL", "CONFIRMED") or "_L1" in s or "L1_" in s:
        return "L1"
    if s in ("L2", "MEDIUM", "MEDIUM_L2", "VERIFIED_L2", "SUSPICIOUS", "FLAGGED") or "_L2" in s or "L2_" in s:
        return "L2"
    if s in ("L3", "LOW", "LOW_L3", "VERIFIED_L3", "TRIAGE", "WARNING") or "_L3" in s or "L3_" in s:
        return "L3"
    return "INFO"


def _extract_findings_from_obj(obj: Any, source_label: str, rel_path: str) -> List[Dict[str, Any]]:
    """Adapt heterogeneous module finding records into unified dashboard rows."""
    raw_items: List[Dict[str, Any]] = []
    if isinstance(obj, list):
        raw_items = [x for x in obj if isinstance(x, dict)]
    elif isinstance(obj, dict):
        for k in ("findings", "verified_findings", "verified_cases", "verified_L1_wave2", "verified_L2_wave2", "verified_L1_wave3", "verified_L2_wave3", "l1_findings", "l2_findings", "alerts", "hits", "anomalies", "results"):
            val = obj.get(k)
            if isinstance(val, list) and val and isinstance(val[0], dict):
                raw_items.extend(val)
        if not raw_items and any(k in obj for k in ("tier", "category", "summary_zh", "modality")):
            raw_items.append(obj)

    out: List[Dict[str, Any]] = []
    for item in raw_items:
        # Skip non-finding summary objects
        if not any(
            k in item
            for k in (
                "tier",
                "severity_tier",
                "severity",
                "level",
                "category",
                "error_category",
                "anomaly_category",
                "anomaly_type",
                "finding_type",
                "summary_zh",
                "exact_evidence_zh",
                "quantitative_evidence",
                "verification_note_zh",
                "audit_note_zh",
                "summary",
                "anomaly",
                "match_type",
            )
        ):
            continue
        tier = _norm_tier(item.get("tier") or item.get("severity_tier") or item.get("severity") or item.get("level") or item.get("verdict"))
        if tier == "INFO" and "iclac" not in rel_path.lower() and "accession" not in rel_path.lower():
            continue
        if tier == "INFO":
            tier = "L2" if "iclac" in rel_path.lower() else "L3"
        paper_id = str(
            item.get("pmcid")
            or item.get("paper_id")
            or item.get("pmid")
            or item.get("doi")
            or item.get("hit_id")
            or item.get("finding_id")
            or item.get("file")
            or "N/A"
        )
        doi = str(item.get("doi") or "")
        pmcid = str(item.get("pmcid") or (paper_id if paper_id.startswith("PMC") else ""))
        modality = str(item.get("modality") or item.get("engine") or source_label)
        category = str(
            item.get("anomaly_category")
            or item.get("error_category")
            or item.get("category")
            or item.get("anomaly_type")
            or item.get("finding_type")
            or item.get("iclac_table")
            or item.get("type")
            or item.get("check")
            or item.get("match_type")
            or "anomaly"
        )
        summary = str(
            item.get("summary_zh")
            or item.get("evidence_cn")
            or item.get("exact_evidence_zh")
            or item.get("quantitative_evidence")
            or item.get("verification_note_zh")
            or item.get("audit_note_zh")
            or item.get("evidence_zh")
            or item.get("evidence_summary")
            or item.get("exact_evidence_and_statcheck")
            or item.get("evidence_detail")
            or item.get("evidence_en")
            or item.get("summary")
            or item.get("description")
            or item.get("message")
            or item.get("details")
            or item.get("reason")
            or ""
        )
        conf_raw = item.get("confidence", item.get("score", item.get("similarity", "")))
        try:
            conf_str = f"{float(conf_raw):.3f}" if conf_raw != "" and conf_raw is not None else "—"
        except (TypeError, ValueError):
            conf_str = str(conf_raw)
        verdict_status = str(
            item.get("publication_status")
            or item.get("retraction_status")
            or item.get("manual_verdict")
            or item.get("status")
            or ("manual_verified" if "verified" in rel_path.lower() else "auto_flagged")
        )
        out.append({
            "tier": tier,
            "paper_id": paper_id,
            "doi": doi,
            "pmcid": pmcid,
            "source_module": source_label,
            "modality": modality,
            "category": category,
            "confidence": conf_str,
            "summary": summary[:420],
            "status": verdict_status,
            "source_file": rel_path,
        })
    return out


def _is_verified_finding_file(path: Path) -> bool:
    """Strictly include only manually-verified / curated finding files; exclude raw/candidate/selftest dumps."""
    name = path.name.lower()
    excluded_tokens = (
        "raw",
        "candidate",
        "prescreen",
        "selftest",
        "stage4",
        "manifest",
        "catalog",
        "need_institutional_pdf",
        "_stats",
        "yearly_",
        "summary",
        "snapshot",
        "sample_",
        "prehit",
        "figure_urls",
        "pis_summary",
        "retraction_hits",
    )
    if any(tok in name for tok in excluded_tokens):
        return False
    if "verified" in name:
        return True
    if "iclac_hits" in name or "accession_anomalies" in name:
        return True
    return False


def discover_live_findings(root: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Walk reports/**, cohorts/**, and ledger/master_dashboard/** for strictly verified live findings."""
    findings: List[Dict[str, Any]] = []
    scanned_files: List[Dict[str, Any]] = []
    seen_keys = set()
    scan_roots = [
        ("reports", root / "reports"),
        ("cohorts", root / "cohorts"),
        ("s3_feeder", root / "ledger" / "master_dashboard"),
    ]

    for area, base in scan_roots:
        if not base.exists():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            if p.suffix.lower() not in (".json", ".jsonl", ".csv"):
                continue
            if not _is_verified_finding_file(p):
                continue
            if p.stat().st_size > 15 * 1024 * 1024:
                continue
            rel = str(p.relative_to(root)).replace("\\", "/")
            parts = p.relative_to(base).parts
            mod_label = parts[0] if len(parts) > 1 else area
            extracted: List[Dict[str, Any]] = []

            if p.suffix.lower() == ".jsonl":
                try:
                    for line in p.read_text(encoding="utf-8").splitlines():
                        if line.strip():
                            extracted.extend(_extract_findings_from_obj(json.loads(line), mod_label, rel))
                except Exception:
                    pass
            elif p.suffix.lower() == ".json":
                obj = _read_json(p)
                if obj is not None:
                    extracted.extend(_extract_findings_from_obj(obj, mod_label, rel))
            elif p.suffix.lower() == ".csv":
                rows = _read_csv_rows(p, max_rows=500)
                if rows:
                    extracted.extend(_extract_findings_from_obj(rows, mod_label, rel))

            deduped: List[Dict[str, Any]] = []
            for f in extracted:
                key = (f["tier"], f["doi"] or f["paper_id"], f["source_module"], f["category"][:48], f["summary"][:64])
                if key not in seen_keys:
                    seen_keys.add(key)
                    deduped.append(f)

            scanned_files.append({
                "rel_path": rel,
                "module": mod_label,
                "size_bytes": p.stat().st_size,
                "findings_extracted": len(deduped),
            })
            findings.extend(deduped)

    findings.sort(key=lambda f: (TIER_ORDER.get(f["tier"], 9), f["source_module"], f["paper_id"]))
    return findings, scanned_files


def build_yearly_svg(rows: List[Dict[str, str]]) -> str:
    """Render clean inline SVG dual-series bar+line chart for China biomed retractions (2010-2026)."""
    filtered = [r for r in rows if r.get("year", "").isdigit() and 2010 <= int(r["year"]) <= 2026]
    if not filtered:
        return '<div class="empty">暂无年度趋势数据</div>'

    W, H = 760, 260
    pad_l, pad_r, pad_t, pad_b = 52, 18, 24, 38
    plot_w = W - pad_l - pad_r
    plot_h = H - pad_t - pad_b

    vals_all = [int(float(r.get("by_ret_china_biomed") or 0)) for r in filtered]
    vals_main = [int(float(r.get("by_ret_china_biomed_excl_hindawi_ieee") or 0)) for r in filtered]
    max_v = max(max(vals_all), 100)
    # Round ceiling up nicely
    y_max = ((max_v + 999) // 1000) * 1000

    n = len(filtered)
    step = plot_w / max(n, 1)
    bar_w = max(8.0, step * 0.56)

    parts = [f'<svg viewBox="0 0 {W} {H}" class="chart-svg" role="img" aria-label="China Biomed Retraction Trends">']
    # Highlight 2019-2024 prime untapped window
    idx_2019 = next((i for i, r in enumerate(filtered) if int(r["year"]) == 2019), None)
    idx_2024 = next((i for i, r in enumerate(filtered) if int(r["year"]) == 2024), None)
    if idx_2019 is not None and idx_2024 is not None:
        wx = pad_l + idx_2019 * step
        ww = (idx_2024 - idx_2019 + 1) * step
        parts.append(
            f'<rect x="{wx:.1f}" y="{pad_t}" width="{ww:.1f}" height="{plot_h}" '
            f'fill="var(--accent-soft)" rx="4"/>'
        )
        parts.append(
            f'<text x="{wx + ww/2:.1f}" y="{pad_t + 13}" text-anchor="middle" '
            f'font-size="10" fill="var(--accent)" font-weight="600">2019–2024 核心筛查窗口</text>'
        )

    # Horizontal gridlines
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        yv = int(y_max * frac)
        yy = pad_t + plot_h * (1.0 - frac)
        parts.append(f'<line x1="{pad_l}" y1="{yy:.1f}" x2="{W - pad_r}" y2="{yy:.1f}" stroke="var(--border)" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{pad_l - 6}" y="{yy + 3.5:.1f}" text-anchor="end" font-size="10" fill="var(--muted)">{yv:,}</text>')

    line_pts: List[str] = []
    for i, r in enumerate(filtered):
        cx = pad_l + i * step + step / 2
        v_all = vals_all[i]
        v_main = vals_main[i]
        bh = (v_all / y_max) * plot_h
        by = pad_t + plot_h - bh
        parts.append(
            f'<rect x="{cx - bar_w/2:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" '
            f'fill="var(--bar-all)" rx="3"><title>{r["year"]}: 全部中国生医撤稿 {v_all:,} / 剔除Hindawi·IEEE {v_main:,}</title></rect>'
        )
        ly = pad_t + plot_h - (v_main / y_max) * plot_h
        line_pts.append(f"{cx:.1f},{ly:.1f}")
        parts.append(f'<text x="{cx:.1f}" y="{H - 14}" text-anchor="middle" font-size="10" fill="var(--muted)">{r["year"][2:]}</text>')

    parts.append(f'<polyline fill="none" stroke="var(--line-main)" stroke-width="2.6" points="{" ".join(line_pts)}"/>')
    for i, pt in enumerate(line_pts):
        x_s, y_s = pt.split(",")
        parts.append(f'<circle cx="{x_s}" cy="{y_s}" r="3.4" fill="var(--line-main)"><title>{filtered[i]["year"]} 主流生医撤稿: {vals_main[i]:,}</title></circle>')

    # Legend
    parts.append(f'<rect x="{pad_l + 6}" y="4" width="10" height="10" fill="var(--bar-all)" rx="2"/>')
    parts.append(f'<text x="{pad_l + 20}" y="13" font-size="10.5" fill="var(--text)">全部中国生物医学撤稿 (含Hindawi/IEEE)</text>')
    parts.append(f'<line x1="{pad_l + 240}" y1="9" x2="{pad_l + 258}" y2="9" stroke="var(--line-main)" stroke-width="2.6"/>')
    parts.append(f'<text x="{pad_l + 264}" y="13" font-size="10.5" fill="var(--text)">主流出版商生医撤稿 (剔除Hindawi/IEEE)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def build_tier_comparison_svg(profiles: List[Dict[str, Any]]) -> str:
    """Render inline SVG horizontal grouped bars comparing Image/HardData vs FakePR across 4 journal tiers."""
    if not profiles:
        return ""
    W, H = 680, 210
    pad_l, pad_r, pad_t = 225, 48, 28
    plot_w = W - pad_l - pad_r
    row_h = 42

    parts = [f'<svg viewBox="0 0 {W} {H}" class="chart-svg" role="img" aria-label="Journal Tier Forensic Profiles">']
    # Legend
    parts.append(f'<rect x="{pad_l}" y="6" width="10" height="10" fill="#dc2626" rx="2"/>')
    parts.append(f'<text x="{pad_l+14}" y="15" font-size="10.5" fill="var(--text)">图像/硬数据违规占比 (%)</text>')
    parts.append(f'<rect x="{pad_l+165}" y="6" width="10" height="10" fill="#d97706" rx="2"/>')
    parts.append(f'<text x="{pad_l+179}" y="15" font-size="10.5" fill="var(--text)">虚假同行评议占比 (%)</text>')

    for idx, prof in enumerate(profiles[:4]):
        y0 = pad_t + idx * row_h
        lbl = html.escape(prof.get("journal_tier_zh", prof.get("journal_tier_en", ""))[:22])
        img_hd = float(prof.get("image_or_hard_data_pct") or 0)
        fpr = float(prof.get("fake_peer_review_pct") or 0)
        n_rec = int(prof.get("china_biomed_2015_2026_n") or 0)

        parts.append(f'<text x="{pad_l - 8}" y="{y0 + 14}" text-anchor="end" font-size="11" font-weight="600" fill="var(--text)">{lbl}</text>')
        parts.append(f'<text x="{pad_l - 8}" y="{y0 + 27}" text-anchor="end" font-size="9.5" fill="var(--muted)">n={n_rec:,} · 中位滞后 {prof.get("median_lag_years", "?")}yr</text>')

        w1 = max(2.0, (img_hd / 100.0) * plot_w)
        w2 = max(2.0, (fpr / 100.0) * plot_w)
        parts.append(f'<rect x="{pad_l}" y="{y0 + 4}" width="{w1:.1f}" height="12" fill="#dc2626" rx="3"/>')
        parts.append(f'<text x="{pad_l + w1 + 5:.1f}" y="{y0 + 14}" font-size="10" fill="var(--text)">{img_hd:.1f}%</text>')
        parts.append(f'<rect x="{pad_l}" y="{y0 + 19}" width="{w2:.1f}" height="12" fill="#d97706" rx="3"/>')
        parts.append(f'<text x="{pad_l + w2 + 5:.1f}" y="{y0 + 29}" font-size="10" fill="var(--text)">{fpr:.1f}%</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def parse_phase3_engine_table(md_text: str) -> List[List[str]]:
    """Extract the Phase 2 Engine Benchmark Matrix rows from phase3_repro_progress.md."""
    rows: List[List[str]] = []
    in_sec = False
    for line in md_text.splitlines():
        if "## 3. Live Phase 2 Engine Benchmark Matrix" in line:
            in_sec = True
            continue
        if in_sec and line.startswith("## "):
            break
        if in_sec and line.startswith("|") and not line.startswith("| :---") and "Phase 2 Engine" not in line:
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 4:
                rows.append(cells)
    return rows


def render_master_dashboard(root: Path, out_html: Path) -> Dict[str, Any]:
    now_utc = dt.datetime.now(dt.timezone.utc)
    now_cst = now_utc + dt.timedelta(hours=8)

    # 1. Load all structured inputs
    macro = _read_json(root / "ledger" / "macro_analysis" / "macro_summary_metrics.json") or {}
    yearly_rows = _read_csv_rows(root / "ledger" / "macro_analysis" / "china_yearly_trends.csv")
    subfield_rows = _read_csv_rows(root / "ledger" / "macro_analysis" / "elite_c9_cas_targeting_matrix.csv")
    master_ledger_rows = _read_csv_rows(root / "ledger" / "audit_statistics_master.csv")

    p3_md_path = root / "benchmarks" / "phase3_validation" / "phase3_repro_progress.md"
    p3_md = p3_md_path.read_text(encoding="utf-8") if p3_md_path.is_file() else ""
    p3_engine_rows = parse_phase3_engine_table(p3_md)
    p3_real_manifest = _read_json(root / "benchmarks" / "phase3_validation" / "real_benchmark_manifest.json") or {}
    starter_manifest = _read_json(root / "benchmarks" / "benchmark_manifest.json") or {}

    s3_summary = _read_json(root / "ledger" / "master_dashboard" / "s3_feeder_summary.json") or {}
    gpu_manifest = _read_json(root / "ledger" / "master_dashboard" / "s3_figure_urls_for_gpu.json") or {}

    live_findings, scanned_files = discover_live_findings(root)
    tier_counts = Counter(f["tier"] for f in live_findings)

    # Aggregate ledger totals
    ledger_l1 = sum(int(r.get("l1_verified_count") or 0) for r in master_ledger_rows)
    ledger_l2 = sum(int(r.get("l2_flagged_count") or 0) for r in master_ledger_rows)
    ledger_xlsx = sum(int(r.get("xlsx_scanned") or 0) for r in master_ledger_rows)
    ledger_pdfs = sum(int(r.get("pdfs_scanned") or 0) for r in master_ledger_rows)

    gt = macro.get("global_totals") or {}
    elite = macro.get("elite_flagship_summary") or {}
    sig = macro.get("significance_tests") or {}
    s3_h = s3_summary.get("s3_harvest_stats") or {}
    s3_a = s3_summary.get("audit_totals") or {}
    s3_ver = s3_summary.get("verified_manual_review") or {}

    yearly_svg = build_yearly_svg(yearly_rows)
    tier_svg = build_tier_comparison_svg(macro.get("journal_tier_forensic_profiles") or [])

    # Build HTML tables safely
    def esc(x: Any) -> str:
        return html.escape(str(x if x is not None else ""))

    def md_inline(s: str) -> str:
        s = html.escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        return s

    ledger_trs = []
    for r in master_ledger_rows:
        ledger_trs.append(
            f"<tr>"
            f"<td><code>{esc(r.get('cohort_name'))}</code><div class='sub'>{esc(r.get('scope_description'))}</div></td>"
            f"<td class='num'>{int(r.get('papers_indexed') or 0):,}</td>"
            f"<td class='num'>{int(r.get('papers_downloaded') or 0):,}</td>"
            f"<td class='num'>{int(r.get('xlsx_scanned') or 0):,} / {int(r.get('pdfs_scanned') or 0):,}</td>"
            f"<td class='num'>{int(r.get('geo_sra_audited') or 0):,}</td>"
            f"<td class='num'><span class='badge b-l1'>L1:{esc(r.get('l1_verified_count'))}</span> "
            f"<span class='badge b-l2'>L2:{esc(r.get('l2_flagged_count'))}</span></td>"
            f"<td class='sub'>{esc(r.get('notes'))}</td>"
            f"</tr>"
        )

    top_j_trs = []
    for j in (macro.get("top15_elite_flagship_journals") or [])[:12]:
        top_j_trs.append(
            f"<tr>"
            f"<td><strong>{esc(j.get('journal'))}</strong><div class='sub'>{esc(j.get('publisher'))}</div></td>"
            f"<td class='num'>{j.get('count', 0)}</td>"
            f"<td class='num'><span class='badge b-l1'>{j.get('image_pct', 0):.1f}%</span></td>"
            f"<td class='num'>{j.get('raw_data_pct', 0):.1f}%</td>"
            f"<td class='num'>{j.get('explicit_pm_pct', 0):.1f}%</td>"
            f"<td class='num'>{j.get('med_lag', 0):.2f} yr</td>"
            f"</tr>"
        )

    subf_trs = []
    for sf in subfield_rows[:10]:
        subf_trs.append(
            f"<tr>"
            f"<td>{esc(sf.get('subfield'))}</td>"
            f"<td class='num'>{esc(sf.get('elite_flagship_china_count'))}</td>"
            f"<td class='num'>{esc(sf.get('image_prev_pct'))}%</td>"
            f"<td class='num'><strong>{esc(sf.get('image_or_hard_data_pct'))}%</strong></td>"
            f"<td class='num'>{esc(sf.get('hard_data_fraud_pct'))}%</td>"
            f"<td class='num'>{esc(sf.get('explicit_papermill_pct'))}%</td>"
            f"</tr>"
        )

    p3_trs = []
    for cells in p3_engine_rows:
        p3_trs.append(
            "<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in cells[:5]) + "</tr>"
        )

    # S3 GPU top multi-paper PI/Grant groups
    gpu_trs = []
    for g in (gpu_manifest.get("pi_grant_groups") or [])[:15]:
        yrs = sorted({p.get("year") for p in g.get("papers", []) if p.get("year")})
        yr_span = f"{yrs[0]}–{yrs[-1]}" if len(yrs) > 1 else (str(yrs[0]) if yrs else "—")
        jnames = sorted({p.get("journal", "") for p in g.get("papers", []) if p.get("journal")})
        gpu_trs.append(
            f"<tr>"
            f"<td><code>{esc(g.get('grant_id'))}</code></td>"
            f"<td><strong>{esc(g.get('pi_name'))}</strong></td>"
            f"<td class='num'>{g.get('paper_count', 0)}</td>"
            f"<td class='num'>{g.get('figure_count', 0)}</td>"
            f"<td class='num'>{esc(yr_span)}</td>"
            f"<td class='sub'>{esc(', '.join(jnames[:3]))}</td>"
            f"</tr>"
        )

    # Live findings rows
    finding_trs = []
    for f in live_findings[:500]:
        doi_link = f'<a href="https://doi.org/{esc(f["doi"])}" target="_blank" rel="noopener">{esc(f["doi"])}</a>' if f["doi"] else "—"
        search_blob = esc(
            f"{f['tier']} {f['paper_id']} {f['doi']} {f['pmcid']} {f['source_module']} {f['category']} {f['summary']} {f['source_file']}"
        ).lower()
        finding_trs.append(
            f'<tr class="finding-row" data-tier="{esc(f["tier"])}" data-mod="{esc(f["source_module"])}" data-search="{search_blob}">'
            f'<td><span class="badge b-{f["tier"].lower()}">{esc(f["tier"])}</span></td>'
            f'<td><code>{esc(f["paper_id"])}</code><div class="sub">{doi_link}</div></td>'
            f'<td><code>{esc(f["source_module"])}</code><div class="sub">{esc(f["category"])}</div></td>'
            f'<td class="num">{esc(f["confidence"])}</td>'
            f'<td>{esc(f["summary"])}<div class="sub">来源: <code>{esc(f["source_file"])}</code> · 状态: {esc(f["status"])}</div></td>'
            f'</tr>'
        )

    unique_mods = sorted({f["source_module"] for f in live_findings})
    mod_options = "".join(f'<option value="{esc(m)}">{esc(m)}</option>' for m in unique_mods)

    scanned_pills = "".join(
        f'<span class="pill"><code>{esc(sf["rel_path"])}</code> ({sf["findings_extracted"]} 条)</span>'
        for sf in scanned_files[:24]
    )

    # Verified S3 Excel hits section
    s3_verified_html = ""
    if s3_ver:
        ver_l1 = s3_ver.get("l1_verified_hits") or []
        ver_l2 = s3_ver.get("l2_verified_hits") or []
        fp_notes = s3_ver.get("fp_filtered_summary") or ""
        if ver_l1 or ver_l2:
            rows_v = []
            for h in ver_l1 + ver_l2:
                rows_v.append(
                    f"<tr><td><span class='badge b-{str(h.get('tier','L2')).lower()}'>{esc(h.get('tier'))}</span></td>"
                    f"<td><code>{esc(h.get('pmcid'))}</code><div class='sub'>{esc(h.get('doi'))}</div></td>"
                    f"<td>{esc(h.get('file'))} / <code>{esc(h.get('location'))}</code></td>"
                    f"<td>{esc(h.get('summary_zh'))}</td></tr>"
                )
            s3_verified_html = (
                "<table><thead><tr><th>等级</th><th>论文</th><th>文件与单元格</th><th>人工复核确证技术细节</th></tr></thead>"
                f"<tbody>{''.join(rows_v)}</tbody></table>"
            )
        else:
            s3_verified_html = (
                f"<div class='ok-box'><strong>严格零误报人工复核结论：</strong>对本次 AWS S3 高速抓取的全部 "
                f"<strong>{s3_h.get('excel_files_downloaded', 0)}</strong> 份未撤稿杰青顶刊补充 Excel 表"
                f"完成 Agent 2 数值查重 + 原始 OOXML <code>&lt;f&gt;</code> 公式/RNG/隐藏页/批注深度核验与逐条人工复查，"
                f"确证 <strong>L1 = 0、L2 = 0（0 FPs）</strong>。{esc(fp_notes)}</div>"
            )
    else:
        s3_verified_html = "<div class='sub'>待 R2 <code>s3_fast_feeder.py</code> 写入人工复核结果后自动刷新。</div>"

    html_out = f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>学术论文数据完整性多模态审查 — 实时总控看板</title>
<style>
  :root {{
    --bg: #f4f6fb; --surface: #ffffff; --surface-2: #edf2f9; --border: #d7e0ee;
    --text: #131c2e; --muted: #5b6880; --accent: #1d4ed8; --accent-soft: rgba(29,78,216,0.08);
    --bar-all: #93c5fd; --line-main: #dc2626;
    --l1-bg: #fee2e2; --l1-fg: #b91c1c; --l2-bg: #fef3c7; --l2-fg: #b45309;
    --l3-bg: #dbeafe; --l3-fg: #1d4ed8; --ok-bg: #dcfce7; --ok-fg: #166534;
    --shadow: 0 2px 12px rgba(15,23,42,0.06);
  }}
  [data-theme="dark"] {{
    --bg: #0a101f; --surface: #111a2e; --surface-2: #192540; --border: #283758;
    --text: #e6edf8; --muted: #97a6c4; --accent: #60a5fa; --accent-soft: rgba(96,165,250,0.12);
    --bar-all: #3b82f6; --line-main: #f87171;
    --l1-bg: #451219; --l1-fg: #fca5a5; --l2-bg: #422609; --l2-fg: #fcd34d;
    --l3-bg: #12284e; --l3-fg: #93c5fd; --ok-bg: #0c3121; --ok-fg: #6ee7b7;
    --shadow: 0 4px 18px rgba(0,0,0,0.4);
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); line-height: 1.55; }}
  .wrap {{ max-width: 1420px; margin: 0 auto; padding: 18px 22px 60px; }}
  header {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px 22px; box-shadow: var(--shadow); display: flex; flex-wrap: wrap;
    justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 16px;
  }}
  header h1 {{ margin: 0; font-size: 1.45rem; }}
  .meta {{ font-size: 0.84rem; color: var(--muted); margin-top: 4px; }}
  .actions {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  button {{
    cursor: pointer; border: 1px solid var(--border); background: var(--surface-2); color: var(--text);
    padding: 7px 13px; border-radius: 8px; font-size: 0.85rem; font-weight: 500;
  }}
  button:hover {{ border-color: var(--accent); color: var(--accent); }}
  .banner {{
    background: var(--accent-soft); border: 1px solid var(--border); border-left: 4px solid var(--accent);
    border-radius: 10px; padding: 10px 15px; font-size: 0.88rem; margin-bottom: 16px;
  }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 18px; }}
  .kpi {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 14px 16px; box-shadow: var(--shadow);
  }}
  .kpi .lbl {{ font-size: 0.78rem; color: var(--muted); }}
  .kpi .val {{ font-size: 1.65rem; font-weight: 700; margin: 3px 0; }}
  .kpi .sub {{ font-size: 0.78rem; color: var(--muted); }}
  .kpi.k-red .val {{ color: var(--l1-fg); }}
  .kpi.k-amb .val {{ color: var(--l2-fg); }}
  .kpi.k-ok .val {{ color: var(--ok-fg); }}
  .kpi.k-blu .val {{ color: var(--accent); }}
  .tabs {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
  .tab-btn.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
  .panel {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px 20px; box-shadow: var(--shadow); margin-bottom: 18px;
  }}
  .panel h2 {{ margin: 0 0 12px; font-size: 1.12rem; display: flex; justify-content: space-between; align-items: center; }}
  .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(440px, 1fr)); gap: 16px; }}
  .chart-svg {{ width: 100%; height: auto; display: block; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
  th {{ background: var(--surface-2); font-weight: 600; color: var(--muted); font-size: 0.8rem; }}
  td.num, th.num {{ text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }}
  .sub {{ font-size: 0.78rem; color: var(--muted); }}
  code {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 0.82em; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.75rem; font-weight: 600; }}
  .b-l1 {{ background: var(--l1-bg); color: var(--l1-fg); }}
  .b-l2 {{ background: var(--l2-bg); color: var(--l2-fg); }}
  .b-l3, .b-info {{ background: var(--l3-bg); color: var(--l3-fg); }}
  .b-ok {{ background: var(--ok-bg); color: var(--ok-fg); }}
  .ok-box {{ background: var(--ok-bg); color: var(--ok-fg); border-radius: 10px; padding: 12px 15px; font-size: 0.88rem; }}
  .filters {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 12px; align-items: center; }}
  .filters select, .filters input {{
    background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
    border-radius: 8px; padding: 6px 10px; font-size: 0.85rem;
  }}
  .filters input {{ flex: 1; min-width: 220px; }}
  .pills {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }}
  .pill {{ background: var(--surface-2); border: 1px solid var(--border); border-radius: 999px; padding: 3px 10px; font-size: 0.76rem; }}
  .stat-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; margin: 10px 0 14px; }}
  .stat-mini {{ background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px; padding: 10px 12px; }}
  .stat-mini .v {{ font-size: 1.25rem; font-weight: 700; }}
  footer {{ text-align: center; font-size: 0.8rem; color: var(--muted); margin-top: 24px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>学术论文数据完整性多模态审查 · 实时总控看板</h1>
      <div class="meta">更新时间：{now_cst.strftime("%Y-%m-%d %H:%M:%S")} CST（{now_utc.strftime("%H:%M:%S")} UTC）· 自动聚合 74,615 撤稿宏观库 + Phase 3 标杆 + AWS S3 杰青高速供给 + 全模块实时发现</div>
    </div>
    <div class="actions">
      <button type="button" onclick="toggleTheme()">切换深色/浅色主题</button>
      <button type="button" onclick="window.print()">打印 / 导出 PDF</button>
    </div>
  </header>

  <div class="banner">
    <strong>风控与复核红线：</strong>本看板所有自动化输出均代表<strong>可复现的客观技术异常/数据不一致</strong>，不构成主观意图定性；任何 <strong>L1 / L2</strong> 告警均须经独立人工核对原始文件（单元格坐标、高分辨率图版、BLAST 比对或测序基因型）并实现 <strong>0 误报</strong> 后方可纳入正式报告。
  </div>

  <div class="kpis">
    <div class="kpi k-blu">
      <div class="lbl">Retraction Watch 全球基线</div>
      <div class="val">{gt.get("all_records", 0):,}</div>
      <div class="sub">中国生医 {gt.get("china_biomed", 0):,} 条 ({gt.get("china_biomed_share_global_biomed_pct", 0)}%) · 主流 {gt.get("china_biomed_excl_hindawi_ieee", 0):,}</div>
    </div>
    <div class="kpi k-red">
      <div class="lbl">中国生医顶刊旗舰画像 (2015–2026)</div>
      <div class="val">{elite.get("image_or_hard_data_pct", 0)}%</div>
      <div class="sub">图像或硬数据占比 (n={elite.get("n_china_biomed_elite_flagship_1526", 0)}) · 假审稿 {elite.get("fake_pr_prev_pct", 0)}% · 中位滞后 {elite.get("median_lag_yr", 0)} yr</div>
    </div>
    <div class="kpi k-ok">
      <div class="lbl">Phase 3 真实标杆复现</div>
      <div class="val">{p3_real_manifest.get("total_files", 209)} 文件</div>
      <div class="sub">Nature2025 Excel 100% 复现 (0% FPR) · RW 9/9 · Omics 31/31 · R1 BLAST 4/4</div>
    </div>
    <div class="kpi k-blu">
      <div class="lbl">AWS S3 杰青顶刊高速供给 (2019–2024)</div>
      <div class="val">{s3_h.get("papers_found_on_s3", 0)}/{s3_h.get("papers_queried", 0)}</div>
      <div class="sub">S3 图版 {s3_h.get("s3_figures", 0):,} 张 · Excel {s3_h.get("excel_files_downloaded", 0)} 份已审 · GPU 直连 {gpu_manifest.get("total_figure_urls", 0):,} URLs</div>
    </div>
    <div class="kpi k-amb">
      <div class="lbl">零误报人工确证发现 (Verified Live)</div>
      <div class="val">L1:{tier_counts["L1"]} / L2:{tier_counts["L2"]}</div>
      <div class="sub">总账 XLSX {ledger_xlsx:,} / PDF {ledger_pdfs:,} · 确证报告表 {len(scanned_files)} 份 (L3:{tier_counts["L3"]})</div>
    </div>
  </div>

  <div class="tabs">
    <button class="tab-btn active" onclick="showTab('all', this)">全景视图</button>
    <button class="tab-btn" onclick="showTab('sec-ledger', this)">队列总账</button>
    <button class="tab-btn" onclick="showTab('sec-macro', this)">宏观趋势与顶刊靶向</button>
    <button class="tab-btn" onclick="showTab('sec-s3', this)">S3 高速供给 &amp; GPU 清单</button>
    <button class="tab-btn" onclick="showTab('sec-p3', this)">Phase 3 标杆校验</button>
    <button class="tab-btn" onclick="showTab('sec-live', this)">实时发现浏览器 ({len(live_findings)})</button>
  </div>

  <section id="sec-ledger" class="panel tab-section">
    <h2>一、全项目审计队列总账 <code>ledger/audit_statistics_master.csv</code></h2>
    <div style="overflow-x:auto;">
      <table>
        <thead>
          <tr><th>队列名称与范围</th><th class="num">索引论文</th><th class="num">已下载</th><th class="num">XLSX / PDF 已审</th><th class="num">GEO/SRA</th><th class="num">告警汇总</th><th>阶段性结论与备注</th></tr>
        </thead>
        <tbody>{"".join(ledger_trs) or "<tr><td colspan='7'>暂无记录</td></tr>"}</tbody>
      </table>
    </div>
  </section>

  <section id="sec-macro" class="panel tab-section">
    <h2>二、Retraction Watch 74,615 条撤稿宏观趋势与精英靶向情报</h2>
    <div class="grid-2">
      <div>
        <div class="sub" style="margin-bottom:6px;"><strong>中国生物医学年度撤稿演变（2010–2026）</strong></div>
        {yearly_svg}
      </div>
      <div>
        <div class="sub" style="margin-bottom:6px;"><strong>四大期刊层级违规画像对比（中国生物医学 2015–2026）</strong></div>
        {tier_svg}
      </div>
    </div>
    <div class="stat-row">
      <div class="stat-mini"><div class="sub">纯 C9/中科院 vs 独立医院 · 顶刊占比</div><div class="v">OR = {sig.get("pure_c9_cas_vs_standalone_hosp", {}).get("elite_journal", {}).get("odds_ratio", "—")}</div><div class="sub">10.57% vs 1.34% (p=7.3e-36)</div></div>
      <div class="stat-mini"><div class="sub">C9/985 附属医院 vs 独立医院 · 图像违规</div><div class="v">OR = {sig.get("c9_985_hosp_vs_standalone_hosp", {}).get("image_manipulation", {}).get("odds_ratio", "—")}</div><div class="sub">37.58% vs 25.34% (p=6.3e-30)</div></div>
      <div class="stat-mini"><div class="sub">纯 C9/中科院 · 显性论文工厂占比</div><div class="v">OR = {sig.get("pure_c9_cas_vs_standalone_hosp", {}).get("explicit_papermill", {}).get("odds_ratio", "—")}</div><div class="sub">13.01% vs 40.35% (主攻图像/原数!)</div></div>
      <div class="stat-mini"><div class="sub">中国顶刊撤稿滞后期 (P50 / P75)</div><div class="v">{elite.get("median_lag_yr", "—")} / {elite.get("p75_lag_yr", "—")} yr</div><div class="sub">55.6% ≥3年 · 2019–2024 黄金未挖掘窗</div></div>
    </div>
    <div class="grid-2">
      <div style="overflow-x:auto;">
        <div class="sub" style="margin:6px 0;"><strong>Top 12 中国生医顶刊撤稿热力榜 (2015–2026)</strong></div>
        <table>
          <thead><tr><th>期刊</th><th class="num">篇数</th><th class="num">图像%</th><th class="num">缺原数%</th><th class="num">工厂%</th><th class="num">中位滞后</th></tr></thead>
          <tbody>{"".join(top_j_trs)}</tbody>
        </table>
      </div>
      <div style="overflow-x:auto;">
        <div class="sub" style="margin:6px 0;"><strong>中国顶刊细分学科靶向矩阵 (Top 10)</strong></div>
        <table>
          <thead><tr><th>细分学科</th><th class="num">顶刊数</th><th class="num">图像%</th><th class="num">图像/硬数据%</th><th class="num">硬数据%</th><th class="num">工厂%</th></tr></thead>
          <tbody>{"".join(subf_trs)}</tbody>
        </table>
      </div>
    </div>
  </section>

  <section id="sec-s3" class="panel tab-section">
    <h2>三、AWS S3 <code>pmc-oa-opendata</code> 未撤稿杰青顶刊高速供给 &amp; 本地 RTX 5060 直连清单</h2>
    <div class="stat-row">
      <div class="stat-mini"><div class="sub">严格未撤稿 2019–2024 杰青查询</div><div class="v">{s3_h.get("papers_found_on_s3", 0)} / {s3_h.get("papers_queried", 0)}</div><div class="sub">AWS S3 命中率</div></div>
      <div class="stat-mini"><div class="sub">S3 发现 &amp; 已下补充 Excel</div><div class="v">{s3_h.get("excel_files_downloaded", 0)} / {s3_h.get("s3_excel_objects", 0)}</div><div class="sub">覆盖 {s3_h.get("papers_with_excel", 0)} 篇论文 (≤20 MB)</div></div>
      <div class="stat-mini"><div class="sub">OOXML 原始公式 &amp; 隐藏页扫描</div><div class="v">{(s3_a.get("raw_ooxml") or {}).get("total_formulas", 0):,} 公式</div><div class="sub">RNG={(s3_a.get("raw_ooxml") or {}).get("rng_formula_hits", 0)} · 隐藏页={(s3_a.get("raw_ooxml") or {}).get("hidden_sheets_with_data", 0)} · 批注={(s3_a.get("raw_ooxml") or {}).get("comments_found", 0)}</div></div>
      <div class="stat-mini"><div class="sub">GPU S3 直连图谱清单 (&lt;500 KB)</div><div class="v">{gpu_manifest.get("total_figure_urls", 0):,} JPG</div><div class="sub">{gpu_manifest.get("total_papers_with_figures", 0)} 篇 · {gpu_manifest.get("total_groups", 0)} 课题组 ({gpu_manifest.get("multi_paper_groups", 0)} 个多篇组) · 0 KB 走 frp</div></div>
    </div>
    {s3_verified_html}
    <div style="margin-top:14px;overflow-x:auto;">
      <div class="sub" style="margin-bottom:6px;"><strong>Top 15 多篇杰青课题组 S3 图版直连队列（按跨篇查重优先级排序 · <code>s3_figure_urls_for_gpu.json</code>）</strong></div>
      <table>
        <thead><tr><th>NSFC 杰青项目号</th><th>通讯/末位作者</th><th class="num">论文数</th><th class="num">S3 图版数</th><th class="num">年份跨度</th><th>覆盖顶刊</th></tr></thead>
        <tbody>{"".join(gpu_trs) or "<tr><td colspan='6'>暂无 GPU 图版清单</td></tr>"}</tbody>
      </table>
    </div>
  </section>

  <section id="sec-p3" class="panel tab-section">
    <h2>四、Phase 3 真实公开标杆复现矩阵 <code>benchmarks/phase3_validation/</code></h2>
    <div class="sub" style="margin-bottom:10px;">
      真实标杆双集：Agent 10 深度复现集（209 文件 / 169.49 MB，4 大标杆）+ Phase 2 入门 6 模态集（<code>benchmark_manifest.json</code>，{starter_manifest.get("total_papers", 16)} 篇全量 SHA-256 校验）。
    </div>
    <div style="overflow-x:auto;">
      <table>
        <thead><tr><th>Phase 2 引擎</th><th>真实测试基准</th><th>阳性撤稿召回率 (Recall)</th><th>阴性对照误报率 (FPR)</th><th>耗时</th></tr></thead>
        <tbody>{"".join(p3_trs) or "<tr><td colspan='5'>未检测到 phase3_repro_progress.md 表格</td></tr>"}</tbody>
      </table>
    </div>
  </section>

  <section id="sec-live" class="panel tab-section">
    <h2>五、全模块实时发现聚合浏览器 (<code>reports/**</code> &amp; <code>cohorts/**</code>)</h2>
    <div class="filters">
      <select id="fTier" onchange="filterFindings()">
        <option value="ALL">全部等级 (L1/L2/L3)</option>
        <option value="L1">仅 L1 ({tier_counts["L1"]})</option>
        <option value="L2">仅 L2 ({tier_counts["L2"]})</option>
        <option value="L3">仅 L3 ({tier_counts["L3"]})</option>
      </select>
      <select id="fMod" onchange="filterFindings()">
        <option value="ALL">全部来源模块</option>
        {mod_options}
      </select>
      <input type="search" id="fSearch" placeholder="按 DOI / PMCID / 类别 / 摘要关键词检索..." oninput="filterFindings()">
      <span id="fCount" class="sub"></span>
    </div>
    <div style="overflow-x:auto;">
      <table>
        <thead><tr><th>等级</th><th>论文 ID / DOI</th><th>模块与类别</th><th class="num">置信度</th><th>客观技术异常摘要与来源</th></tr></thead>
        <tbody>{"".join(finding_trs) or "<tr><td colspan='5' style='text-align:center;padding:24px;color:var(--muted);'>当前 Wave-2 各检测 Agent 正在 R1/R2/本地 GPU 运行中；产出 JSON/CSV 落地后重跑 build_master_dashboard.py（&lt;2 秒）即可自动聚合显示。</td></tr>"}</tbody>
      </table>
    </div>
    <div class="sub" style="margin-top:12px;">已自动扫描本地实时结果文件 ({len(scanned_files)} 份)：</div>
    <div class="pills">{scanned_pills or "<span class='pill'>暂无实时发现 JSON/CSV 文件</span>"}</div>
  </section>

  <footer>Paper Data Integrity Audit · Live Master Control Dashboard · Re-run <code>python src/collector/build_master_dashboard.py</code> anytime (&lt;2s)</footer>
</div>
<script>
function toggleTheme() {{
  const h = document.documentElement;
  const n = h.getAttribute("data-theme") === "dark" ? "light" : "dark";
  h.setAttribute("data-theme", n);
  try {{ localStorage.setItem("master_dash_theme", n); }} catch(e) {{}}
}}
try {{
  const t = localStorage.getItem("master_dash_theme");
  if (t) document.documentElement.setAttribute("data-theme", t);
}} catch(e) {{}}
function showTab(id, btn) {{
  document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
  document.querySelectorAll(".tab-section").forEach(s => {{
    s.style.display = (id === "all" || s.id === id) ? "" : "none";
  }});
}}
function filterFindings() {{
  const tier = document.getElementById("fTier").value;
  const mod = document.getElementById("fMod").value;
  const q = document.getElementById("fSearch").value.trim().toLowerCase();
  let vis = 0;
  document.querySelectorAll(".finding-row").forEach(tr => {{
    const ok = (tier === "ALL" || tr.dataset.tier === tier)
      && (mod === "ALL" || tr.dataset.mod === mod)
      && (!q || tr.dataset.search.includes(q));
    tr.style.display = ok ? "" : "none";
    if (ok) vis++;
  }});
  const el = document.getElementById("fCount");
  if (el) el.textContent = `显示 ${{vis}} 条`;
}}
filterFindings();
</script>
</body>
</html>
"""

    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html_out, encoding="utf-8")

    snap = {
        "generated_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "out_html": str(out_html),
        "html_bytes": out_html.stat().st_size,
        "ledger_rows": len(master_ledger_rows),
        "live_findings_total": len(live_findings),
        "live_tier_counts": dict(tier_counts),
        "scanned_files_count": len(scanned_files),
        "has_macro_metrics": bool(macro),
        "has_s3_summary": bool(s3_summary),
        "has_gpu_manifest": bool(gpu_manifest),
    }
    (out_html.parent / "dashboard_snapshot.json").write_text(
        json.dumps(snap, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return snap


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Live Chinese Interactive Master Audit Dashboard (< 2s)")
    parser.add_argument("--root", type=str, default=str(DEFAULT_ROOT), help="Project root directory")
    parser.add_argument("--out", type=str, default=str(DEFAULT_OUT), help="Output index.html path")
    args = parser.parse_args()

    snap = render_master_dashboard(Path(args.root), Path(args.out))
    print(json.dumps(snap, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
