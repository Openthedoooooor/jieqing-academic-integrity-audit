import json
import math
import os
import re
import zipfile
from collections import defaultdict
import numpy as np
import openpyxl
import requests

WORKDIR = os.path.expanduser("~/rt_work/rt06")
WB_DIR = os.path.join(WORKDIR, "workbooks")
API_JSON = os.path.join(WORKDIR, "api_metadata_complete.json")
RES_JSON = os.path.join(WORKDIR, "r1_forensic_results.json")
OUT_JSON = os.path.join(WORKDIR, "r1_targeted_verify.json")
HEADERS = {"User-Agent": "RedTeamScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

def col_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def find_xlsx_for_art(art):
    pdir = os.path.join(WB_DIR, art)
    out = []
    if os.path.isdir(pdir):
        for fn in os.listdir(pdir):
            if fn.lower().endswith(".xlsx") and not fn.startswith("~$"):
                out.append(os.path.join(pdir, fn))
    return sorted(out)

def load_all_cells(xp, max_rows=3000, max_cols=60):
    """Return dict sheet -> list of (r, c, float_val)."""
    wb = openpyxl.load_workbook(xp, data_only=True, read_only=True)
    data = {}
    for sn in wb.sheetnames:
        ws = wb[sn]
        pts = []
        grid = {}
        for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
            if r_idx >= max_rows:
                break
            for c_idx, v in enumerate(row[:max_cols]):
                if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                    fv = float(v)
                    pts.append((r_idx, c_idx, fv))
                    grid[(r_idx, c_idx)] = fv
        data[sn] = {"pts": pts, "grid": grid, "nrows": r_idx + 1 if pts else 0}
    wb.close()
    return data

def find_cross_sheet_exact_blocks(sheets_data, min_len=5, min_dp=3):
    """Index high-precision floats across all sheets and report cross-sheet/cross-col matching sequences."""
    val_locs = defaultdict(list)
    for sn, info in sheets_data.items():
        for r, c, v in info["pts"]:
            if v == 0.0 or v == 1.0 or v == -1.0:
                continue
            s = f"{v:.8f}".rstrip("0")
            if "." in s and len(s.split(".")[1]) >= min_dp:
                rv = round(v, 7)
                if len(val_locs[rv]) < 20:
                    val_locs[rv].append((sn, r, c, v))
    # Find pairs of (sn1, c1) vs (sn2, c2) with >= min_len shared high-precision values
    pair_hits = defaultdict(list)
    for rv, locs in val_locs.items():
        if len(locs) < 2 or len(locs) > 12:
            continue
        for i in range(len(locs)):
            for j in range(i + 1, len(locs)):
                sn1, r1, c1, v1 = locs[i]
                sn2, r2, c2, v2 = locs[j]
                if (sn1, c1) == (sn2, c2) and r1 == r2:
                    continue
                if sn1 != sn2 or c1 != c2:
                    k = ((sn1, c1), (sn2, c2)) if (sn1, c1) <= (sn2, c2) else ((sn2, c2), (sn1, c1))
                    pair_hits[k].append((r1, r2, v1))
    top = []
    for ((sn1, c1), (sn2, c2)), items in sorted(pair_hits.items(), key=lambda x: -len(x[1]))[:12]:
        uniq_vals = len(set(round(x[2], 6) for x in items))
        if uniq_vals >= min_len:
            top.append({
                "src": f"{sn1}!{col_letter(c1)}",
                "dst": f"{sn2}!{col_letter(c2)}",
                "n_shared": len(items),
                "n_unique": uniq_vals,
                "sample_vals": [round(x[2], 7) for x in items[:6]],
                "sample_rows_src": [x[0] + 1 for x in items[:6]],
                "sample_rows_dst": [x[1] + 1 for x in items[:6]],
            })
    return top

def find_cross_sheet_row_dups(sheets_data, min_len=5, min_dp=2):
    val_locs = defaultdict(list)
    for sn, info in sheets_data.items():
        for r, c, v in info["pts"]:
            if v in (0.0, 1.0, -1.0):
                continue
            s = f"{v:.8f}".rstrip("0")
            if "." in s and len(s.split(".")[1]) >= min_dp:
                rv = round(v, 6)
                if len(val_locs[rv]) < 15:
                    val_locs[rv].append((sn, r, c, v))
    pair_hits = defaultdict(list)
    for rv, locs in val_locs.items():
        if len(locs) < 2 or len(locs) > 10:
            continue
        for i in range(len(locs)):
            for j in range(i + 1, len(locs)):
                sn1, r1, c1, v1 = locs[i]
                sn2, r2, c2, v2 = locs[j]
                if sn1 == sn2 and r1 == r2:
                    continue
                k = ((sn1, r1), (sn2, r2)) if (sn1, r1) <= (sn2, r2) else ((sn2, r2), (sn1, r1))
                pair_hits[k].append((c1, c2, v1))
    top = []
    for ((sn1, r1), (sn2, r2)), items in sorted(pair_hits.items(), key=lambda x: -len(x[1]))[:10]:
        uniq_vals = len(set(round(x[2], 6) for x in items))
        if uniq_vals >= min_len:
            top.append({
                "src": f"{sn1}!R{r1+1}",
                "dst": f"{sn2}!R{r2+1}",
                "n_shared": len(items),
                "n_unique": uniq_vals,
                "sample_vals": [round(x[2], 7) for x in items[:6]],
            })
    return top

def find_tail_lock_pairs(sheets_data, min_matches=5):
    """Detect columns/rows with identical trailing decimal digits (offset by clean 0.01/0.1/1/10/100)."""
    hits = []
    for sn, info in sheets_data.items():
        by_col = defaultdict(dict)
        for r, c, v in info["pts"]:
            s = f"{abs(v):.8f}".rstrip("0")
            if "." in s and len(s.split(".")[1]) >= 3:
                by_col[c][r] = v
        cols = sorted(by_col.keys())[:40]
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                c1, c2 = cols[i], cols[j]
                common = sorted(set(by_col[c1].keys()) & set(by_col[c2].keys()))
                if len(common) < min_matches:
                    continue
                tail_eq = []
                for r in common:
                    v1, v2 = by_col[c1][r], by_col[c2][r]
                    d = v2 - v1
                    if abs(d) < 1e-8:
                        continue
                    # check if d is a clean multiple of 0.01 (tail 2+ decimal places preserved)
                    if abs(d * 100 - round(d * 100)) < 1e-5:
                        tail_eq.append((r + 1, round(v1, 6), round(v2, 6), round(d, 4)))
                if len(tail_eq) >= min_matches:
                    hits.append({
                        "sheet": sn,
                        "col1": col_letter(c1),
                        "col2": col_letter(c2),
                        "n_tail_lock": len(tail_eq),
                        "n_common": len(common),
                        "samples": tail_eq[:6],
                    })
                    if len(hits) >= 8:
                        return hits
    return hits

def download_missing_zip(url, dest):
    try:
        with requests.get(url, headers=HEADERS, stream=True, timeout=90) as r:
            if r.status_code != 200:
                return False, f"HTTP_{r.status_code}"
            total = 0
            with open(dest, "wb") as f:
                for ch in r.iter_content(chunk_size=131072):
                    if ch:
                        total += len(ch)
                        if total > 120 * 1024 * 1024:
                            return False, "TOO_LARGE_120MB"
                        f.write(ch)
            return True, f"OK_{total//1048576}MB"
    except Exception as e:
        return False, str(e)

def main():
    with open(API_JSON, "r", encoding="utf-8") as f:
        api = json.load(f)
    with open(RES_JSON, "r", encoding="utf-8") as f:
        res = json.load(f)

    targets = [
        "10.1038/s41467-025-63839-8",
        "10.1038/s41467-025-64158-8",
        "10.1038/s41467-025-65141-z",
        "10.1038/s41467-025-65142-y",
        "10.1038/s41467-025-67765-7",
        "10.1038/s41467-025-67877-0",
        "10.1038/s41467-025-68057-w",
        "10.1038/s41467-025-68082-9",
        "10.1038/s41467-026-69539-1",
        "10.1038/s41467-026-70285-7",
    ]
    out = {}

    # Check the 10 NO_SIG papers deeply
    for doi in targets:
        art = doi.split("s41467-")[1]
        xps = find_xlsx_for_art(art)
        rec = {"doi": doi, "xlsx_files": [os.path.basename(x) for x in xps], "cross_col_dups": [], "cross_row_dups": [], "tail_locks": []}
        for xp in xps:
            try:
                sd = load_all_cells(xp)
                rec["cross_col_dups"].extend(find_cross_sheet_exact_blocks(sd, min_len=4, min_dp=2))
                rec["cross_row_dups"].extend(find_cross_sheet_row_dups(sd, min_len=4, min_dp=2))
                rec["tail_locks"].extend(find_tail_lock_pairs(sd, min_matches=5))
            except Exception as e:
                rec["err"] = str(e)
        rec["cross_col_dups"] = rec["cross_col_dups"][:8]
        rec["cross_row_dups"] = rec["cross_row_dups"][:8]
        rec["tail_locks"] = rec["tail_locks"][:8]
        out[doi] = rec
        print(f"Verified {art}: col_dups={len(rec['cross_col_dups'])}, row_dups={len(rec['cross_row_dups'])}, tail_locks={len(rec['tail_locks'])}")

    # Check the 3 missing downloadable papers (68267-2, 68364-w, 68270-7)
    missing_info = {}
    for doi in ["10.1038/s41467-025-68267-2", "10.1038/s41467-026-68364-w", "10.1038/s41467-025-68270-7"]:
        a = api.get(doi, {})
        missing_info[doi] = {
            "sd_links": a.get("sd_links", []),
            "all_esm_xlsx": a.get("all_esm_xlsx", []),
            "pmcid": a.get("pmcid", ""),
        }
        print(f"Missing {doi}: pmcid={a.get('pmcid')} sd_links={len(a.get('sd_links',[]))} esm={len(a.get('all_esm_xlsx',[]))}")
        for sl in a.get("sd_links", []):
            print("  SD:", sl)

    # Check 68270-7 74MB zip download + inspect Table-S24-Figure_5f
    z_urls = [u for u in api.get("10.1038/s41467-025-68270-7", {}).get("all_esm_xlsx", []) if u.lower().endswith(".zip")]
    if z_urls:
        art = "025-68270-7"
        pdir = os.path.join(WB_DIR, art)
        os.makedirs(pdir, exist_ok=True)
        zdest = os.path.join(pdir, os.path.basename(z_urls[0]))
        ok, msg = download_missing_zip(z_urls[0], zdest)
        missing_info["10.1038/s41467-025-68270-7"]["dl_status"] = msg
        if ok:
            try:
                with zipfile.ZipFile(zdest, "r") as zf:
                    names = zf.namelist()
                    missing_info["10.1038/s41467-025-68270-7"]["zip_entries_count"] = len(names)
                    missing_info["10.1038/s41467-025-68270-7"]["zip_sample"] = names[:20]
            except Exception as e:
                missing_info["10.1038/s41467-025-68270-7"]["zip_err"] = str(e)

    # For 68267-2 and 68364-w, fetch their Nature HTML page or PMC to find exact Source Data links
    for doi in ["10.1038/s41467-025-68267-2", "10.1038/s41467-026-68364-w"]:
        art = doi.split("s41467-")[1]
        url = f"https://www.nature.com/articles/s41467-{art}"
        try:
            html = requests.get(url, headers=HEADERS, timeout=25).text
            all_static = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\s<>]+', html)))
            missing_info[doi]["all_static_esm"] = all_static
            print(f"Found {len(all_static)} static-content links on {art}: {all_static[:6]}")
        except Exception as e:
            missing_info[doi]["err"] = str(e)

    final = {"targeted_10": out, "missing_3": missing_info}
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(final, f, ensure_ascii=False, indent=1)
    print("DONE targeted verify.")

if __name__ == "__main__":
    main()
