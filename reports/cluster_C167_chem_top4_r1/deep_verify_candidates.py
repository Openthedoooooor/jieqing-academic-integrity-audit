#!/usr/bin/env python3
"""
Deep-dive OOXML + Crossref + context inspector for top C167 candidate papers on R1.
Distinguishes benign formulas / normalization / shared controls from genuine L1/L2 anomalies.
"""
import json, re, time, zipfile
from pathlib import Path
import openpyxl
import requests

BASE = Path.home() / "audit_C167_chem_top4"
WB_DIR = BASE / "workbooks"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

CANDIDATES = [
    ("10.1038/s41467-023-38353-4", "s10", [6, 7]),
    ("10.1038/s44160-022-00167-5", "fig.4b", [14, 16]),
    ("10.1038/s41467-026-80174-8", "S Fig. 10b", [2, 20]),
    ("10.1038/s41467-026-75150-1", "Fig.4a-f", [18, 23]),
    ("10.1038/s41467-026-75150-1", "Fig.7c", [21, 25]),
    ("10.1038/s41467-025-66454-9", "Fig. 3b", [4, 6]),
    ("10.1038/s41467-025-63839-8", "Supplementary Fig. 31", [17, 24]),
    ("10.1038/s41467-025-63839-8", "Supplementary Fig. 32", [18, 21]),
    ("10.1038/s41467-026-78320-3", "Fig. 4F", [6, 8]),
    ("10.1038/s41467-025-66970-8", "Figure 1a", [2, 3]),
    ("10.1038/s41467-025-66970-8", "Figure 2f", [2, 3]),
    ("10.1038/s41467-025-66970-8", "Figure 5b", [18, 19]),
    ("10.1038/s41467-025-66970-8", "s8", [2, 25]),
    ("10.1038/s41467-025-66970-8", "s17", [2, 3]),
    ("10.1038/s41467-026-76585-2", "Fig.2i", [3, 16]),
    ("10.1038/s41467-026-75268-2", "Figure 3e", [33, 35]),
    ("10.1038/s41467-026-75268-2", "Supplementary Figure 46", [25, 28]),
    ("10.1038/s41467-026-76584-3", "Supplementary Fig. 28a", [78, 80]),
    ("10.1038/s41467-026-74885-1", "Fig. 4d", [1, 4]),
    ("10.1038/s41467-026-75580-x", "Supplementary Fig.36", [2, 9]),
    ("10.1038/s41467-026-73953-w", "Supplementary Fig. 32", [6, 8]),
    ("10.1038/s41467-026-73953-w", "Supplementary Fig. 9", [36, 38]),
    ("10.1038/s41467-026-79395-8", "Supplementary Fig. 19", [3, 5]),
    ("10.1038/s41467-026-76427-1", "Fig4a", [4, 5]),
    ("10.1038/s41467-026-76504-5", "s24", [10, 24]),
]

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def find_wb_for_sheet(doi, sname):
    pdir = WB_DIR / safe_slug(doi)
    for p in sorted(pdir.rglob("*.xlsx")):
        if p.name.startswith("~$") or "__macosx" in str(p).lower():
            continue
        try:
            wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
            if sname in wb.sheetnames:
                wb.close()
                return p
            wb.close()
        except Exception:
            pass
    return None

def check_crossref(doi):
    try:
        r = requests.get(f"https://api.crossref.org/works/{doi}", headers=HEADERS, timeout=15)
        if r.status_code != 200:
            return f"HTTP {r.status_code}"
        msg = r.json().get("message", {})
        upd = msg.get("updated-by") or []
        pub = msg.get("published", {}).get("date-parts", [[]])[0]
        pub_s = "-".join(str(x) for x in pub)
        if upd:
            return f"pub={pub_s} | UPDATED_BY={[u.get('type') for u in upd]}"
        return f"pub={pub_s} | unretracted/no-updates"
    except Exception as e:
        return f"err={e}"

def main():
    seen_cr = {}
    out_lines = []
    for doi, sname, cols in CANDIDATES:
        if doi not in seen_cr:
            seen_cr[doi] = check_crossref(doi)
            time.sleep(0.15)
        wb_path = find_wb_for_sheet(doi, sname)
        print("=" * 100)
        print(f"DOI: {doi} | {seen_cr[doi]} | sheet='{sname}' | cols={cols}")
        if not wb_path:
            print("  [MISS] workbook not found for sheet")
            continue
        print(f"  WB: {wb_path.name}")
        # Read formulas AND values
        wb_f = openpyxl.load_workbook(wb_path, read_only=True, data_only=False)
        wb_v = openpyxl.load_workbook(wb_path, read_only=True, data_only=True)
        ws_f = wb_f[sname]
        ws_v = wb_v[sname]
        rows_f = []
        rows_v = []
        for i, rf in enumerate(ws_f.iter_rows(values_only=True)):
            if i >= 120:
                break
            rows_f.append(rf)
        for i, rv in enumerate(ws_v.iter_rows(values_only=True)):
            if i >= 120:
                break
            rows_v.append(rv)
        wb_f.close()
        wb_v.close()

        for c in cols:
            ci = c - 1
            hdr = [rows_v[r][ci] if r < len(rows_v) and ci < len(rows_v[r]) else None for r in range(min(5, len(rows_v)))]
            hdr_left = [rows_v[r][ci-1] if ci > 0 and r < len(rows_v) and ci-1 < len(rows_v[r]) else None for r in range(min(5, len(rows_v)))]
            f_sample = []
            v_sample = []
            f_count_col = 0
            for r in range(len(rows_f)):
                fv = rows_f[r][ci] if ci < len(rows_f[r]) else None
                vv = rows_v[r][ci] if r < len(rows_v) and ci < len(rows_v[r]) else None
                if isinstance(fv, str) and fv.startswith("="):
                    f_count_col += 1
                    if len(f_sample) < 3:
                        f_sample.append(f"R{r+1}:{fv}")
                if vv is not None and not isinstance(vv, str) and len(v_sample) < 5:
                    v_sample.append(f"R{r+1}:{vv}")
            print(f"  C{c} hdr={hdr} | left_hdr={hdr_left[:3]}")
            print(f"     formulas_in_top120={f_count_col} {f_sample} | vals={v_sample}")

if __name__ == "__main__":
    main()
