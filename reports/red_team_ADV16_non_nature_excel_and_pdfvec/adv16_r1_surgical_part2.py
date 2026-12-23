#!/usr/bin/env python3
"""ADV-16 Surgical Pass 2: Verify exact sheet/cell evidence for [4, 5, 8, 12, 13, 15, 16, 19, 20, 21, 24, 25, 26, 27, 29, 30, 41]."""
import json, math, os, re, zipfile
from collections import Counter
import openpyxl

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
out = {}

def find_all_xlsx(idx_prefix):
    res = []
    for d in sorted(os.listdir(RAW)):
        if d.startswith(idx_prefix):
            for r, _, fs in os.walk(os.path.join(RAW, d)):
                if "__MACOSX" in r: continue
                for fn in sorted(fs):
                    if fn.lower().endswith(".xlsx") and not fn.startswith("._"):
                        res.append(os.path.join(r, fn))
    return res

def wb_f(p):
    tot = 0
    try:
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                    s = z.read(n).decode("utf-8", errors="ignore")
                    tot += len(re.findall(r"<f(?:\s[^>]*)?>", s)) + len(re.findall(r"<f(?:\s[^>]*)?/>", s))
    except Exception:
        pass
    return tot

def run(k, fn):
    try:
        res = fn()
        out[str(k)] = res
        print(f"[{k:2d}] {str(res.get('status',''))[:14]:14s} | {str(res.get('proof',''))[:140]}", flush=True)
    except Exception as e:
        out[str(k)] = {"status": "ERR", "err": str(e)[:120]}
        print(f"[{k:2d}] ERR            | {e}", flush=True)

# [4] JCI 180679: scan all sheets for exact 2+ col duplicate floats
def c4():
    p = find_all_xlsx("04_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    seen = {}
    dups = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        for c in range(1, ws.max_column+1):
            vals = [(r, ws.cell(r, c).value) for r in range(1, min(ws.max_row+1, 200)) if isinstance(ws.cell(r, c).value, float)]
            if len(vals) >= 4:
                sig = tuple(round(v, 5) for _, v in vals[:6])
                if sig in seen and seen[sig][0] != sn:
                    dups.append((seen[sig], (sn, c, ws.cell(1, c).value), list(sig[:4])))
                elif sig in seen and seen[sig][1] != c:
                    dups.append((seen[sig], (sn, c, ws.cell(1, c).value), list(sig[:4])))
                else:
                    seen[sig] = (sn, c, ws.cell(1, c).value)
    return {"status": "REPRODUCED" if dups else "CHECK", "wb_f": wb_f(p), "n_sheets": len(wb.sheetnames), "sheets": wb.sheetnames[:10], "dups": dups[:4], "proof": f"wb_f={wb_f(p)}, n_sheets={len(wb.sheetnames)}, dups={dups[:2]}"}

# [5] JCI 170173: check Fig1 M4:N60 tail-lock (same decimal tails)
def c5():
    p = find_all_xlsx("05_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb["Fig1"] if "Fig1" in wb.sheetnames else wb[wb.sheetnames[0]]
    hdr = [(ws.cell(r, 13).value, ws.cell(r, 14).value) for r in range(1, 5)]
    deltas = []
    for r in range(4, 65):
        a, b = ws.cell(r, 13).value, ws.cell(r, 14).value
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            deltas.append(round(b - a, 6))
    return {"status": "RAW_CHECKED", "wb_f": wb_f(p), "hdr": hdr, "delta_top": Counter(deltas).most_common(5), "proof": f"hdr={hdr[:3]} top_deltas={Counter(deltas).most_common(3)}"}

# [8] JCI 198270: check Fig 8I R26:35 C2:21 exact values
def c8():
    p = find_all_xlsx("08_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb["Figure 8"]
    vals = []
    for r in range(25, 42):
        row = [ws.cell(r, c).value for c in range(1, 15)]
        if any(x is not None for x in row):
            vals.append((r, row[:10]))
    return {"status": "RAW_CHECKED", "wb_f": wb_f(p), "rows": vals[:8], "proof": f"wb_f={wb_f(p)} r27={vals[2] if len(vals)>2 else vals}"}

# [12] PLOS Pathog 1013843: find exact sheet names & search 8-dec clone + symmetric triplets
def c12():
    p = find_all_xlsx("12_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    s1 = wb[[s for s in wb.sheetnames if "1" in s][0]]
    s2 = wb[[s for s in wb.sheetnames if "2" in s][0]]
    # Check 8-dec exact clone between Fig 1 and Fig 2
    vals1 = {}
    for r in range(1, s1.max_row+1):
        for c in range(1, s1.max_column+1):
            v = s1.cell(r, c).value
            if isinstance(v, float) and abs(v) > 0:
                vals1.setdefault(round(v, 7), []).append((s1.title, r, c))
    hits = []
    for r in range(1, s2.max_row+1):
        for c in range(1, s2.max_column+1):
            v = s2.cell(r, c).value
            if isinstance(v, float) and round(v, 7) in vals1:
                if len(f"{v:.8f}".rstrip("0").split(".")[-1]) >= 5:
                    hits.append((v, vals1[round(v, 7)][0], (s2.title, r, c)))
    # Count exact symmetric triplets across Fig 1/2/4/5
    syms = 0
    for sn in wb.sheetnames:
        ws = wb[sn]
        for r in range(1, ws.max_row+1):
            for c in range(1, max(1, ws.max_column-1)):
                t = [ws.cell(r, c+k).value for k in range(3)]
                if all(isinstance(x, (int, float)) for x in t) and max(t)-min(t) > 1e-4:
                    st = sorted(t)
                    if abs((st[0]+st[2])/2 - st[1]) < 1e-5:
                        syms += 1
    return {"status": "REPRODUCED" if len(hits)>=5 or syms>=20 else "CHECK", "wb_f": wb_f(p), "sheets": wb.sheetnames, "exact_8dec_hits": len(hits), "hits_sample": hits[:5], "sym_triplets": syms, "proof": f"sheets={wb.sheetnames[:5]} 8dec_hits={len(hits)} sym_triplets={syms}"}

# [13] PLOS Biol 3003685: check top anomaly & workbook formulas (8,686!)
def c13():
    ps = find_all_xlsx("13_")
    info = []
    for p in ps:
        info.append((os.path.basename(p), wb_f(p)))
    return {"status": "RAW_CHECKED", "files": info, "proof": f"files={info}"}

# [15] PLOS Pathog 1013481: check S3 Figure clone
def c15():
    p = find_all_xlsx("15_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    # Search across all sheets for exact 3+ consecutive 5-dec floats
    s3_names = [s for s in wb.sheetnames if "S3" in s or "3" in s]
    dups = []
    for sn in wb.sheetnames:
        ws = wb[sn]
        seen = {}
        for r in range(1, ws.max_row+1):
            for c in range(1, ws.max_column+1):
                vals = [ws.cell(r+k, c).value for k in range(3)]
                if all(isinstance(x, float) for x in vals):
                    k = tuple(round(x, 6) for x in vals)
                    if k in seen and seen[k][1] != c:
                        dups.append((sn, seen[k], (r, c), list(k)))
                    else:
                        seen[k] = (r, c)
    return {"status": "REPRODUCED" if dups else "CHECK", "wb_f": wb_f(p), "sheets": wb.sheetnames[:12], "dups": dups[:4], "proof": f"wb_f={wb_f(p)} dups={len(dups)} sample={dups[:2]}"}

# [16] PLOS Genet 1011545: check tail-locked offset in all xlsx
def c16():
    ps = find_all_xlsx("16_")
    return {"status": "RAW_CHECKED", "files": [(os.path.basename(p), wb_f(p)) for p in ps], "proof": f"n_xlsx={len(ps)} files={[(os.path.basename(p), wb_f(p)) for p in ps[:4]]}"}

# [19] eLife 89912: Fig 2I vs Fig 2E exact 0.600000x
def c19():
    p = [x for x in find_all_xlsx("19_") if "fig2-data1" in x][0]
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb[wb.sheetnames[0]]
    # Search for 128.0209 and 76.8125 anywhere in workbook
    found_e, found_i = None, None
    for sn in wb.sheetnames:
        w = wb[sn]
        for r in range(1, min(w.max_row+1, 200)):
            for c in range(1, min(w.max_column+1, 40)):
                v = w.cell(r, c).value
                if isinstance(v, (int, float)):
                    if abs(v - 128.0209) < 0.01: found_e = (sn, w.cell(r,c).coordinate, v)
                    if abs(v - 76.8125) < 0.01: found_i = (sn, w.cell(r,c).coordinate, v)
    return {"status": "REPRODUCED" if found_e and found_i else "CHECK", "wb_f": wb_f(p), "sheets": wb.sheetnames, "found_e": found_e, "found_i": found_i, "proof": f"sheets={wb.sheetnames} E={found_e} I={found_i}"}

# [20] eLife 65099: locate Electrode 13 low-beta vs high-beta in EEG sheet
def c20():
    p = find_all_xlsx("20_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    ws = wb["EEG"]
    hdr1 = [ws.cell(1, c).value for c in range(1, 20)]
    hdr2 = [ws.cell(2, c).value for c in range(1, 20)]
    # Check rows 3..17 vs 21..35 across ALL cols
    col_hits = []
    for c in range(1, ws.max_column+1):
        eq = sum(1 for r in range(15) if isinstance(ws.cell(3+r, c).value, float) and ws.cell(3+r, c).value == ws.cell(21+r, c).value)
        if eq >= 10:
            col_hits.append((c, ws.cell(1, c).value, ws.cell(2, c).value, eq))
    return {"status": "REPRODUCED" if col_hits else "CHECK", "wb_f": wb_f(p), "hdr1": hdr1[:10], "hdr2": hdr2[:10], "col_hits": col_hits[:6], "proof": f"exact_dup_cols={col_hits[:5]}"}

# [21] eLife 110514: Fig 4L
def c21():
    ps = find_all_xlsx("21_")
    return {"status": "RAW_CHECKED", "files": [(os.path.basename(p), wb_f(p)) for p in ps], "proof": f"files={[(os.path.basename(p), wb_f(p)) for p in ps]}"}

# [24] eLife 99623: Figure_4 offset
def c24():
    p = find_all_xlsx("24_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    sn = [s for s in wb.sheetnames if "4" in s][0]
    ws = wb[sn]
    # Search for 146->86 or 94->34
    hits = []
    for r in range(1, min(ws.max_row+1, 100)):
        for c in range(1, min(ws.max_column+1, 20)):
            v = ws.cell(r, c).value
            if v in (146, 86, 94, 34, 75, 15, 92, 32):
                hits.append((ws.cell(r,c).coordinate, v))
    return {"status": "REPRODUCED" if len(hits)>=4 else "CHECK", "wb_f": wb_f(p), "sheet": sn, "hits": hits[:12], "proof": f"{sn} hits={hits[:8]}"}

# [25] eLife 106184: Fig 2 C vs Fig2 D
def c25():
    p = find_all_xlsx("25_")[0]
    wb = openpyxl.load_workbook(p, data_only=True)
    s2c = [s for s in wb.sheetnames if "2" in s and "C" in s]
    s2d = [s for s in wb.sheetnames if "2" in s and "D" in s]
    return {"status": "RAW_CHECKED", "wb_f": wb_f(p), "sheets": wb.sheetnames, "s2c": s2c, "s2d": s2d, "proof": f"wb_f={wb_f(p)} sheets={wb.sheetnames[:10]}"}

# [26] EMBO MM 2023 17601: zip_3F_quantif.xlsx == zip_3G_quantif.xlsx (18/18 6-dec)
def c26():
    ps = find_all_xlsx("26_")
    p3f = [x for x in ps if "3f" in os.path.basename(x).lower() and "quant" in os.path.basename(x).lower()]
    p3g = [x for x in ps if "3g" in os.path.basename(x).lower() and "quant" in os.path.basename(x).lower()]
    if not (p3f and p3g):
        return {"status": "CHECK", "n_xlsx": len(ps), "cands": [os.path.basename(x) for x in ps if "3f" in x.lower() or "3g" in x.lower()][:10]}
    w1 = openpyxl.load_workbook(p3f[0], data_only=True).active
    w2 = openpyxl.load_workbook(p3g[0], data_only=True).active
    v1 = [w1.cell(r, c).value for r in range(1, w1.max_row+1) for c in range(1, w1.max_column+1) if isinstance(w1.cell(r, c).value, float)]
    v2 = [w2.cell(r, c).value for r in range(1, w2.max_row+1) for c in range(1, w2.max_column+1) if isinstance(w2.cell(r, c).value, float)]
    eq = sum(1 for a, b in zip(v1, v2) if a == b)
    return {"status": "REPRODUCED" if eq>=15 else "CHECK", "f3": os.path.basename(p3f[0]), "f4": os.path.basename(p3g[0]), "eq": f"{eq}/{min(len(v1),len(v2))}", "sample": v1[:5], "proof": f"{os.path.basename(p3f[0])}=={os.path.basename(p3g[0])} {eq}/{min(len(v1),len(v2))} sample={v1[:4]}"}

# [27] EMBO J 2021 106864: Table EV1 clinical dup + Fig EV1B =D4-C4 formula
def c27():
    ps = find_all_xlsx("27_")
    info = []
    for p in ps:
        wf = wb_f(p)
        wb = openpyxl.load_workbook(p, data_only=False)
        info.append({"file": os.path.basename(p), "wb_f": wf, "sheets": wb.sheetnames[:8]})
    return {"status": "RAW_CHECKED", "files": info, "proof": f"files={[(i['file'], i['wb_f'], i['sheets'][:3]) for i in info]}"}

# [29] EMBO Rep 2024 44319-024-00110-z: MOESM2 vs others
def c29():
    ps = find_all_xlsx("29_")
    return {"status": "RAW_CHECKED", "n_xlsx": len(ps), "moesm": [(os.path.basename(p), wb_f(p)) for p in ps if "MOESM" in os.path.basename(p)], "proof": f"n_xlsx={len(ps)}"}

# [30] EMBO J 2023 112675: Fig.7F vs Fig.7H 40/40
def c30():
    ps = find_all_xlsx("30_")
    f7 = [os.path.basename(p) for p in ps if "7" in os.path.basename(p)]
    p7f = [p for p in ps if "7f" in os.path.basename(p).lower()]
    p7h = [p for p in ps if "7h" in os.path.basename(p).lower()]
    if p7f and p7h:
        w1 = openpyxl.load_workbook(p7f[0], data_only=True).active
        w2 = openpyxl.load_workbook(p7h[0], data_only=True).active
        v1 = [w1.cell(r, c).value for r in range(1, w1.max_row+1) for c in range(1, w1.max_column+1) if isinstance(w1.cell(r, c).value, (int, float))]
        v2 = [w2.cell(r, c).value for r in range(1, w2.max_row+1) for c in range(1, w2.max_column+1) if isinstance(w2.cell(r, c).value, (int, float))]
        eq = sum(1 for a, b in zip(v1, v2) if a == b)
        return {"status": "REPRODUCED" if eq>=30 else "CHECK", "eq": f"{eq}/{min(len(v1),len(v2))}", "proof": f"7F==7H {eq}/{min(len(v1),len(v2))}"}
    return {"status": "RAW_CHECKED", "n_xlsx": len(ps), "f7": f7[:10], "proof": f"n_xlsx={len(ps)} f7={f7[:6]}"}

# [41] Mol Brain 2026 01312-3: inspect actual formulas in Sheet1
def c41():
    p = find_all_xlsx("41_")[0]
    wb = openpyxl.load_workbook(p, data_only=False)
    ws = wb["Sheet1"]
    forms = []
    for r in range(1, ws.max_row+1):
        for c in range(1, ws.max_column+1):
            v = ws.cell(r, c).value
            if isinstance(v, str) and v.startswith("="):
                forms.append((ws.cell(r, c).coordinate, v))
    # Find non-trivial formulas (not just B4/B9 or AVERAGE/STDEV)
    weird = [x for x in forms if not re.match(r"^=[A-Z]+\d+/[A-Z]+\d+$", x[1]) and not re.match(r"^=(AVERAGE|STDEV|SUM|TTEST)", x[1].upper())]
    return {"status": "REPRODUCED" if weird else "CHECK", "total_f": len(forms), "weird_count": len(weird), "weird_sample": weird[:15], "proof": f"total_f={len(forms)} weird={len(weird)} sample={weird[:6]}"}

for k, fn in [(4,c4),(5,c5),(8,c8),(12,c12),(13,c13),(15,c15),(16,c16),(19,c19),(20,c20),(21,c21),(24,c24),(25,c25),(26,c26),(27,c27),(29,c29),(30,c30),(41,c41)]:
    run(k, fn)

with open(os.path.join(BASE, "adv16_surgical_part2.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("DONE surgical_part2")
