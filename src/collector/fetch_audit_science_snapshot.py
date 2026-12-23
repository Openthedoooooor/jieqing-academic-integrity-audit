#!/usr/bin/env python3
"""
fetch_audit_science_snapshot.py — Polite, resumable snapshot collector for
https://audit.science/ public read-only JSON-RPC endpoints.

Outputs to: d:\coding\论文审查\data\external\audit_science\
"""

from __future__ import annotations

import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(r"d:\coding\论文审查")
OUT_DIR = ROOT / "data" / "external" / "audit_science"
PAGES_DIR = OUT_DIR / "pages"

BASE_URL = "https://audit.science/rpc"
USER_AGENT = "ScientificIntegrityBenchmarker/1.0 (polite-research-snapshot; ~2req/s)"
SLEEP_SEC = 0.45  # ~2 req/s, well below the server's 40 req/s general limit


def fetch_json(url: str, max_retries: int = 4) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
        method="GET",
    )
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                retry_after = float(e.headers.get("Retry-After", "5") or "5")
                time.sleep(min(retry_after + 1.0, 30.0))
            elif e.code >= 500 and attempt < max_retries - 1:
                time.sleep(2.0 * (attempt + 1))
            else:
                raise
        except Exception:
            if attempt < max_retries - 1:
                time.sleep(2.0 * (attempt + 1))
            else:
                raise
    raise RuntimeError(f"Failed after {max_retries} attempts: {url}")


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PAGES_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Macro endpoints
    macro_endpoints = {
        "stats_overview.json": f"{BASE_URL}/stats.overview",
        "stats_pipeline.json": f"{BASE_URL}/stats.pipeline",
        "filters_options.json": f"{BASE_URL}/filters.options",
        "analytics_concentration.json": f"{BASE_URL}/analytics.concentration",
    }
    macro_summary: dict[str, Any] = {}
    for fname, url in macro_endpoints.items():
        data = fetch_json(url)
        write_json(OUT_DIR / fname, data)
        macro_summary[fname] = "ok"
        time.sleep(SLEEP_SEC)

    # 2. Check default feed count (critical+high, excl legacy cell lines) for metadata
    default_p1 = fetch_json(f"{BASE_URL}/findings.list?page_size=1&page=1")
    default_total = default_p1.get("total", 0)
    time.sleep(SLEEP_SEC)

    # 3. Full deduplicated findings list (all severities + legacy cell lines included)
    params_base = {
        "include_author_diagnostics": "1",
        "exclude_legacy_cell_lines": "0",
        "page_size": "100",
    }

    def fetch_page(page_num: int, force: bool = False) -> dict[str, Any]:
        cache_path = PAGES_DIR / f"page_{page_num:04d}.json"
        if cache_path.exists() and not force:
            return json.loads(cache_path.read_text(encoding="utf-8"))
        qs = urllib.parse.urlencode({**params_base, "page": str(page_num)})
        data = fetch_json(f"{BASE_URL}/findings.list?{qs}")
        write_json(cache_path, data)
        time.sleep(SLEEP_SEC)
        return data

    p1 = fetch_page(1)
    total = int(p1.get("total", 0))
    total_pages = int(p1.get("total_pages", 1))
    print(f"Full findings.list total={total}, total_pages={total_pages}, default_crit_high={default_total}", flush=True)

    all_items: list[dict[str, Any]] = list(p1.get("items", []))
    seen_ids: set[Any] = {it.get("id") for it in all_items}

    max_pages = min(total_pages, 500)
    for p in range(2, max_pages + 1):
        pdata = fetch_page(p)
        for it in pdata.get("items", []):
            fid = it.get("id")
            if fid not in seen_ids:
                seen_ids.add(fid)
                all_items.append(it)
        if p % 15 == 0 or p == max_pages:
            print(f"  fetched page {p}/{max_pages} -> accumulated={len(all_items)}", flush=True)

    # 4. Save consolidated JSON & flat CSV
    write_json(OUT_DIR / "findings_all_dedup.json", all_items)

    csv_cols = [
        "id",
        "paper_id",
        "paper_doi",
        "paper_title",
        "journal_canonical",
        "venue_tier",
        "field_canonical",
        "year",
        "citations",
        "is_on_pubpeer",
        "pubpeer_url",
        "pubpeer_comment_count",
        "is_retracted",
        "has_correction",
        "has_expression_of_concern",
        "is_novel_discovery",
        "impact_clinical",
        "impact_industry",
        "impact_academic",
        "impact_public",
        "impact_score",
        "impact_grade",
        "category_canonical",
        "issue_type",
        "conclusion_impact",
        "effective_severity",
        "effective_verdict",
        "has_visual_proof",
        "created_at",
        "title",
        "summary",
    ]
    csv_path = OUT_DIR / "findings_all_dedup.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_cols)
        w.writeheader()
        for it in all_items:
            row = {k: it.get(k, "") for k in csv_cols}
            w.writerow(row)

    meta = {
        "snapshot_utc": datetime.now(timezone.utc).isoformat(),
        "source": "https://audit.science/rpc/*",
        "default_critical_high_total": default_total,
        "all_severities_reported_total": total,
        "all_severities_pages_fetched": max_pages,
        "all_severities_unique_rows_saved": len(all_items),
        "macro_endpoints": macro_summary,
    }
    write_json(OUT_DIR / "snapshot_metadata.json", meta)
    print(json.dumps(meta, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
