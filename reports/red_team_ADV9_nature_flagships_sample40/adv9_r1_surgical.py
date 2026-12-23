#!/usr/bin/env python3
"""
Red-Team ADV-9 Surgical Exact-Coordinate Re-Verification (runs on R1).
Directly reads the exact claimed workbooks/sheets/cells (including legacy .xls via xlrd)
and prints verbatim values, headers, formula counts, and exact mathematical checks.
"""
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

def split_ref(ref):
    m = re.match(r"^([A-Z]+)(\d+)$", ref)
    return (c2i(m.group(1)), int(m.group(2)) - 1) if m else (None, None)

def pfloat(s):
    try:
        v = float(str(s).strip())
        return v if math.isfinite(v) else None
    except Exception:
        return None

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
            cells = {}
            fc = 0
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
                elif t == "inlineStr" and isel is not None:
                    vs = "".join(isel.itertext())
                elif t in ("str", "b", "e") and vel is not None:
                    vs = vel.text
                elif vel is not None and vel.text is not None:
                    vs = vel.text; nv = pfloat(vs)
                if vs is not None or hf:
                    cells[(ri, ci)] = (vs, nv, hf)
            res["sheet_f"][sname] = fc
            res["wb_f"] += fc
            res["sheets"][sname] = cells
    return res

def find_wb(aid, pat):
    pdir = Path(FETCH[aid]["data_dir"])
    for f in sorted(pdir.rglob("*")):
        if f.is_file() and f.suffix.lower() in (".xlsx", ".xls") and re.search(pat, f.name, re.I):
            return f
    return None

def find_sheet(wb, pat):
    for sn in wb["sheets"]:
        if re.search(pat, sn, re.I):
            return sn, wb["sheets"][sn]
    return None, None

def gv(cells, r1, col):
    t = cells.get((r1 - 1, c2i(col)))
    return t[1] if t else None

def gs(cells, r1, col):
    t = cells.get((r1 - 1, c2i(col)))
    return t[0] if t else None

def gf(cells, r1, col):
    t = cells.get((r1 - 1, c2i(col)))
    return t[2] if t else False

def report(aid, msg):
    print(f"[{aid}] {msg}", flush=True)

# 1. ADV9-08: MOESM14 Fig.8c C3:C10 == C11:C18
f = find_wb("ADV9-08", r"MOESM14")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"8c")
    if cs:
        a = [gv(cs, r, "C") for r in range(3, 11)]
        b = [gv(cs, r, "C") for r in range(11, 19)]
        eq = sum(1 for x, y in zip(a, b) if x is not None and y is not None and abs(x - y) < 1e-8)
        report("ADV9-08", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | C3:C10==C11:C18: {eq}/8 | hdr={gs(cs,1,'C')}/{gs(cs,2,'C')} | a[:4]={[round(x,6) if x else None for x in a[:4]]} | b[:4]={[round(x,6) if x else None for x in b[:4]]}")

# 2. ADV9-10: MOESM10 Figure 26c (369,899 rows)
f = find_wb("ADV9-10", r"MOESM10")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"26c")
    if cs:
        rows = sorted(set(r for (r, c) in cs if c in (1, 3) and cs[(r, c)][1] is not None))
        eq = 0; maxd = 0.0; n = 0
        for r in rows:
            v1 = cs.get((r, 1), (None, None, False))[1]
            v2 = cs.get((r, 3), (None, None, False))[1]
            if v1 is not None and v2 is not None:
                n += 1; d = abs(v1 - v2)
                if d == 0: eq += 1
                if d > maxd: maxd = d
        report("ADV9-10", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | B vs D: eq={eq}/{n} max|B-D|={maxd} | hdrB={gs(cs,1,'B')}/{gs(cs,2,'B')} hdrD={gs(cs,1,'D')}/{gs(cs,2,'D')}")

# 3. ADV9-11: MOESM5 Figure 3A (C/D vs E/F) & 3D (E/F vs G/H)
f = find_wb("ADV9-11", r"MOESM5")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"3A")
    if cs:
        rows = [r for r in range(2, 2010) if gv(cs, r, "C") is not None and gv(cs, r, "E") is not None]
        eqx = sum(1 for r in rows if abs(gv(cs, r, "C") - gv(cs, r, "E")) == 0)
        eqy = sum(1 for r in rows if gv(cs, r, "D") is not None and gv(cs, r, "F") is not None and abs(gv(cs, r, "D") - gv(cs, r, "F")) == 0)
        report("ADV9-11", f"{f.name}::{sn} wb_f={wb['wb_f']} | 333K(C/D) vs 353K(E/F): eqX={eqx}/{len(rows)} eqY={eqy}/{len(rows)} | hdr={gs(cs,1,'C')}/{gs(cs,1,'E')}")
    sn2, cs2 = find_sheet(wb, r"3D")
    if cs2:
        diffs = [round(gv(cs2, r, "F") - gv(cs2, r, "H"), 4) for r in range(2, 1050) if gv(cs2, r, "F") is not None and gv(cs2, r, "H") is not None]
        top_d, top_k = Counter(diffs).most_common(1)[0] if diffs else (None, 0)
        report("ADV9-11", f"{f.name}::{sn2} | 448K(F) - 348K(H): top_delta={top_d} ({top_k}/{len(diffs)}) | hdr={gs(cs2,1,'F')}/{gs(cs2,1,'H')}")

# 4. ADV9-12: MOESM7 Fig. 4e
f = find_wb("ADV9-12", r"MOESM7")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"4e")
    if cs:
        report("ADV9-12", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | R1-R8 A..E: {[[gs(cs,r,c) for c in 'ABCDE'] for r in range(1,9)]}")
    else:
        report("ADV9-12", f"{f.name} sheets={list(wb['sheets'].keys())}")

# 5. ADV9-15: MOESM3 Dor cKO_Olig1 (157/168 midpoint)
f = find_wb("ADV9-15", r"MOESM3")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"Dor|Olig1")
    if not cs:
        report("ADV9-15", f"{f.name} sheets={list(wb['sheets'].keys())}")
    else:
        # Find Ctrl_1, Ctrl_2, Ctrl_3 columns from row 1-3
        hdrs = {c: gs(cs, 1, c) for c in "ABCDEFGHIJKLMN"}
        exact_mid = 0; total = 0; shifted_sig = []
        for r in range(2, 200):
            c1 = gv(cs, r, "B"); c2 = gv(cs, r, "C"); c3 = gv(cs, r, "D")
            if c1 is None or c2 is None or c3 is None: continue
            total += 1
            mid = 0.5 * (c1 + c2)
            diff = c3 - mid
            if abs(diff) < 1e-6:
                exact_mid += 1
            elif abs(diff - round(diff, 2)) < 1e-5 and len(shifted_sig) < 12:
                shifted_sig.append((r, gs(cs, r, "A"), round(diff, 4)))
        report("ADV9-15", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} mod_by='{wb['mod_by']}' | hdrs={hdrs} | exact_mid={exact_mid}/{total} | shifted_sample={shifted_sig[:6]}")

# 6. ADV9-16: MOESM2 Fig3 M28:M88 vs O4:O64
f = find_wb("ADV9-16", r"MOESM2")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"Fig3|^3$")
    if cs:
        rats = []
        for i in range(61):
            m_val = gv(cs, 28 + i, "M"); o_val = gv(cs, 4 + i, "O")
            if m_val is not None and o_val is not None and o_val != 0:
                rats.append(m_val / o_val)
        report("ADV9-16", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | M28:M88/O4:O64 n={len(rats)} min={min(rats):.6f} max={max(rats):.6f} | hdrM={gs(cs,1,'M')}/{gs(cs,2,'M')} hdrO={gs(cs,1,'O')}/{gs(cs,2,'O')}")

# 7. ADV9-18: MOESM6 ED Fig 4f & Fig 3g
f = find_wb("ADV9-18", r"MOESM6")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"4f")
    if cs:
        eq1 = sum(1 for i in range(52) if gv(cs, 34+i, "B") is not None and gv(cs, 171+i, "B") is not None and abs(gv(cs, 34+i, "B") - gv(cs, 171+i, "B")) < 1e-8)
        eq2 = sum(1 for i in range(21) if gv(cs, 148+i, "G") is not None and gv(cs, 221+i, "G") is not None and abs(gv(cs, 148+i, "G") - gv(cs, 221+i, "G")) < 1e-8)
        report("ADV9-18", f"{f.name}::{sn} wb_f={wb['wb_f']} | B34:B85==B171:B222: {eq1}/52 | G148:G168==G221:G241: {eq2}/21 | hdrB={gs(cs,1,'B')}/{gs(cs,2,'B')} hdrG={gs(cs,1,'G')}/{gs(cs,2,'G')}")
    sn2, cs2 = find_sheet(wb, r"3g")
    if cs2:
        eq3 = sum(1 for i in range(11) if gv(cs2, 63+i, "C") is not None and gv(cs2, 94+i, "C") is not None and abs(gv(cs2, 63+i, "C") - gv(cs2, 94+i, "C")) < 1e-8)
        report("ADV9-18", f"{f.name}::{sn2} | C63:C73==C94:C104: {eq3}/11 | hdrC={gs(cs2,1,'C')}/{gs(cs2,2,'C')}")

# 8. ADV9-19: Legacy .xls via xlrd
pdir19 = Path(FETCH["ADV9-19"]["data_dir"])
xls19 = sorted(pdir19.rglob("*.xls*"))
report("ADV9-19", f"Files: {[x.name for x in xls19]}")
try:
    import xlrd
    for x in xls19:
        if x.suffix.lower() == ".xls":
            wb = xlrd.open_workbook(str(x))
            report("ADV9-19", f"  {x.name} sheets={wb.sheet_names()}")
            for sh in wb.sheets():
                if re.search(r"s7|uv|7", sh.name, re.I):
                    report("ADV9-19", f"    {sh.name}: {sh.nrows}x{sh.ncols} row0={sh.row_values(0)[:8]} row1={sh.row_values(1)[:8]}")
except Exception as e:
    report("ADV9-19", f"xlrd err: {e}")

# 9. ADV9-23: Fig 5b (GSTM2)
pdir23 = Path(FETCH["ADV9-23"]["data_dir"])
for x in sorted(pdir23.rglob("*.xlsx")):
    wb = load_xlsx(x)
    for sn, cs in wb["sheets"].items():
        txt = " ".join(str(v[0]) for (r, c), v in cs.items() if r < 5 and v[0])
        if "5b" in txt.lower() or "gstm2" in txt.lower():
            report("ADV9-23", f"{x.name}::{sn} wb_f={wb['wb_f']} | hdr={txt[:150]}")
            e_vals = [gv(cs, r, "E") for r in range(305, 428)]
            e_nz = [v for v in e_vals if v is not None]
            other = set()
            for r in range(1, 550):
                for c in "FGHIJKL":
                    v = gv(cs, r, c)
                    if v is not None: other.add(round(v, 6))
            overlap = sum(1 for v in e_nz if round(v, 6) in other)
            report("ADV9-23", f"  E305:E427 n={len(e_nz)} exact_in_F..L={overlap}/{len(e_nz)}")

# 10. ADV9-24: MOESM3 Extended Data Fig. 7j
f = find_wb("ADV9-24", r"MOESM3")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"Fig\.?\s*7|ED.*7")
    if cs:
        report("ADV9-24", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | rows 1-10: {[[gs(cs,r,c) for c in 'ABCDEFGHIJ'] for r in range(1,6)]}")
    else:
        report("ADV9-24", f"{f.name} sheets={list(wb['sheets'].keys())}")

# 11. ADV9-25: MOESM9 ExData Fig. 3 (G53:J58 vs L53:O58)
f = find_wb("ADV9-25", r"MOESM9")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"ExData.*3|Fig.*3")
    if cs:
        exact = 0; int_shift = 0; tot = 0; pairs = []
        for r in range(53, 59):
            for c1, c2 in zip("GHIJ", "LMNO"):
                v1 = gv(cs, r, c1); v2 = gv(cs, r, c2)
                if v1 is None or v2 is None: continue
                tot += 1; d = v2 - v1
                if abs(d) < 1e-6: exact += 1
                elif abs(d - round(d)) < 1e-5: int_shift += 1
                if len(pairs) < 6: pairs.append((f"{c1}{r}->{c2}{r}", round(v1,5), round(v2,5), round(d,5)))
        report("ADV9-25", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | G53:J58 vs L53:O58: exact={exact}/{tot} int_shift={int_shift}/{tot} | sample={pairs}")

# 12. ADV9-26: Live MOESM16 AJ182:AJ187 vs AK182:AK187
f = find_wb("ADV9-26", r"MOESM16")
if f:
    wb = load_xlsx(f)
    sn, cs = list(wb["sheets"].items())[0]
    aj = [gv(cs, r, "AJ") for r in range(182, 188)]
    ak = [gv(cs, r, "AK") for r in range(182, 188)]
    eq = sum(1 for x, y in zip(aj, ak) if x is not None and y is not None and abs(x - y) < 1e-9)
    report("ADV9-26", f"{f.name}::{sn} wb_f={wb['wb_f']} modified='{wb['modified']}' mod_by='{wb['mod_by']}' | AJ182:187({gs(cs,181,'AJ')}) == AK182:187({gs(cs,181,'AK')}): {eq}/6 | vals={aj}")

# 13. ADV9-27: MOESM3 fig.4b (30% vs 20% strain)
f = find_wb("ADV9-27", r"MOESM3")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"4b")
    if cs:
        hdrs = {c: gs(cs, 1, c) for c in "ABCDEFGHIJKLMNO"}
        report("ADV9-27", f"{f.name}::{sn} wb_f={wb['wb_f']} | hdrs={hdrs}")
        # Check ratio between consecutive Y columns
        for c1, c2 in [("L","N"), ("J","L"), ("H","J"), ("F","H"), ("B","D")]:
            rs = []
            for r in range(3, 150):
                a = gv(cs, r, c1); b = gv(cs, r, c2)
                if a and b and a != 0: rs.append(b / a)
            if len(rs) >= 20:
                mean_r = sum(rs)/len(rs)
                std_r = (sum((x-mean_r)**2 for x in rs)/len(rs))**0.5
                if std_r < 0.01:
                    report("ADV9-27", f"  {c2}/{c1} n={len(rs)} mean_ratio={mean_r:.8f} std={std_r:.2e} hdr={gs(cs,1,c1)}->{gs(cs,1,c2)}")

# 14. ADV9-28: MOESM15 Sheet1 C27:C211 vs I27:I211
f = find_wb("ADV9-28", r"MOESM15")
if f:
    wb = load_xlsx(f)
    sn, cs = list(wb["sheets"].items())[0]
    tail_eq = 0; tot = 0; max_err = 0.0
    for r in range(27, 212):
        a = gv(cs, r, "C"); b = gv(cs, r, "I")
        if a is None or b is None: continue
        tot += 1
        d = abs(b - a)
        err = abs((d * 100) - round(d * 100))
        if err < 1e-6: tail_eq += 1
        if err > max_err: max_err = err
    report("ADV9-28", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | C27:211({gs(cs,1,'C')}) vs I27:211({gs(cs,1,'I')}): 6dp_tail_lock={tail_eq}/{tot} max_err={max_err:.2e}")

# 15. ADV9-30: affine y = 0.4*x - 1.078
pdir30 = Path(FETCH["ADV9-30"]["data_dir"])
for x in sorted(pdir30.rglob("*.xlsx")):
    wb = load_xlsx(x)
    for sn, cs in wb["sheets"].items():
        if re.search(r"gh|3|4|5|6", sn, re.I):
            # quick check for 0.4*C - 1.078
            c_vals = [gv(cs, r, "C") for r in range(4, 15)]
            j_vals = [gv(cs, r, "J") for r in range(4, 15)]
            matches = sum(1 for a, b in zip(c_vals, j_vals) if a is not None and b is not None and abs(b - (0.4*a - 1.078)) < 1e-4)
            if matches >= 4:
                report("ADV9-30", f"{x.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | J == 0.4*C - 1.078: {matches}/6 | hdrC={gs(cs,1,'C')}/{gs(cs,2,'C')} hdrJ={gs(cs,1,'J')}/{gs(cs,2,'J')}")

# 16. ADV9-32: MOESM23 Fig S5n
f = find_wb("ADV9-32", r"MOESM23")
if f:
    wb = load_xlsx(f)
    sn, cs = find_sheet(wb, r"S5n|5n")
    if cs:
        c9 = [gv(cs, r, "C") for r in range(9, 13)]
        d10 = [gv(cs, r, "D") for r in range(10, 14)]
        diffs = [round(b - a, 6) for a, b in zip(c9, d10) if a is not None and b is not None]
        c5 = gv(cs, 5, "C"); e13 = gv(cs, 13, "E")
        report("ADV9-32", f"{f.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]} | D10:13 - C9:12 = {diffs} | E13-C5 = {round(e13-c5,6) if (c5 and e13) else None}")

# 17. ADV9-33: MOESM?? Extended Data Fig 9c vs 9m
pdir33 = Path(FETCH["ADV9-33"]["data_dir"])
for x in sorted(pdir33.rglob("*.xlsx")):
    wb = load_xlsx(x)
    for sn, cs in wb["sheets"].items():
        if re.search(r"9c|9m", sn, re.I):
            report("ADV9-33", f"{x.name}::{sn} wb_f={wb['wb_f']} sheet_f={wb['sheet_f'][sn]}")
            vals_0744 = [(r, c, v[1]) for (r, c), v in cs.items() if v[1] is not None and abs(v[1] - 0.744901) < 1e-4]
            vals_0482 = [(r, c, v[1]) for (r, c), v in cs.items() if v[1] is not None and abs(v[1] - 0.482931) < 1e-4]
            vals_0823 = [(r, c, v[1]) for (r, c), v in cs.items() if v[1] is not None and abs(v[1] - 0.823745) < 1e-4]
            if vals_0744 or vals_0482 or vals_0823:
                report("ADV9-33", f"  matches: 0.744901={vals_0744} 0.482931={vals_0482} 0.823745={vals_0823}")

# 18. ADV9-35: Fig 5c vs ED Fig 6c (BV/TV 20/20 mice)
pdir35 = Path(FETCH["ADV9-35"]["data_dir"])
b5 = None; b6 = None
for x in sorted(pdir35.rglob("*.xlsx")):
    wb = load_xlsx(x)
    for sn, cs in wb["sheets"].items():
        if re.search(r"5c", sn, re.I):
            b5 = (x.name, sn, wb["wb_f"], [gv(cs, 9, col) for col in "BCDEFGHIJKLMNOPQRSTU"])
        if re.search(r"6c", sn, re.I):
            b6 = (x.name, sn, wb["wb_f"], [gv(cs, 7, col) for col in "BCDEFGHIJKLMNOPQRSTU"])
if b5 and b6:
    ds = [round(y - x, 6) for x, y in zip(b5[3], b6[3]) if x is not None and y is not None]
    int_d = sum(1 for d in ds if abs(d - round(d)) < 1e-5)
    report("ADV9-35", f"{b5[0]}::{b5[1]}(wb_f={b5[2]}) vs {b6[0]}::{b6[1]}(wb_f={b6[2]}) | int_tail_match={int_d}/{len(ds)} | deltas={ds}")

# 19. ADV9-36: MOESM20 Figure S5d Il1b (Row 14)
f = find_wb("ADV9-36", r"MOESM20")
if f:
    wb = load_xlsx(f)
    sn, cs = list(wb["sheets"].items())[0]
    row14 = {c: gv(cs, 14, c) for c in "CDEFGHIJKLMN"}
    report("ADV9-36", f"{f.name}::{sn} wb_f={wb['wb_f']} | R14={row14}")

# 20. ADV9-38: Legacy .xls via xlrd (MOESM9 Fig.5b)
pdir38 = Path(FETCH["ADV9-38"]["data_dir"])
xls38 = sorted(pdir38.rglob("*.xls*"))
report("ADV9-38", f"Files: {[x.name for x in xls38]}")
try:
    import xlrd
    for x in xls38:
        if re.search(r"MOESM9|MOESM11", x.name, re.I) and x.suffix.lower() == ".xls":
            wb = xlrd.open_workbook(str(x))
            report("ADV9-38", f"  {x.name} sheets={wb.sheet_names()}")
            for sh in wb.sheets():
                if re.search(r"5b", sh.name, re.I) and sh.ncols >= 14 and sh.nrows >= 17:
                    jcol = [sh.cell_value(r, 9) for r in range(3, 17)]
                    ncol = [sh.cell_value(r, 13) for r in range(3, 17)]
                    eq = sum(1 for a, b in zip(jcol, ncol) if a == b)
                    report("ADV9-38", f"    {sh.name} J4:J17==N4:N17: {eq}/14 | J={jcol[:6]} N={ncol[:6]}")
except Exception as e:
    report("ADV9-38", f"xlrd err: {e}")

# 21. ADV9-39: MOESM12 Sheet6 ED Fig 3i (93/94 midpoints)
f = find_wb("ADV9-39", r"MOESM12")
if f:
    wb = load_xlsx(f)
    if "Sheet6" in wb["sheets"]:
        cs = wb["sheets"]["Sheet6"]
        mid_exact = 0; mid_005 = 0; tot = 0
        for r in range(6, 50):
            c1 = gv(cs, r, "B"); c2 = gv(cs, r, "C"); c3 = gv(cs, r, "D")
            if c1 is None or c2 is None or c3 is None: continue
            if c1 == 0 and c2 == 0 and c3 == 0: continue
            tot += 1
            err = abs(c3 - 0.5 * (c1 + c2))
            if err < 1e-5: mid_exact += 1
            if err <= 0.005: mid_005 += 1
        report("ADV9-39", f"{f.name}::Sheet6 wb_f={wb['wb_f']} sheet_f={wb['sheet_f']['Sheet6']} | Col3==(Col1+Col2)/2: exact={mid_exact}/{tot} r005={mid_005}/{tot}")
    else:
        report("ADV9-39", f"{f.name} sheets={list(wb['sheets'].keys())}")

# 22. ADV9-37: MOESM5 ED Fig 3d->3e & Fig 5i
f = find_wb("ADV9-37", r"MOESM5")
if f:
    wb = load_xlsx(f)
    for sn, cs in wb["sheets"].items():
        if re.search(r"3|5|extended", sn, re.I):
            report("ADV9-37", f"  sheet {sn} f={wb['sheet_f'][sn]}")

print("SURGICAL_DONE")
