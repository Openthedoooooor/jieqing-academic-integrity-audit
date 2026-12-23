import json
import math
import os
import re
import shutil
import subprocess
import zipfile
import numpy as np
import openpyxl
import requests

WORKDIR = os.path.expanduser("~/rt_work/rt06")
WB_DIR = os.path.join(WORKDIR, "workbooks")
OUT_JSON = os.path.join(WORKDIR, "r1_final_4_checks.json")
HEADERS = {"User-Agent": "RedTeamScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}

def col_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def check_63839():
    """Check 10.1038/s41467-025-63839-8 for exact delta = +0.0015 / +0.0030 / -0.0300."""
    pdir = os.path.join(WB_DIR, "025-63839-8")
    out = {"files": [], "hits": []}
    for fn in sorted(os.listdir(pdir)):
        if not fn.endswith(".xlsx"):
            continue
        out["files"].append(fn)
        wb = openpyxl.load_workbook(os.path.join(pdir, fn), data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            rows = []
            for r_i, row in enumerate(ws.iter_rows(values_only=True)):
                if r_i >= 3000:
                    break
                rows.append(list(row[:60]))
            if len(rows) < 5:
                continue
            ncols = max(len(r) for r in rows)
            cols = {}
            for c in range(ncols):
                d = {}
                for r in range(len(rows)):
                    if c < len(rows[r]):
                        v = rows[r][c]
                        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                            d[r] = float(v)
                if len(d) >= 10:
                    cols[c] = d
            cids = sorted(cols.keys())
            for i in range(len(cids)):
                for j in range(i + 1, len(cids)):
                    c1, c2 = cids[i], cids[j]
                    common = sorted(set(cols[c1].keys()) & set(cols[c2].keys()))
                    if len(common) < 10:
                        continue
                    v1 = np.array([cols[c1][r] for r in common])
                    v2 = np.array([cols[c2][r] for r in common])
                    diff = v2 - v1
                    if np.std(diff) < 1e-4 and abs(np.mean(diff)) > 1e-6:
                        out["hits"].append({
                            "sheet": sn,
                            "col1": col_letter(c1),
                            "col2": col_letter(c2),
                            "n": len(common),
                            "diff_mean": round(float(np.mean(diff)), 7),
                            "diff_std": float(f"{np.std(diff):.2e}"),
                            "sample": [[round(float(v1[k]), 6), round(float(v2[k]), 6)] for k in range(3)],
                        })
                    # Also check exact match / very small delta
                    elif np.mean(np.abs(diff)) < 0.05 and np.std(diff) < 0.005 and abs(np.mean(diff)) > 1e-5:
                        if "31" in sn or "s31" in sn.lower() or "30" in sn:
                            out["hits"].append({
                                "sheet": sn,
                                "col1": col_letter(c1),
                                "col2": col_letter(c2),
                                "n": len(common),
                                "diff_mean": round(float(np.mean(diff)), 7),
                                "diff_std": float(f"{np.std(diff):.2e}"),
                                "note": "small_std_near_S31",
                            })
        wb.close()
    return out

def check_68270():
    """Inspect downloaded 74MB zip for 10.1038/s41467-025-68270-7 (Table-S24-Figure_5f)."""
    pdir = os.path.join(WB_DIR, "025-68270-7")
    zpath = os.path.join(pdir, "41467_2025_68270_MOESM4_ESM.zip")
    out = {"zip_exists": os.path.exists(zpath)}
    if not out["zip_exists"]:
        return out
    out["zip_size_mb"] = round(os.path.getsize(zpath) / 1048576, 1)
    with zipfile.ZipFile(zpath, "r") as zf:
        names = zf.namelist()
        out["n_entries"] = len(names)
        targets = [n for n in names if ("5f" in n.lower() or "s24" in n.lower()) and n.lower().endswith(".xlsx")]
        out["target_files"] = targets[:10]
        if targets:
            tname = targets[0]
            epath = os.path.join(pdir, os.path.basename(tname))
            with zf.open(tname) as src, open(epath, "wb") as dst:
                dst.write(src.read())
            # Count raw OOXML formulas
            with zipfile.ZipFile(epath, "r") as xzf:
                fcnt = 0
                for wn in xzf.namelist():
                    if re.match(r"xl/worksheets/sheet\d+\.xml$", wn):
                        fcnt += len(re.findall(r"<f(?:\s|>)", xzf.read(wn).decode("utf-8", errors="ignore")))
                out["target_xlsx_formulas"] = fcnt
            # Check exact col matches
            wb = openpyxl.load_workbook(epath, data_only=True, read_only=True)
            for sn in wb.sheetnames[:3]:
                ws = wb[sn]
                c1, c2 = [], []
                hdr = None
                for r_i, row in enumerate(ws.iter_rows(values_only=True)):
                    if r_i == 0:
                        hdr = [str(x)[:40] if x is not None else "" for x in row[:10]]
                        continue
                    if len(row) >= 3:
                        a, b = row[1], row[2]
                        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                            c1.append(float(a))
                            c2.append(float(b))
                if c1:
                    eq = sum(1 for a, b in zip(c1, c2) if abs(a - b) < 1e-12)
                    out[f"sheet_{sn}"] = {"hdr": hdr, "n_numeric_pairs": len(c1), "n_exact_eq": eq, "sample_b": c1[:3], "sample_c": c2[:3]}
            wb.close()
    return out

def check_rar_paper(art, url):
    pdir = os.path.join(WB_DIR, art)
    os.makedirs(pdir, exist_ok=True)
    rpath = os.path.join(pdir, os.path.basename(url))
    out = {"url": url}
    # Check available extractors
    tool = shutil.which("unrar") or shutil.which("7z") or shutil.which("unar") or shutil.which("bsdtar")
    out["extractor"] = tool or "NONE"
    if not os.path.exists(rpath):
        r = requests.get(url, headers=HEADERS, timeout=60)
        out["http"] = r.status_code
        if r.status_code == 200:
            with open(rpath, "wb") as f:
                f.write(r.content)
            out["size_kb"] = len(r.content) // 1024
    if os.path.exists(rpath) and tool:
        try:
            if tool.endswith("unrar"):
                subprocess.run([tool, "x", "-y", rpath, pdir + "/"], check=True, capture_output=True)
            elif tool.endswith("7z"):
                subprocess.run([tool, "x", "-y", f"-o{pdir}", rpath], check=True, capture_output=True)
            elif tool.endswith("bsdtar"):
                subprocess.run([tool, "-xf", rpath, "-C", pdir], check=True, capture_output=True)
            elif tool.endswith("unar"):
                subprocess.run([tool, "-f", "-o", pdir, rpath], check=True, capture_output=True)
        except Exception as e:
            out["extract_err"] = str(e)
    # Find extracted xlsx
    xlsxs = []
    for root, _, files in os.walk(pdir):
        for fn in files:
            if fn.lower().endswith(".xlsx") and not fn.startswith("~$"):
                xlsxs.append(os.path.join(root, fn))
    out["xlsx_found"] = [os.path.basename(x) for x in xlsxs]
    for xp in xlsxs[:3]:
        with zipfile.ZipFile(xp, "r") as xzf:
            fcnt = 0
            for wn in xzf.namelist():
                if re.match(r"xl/worksheets/sheet\d+\.xml$", wn):
                    fcnt += len(re.findall(r"<f(?:\s|>)", xzf.read(wn).decode("utf-8", errors="ignore")))
        out[f"formulas_{os.path.basename(xp)}"] = fcnt
    return out

def check_68104_formulas():
    pdir = os.path.join(WB_DIR, "025-68104-6")
    out = {}
    for fn in os.listdir(pdir):
        if fn.endswith(".xlsx"):
            xp = os.path.join(pdir, fn)
            wb = openpyxl.load_workbook(xp, data_only=False, read_only=True)
            if "Figure 2h" in wb.sheetnames:
                ws = wb["Figure 2h"]
                rows = []
                for r_i, row in enumerate(ws.iter_rows(values_only=True)):
                    if r_i >= 25:
                        break
                    rows.append([str(x)[:40] if x is not None else "" for x in row[:10]])
                out["Figure 2h"] = rows
            wb.close()
    return out

def check_63198_kb():
    pdir = os.path.join(WB_DIR, "025-63198-4")
    out = {}
    for fn in os.listdir(pdir):
        if fn.endswith(".xlsx"):
            xp = os.path.join(pdir, fn)
            with zipfile.ZipFile(xp, "r") as zf:
                fcnt = sum(len(re.findall(r"<f(?:\s|>)", zf.read(wn).decode("utf-8", errors="ignore"))) for wn in zf.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", wn))
            out[fn] = {"total_formulas": fcnt}
            wb = openpyxl.load_workbook(xp, data_only=True, read_only=True)
            out[fn]["sheets"] = wb.sheetnames
            for sn in wb.sheetnames:
                if "24" in sn:
                    ws = wb[sn]
                    kb_tot, kb_m = 0, 0
                    for row in ws.iter_rows(values_only=True):
                        for v in row:
                            if isinstance(v, float) and math.isfinite(v):
                                s = f"{abs(v):.8f}".rstrip("0")
                                if "." in s and len(s.split(".")[1]) == 2:
                                    kb_tot += 1
                                    if s.split(".")[1] in {"12","23","34","45","56","67","78","89"}:
                                        kb_m += 1
                    out[fn][f"kb_{sn}"] = {"matched": kb_m, "total_2dp": kb_tot}
            wb.close()
    return out

def main():
    res = {
        "63839": check_63839(),
        "68270": check_68270(),
        "68267": check_rar_paper("025-68267-2", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-68267-2/MediaObjects/41467_2025_68267_MOESM4_ESM.rar"),
        "68364": check_rar_paper("026-68364-w", "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-68364-w/MediaObjects/41467_2026_68364_MOESM4_ESM.rar"),
        "68104_fig2h": check_68104_formulas(),
        "63198_moesm4": check_63198_kb(),
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print(json.dumps({
        "63839_hits": len(res["63839"]["hits"]),
        "68270_target": res["68270"].get("target_files"),
        "68270_formulas": res["68270"].get("target_xlsx_formulas"),
        "68267_ext": res["68267"].get("extractor"),
        "68267_xlsx": res["68267"].get("xlsx_found"),
        "68364_xlsx": res["68364"].get("xlsx_found"),
        "63198_sheets": list(res["63198_moesm4"].keys()),
    }, indent=2))

if __name__ == "__main__":
    main()
