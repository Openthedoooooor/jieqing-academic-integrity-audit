#!/usr/bin/env python3
import json, math, re, zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

BASE = Path.home() / "adv9_nature_flagships"
FETCH = {x["adv9_id"]: x for x in json.loads((BASE / "work" / "adv9_fetch_results.json").read_text(encoding="utf-8"))}

def c2i(s):
    n = 0
    for ch in s: n = n * 26 + (ord(ch.upper()) - 64)
    return n - 1

def idx2c(i):
    s = ""; i += 1
    while i > 0:
        i, r = divmod(i - 1, 26); s = chr(65 + r) + s
    return s

def split_ref(ref):
    m = re.match(r"^([A-Z]+)(\d+)$", ref)
    return (c2i(m.group(1)), int(m.group(2)) - 1) if m else (None, None)

def pfloat(s):
    try:
        v = float(str(s).strip()); return v if math.isfinite(v) else None
    except Exception: return None

def load_xlsx(path):
    res = {"wb_f": 0, "sheet_f": {}, "sheets": {}, "mod_by": "", "modified": ""}
    with zipfile.ZipFile(path, "r") as zf:
        names = set(zf.namelist())
        if "docProps/core.xml" in names:
            cr = ET.fromstring(zf.read("docProps/core.xml"))
            for el in cr.iter():
                tg = el.tag.split("}")[-1].lower()
                if tg == "lastmodifiedby" and el.text: res["mod_by"] = el.text.strip()
                elif tg == "modified" and el.text: res["modified"] = el.text.strip()
        sst = []
        if "xl/sharedStrings.xml" in names:
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sr.findall("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si"):
                sst.append("".join(si.itertext()))
        smap = []
        wbr = ET.fromstring(zf.read("xl/workbook.xml"))
        rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        mp = {}
        for rel in rr:
            tgt = rel.attrib.get("Target", "").lstrip("/")
            if not tgt.startswith("xl/"): tgt = "xl/" + tgt
            mp[rel.attrib.get("Id")] = tgt
        for sh in wbr.iter():
            if sh.tag.endswith("}sheet"):
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                if mp.get(rid) in names:
                    smap.append((sh.attrib.get("name", "Sheet"), mp[rid]))
        for sname, spath in smap:
            sroot = ET.fromstring(zf.read(spath))
            cells = {}; fc = 0
            for c in sroot.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
                ref = c.attrib.get("r", "")
                ci, ri = split_ref(ref)
                if ci is None: continue
                t = c.attrib.get("t", "")
                fel = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f")
                vel = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v")
                isel = c.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}is")
                hf = fel is not None
                if hf: fc += 1
                vs, nv = None, None
                if t == "s" and vel is not None and vel.text is not None:
                    try: vs = sst[int(vel.text)]
                    except Exception: vs = vel.text
                elif t == "inlineStr" and isel is not None: vs = "".join(isel.itertext())
                elif t in ("str", "b", "e") and vel is not None: vs = vel.text
                elif vel is not None and vel.text is not None: vs = vel.text; nv = pfloat(vs)
                if vs is not None or hf: cells[(ri, ci)] = (vs, nv, hf)
            res["sheet_f"][sname] = fc; res["wb_f"] += fc; res["sheets"][sname] = cells
    return res

def find_wb(aid, pat):
    for f in sorted(Path(FETCH[aid]["data_dir"]).rglob("*")):
        if f.is_file() and f.suffix.lower() in (".xlsx", ".xls") and re.search(pat, f.name, re.I): return f
    return None

def gv(cs, r1, col): t = cs.get((r1-1, c2i(col))); return t[1] if t else None
def gs(cs, r1, col): t = cs.get((r1-1, c2i(col))); return t[0] if t else None
def P(aid, msg): print(f"[{aid}] {msg}", flush=True)

# 1. ADV9-09: ED Fig 9g vs 9h
for f in sorted(Path(FETCH["ADV9-09"]["data_dir"]).rglob("*.xlsx")):
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        if re.search(r"9g|9h", sn, re.I):
            P("ADV9-09", f"{f.name}::{sn} f={wb['sheet_f'][sn]} mod_by='{wb['mod_by']}' | 0.9806={[(r+1,idx2c(c)) for (r,c),v in cs.items() if v[1] and abs(v[1]-0.9806)<1e-4]} | 1.0845={[(r+1,idx2c(c)) for (r,c),v in cs.items() if v[1] and abs(v[1]-1.0845)<1e-4]}")

# 2. ADV9-12: MOESM7 Fig 4e rows 4..21
f = find_wb("ADV9-12", r"MOESM7")
wb = load_xlsx(f); cs = wb["sheets"]["Fig. 4e"]
rep2 = [(gs(cs,r,"C"), gv(cs,r,"D")) for r in range(10, 16)]
rep3 = [(gs(cs,r,"C"), gv(cs,r,"D")) for r in range(16, 22)]
P("ADV9-12", f"{f.name}::Fig. 4e wb_f={wb['wb_f']} | rep2(R10:15)={rep2} | rep3(R16:21)={rep3}")

# 3. ADV9-13: MOESM11 fig 5 b & MOESM9 fig 4 k
f = find_wb("ADV9-13", r"MOESM11")
wb = load_xlsx(f)
for sn, cs in wb["sheets"].items():
    if "5" in sn:
        P("ADV9-13", f"{f.name}::{sn} wb_f={wb['wb_f']} | hdrs={ {idx2c(c): gs(cs,1,idx2c(c)) or gs(cs,2,idx2c(c)) for c in range(15)} }")
        for c1, c2 in [("E","I"),("E","M")]:
            rs = [gv(cs,r,c2)/gv(cs,r,c1) for r in range(3,50) if gv(cs,r,c1) and gv(cs,r,c2)]
            P("ADV9-13", f"  {c2}/{c1}: n={len(rs)} min={min(rs):.6f} max={max(rs):.6f}" if rs else f"  {c2}/{c1}: empty")

# 4. ADV9-15: MOESM3 Dor cKO_Olig1 (print rows 1..5 to find Ctrl_1,2,3)
f = find_wb("ADV9-15", r"MOESM3")
wb = load_xlsx(f)
sn = [k for k in wb["sheets"] if "Olig1" in k][0]
cs = wb["sheets"][sn]
for r in range(1, 6):
    P("ADV9-15", f"  R{r}: {[gs(cs,r,idx2c(c)) for c in range(14)]}")
# Test columns for Ctrl_1, Ctrl_2, Ctrl_3 dynamically
hdr_row = {c: (gs(cs, 2, idx2c(c)) or gs(cs, 3, idx2c(c)) or "") for c in range(15)}
# Find Ctrl_1,2,3
c1 = c2 = c3 = None
for r in (2, 3, 4):
    for c in range(15):
        s = str(gs(cs, r, idx2c(c)) or "").lower()
        if re.search(r"ctrl.*1|control.*1|wt.*1", s): c1 = idx2c(c)
        if re.search(r"ctrl.*2|control.*2|wt.*2", s): c2 = idx2c(c)
        if re.search(r"ctrl.*3|control.*3|wt.*3", s): c3 = idx2c(c)
if c1 and c2 and c3:
    ex_m = 0; tot = 0; shifted = []
    for r in range(4, 200):
        v1, v2, v3 = gv(cs,r,c1), gv(cs,r,c2), gv(cs,r,c3)
        if v1 is None or v2 is None or v3 is None: continue
        tot += 1; d = v3 - 0.5*(v1+v2)
        if abs(d) < 1e-4: ex_m += 1
        elif abs(d - round(d, 2)) < 1e-4: shifted.append((r, gs(cs,r,"A"), round(d,3)))
    P("ADV9-15", f"  COLS {c1},{c2},{c3}: exact_mid={ex_m}/{tot} | shifted={len(shifted)} sample={shifted[:8]}")

# 5. ADV9-19: Supplementary_Fig7 in MOESM4.xls
import xlrd
f = find_wb("ADV9-19", r"MOESM4")
wb = xlrd.open_workbook(str(f)); sh = wb.sheet_by_name("Supplementary_Fig7")
P("ADV9-19", f"MOESM4.xls::Supplementary_Fig7 ({sh.nrows}x{sh.ncols}) hdrs={sh.row_values(1)[:8]}")
for c1 in range(2, sh.ncols):
    for c2 in range(c1+1, sh.ncols):
        diffs = []
        for r in range(2, sh.nrows):
            a, b = sh.cell_value(r, c1), sh.cell_value(r, c2)
            if isinstance(a, float) and isinstance(b, float):
                diffs.append(round(b - a, 5))
        if diffs:
            top_d, top_k = Counter(diffs).most_common(1)[0]
            if top_k >= 100:
                P("ADV9-19", f"  {sh.cell_value(1,c1)} vs {sh.cell_value(1,c2)}: top_delta={top_d} ({top_k}/{len(diffs)})")
# Also check exact duplicate across ALL sheets of MOESM4/6/7/8
for fn in sorted(Path(FETCH["ADV9-19"]["data_dir"]).rglob("*.xls")):
    xb = xlrd.open_workbook(str(fn))
    for sn in xb.sheet_names():
        s = xb.sheet_by_name(sn)
        if s.nrows < 50: continue
        for c1 in range(1, min(s.ncols, 12)):
            for c2 in range(c1+1, min(s.ncols, 12)):
                eq = sum(1 for r in range(2, min(s.nrows, 1000)) if isinstance(s.cell_value(r,c1), float) and s.cell_value(r,c1)==s.cell_value(r,c2))
                if eq >= 50:
                    P("ADV9-19", f"  DUP {fn.name}::{sn} c{c1}({s.cell_value(1,c1)})==c{c2}({s.cell_value(1,c2)}): {eq}/{s.nrows-2}")

# 6. ADV9-24: MOESM3 Extended Data Fig. 7
f = find_wb("ADV9-24", r"MOESM3")
wb = load_xlsx(f)
sn = [k for k in wb["sheets"] if "7" in k]
for s in sn:
    cs = wb["sheets"][s]
    # Check 7j
    locs = [(r+1, idx2c(c), v[0]) for (r,c), v in cs.items() if v[0] and "7j" in str(v[0]).lower()]
    if locs:
        P("ADV9-24", f"{f.name}::{s} 7j_hdrs={locs}")
        r0 = locs[0][0]
        # dump cols in next 12 rows
        for c1 in range(0, 20):
            for c2 in range(c1+1, 20):
                rs = [gv(cs,r,idx2c(c2))/gv(cs,r,idx2c(c1)) for r in range(r0+2, r0+10) if gv(cs,r,idx2c(c1)) and gv(cs,r,idx2c(c2)) and gv(cs,r,idx2c(c1))!=0]
                if len(rs) >= 6:
                    mr = sum(rs)/len(rs); sd = (sum((x-mr)**2 for x in rs)/len(rs))**0.5
                    if sd < 1e-4:
                        P("ADV9-24", f"  7j RATIO {idx2c(c2)}/{idx2c(c1)}: n={len(rs)} mean={mr:.6f} std={sd:.2e}")

# 7. ADV9-25: MOESM9 ExData Fig. 3 (exact name!)
f = find_wb("ADV9-25", r"MOESM9")
wb = load_xlsx(f); cs = wb["sheets"]["ExData Fig. 3"]
eq = 0; ish = 0; tot = 0; sample = []
for r in range(53, 59):
    for c1, c2 in zip("GHIJ", "LMNO"):
        a, b = gv(cs,r,c1), gv(cs,r,c2)
        if a is None or b is None: continue
        tot += 1; d = b - a
        if abs(d) < 1e-6: eq += 1
        elif abs(d - round(d)) < 1e-5: ish += 1
        if len(sample) < 6: sample.append((f"{c1}{r}->{c2}{r}", round(a,5), round(b,5), round(d,5)))
P("ADV9-25", f"MOESM9::ExData Fig. 3 wb_f={wb['wb_f']} f_sheet={wb['sheet_f']['ExData Fig. 3']} | G53:J58 vs L53:O58: exact={eq}/{tot} int_shift={ish}/{tot} | {sample}")

# 8. ADV9-27: MOESM3 fig.4b N vs P (20% vs 30% strain)
f = find_wb("ADV9-27", r"MOESM3")
wb = load_xlsx(f); cs = wb["sheets"]["fig.4b"]
rs = [gv(cs,r,"P")/gv(cs,r,"N") for r in range(3, 200) if gv(cs,r,"N") and gv(cs,r,"P") and gv(cs,r,"N")!=0]
if rs:
    mr = sum(rs)/len(rs); sd = (sum((x-mr)**2 for x in rs)/len(rs))**0.5
    P("ADV9-27", f"MOESM3::fig.4b wb_f={wb['wb_f']} | P(30%)/N(20%): n={len(rs)} mean_r={mr:.8f} std={sd:.2e} CV={sd/mr:.2e}")

# 9. ADV9-29: MOESM12 Extended_Data_Fig_3d N1:P12 vs AC1:AE12
f = find_wb("ADV9-29", r"MOESM12")
wb = load_xlsx(f); cs = wb["sheets"]["Extended_Data_Fig_3d"]
eq = 0; ish = 0; tot = 0
for r in range(1, 13):
    for c1, c2 in zip("NOP", ["AC","AD","AE"]):
        a, b = gv(cs,r,c1), gv(cs,r,c2)
        if a is None or b is None: continue
        tot += 1; d = b - a
        if abs(d) < 1e-5: eq += 1
        elif abs(d - round(d)) < 1e-4: ish += 1
P("ADV9-29", f"MOESM12::Extended_Data_Fig_3d wb_f={wb['wb_f']} mod_by='{wb['mod_by']}' | N1:P12 vs AC1:AE12: exact={eq}/{tot} int_tail_shift={ish}/{tot}")

# 10. ADV9-30: Search for y = 0.4*x - 1.078 across ALL workbooks/sheets
for f in sorted(Path(FETCH["ADV9-30"]["data_dir"]).rglob("*.xlsx")):
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        if re.search(r"gh|serum|4[a-z]|5[a-z]|6[a-z]|1[a-z]|2[a-z]", sn, re.I):
            for c1 in "CDEF":
                for c2 in "GHIJ":
                    hits = sum(1 for r in range(1, 20) if gv(cs,r,c1) is not None and gv(cs,r,c2) is not None and abs(gv(cs,r,c2) - (0.4*gv(cs,r,c1) - 1.078)) < 1e-3)
                    if hits >= 5:
                        P("ADV9-30", f"{f.name}::{sn} wb_f={wb['wb_f']} | {c2}==0.4*{c1}-1.078: {hits} rows")

# 11. ADV9-31: Fig 1k CCK-8
for f in sorted(Path(FETCH["ADV9-31"]["data_dir"]).rglob("*.xlsx")):
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        if re.search(r"1k", sn, re.I):
            P("ADV9-31", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} mod_by='{wb['mod_by']}'")
            for r in range(1, 10):
                vals = [gs(cs,r,idx2c(c)) for c in range(12)]
                if any(vals): P("ADV9-31", f"  R{r}: {vals[:10]}")

# 12. ADV9-35: exact Fig 5c vs ED Fig 6c
b5 = None; b6 = None
for f in sorted(Path(FETCH["ADV9-35"]["data_dir"]).rglob("*.xlsx")):
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        if sn.strip().lower() in ("figure 5c", "fig 5c", "fig. 5c"):
            b5 = (f.name, sn, wb["wb_f"], [gv(cs, 9, col) for col in "BCDEFGHIJKLMNOPQRSTU"])
        if "6c" in sn.lower():
            b6 = (f.name, sn, wb["wb_f"], [gv(cs, 7, col) for col in "BCDEFGHIJKLMNOPQRSTU"])
if b5 and b6:
    ds = [round(y - x, 6) for x, y in zip(b5[3], b6[3]) if x is not None and y is not None]
    ish = sum(1 for d in ds if abs(d - round(d)) < 1e-4)
    P("ADV9-35", f"{b5[0]}::{b5[1]}(wb_f={b5[2]}) vs {b6[0]}::{b6[1]}(wb_f={b6[2]}) | int_tail_match={ish}/{len(ds)} | deltas={ds[:10]}")

# 13. ADV9-37: MOESM5 ED Fig 3d->3e (18/18 mice 4-6 dec tails) & Fig 3c & Fig 5i
f = find_wb("ADV9-37", r"MOESM5")
wb = load_xlsx(f)
for sn in ("Extended data Figure 3", "Figure 3", "Figure 5"):
    cs = wb["sheets"][sn]
    P("ADV9-37", f"{f.name}::{sn} f={wb['sheet_f'][sn]} mod_by='{wb['mod_by']}' | n_cells={len(cs)}")
# Search 0.97778x in Figure 3 and exact clone in Figure 5
cs3 = wb["sheets"]["Figure 3"]
for r in range(1, 30):
    vals = [gs(cs3, r, idx2c(c)) for c in range(10)]
    if any(vals): pass
P("ADV9-37", f"  Fig3 R1-3: {[[gs(cs3,r,idx2c(c)) for c in range(8)] for r in range(1,4)]}")

# 14. ADV9-38: MOESM9.xls Fig.5b & MOESM11.xls ED Fig.5
f9 = find_wb("ADV9-38", r"MOESM9")
xb9 = xlrd.open_workbook(str(f9)); sh9 = xb9.sheet_by_name("Source Data Fig.5")
P("ADV9-38", f"MOESM9.xls::Source Data Fig.5 ({sh9.nrows}x{sh9.ncols}) hdrs={sh9.row_values(1)[:16]}")
j = [sh9.cell_value(r, 9) for r in range(3, 17)]; n = [sh9.cell_value(r, 13) for r in range(3, 17)]
P("ADV9-38", f"  J4:J17({sh9.cell_value(2,9)}) == N4:N17({sh9.cell_value(2,13)}): {sum(1 for a,b in zip(j,n) if a==b)}/14 | J={j[:6]}")

# 15. ADV9-40: Search for AST / ALT midpoint tables across ALL workbooks
for f in sorted(Path(FETCH["ADV9-40"]["data_dir"]).rglob("*.xlsx")):
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        txt = " ".join(str(v[0]) for (r,c), v in cs.items() if r < 8 and v[0])
        if re.search(r"\b(ast|alt)\b", txt, re.I):
            P("ADV9-40", f"{f.name}::{sn} wb_f={wb['wb_f']} | hdr={txt[:140]}")

print("SURGICAL2_DONE")
