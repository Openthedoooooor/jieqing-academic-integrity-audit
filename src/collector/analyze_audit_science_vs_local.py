#!/usr/bin/env python3
"""
analyze_audit_science_vs_local.py — Comprehensive macro statistical analysis of
https://audit.science/ (snapshot) AND exact cross-comparison (overlap, complementarity,
and exclusive novel-discovery rate) against our local 1,211 strictly deduplicated
unretracted L1 corpus (1,004 Hard Core L1 + 207 Pure Omics L1; 27 main-journal Nature L1).

Outputs:
  - d:\coding\论文审查\reports\external_benchmarks\audit_science_summary.json
  - d:\coding\论文审查\reports\external_benchmarks\audit_science_local_overlap.csv
  - d:\coding\论文审查\reports\external_benchmarks\audit_science_local_exclusive_nature.csv
  - d:\coding\论文审查\reports\external_benchmarks\audit_science_scanner_roi.csv
  - d:\coding\论文审查\reports\external_benchmarks\audit_science_cross_comparison.html
"""

from __future__ import annotations

import collections
import csv
import html
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(r"d:\coding\论文审查")
EXT_DIR = ROOT / "data" / "external" / "audit_science"
LOCAL_L1_CSV = ROOT / "ledger" / "macro_analysis" / "live_unique_l1_papers_master.csv"
OUT_DIR = ROOT / "reports" / "external_benchmarks"


def norm_doi(s: str | None) -> str:
    if not s:
        return ""
    s = s.strip().lower()
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    return s.strip().rstrip(".")


def norm_pmcid(s: str | None) -> str:
    if not s:
        return ""
    m = re.search(r"(pmc\d+)", s.strip(), re.I)
    return m.group(1).upper() if m else ""


def norm_title(s: str | None) -> str:
    if not s:
        return ""
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def norm_journal(j: str | None) -> str:
    s = (j or "").strip()
    low = s.lower()
    mapping = {
        "nat commun": "Nature Communications",
        "nature communications": "Nature Communications",
        "commun biol": "Communications Biology",
        "communications biology": "Communications Biology",
        "plos biol": "PLOS Biology",
        "plos biology": "PLOS Biology",
        "sci rep": "Scientific Reports",
        "scientific reports": "Scientific Reports",
        "adv sci": "Advanced Science",
        "adv sci (weinh)": "Advanced Science",
        "advanced science": "Advanced Science",
        "nat metab": "Nature Metabolism",
        "nature metabolism": "Nature Metabolism",
        "nat cell biol": "Nature Cell Biology",
        "nature cell biology": "Nature Cell Biology",
        "nat chem biol": "Nature Chemical Biology",
        "nature chemical biology": "Nature Chemical Biology",
        "nat immunol": "Nature Immunology",
        "nature immunology": "Nature Immunology",
        "j clin invest": "Journal of Clinical Investigation",
        "journal of clinical investigation": "Journal of Clinical Investigation",
        "signal transduct target ther": "Signal Transduction and Targeted Therapy",
        "cell death dis": "Cell Death & Disease",
        "cell death & disease": "Cell Death & Disease",
        "nature": "Nature",
    }
    return mapping.get(low, s)


def classify_local_modality(lm: str) -> tuple[bool, list[str]]:
    parts = [x.strip() for x in (lm or "").replace("+", ";").split(";") if x.strip()]
    is_omics_only = bool(parts) and all("omics" in x.lower() for x in parts)
    return (not is_omics_only), parts


def svg_hbar(items: list[tuple[str, float, str, str]], max_val: float | None = None, width: int = 860) -> str:
    if not items:
        return ""
    mv = max_val if max_val else max((v for _, v, _, _ in items), default=1) * 1.15
    if mv <= 0:
        mv = 1.0
    row_h = 30
    pl, pr, pt, pb = 250, 175, 16, 14
    h = pt + pb + len(items) * row_h
    cw = width - pl - pr
    out = [f'<svg viewBox="0 0 {width} {h}" class="chart-svg">']
    for i, (label, val, note, color) in enumerate(items):
        y = pt + i * row_h
        bw = max(2.0, (val / mv) * cw)
        out.append(f'<text x="{pl-10}" y="{y+19}" text-anchor="end" font-size="12" fill="#1e293b">{html.escape(label)}</text>')
        out.append(f'<rect x="{pl}" y="{y+6}" width="{cw}" height="16" rx="4" fill="#f1f5f9"/>')
        out.append(f'<rect x="{pl}" y="{y+6}" width="{bw:.1f}" height="16" rx="4" fill="{color}"/>')
        out.append(f'<text x="{pl+bw+8:.1f}" y="{y+19}" font-size="11.5" font-weight="600" fill="#0f172a">{html.escape(note)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def svg_yearly_comparison(ext_by_yr: dict[int, int], ext_ch_by_yr: dict[int, int], loc_hard_by_yr: dict[int, int]) -> str:
    years = list(range(2015, 2027))
    e_all = [ext_by_yr.get(y, 0) for y in years]
    e_ch = [ext_ch_by_yr.get(y, 0) for y in years]
    l_h = [loc_hard_by_yr.get(y, 0) for y in years]

    w, h = 900, 320
    pl, pr, pt, pb = 62, 62, 34, 46
    cw, ch = w - pl - pr, h - pt - pb
    max_ext = max(e_all) * 1.18 if max(e_all) else 100
    max_loc = max(l_h) * 1.18 if max(l_h) else 100

    out = [
        f'<svg viewBox="0 0 {w} {h}" class="chart-svg">',
        f'<rect x="{pl}" y="{pt}" width="{cw}" height="{ch}" fill="#f8fafc" stroke="#e2e8f0"/>',
    ]
    for k in range(5):
        gy = pt + ch - (k / 4) * ch
        v_l = int(round(max_ext * k / 4))
        v_r = int(round(max_loc * k / 4))
        out.append(f'<line x1="{pl}" y1="{gy:.1f}" x2="{pl+cw}" y2="{gy:.1f}" stroke="#e2e8f0" stroke-dasharray="3,3"/>')
        out.append(f'<text x="{pl-8}" y="{gy+4:.1f}" text-anchor="end" font-size="11" fill="#1d4ed8">{v_l}</text>')
        out.append(f'<text x="{pl+cw+8}" y="{gy+4:.1f}" text-anchor="start" font-size="11" fill="#b91c1c">{v_r}</text>')

    step = cw / len(years)
    for i, y in enumerate(years):
        cx = pl + i * step + step * 0.5
        bw = step * 0.44
        h_all = (e_all[i] / max_ext) * ch
        h_ch = (e_ch[i] / max_ext) * ch
        out.append(f'<rect x="{cx - bw/2:.1f}" y="{pt+ch-h_all:.1f}" width="{bw:.1f}" height="{h_all:.1f}" rx="3" fill="#93c5fd"/>')
        out.append(f'<rect x="{cx - bw/2:.1f}" y="{pt+ch-h_ch:.1f}" width="{bw:.1f}" height="{h_ch:.1f}" rx="3" fill="#1d4ed8"/>')
        if e_all[i] > 0:
            out.append(f'<text x="{cx:.1f}" y="{pt+ch-h_all-4:.1f}" text-anchor="middle" font-size="10" fill="#1e40af">{e_all[i]}</text>')
        out.append(f'<text x="{cx:.1f}" y="{pt+ch+18}" text-anchor="middle" font-size="11" fill="#334155">{y}</text>')

    pts = []
    for i, y in enumerate(years):
        cx = pl + i * step + step * 0.5
        cy = pt + ch - (l_h[i] / max_loc) * ch
        pts.append((cx, cy, l_h[i]))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    out.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="2.8" points="{poly}"/>')
    for x, y, val in pts:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>')
        if val >= 20:
            out.append(f'<text x="{x:.1f}" y="{y-9:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#991b1b">{val}</text>')

    # Legend
    out.append(f'<rect x="{pl}" y="8" width="12" height="12" rx="2" fill="#93c5fd"/>')
    out.append(f'<text x="{pl+16}" y="18" font-size="11.5" fill="#1e293b">audit.science 全部已确认论文（左轴）</text>')
    out.append(f'<rect x="{pl+230}" y="8" width="12" height="12" rx="2" fill="#1d4ed8"/>')
    out.append(f'<text x="{pl+246}" y="18" font-size="11.5" fill="#1e293b">其中 Critical+High（左轴）</text>')
    out.append(f'<line x1="{pl+425}" y1="14" x2="{pl+445}" y2="14" stroke="#dc2626" stroke-width="3"/>')
    out.append(f'<text x="{pl+450}" y="18" font-size="11.5" fill="#991b1b">本项目硬核 L1 核心 1,004 篇（右轴）</text>')
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    overview = json.loads((EXT_DIR / "stats_overview.json").read_text(encoding="utf-8"))
    pipeline = json.loads((EXT_DIR / "stats_pipeline.json").read_text(encoding="utf-8"))
    filters = json.loads((EXT_DIR / "filters_options.json").read_text(encoding="utf-8"))
    conc = json.loads((EXT_DIR / "analytics_concentration.json").read_text(encoding="utf-8"))
    snap_meta = json.loads((EXT_DIR / "snapshot_metadata.json").read_text(encoding="utf-8"))
    ext_items: list[dict[str, Any]] = json.loads((EXT_DIR / "findings_all_dedup.json").read_text(encoding="utf-8"))

    with LOCAL_L1_CSV.open(encoding="utf-8-sig") as f:
        local_rows = list(csv.DictReader(f))

    # Build lookup indices for audit.science
    ext_by_doi: dict[str, dict[str, Any]] = {}
    ext_by_pmcid: dict[str, dict[str, Any]] = {}
    ext_by_title: dict[str, dict[str, Any]] = {}

    sev_counter: collections.Counter[str] = collections.Counter()
    issue_counter: collections.Counter[str] = collections.Counter()
    journal_counter: collections.Counter[str] = collections.Counter()
    field_counter: collections.Counter[str] = collections.Counter()
    grade_counter: collections.Counter[str] = collections.Counter()
    concl_counter: collections.Counter[str] = collections.Counter()
    tier_counter: collections.Counter[str] = collections.Counter()
    ext_year_all: collections.Counter[int] = collections.Counter()
    ext_year_ch: collections.Counter[int] = collections.Counter()

    ext_pubpeer = 0
    ext_retracted = 0
    ext_novel = 0
    ext_visual = 0
    ext_nature_all = 0
    ext_nature_ch = 0

    for it in ext_items:
        d = norm_doi(it.get("paper_doi"))
        if not d and str(it.get("paper_id") or "").upper().startswith("DOI:"):
            d = norm_doi(str(it.get("paper_id")))
        pmc = norm_pmcid(it.get("paper_id"))
        nt = norm_title(it.get("paper_title"))
        if d:
            ext_by_doi[d] = it
        if pmc:
            ext_by_pmcid[pmc] = it
        if len(nt) >= 35:
            ext_by_title[nt] = it

        sev = (it.get("effective_severity") or "unknown").lower()
        sev_counter[sev] += 1
        issue_counter[it.get("issue_type") or "unknown"] += 1
        jn = norm_journal(it.get("journal_canonical"))
        journal_counter[jn or "Unknown"] += 1
        field_counter[it.get("field_canonical") or "other"] += 1
        grade_counter[it.get("impact_grade") or "ungraded"] += 1
        concl_counter[it.get("conclusion_impact") or "unknown"] += 1
        tier_counter[it.get("venue_tier") or "unknown"] += 1

        yr = it.get("year")
        if isinstance(yr, int) and 1990 <= yr <= 2030:
            ext_year_all[yr] += 1
            if sev in ("critical", "high"):
                ext_year_ch[yr] += 1

        if it.get("is_on_pubpeer"):
            ext_pubpeer += 1
        if it.get("is_retracted"):
            ext_retracted += 1
        if it.get("is_novel_discovery"):
            ext_novel += 1
        if it.get("has_visual_proof"):
            ext_visual += 1
        if jn == "Nature":
            ext_nature_all += 1
            if sev in ("critical", "high"):
                ext_nature_ch += 1

    # Cross-match local 1,211 L1 rows against audit.science
    overlap_rows: list[dict[str, Any]] = []
    local_nature_rows: list[dict[str, Any]] = []
    loc_hard_year: collections.Counter[int] = collections.Counter()

    mod_stats: dict[str, dict[str, int]] = collections.defaultdict(lambda: {"local_n": 0, "overlap_all": 0, "overlap_crit_high": 0})
    journal_overlap: dict[str, dict[str, int]] = collections.defaultdict(lambda: {"local_n": 0, "overlap_all": 0})

    total_hard = 0
    total_omics_only = 0
    ov_hard_all = 0
    ov_hard_ch = 0
    ov_omics_all = 0
    ov_all_total = 0
    ov_all_ch = 0
    ov_match_method: collections.Counter[str] = collections.Counter()
    ov_ext_issue: collections.Counter[str] = collections.Counter()
    ov_ext_sev: collections.Counter[str] = collections.Counter()

    for r in local_rows:
        d = norm_doi(r.get("doi"))
        pmc = norm_pmcid(r.get("pmcid"))
        nt = norm_title(r.get("title"))
        is_hard, mods = classify_local_modality(r.get("l1_modalities", ""))
        jn = norm_journal(r.get("journal"))
        try:
            py = int(r.get("pub_year") or 0)
        except ValueError:
            py = 0

        if is_hard:
            total_hard += 1
            if 1990 <= py <= 2030:
                loc_hard_year[py] += 1
        else:
            total_omics_only += 1

        matched = None
        match_by = ""
        if d and d in ext_by_doi:
            matched = ext_by_doi[d]
            match_by = "DOI"
        elif pmc and pmc in ext_by_pmcid:
            matched = ext_by_pmcid[pmc]
            match_by = "PMCID"
        elif len(nt) >= 40 and nt in ext_by_title:
            matched = ext_by_title[nt]
            match_by = "TITLE"

        is_ov = matched is not None
        ext_sev = (matched.get("effective_severity") or "").lower() if matched else ""
        is_ch = ext_sev in ("critical", "high")

        journal_overlap[jn or "Unknown"]["local_n"] += 1
        if is_ov:
            journal_overlap[jn or "Unknown"]["overlap_all"] += 1
            ov_all_total += 1
            if is_ch:
                ov_all_ch += 1
            if is_hard:
                ov_hard_all += 1
                if is_ch:
                    ov_hard_ch += 1
            else:
                ov_omics_all += 1
            ov_match_method[match_by] += 1
            ov_ext_issue[matched.get("issue_type") or "unknown"] += 1
            ov_ext_sev[ext_sev] += 1

            overlap_rows.append({
                "match_by": match_by,
                "doi": r.get("doi", ""),
                "pmcid": r.get("pmcid", ""),
                "pub_year": r.get("pub_year", ""),
                "journal": jn,
                "local_is_hard_core": is_hard,
                "local_modalities": r.get("l1_modalities", ""),
                "local_excel_mechanisms": r.get("excel_mechanisms", ""),
                "local_institution": r.get("institution", ""),
                "local_pi": r.get("pi_or_corresponding", ""),
                "local_clusters": r.get("clusters", ""),
                "ext_finding_id": matched.get("id", ""),
                "ext_severity": ext_sev,
                "ext_issue_type": matched.get("issue_type", ""),
                "ext_impact_grade": matched.get("impact_grade", ""),
                "ext_conclusion_impact": matched.get("conclusion_impact", ""),
                "ext_is_on_pubpeer": matched.get("is_on_pubpeer", ""),
                "ext_citations": matched.get("citations", ""),
                "ext_title": matched.get("title", ""),
                "local_evidence_brief": (r.get("evidence_brief") or "")[:300],
            })

        # Modality buckets (non-exclusive per paper modality)
        for m in mods:
            mod_stats[m]["local_n"] += 1
            if is_ov:
                mod_stats[m]["overlap_all"] += 1
                if is_ch:
                    mod_stats[m]["overlap_crit_high"] += 1

        if jn == "Nature":
            local_nature_rows.append({
                "doi": r.get("doi", ""),
                "pmcid": r.get("pmcid", ""),
                "pmid": r.get("pmid", ""),
                "pub_year": r.get("pub_year", ""),
                "local_modalities": r.get("l1_modalities", ""),
                "local_excel_mechanisms": r.get("excel_mechanisms", ""),
                "local_institution": r.get("institution", ""),
                "local_pi": r.get("pi_or_corresponding", ""),
                "in_audit_science": is_ov,
                "ext_finding_id": matched.get("id", "") if matched else "",
                "ext_severity": ext_sev,
                "ext_issue_type": matched.get("issue_type", "") if matched else "",
                "ext_impact_grade": matched.get("impact_grade", "") if matched else "",
                "ext_is_on_pubpeer": matched.get("is_on_pubpeer", "") if matched else "",
                "ext_finding_title": matched.get("title", "") if matched else "",
                "local_evidence_brief": (r.get("evidence_brief") or "")[:240],
            })

    # Write overlap CSV
    ov_csv = OUT_DIR / "audit_science_local_overlap.csv"
    if overlap_rows:
        with ov_csv.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(overlap_rows[0].keys()))
            w.writeheader()
            w.writerows(overlap_rows)
    else:
        ov_csv.write_text("match_by,doi\n", encoding="utf-8-sig")

    # Write main-journal Nature comparison CSV
    nat_csv = OUT_DIR / "audit_science_local_nature27_comparison.csv"
    with nat_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(local_nature_rows[0].keys()))
        w.writeheader()
        w.writerows(sorted(local_nature_rows, key=lambda x: (not x["in_audit_science"], x["pub_year"], x["doi"])))

    # Scanner ROI analysis from stats_pipeline.json
    scanner_rows = []
    for s in pipeline.get("scanners", []):
        hits = int(s.get("total_hits") or 0)
        prom = int(s.get("promoted") or 0)
        dism = int(s.get("dismissed") or 0)
        rev = prom + dism
        prec = round(100.0 * prom / rev, 2) if rev > 0 else 0.0
        scanner_rows.append({
            "scanner_name": s.get("scanner_name", ""),
            "total_hits": hits,
            "unique_papers": int(s.get("unique_papers") or 0),
            "reviewed": rev,
            "promoted": prom,
            "dismissed": dism,
            "unreviewed": int(s.get("unreviewed") or 0),
            "promotion_precision_pct": prec,
        })
    scanner_rows.sort(key=lambda x: (-x["promoted"], -x["promotion_precision_pct"]))
    scan_csv = OUT_DIR / "audit_science_scanner_roi.csv"
    with scan_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(scanner_rows[0].keys()))
        w.writeheader()
        w.writerows(scanner_rows)

    nature_ov_n = sum(1 for x in local_nature_rows if x["in_audit_science"])
    nature_excl_n = len(local_nature_rows) - nature_ov_n

    summary = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "audit_science_snapshot": snap_meta,
        "audit_science_overview": {
            "total_papers_audited": overview.get("total_papers"),
            "total_findings_db": overview.get("total_findings"),
            "confirmed_findings": overview.get("confirmed_findings"),
            "confirmed_critical": overview.get("confirmed_critical"),
            "confirmed_high": overview.get("confirmed_high"),
            "confirmed_medium_low": overview.get("confirmed_medium_low"),
            "dedup_papers_all_severities": len(ext_items),
            "dedup_papers_crit_high": sev_counter["critical"] + sev_counter["high"],
            "grade_s_a_papers": overview.get("grade_s_a_papers"),
            "outcome_changing_critical": overview.get("outcome_changing_critical"),
            "with_visual_proof": overview.get("with_visual_proof_count"),
            "pubpeer_checked": overview.get("pubpeer_checked_papers"),
            "already_on_pubpeer": overview.get("already_on_pubpeer_papers"),
            "retracted_papers": overview.get("retracted_papers"),
            "dedup_nature_all": ext_nature_all,
            "dedup_nature_crit_high": ext_nature_ch,
            "dedup_pubpeer_n": ext_pubpeer,
            "dedup_retracted_n": ext_retracted,
            "dedup_novel_n": ext_novel,
            "dedup_visual_n": ext_visual,
            "severity_breakdown_dedup": dict(sev_counter),
            "issue_type_breakdown_dedup": dict(issue_counter.most_common()),
            "impact_grade_breakdown_dedup": dict(grade_counter),
            "conclusion_impact_breakdown_dedup": dict(concl_counter),
            "venue_tier_breakdown_dedup": dict(tier_counter),
            "top_15_journals_dedup": journal_counter.most_common(15),
            "top_12_fields_dedup": field_counter.most_common(12),
            "by_year_all": {str(k): v for k, v in sorted(ext_year_all.items())},
            "by_year_crit_high": {str(k): v for k, v in sorted(ext_year_ch.items())},
        },
        "cross_comparison_vs_local": {
            "local_total_l1": len(local_rows),
            "local_hard_core_l1": total_hard,
            "local_omics_only_l1": total_omics_only,
            "overlap_all_local_l1": ov_all_total,
            "overlap_all_local_l1_pct": round(100.0 * ov_all_total / len(local_rows), 2),
            "exclusive_all_local_l1": len(local_rows) - ov_all_total,
            "exclusive_all_local_l1_pct": round(100.0 * (len(local_rows) - ov_all_total) / len(local_rows), 2),
            "overlap_hard_core_all_sev": ov_hard_all,
            "overlap_hard_core_all_sev_pct": round(100.0 * ov_hard_all / total_hard, 2),
            "overlap_hard_core_crit_high": ov_hard_ch,
            "overlap_hard_core_crit_high_pct": round(100.0 * ov_hard_ch / total_hard, 2),
            "exclusive_hard_core_l1": total_hard - ov_hard_all,
            "exclusive_hard_core_l1_pct": round(100.0 * (total_hard - ov_hard_all) / total_hard, 2),
            "overlap_omics_only": ov_omics_all,
            "local_main_nature_total": len(local_nature_rows),
            "local_main_nature_overlap": nature_ov_n,
            "local_main_nature_exclusive": nature_excl_n,
            "local_main_nature_exclusive_pct": round(100.0 * nature_excl_n / len(local_nature_rows), 2) if local_nature_rows else 0.0,
            "match_method_breakdown": dict(ov_match_method),
            "overlap_ext_issue_types": dict(ov_ext_issue),
            "overlap_ext_severities": dict(ov_ext_sev),
            "by_local_modality": {k: v for k, v in sorted(mod_stats.items(), key=lambda kv: -kv[1]["local_n"])},
            "top_journals_local_vs_overlap": sorted(
                [{"journal": j, **v, "overlap_pct": round(100.0 * v["overlap_all"] / v["local_n"], 2)}
                 for j, v in journal_overlap.items() if v["local_n"] >= 8],
                key=lambda x: -x["local_n"],
            )[:15],
        },
        "top_15_scanners_by_promoted": scanner_rows[:15],
        "top_10_highest_precision_scanners_min20rev": sorted(
            [x for x in scanner_rows if x["reviewed"] >= 20],
            key=lambda x: (-x["promotion_precision_pct"], -x["promoted"]),
        )[:10],
    }

    (OUT_DIR / "audit_science_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # Build Standalone Zero-CDN HTML Report
    issue_labels = {
        "miscalculation_or_reporting": "计算/统计报告错误 (Miscalculation)",
        "vector_or_data_duplication": "PDF矢量/数据复制 (Vector/Data Dup)",
        "impossible_statistics": "不可能统计量 (Impossible Stats)",
        "unexplained_image_duplication": "未解释图像复制 (Image Dup)",
        "wrong_target_reagent": "错靶试剂/引物 (Wrong Reagent)",
        "synthetic_or_prng_data": "合成/伪随机数据 (Synthetic/PRNG)",
        "cross_paper_image_reuse": "跨论文图像复用 (Cross-Paper Image)",
        "legacy_cell_line": "传统污染细胞系 (Legacy Cell Line)",
        "other": "其他问题 (Other)",
        "retracted_source": "引用已撤稿源 (Retracted Source)",
    }
    issue_bars = [
        (issue_labels.get(k, k), float(v), f"{v:,} 篇 ({100.0*v/len(ext_items):.1f}%)",
         "#dc2626" if k in ("synthetic_or_prng_data", "vector_or_data_duplication", "unexplained_image_duplication", "wrong_target_reagent") else "#2563eb")
        for k, v in issue_counter.most_common(10)
    ]
    journal_bars = [
        (j, float(c), f"{c:,} 篇 ({100.0*c/len(ext_items):.1f}%)", "#0f766e" if j == "Nature" else "#1d4ed8")
        for j, c in journal_counter.most_common(12)
    ]
    scanner_bars = [
        (x["scanner_name"].replace("batch_v11/", "").replace("batch_v9/", "").replace("batch_v8/", ""),
         float(x["promotion_precision_pct"]),
         f"{x['promotion_precision_pct']:.1f}% ({x['promoted']}/{x['reviewed']} 晋级)",
         "#0f766e" if x["promotion_precision_pct"] >= 50 else "#d97706")
        for x in summary["top_10_highest_precision_scanners_min20rev"]
    ]

    chart_issue = svg_hbar(issue_bars)
    chart_journal = svg_hbar(journal_bars)
    chart_yearly = svg_yearly_comparison(dict(ext_year_all), dict(ext_year_ch), dict(loc_hard_year))
    chart_scanner = svg_hbar(scanner_bars, max_val=100.0)

    # Modality overlap rows HTML
    mod_tr = []
    for m, st in summary["cross_comparison_vs_local"]["by_local_modality"].items():
        ov_p = 100.0 * st["overlap_all"] / st["local_n"] if st["local_n"] else 0.0
        excl_n = st["local_n"] - st["overlap_all"]
        excl_p = 100.0 - ov_p
        mod_tr.append(
            f"<tr><td><strong>{html.escape(m)}</strong></td>"
            f"<td class='num'>{st['local_n']:,}</td>"
            f"<td class='num'>{st['overlap_all']:,} ({ov_p:.1f}%)</td>"
            f"<td class='num'>{st['overlap_crit_high']:,}</td>"
            f"<td class='num strong-teal'>{excl_n:,} ({excl_p:.1f}%)</td></tr>"
        )

    # Nature 27 comparison table HTML
    nat_tr = []
    for nr in sorted(local_nature_rows, key=lambda x: (not x["in_audit_science"], x["pub_year"], x["doi"])):
        badge = (
            f"<span class='badge badge-ov'>重合 · {html.escape(nr['ext_severity'].upper())} · #{nr['ext_finding_id']}</span>"
            if nr["in_audit_science"]
            else "<span class='badge badge-excl'>本项目独家首发</span>"
        )
        ext_info = (
            f"{html.escape(nr['ext_issue_type'])} (Grade {html.escape(str(nr['ext_impact_grade']))}) — {html.escape(str(nr['ext_finding_title'])[:110])}"
            if nr["in_audit_science"]
            else "audit.science 全库未检出"
        )
        nat_tr.append(
            f"<tr><td>{html.escape(nr['pub_year'])}</td>"
            f"<td><code>{html.escape(nr['doi'])}</code></td>"
            f"<td>{html.escape(nr['local_institution'][:42])}</td>"
            f"<td>{html.escape(nr['local_pi'][:36])}</td>"
            f"<td>{html.escape(nr['local_modalities'])}</td>"
            f"<td>{badge}</td>"
            f"<td class='small'>{ext_info}</td></tr>"
        )

    # Overlap detail table HTML (top 50 sorted by severity & citations)
    sev_rank = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    sorted_ov = sorted(overlap_rows, key=lambda x: (sev_rank.get(x["ext_severity"], 9), -(int(x["ext_citations"] or 0))))
    ov_tr = []
    for o in sorted_ov[:80]:
        ov_tr.append(
            f"<tr><td>{html.escape(str(o['pub_year']))}</td>"
            f"<td><code>{html.escape(o['doi'])}</code></td>"
            f"<td>{html.escape(o['journal'])}</td>"
            f"<td>{html.escape(o['local_modalities'])}</td>"
            f"<td><span class='badge badge-sev-{html.escape(o['ext_severity'])}'>{html.escape(o['ext_severity'].upper())}</span></td>"
            f"<td>{html.escape(o['ext_issue_type'])}</td>"
            f"<td class='num'>{html.escape(str(o['ext_citations']))}</td>"
            f"<td class='small'>{html.escape(str(o['ext_title'])[:105])}</td></tr>"
        )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>audit.science 全球开源库宏观统计与本项目 1,211 篇 L1 交叉比对报告</title>
<style>
  :root {{ --bg:#f8fafc; --card:#ffffff; --ink:#0f172a; --muted:#475569; --line:#e2e8f0; --blue:#1d4ed8; --teal:#0f766e; --red:#b91c1c; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; background:var(--bg); color:var(--ink); line-height:1.6; }}
  .wrap {{ max-width:1220px; margin:0 auto; padding:28px 20px 64px; }}
  header {{ background:linear-gradient(135deg,#0f172a 0%,#1e3a8a 60%,#0f766e 100%); color:#fff; border-radius:16px; padding:28px 32px; margin-bottom:24px; }}
  header h1 {{ margin:0 0 8px; font-size:26px; font-weight:800; letter-spacing:-0.3px; }}
  header p {{ margin:0; opacity:.9; font-size:14px; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:14px; margin-bottom:24px; }}
  .kpi {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px 18px; box-shadow:0 1px 2px rgba(15,23,42,.04); }}
  .kpi .lbl {{ font-size:12px; color:var(--muted); font-weight:600; text-transform:uppercase; }}
  .kpi .val {{ font-size:28px; font-weight:800; margin:4px 0 2px; color:var(--ink); }}
  .kpi .val.teal {{ color:var(--teal); }}
  .kpi .val.blue {{ color:var(--blue); }}
  .kpi .val.red {{ color:var(--red); }}
  .kpi .sub {{ font-size:12px; color:var(--muted); }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:22px 24px; margin-bottom:20px; box-shadow:0 1px 3px rgba(15,23,42,.04); }}
  .card h2 {{ margin:0 0 6px; font-size:19px; color:#0f172a; }}
  .card .desc {{ margin:0 0 16px; font-size:13.5px; color:var(--muted); }}
  .chart-svg {{ width:100%; height:auto; display:block; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th,td {{ padding:8px 10px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }}
  th {{ background:#f1f5f9; font-weight:700; color:#334155; position:sticky; top:0; }}
  td.num, th.num {{ text-align:right; font-variant-numeric:tabular-nums; }}
  td.small {{ font-size:12px; color:#334155; }}
  .strong-teal {{ color:var(--teal); font-weight:700; }}
  code {{ font-family:Consolas,monospace; font-size:11.5px; background:#f1f5f9; padding:1px 5px; border-radius:4px; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; white-space:nowrap; }}
  .badge-excl {{ background:#ccfbf1; color:#0f766e; }}
  .badge-ov {{ background:#fee2e2; color:#991b1b; }}
  .badge-sev-critical {{ background:#fee2e2; color:#991b1b; }}
  .badge-sev-high {{ background:#ffedd5; color:#9a3412; }}
  .badge-sev-medium {{ background:#fef3c7; color:#92400e; }}
  .badge-sev-low {{ background:#e2e8f0; color:#334155; }}
  .note-box {{ background:#eff6ff; border-left:4px solid #2563eb; padding:12px 16px; border-radius:8px; font-size:13.5px; margin-bottom:16px; }}
  .table-wrap {{ overflow-x:auto; max-height:540px; overflow-y:auto; border:1px solid var(--line); border-radius:10px; }}
  .search-bar {{ width:100%; max-width:380px; padding:8px 12px; border:1px solid #cbd5e1; border-radius:8px; margin-bottom:12px; font-size:13px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>audit.science 全球开源审查库统计 &amp; 本项目 1,211 篇 L1 交叉比对报告</h1>
    <p>快照时间：{html.escape(snap_meta['snapshot_utc'])} · 外部源：audit.science 公开 JSON-RPC（489,493 篇已审 / 5,994 篇去重确诊论文） vs 本项目严格去重未撤稿 L1 总库（1,004 硬核 L1 + 207 纯组学 L1 = 1,211 篇）</p>
  </header>

  <div class="kpi-grid">
    <div class="kpi">
      <div class="lbl">audit.science 全库规模</div>
      <div class="val blue">{overview['total_papers']:,}</div>
      <div class="sub">已审论文 · {overview['confirmed_findings']:,} 条确诊发现 · {len(ext_items):,} 篇去重论文（Critical+High {sev_counter['critical']+sev_counter['high']:,} 篇）</div>
    </div>
    <div class="kpi">
      <div class="lbl">本项目硬核 L1 独家首发率</div>
      <div class="val teal">{summary['cross_comparison_vs_local']['exclusive_hard_core_l1_pct']:.1f}%</div>
      <div class="sub">{summary['cross_comparison_vs_local']['exclusive_hard_core_l1']:,} / {total_hard:,} 篇硬核 L1 在 audit.science 全库完全未检出（重合 {ov_hard_all:,} 篇）</div>
    </div>
    <div class="kpi">
      <div class="lbl">主刊 Nature (27篇) 独家首发率</div>
      <div class="val teal">{summary['cross_comparison_vs_local']['local_main_nature_exclusive_pct']:.1f}%</div>
      <div class="sub">{nature_excl_n} / {len(local_nature_rows)} 篇主刊 Nature L1 独家检出 · 仅 {nature_ov_n} 篇重合（外库共收 Nature {ext_nature_all} 篇）</div>
    </div>
    <div class="kpi">
      <div class="lbl">全口径 1,211 篇 L1 重合度</div>
      <div class="val red">{ov_all_total:,} 篇 ({summary['cross_comparison_vs_local']['overlap_all_local_l1_pct']:.1f}%)</div>
      <div class="sub">其中落入外库 Critical+High 为 {ov_all_ch:,} 篇 · 独家未曝光 {len(local_rows)-ov_all_total:,} 篇 ({summary['cross_comparison_vs_local']['exclusive_all_local_l1_pct']:.1f}%)</div>
    </div>
  </div>

  <div class="card">
    <h2>1. 交叉比对核心矩阵：按本项目 L1 模态拆解重合度与独家首发率</h2>
    <p class="desc">严格按规范化 DOI（主键）+ PMCID（次键）+ 标题精确比对（本库 1,211 篇 100% 具 DOI；匹配方式分布：{html.escape(json.dumps(dict(ov_match_method), ensure_ascii=False))}）。</p>
    <div class="note-box">
      <strong>核心方法学洞见：</strong>两大系统呈现极强的<strong>深度互补性</strong>。<code>audit.science</code> 横向普扫近 49 万篇全球 OA 论文，强项在于 <code>miscalculation_or_reporting</code>（{issue_counter['miscalculation_or_reporting']:,} 篇）与 <code>PDF 矢量图 XObject 查重</code>；而本项目纵深攻坚中国高校/医院队列、强制解包 <code>.zip/.rar</code> 补充材料与多维浮点机器精度取证（尾数锁死平移、中点复孔、键盘顺子、活公式与引物 BLAST），因此在硬核 L1 中仍保持高达 <strong>{summary['cross_comparison_vs_local']['exclusive_hard_core_l1_pct']:.1f}%</strong> 的独家首发检出率！
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>本项目 L1 模态</th><th class="num">本地独立论文数</th><th class="num">与 audit.science 全严重度重合</th><th class="num">落入外库 Critical+High</th><th class="num">本项目独家首发（外库未见）</th></tr></thead>
        <tbody>{''.join(mod_tr)}</tbody>
      </table>
    </div>
  </div>

  <div class="card">
    <h2>2. 时间分布对比（2015–2026）：全球 AI 普查 vs 本项目近年冰山深挖</h2>
    <p class="desc">蓝柱为 audit.science 全库去重论文按发表年份分布（深蓝为 Critical+High），红线为本项目 1,004 篇硬核 L1 按发表年份分布。</p>
    {chart_yearly}
  </div>

  <div class="card">
    <h2>3. audit.science 全球确诊论文问题类型分布（N = {len(ext_items):,} 去重论文）</h2>
    <p class="desc">红色高亮为硬核数据合成/复制/图像/错靶试剂类问题；蓝色为统计计算报告错误及其他诊断。</p>
    {chart_issue}
  </div>

  <div class="card">
    <h2>4. audit.science Top 12 高发期刊分布（N = {len(ext_items):,} 去重论文）</h2>
    <p class="desc">与本项目一致，Nature Communications 以 {journal_counter['Nature Communications']:,} 篇绝对居首，印证强制 Source Data 公开期刊是数值取证的最富矿区。</p>
    {chart_journal}
  </div>

  <div class="card">
    <h2>5. audit.science 开源流水线扫描器晋级精确率 Top 10（≥20 篇复核）</h2>
    <p class="desc">源自 <code>stats.pipeline</code> 的 120 个生产规则真实淘汰统计，可直接反哺我们 Skill 的扫描器优先级排序。</p>
    {chart_scanner}
  </div>

  <div class="card">
    <h2>6. 本项目 27 篇未撤稿主刊 Nature L1 逐篇对表（{nature_excl_n} 篇独家首发 / {nature_ov_n} 篇跨库印证）</h2>
    <p class="desc">重合条目同时提供了“双独立体系互证”铁证；未重合条目证明常规全球 AI 普查对复杂 Source Data 造假仍有大面积盲区。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>年份</th><th>DOI</th><th>主要机构</th><th>通讯/PI</th><th>本地模态</th><th>比对状态</th><th>audit.science 对应记录</th></tr></thead>
        <tbody>{''.join(nat_tr)}</tbody>
      </table>
    </div>
  </div>

  <div class="card">
    <h2>7. 跨库重合论文明细（按外库严重度与引用量降序，展示前 80 / 共 {len(overlap_rows):,} 篇）</h2>
    <p class="desc">支持实时关键词过滤；完整明细见同目录 <code>audit_science_local_overlap.csv</code>。</p>
    <input id="q" class="search-bar" type="text" placeholder="搜索 DOI / 期刊 / 模态 / 严重度 / 问题类型..." oninput="filterTbl()"/>
    <div class="table-wrap">
      <table id="ovTbl">
        <thead><tr><th>年份</th><th>DOI</th><th>期刊</th><th>本地 L1 模态</th><th>外库严重度</th><th>外库问题类型</th><th class="num">引用</th><th>外库标题摘要</th></tr></thead>
        <tbody>{''.join(ov_tr)}</tbody>
      </table>
    </div>
  </div>
</div>
<script>
function filterTbl() {{
  const q = document.getElementById('q').value.toLowerCase();
  const rows = document.querySelectorAll('#ovTbl tbody tr');
  rows.forEach(tr => {{
    tr.style.display = tr.textContent.toLowerCase().includes(q) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""
    out_html = OUT_DIR / "audit_science_cross_comparison.html"
    out_html.write_text(html_doc, encoding="utf-8")

    print(json.dumps({
        "status": "OK",
        "out_html": str(out_html),
        "bytes": out_html.stat().st_size,
        "ext_dedup_total": len(ext_items),
        "local_total_l1": len(local_rows),
        "local_hard_core_l1": total_hard,
        "local_omics_only_l1": total_omics_only,
        "overlap_all": ov_all_total,
        "overlap_hard_core": ov_hard_all,
        "overlap_hard_core_crit_high": ov_hard_ch,
        "exclusive_hard_core_pct": summary["cross_comparison_vs_local"]["exclusive_hard_core_l1_pct"],
        "nature_total": len(local_nature_rows),
        "nature_overlap": nature_ov_n,
        "nature_exclusive": nature_excl_n,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
