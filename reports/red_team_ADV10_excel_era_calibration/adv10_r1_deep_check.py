#!/usr/bin/env python3
"""
Red-Team ADV-10 Deep Targeted Verification on R1.
For every paper with downloaded Excel files:
- Prints exact sheets, formula counts per sheet, creator/comments
- Runs row-wise + col-wise high-precision exact block check (skipping x-axis headers!)
- Runs targeted verification of specific known anomalies from evidence_brief
- Prints verbatim headers & sample values for manual adversarial adjudication
"""
import json, math, re, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path.home() / "adv10_excel_era"
DATA_DIR = BASE_DIR / "data"
WORK_DIR = BASE_DIR / "work"
OUT_TXT = BASE_DIR / "adv10_deep_verify.txt"

import openpyxl
try:
    import xlrd
except ImportError:
    xlrd = None

NS_MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

X_AXIS_RE = re.compile(r"\b(time|temp|temperature|wavelength|wavenumber|frequency|freq|energy|potential|voltage|current|angle|2theta|2-theta|theta|radius|position|distance|chemical\s*shift|ppm|cycle|strain|shear|gauss|field|m/z|mz|retention|rt|hz|ev|nm|cm-1|cm\^|day|week|month|hour|min|sec|bin|index|number|no\.|id)\b", re.I)

def to_float(v):
    if v is None or isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v) if math.isfinite(v) else None
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if not s or len(s) > 26:
            return None
        try:
            x = float(s)
            return x if math.isfinite(x) else None
        except Exception:
            return None
    return None

def load_wb(path):
    sheets = {}
    pl = str(path).lower()
    if pl.endswith(".xlsx"):
        try:
            wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
            for sn in wb.sheetnames:
                ws = wb[sn]
                rows = []
                for i, r in enumerate(ws.iter_rows(values_only=True)):
                    if i >= 600:
                        break
                    rows.append(list(r[:60]))
                sheets[sn] = rows
            wb.close()
        except Exception as e:
            return {"__ERR__": str(e)}
    elif pl.endswith(".xls") and xlrd:
        try:
            wb = xlrd.open_workbook(str(path))
            for sn in wb.sheet_names():
                sh = wb.sheet_by_name(sn)
                rows = [[sh.cell_value(i, j) for j in range(min(sh.ncols, 60))] for i in range(min(sh.nrows, 600))]
                sheets[sn] = rows
        except Exception as e:
            return {"__ERR__": str(e)}
    return sheets

def get_ooxml_stats(path):
    if not str(path).lower().endswith(".xlsx"):
        return {"tot_f": 0, "per_s": {}, "creator": "", "comments": 0}
    res = {"tot_f": 0, "per_s": {}, "creator": "", "comments": 0}
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                cxml = zf.read("docProps/core.xml").decode("utf-8", errors="replace")
                m = re.search(r"<dc:creator>([^<]*)</dc:creator>", cxml)
                if m: res["creator"] = m.group(1)
            snames = {}
            if "xl/workbook.xml" in names:
                root = ET.fromstring(zf.read("xl/workbook.xml"))
                for i, sh in enumerate(root.findall(f".//{NS_MAIN}sheet"), 1):
                    snames[f"xl/worksheets/sheet{i}.xml"] = sh.attrib.get("name", f"sheet{i}")
            for n in sorted(names):
                if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
                    d = zf.read(n).decode("utf-8", errors="replace")
                    fc = d.count("<f>") + d.count("<f ")
                    res["per_s"][snames.get(n, n)] = fc
                    res["tot_f"] += fc
                if "comments" in n.lower() and n.endswith(".xml"):
                    res["comments"] += zf.read(n).decode("utf-8", errors="replace").count("<t")
    except Exception:
        pass
    return res

def dp(v):
    if isinstance(v, int): return 0
    s = f"{v:.12g}"
    if "e" in s or "E" in s: return 8
    return len(s.split(".")[1]) if "." in s else 0

def scan_blocks_and_rows(sheets, fname):
    """Find non-x-axis exact numeric duplicate blocks (cols & rows, len>=4, dp>=4 or len>=5 dp>=3)."""
    vecs = []
    for sn, rows in sheets.items():
        if sn == "__ERR__" or not rows:
            continue
        max_c = max(len(r) for r in rows)
        # Col headers
        col_hdrs = []
        for c in range(max_c):
            parts = []
            for r in rows[:4]:
                if c < len(r) and r[c] is not None and to_float(r[c]) is None:
                    t = str(r[c]).strip().replace("\n", " ")
                    if t and len(t) <= 55:
                        parts.append(t)
            col_hdrs.append(" | ".join(parts[:2]))
        # Columns
        for c in range(max_c):
            h = col_hdrs[c]
            if X_AXIS_RE.search(h):
                continue
            nums = [(ri, to_float(rows[ri][c])) for ri in range(len(rows)) if c < len(rows[ri]) and to_float(rows[ri][c]) is not None]
            if len(nums) < 4:
                continue
            # contiguous runs
            runs = []
            cur = [nums[0]]
            for it in nums[1:]:
                if it[0] == cur[-1][0] + 1:
                    cur.append(it)
                else:
                    if len(cur) >= 4: runs.append(cur)
                    cur = [it]
            if len(cur) >= 4: runs.append(cur)
            for run in runs:
                vals = [x[1] for x in run]
                if len(set(round(v, 7) for v in vals)) < 3:
                    continue
                # skip monotonic equal-step
                diffs = [round(vals[k+1] - vals[k], 6) for k in range(len(vals)-1)]
                if len(set(diffs)) == 1:
                    continue
                maxd = max(dp(v) for v in vals)
                if (len(vals) >= 4 and maxd >= 4) or (len(vals) >= 5 and maxd >= 3):
                    # Also skip normalized [0,1] or 100.0 survival
                    vecs.append(("C", sn, h, f"r{run[0][0]+1}-{run[-1][0]+1}", tuple(round(v, 8) for v in vals), maxd))
        # Rows (horizontal replicates!)
        for ri, r in enumerate(rows[:200]):
            rh = str(r[0]).strip().replace("\n", " ")[:40] if r and r[0] is not None and to_float(r[0]) is None else ""
            nums = [(ci, to_float(r[ci])) for ci in range(len(r)) if to_float(r[ci]) is not None]
            if len(nums) < 4:
                continue
            cur = [nums[0]]
            for it in nums[1:]:
                if it[0] == cur[-1][0] + 1:
                    cur.append(it)
                else:
                    if len(cur) >= 4:
                        vals = [x[1] for x in cur]
                        maxd = max(dp(v) for v in vals)
                        diffs = [round(vals[k+1] - vals[k], 6) for k in range(len(vals)-1)]
                        if len(set(round(v,7) for v in vals)) >= 3 and len(set(diffs)) > 1 and maxd >= 4:
                            vecs.append(("R", sn, rh, f"c{cur[0][0]+1}-{cur[-1][0]+1}", tuple(round(v, 8) for v in vals), maxd))
                    cur = [it]
            if len(cur) >= 4:
                vals = [x[1] for x in cur]
                maxd = max(dp(v) for v in vals)
                diffs = [round(vals[k+1] - vals[k], 6) for k in range(len(vals)-1)]
                if len(set(round(v,7) for v in vals)) >= 3 and len(set(diffs)) > 1 and maxd >= 4:
                    vecs.append(("R", sn, rh, f"c{cur[0][0]+1}-{cur[-1][0]+1}", tuple(round(v, 8) for v in vals), maxd))

    # Hash by exact rounded tuple
    by_key = defaultdict(list)
    for v in vecs:
        by_key[v[4]].append(v)
    hits = []
    for k, items in by_key.items():
        if len(items) >= 2:
            # Skip obvious identical repeated headers across panels if identical 0.0, 1.0...
            if all(x in (0.0, 1.0, 100.0) for x in k[:2]) and len(k) <= 4:
                continue
            a, b = items[0], items[1]
            # Check if literally same sheet+header (likely repeated panel/summary)
            hits.append(f"[{fname[:18]}] {a[0]}({a[1][:18]}|{a[2][:22]}|{a[3]}) == {b[0]}({b[1][:18]}|{b[2][:22]}|{b[3]}) n={len(k)} dp={a[5]} {list(k[:4])}")
    return hits[:6]

lines = []
for mf in sorted(WORK_DIR.glob("*_meta.json")):
    meta = json.loads(mf.read_text(encoding="utf-8"))
    idx = meta["sample_idx"]
    pdir = DATA_DIR / idx
    efiles = sorted([p for p in pdir.glob("*") if p.suffix.lower() in (".xlsx", ".xls") and p.is_file()])
    lines.append(f"### {idx} | {meta['doi']} | {meta['biblio_status']} | files={len(efiles)}")
    if not efiles:
        lines.append(f"  NO_FILES errs={meta.get('errors', [])[:3]}")
        continue
    # Print compact file summary + non-x-axis exact hits
    all_hits = []
    for ef in efiles[:12]:
        st = get_ooxml_stats(ef)
        wbs = load_wb(ef)
        if "__ERR__" in wbs:
            lines.append(f"  FILE {ef.name}: ERR={wbs['__ERR__']}")
            continue
        lines.append(f"  FILE {ef.name[:35]}: sheets={len(wbs)} f={st['tot_f']} creator={st['creator'][:20]} cmt={st['comments']}")
        hs = scan_blocks_and_rows(wbs, ef.name)
        all_hits.extend(hs)
    for h in all_hits[:6]:
        lines.append("  HIT: " + h)
    # Special check for B01 midpoints, B19 repeated digits, B24 1.25x ratio
    if idx == "B01":
        for ef in efiles[:2]:
            wbs = load_wb(ef)
            for sn, rows in wbs.items():
                if "2d" in sn.lower():
                    lines.append(f"  B01_SHEET[{sn}] sample rows 1-14:")
                    for r in rows[:14]:
                        lines.append(f"    {r[:8]}")
    if idx == "B19":
        for ef in efiles[:2]:
            wbs = load_wb(ef)
            for sn, rows in wbs.items():
                if any(k in sn.lower() for k in ("gapdh", "fig", "qpcr", "1")):
                    rep_cnt = 0
                    for r in rows[:80]:
                        for v in r:
                            if isinstance(v, float) and re.search(r"(\d)\1{3,}", f"{v:.10f}".rstrip("0")):
                                rep_cnt += 1
                    if rep_cnt >= 3:
                        lines.append(f"  B19_REP[{sn}]: {rep_cnt} repeated-digit floats")
    if idx == "B24":
        for ef in efiles[:3]:
            wbs = load_wb(ef)
            for sn, rows in wbs.items():
                if "168" in sn or "chromat" in sn.lower() or "hplc" in sn.lower() or "sec" in sn.lower():
                    lines.append(f"  B24_SHEET[{ef.name[:20]}:{sn}] rows={len(rows)} hdr={rows[0][:8] if rows else []}")

OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {len(lines)} lines to {OUT_TXT}")
