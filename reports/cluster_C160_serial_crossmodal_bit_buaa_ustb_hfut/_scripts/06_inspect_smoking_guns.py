#!/usr/bin/env python3
import json, os, re, zipfile, xml.etree.ElementTree as ET
from collections import defaultdict
import numpy as np

BASE = os.path.expanduser("~/audit_C160")
manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))
rec_map = {r["pmcid"]: r for grp in (manifest["arm1"], manifest["arm2"]) for recs in grp.values() for r in recs}

def get_wbs(pmcid):
    r = rec_map[pmcid]
    files = list(r.get("sup_downloaded", []))
    pdir = os.path.join(BASE, "unpacked", f"{r['hub_id']}_{pmcid}")
    if os.path.isdir(pdir):
        for root, _, fs in os.walk(pdir):
            for fn in fs:
                if fn.lower().endswith((".xlsx", ".xls")):
                    files.append(os.path.join(root, fn))
    return [f for f in files if f.lower().endswith((".xlsx", ".xls"))]

def read_sheet_cells(xlsx_path, sheet_substr=None, max_r=300):
    with zipfile.ZipFile(xlsx_path) as zf:
        names = zf.namelist()
        ss = []
        if "xl/sharedStrings.xml" in names:
            sr = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            ss = ["".join(si.itertext()).strip()[:40] for si in sr]
        snames = {}
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            wr = ET.fromstring(zf.read("xl/workbook.xml"))
            rr = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
            rmap = {rel.get("Id",""): rel.get("Target","").lstrip("/") for rel in rr}
            for sh in wr.iter():
                if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                    rid = next((v for k,v in sh.attrib.items() if k.endswith("id")), "")
                    tgt = rmap.get(rid, "")
                    if tgt and not tgt.startswith("xl/"): tgt = "xl/" + tgt
                    if tgt: snames[tgt] = sh.get("name","")
        out = []
        for sx in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)):
            sn = snames.get(sx, sx)
            if sheet_substr and sheet_substr.lower() not in sn.lower():
                continue
            raw = zf.read(sx)
            if len(raw) > 20_000_000: continue
            root = ET.fromstring(raw)
            rows = defaultdict(dict)
            fmls = 0
            for c_el in root.iter():
                if not (c_el.tag.endswith("}c") or c_el.tag == "c"): continue
                ref = c_el.get("r","")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                if not m: continue
                col, ri = m.group(1), int(m.group(2))
                if ri > max_r: continue
                ct = c_el.get("t","")
                f_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="f" and ch.text), "")
                v_el = next((ch.text for ch in c_el if ch.tag.split("}")[-1]=="v" and ch.text is not None), "")
                if f_el: fmls += 1
                val = ss[int(v_el)] if (ct=="s" and v_el.isdigit() and int(v_el)<len(ss)) else v_el
                rows[ri][col] = (val, f_el)
            out.append((sn, rows, fmls))
        return out

def check_kb(pmcid, label):
    print(f"\n=== {pmcid} ({label}) KB_ASCENDING CHECK ===")
    for wp in get_wbs(pmcid):
        if not wp.endswith(".xlsx"): continue
        for sn, rows, fmls in read_sheet_cells(wp, max_r=600):
            dec2 = []
            for ri, cols in rows.items():
                for c, (v, f) in cols.items():
                    if f: continue
                    if re.match(r"^-?\d+\.\d{2}$", v):
                        dec2.append((ri, c, v))
            if len(dec2) >= 20:
                asc = [x for x in dec2 if x[2][-2:] in {"12","23","34","45","56","67","78","89"}]
                if len(asc)/len(dec2) > 0.20:
                    hdr = {c: rows.get(1,{}).get(c,("",))[0] for c in list(rows.get(1,{}).keys())[:10]}
                    print(f"  WB={os.path.basename(wp)} SHEET='{sn}' fmls={fmls} asc={len(asc)}/{len(dec2)} ({len(asc)/len(dec2):.1%})")
                    print(f"    Headers R1: {hdr}")
                    print(f"    Sample values: {dec2[:18]}")

def check_shg_ratio():
    print("\n=== PMC13500700 (BIT Shoujun Zheng) SHG Fig.1f&g H vs I ===")
    for wp in get_wbs("PMC13500700"):
        if "Figure_1" not in os.path.basename(wp): continue
        for sn, rows, fmls in read_sheet_cells(wp, sheet_substr="1f&g", max_r=2000):
            print(f"  WB={os.path.basename(wp)} SHEET='{sn}' fmls={fmls}")
            for r in range(1, 12):
                print(f"    R{r}: { {c: rows[r][c][0][:14] for c in ['A','B','C','D','E','F','G','H','I','J'] if c in rows.get(r,{})} }")
            ratios = []
            for r in range(2, 1950):
                hv = rows.get(r, {}).get("H", ("",))[0]
                iv = rows.get(r, {}).get("I", ("",))[0]
                try:
                    hf, inf = float(hv), float(iv)
                    if abs(hf) > 1e-6:
                        ratios.append(inf / hf)
                except Exception:
                    pass
            if ratios:
                arr = np.array(ratios)
                print(f"    Ratio I/H (n={len(arr)}): mean={arr.mean():.10f} std={arr.std():.2e} min={arr.min():.10f} max={arr.max():.10f}")

def check_midpoints(pmcid, label):
    print(f"\n=== {pmcid} ({label}) ANY_POSITION_MIDPOINT ===")
    for wp in get_wbs(pmcid):
        if not wp.endswith(".xlsx"): continue
        for sn, rows, fmls in read_sheet_cells(wp, max_r=200):
            hdr1 = {c: v[0] for c, v in list(rows.get(1, {}).items())[:12]}
            hdr2 = {c: v[0] for c, v in list(rows.get(2, {}).items())[:12]}
            hits = 0
            samples = []
            for ri, cols in rows.items():
                if ri < 3: continue
                cs = sorted(cols.keys(), key=lambda x: (len(x), x))
                for i in range(len(cs)-2):
                    try:
                        v1, v2, v3 = float(cols[cs[i]][0]), float(cols[cs[i+1]][0]), float(cols[cs[i+2]][0])
                        if cols[cs[i]][1] or cols[cs[i+1]][1] or cols[cs[i+2]][1]: continue
                        vs = sorted([v1, v2, v3])
                        if vs[2]-vs[0] > 1e-3 and abs((vs[0]+vs[2])/2 - vs[1]) < 1e-7 and len(str(cols[cs[i]][0]).split(".")[-1]) >= 4:
                            hits += 1
                            if len(samples) < 4:
                                samples.append((ri, cs[i:i+3], [cols[c][0][:12] for c in cs[i:i+3]]))
                    except Exception:
                        pass
            if hits >= 3:
                print(f"  WB={os.path.basename(wp)} SHEET='{sn}' fmls={fmls} hits={hits}")
                print(f"    H1: {hdr1}")
                print(f"    H2: {hdr2}")
                print(f"    Samples: {samples}")

def check_ustb_offset():
    print("\n=== PMC13013593 (USTB Jianzhuang Jiang) +45000 OFFSET ===")
    for wp in get_wbs("PMC13013593"):
        for sn, rows, fmls in read_sheet_cells(wp, max_r=10):
            print(f"  WB={os.path.basename(wp)} SHEET='{sn}' fmls={fmls}")
            for r in range(1, 7):
                print(f"    R{r}: { {c: rows[r][c][0][:16] for c in sorted(rows.get(r,{}).keys())[:14]} }")

check_kb("PMC13369909", "BIT Guoyuan Yang")
check_kb("PMC12847956", "BIT Qian Cheng")
check_kb("PMC13389370", "BUAA Haining Chen")
check_shg_ratio()
check_midpoints("PMC13153273", "HFUT Lei Zheng")
check_midpoints("PMC13518916", "HFUT Yan Wang")
check_ustb_offset()
