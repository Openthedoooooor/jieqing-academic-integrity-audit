import json
import math
import os
import re
import zipfile
from xml.etree import ElementTree as ET
import numpy as np

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "02_workbooks_manifest.json"), "r", encoding="utf-8") as f:
    MAN = {r["pmcid"]: r for r in json.load(f)}


def parse_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    c = 0
    for ch in m.group(1):
        c = c * 26 + (ord(ch) - 64)
    return int(m.group(2)) - 1, c - 1


def col_l(idx):
    s, n = "", idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def load_wb(path):
    sheets = {}
    core = {}
    with zipfile.ZipFile(path, "r") as zf:
        names = zf.namelist()
        if "docProps/core.xml" in names:
            root = ET.fromstring(zf.read("docProps/core.xml"))
            for el in root:
                if el.text and el.text.strip():
                    core[el.tag.split("}")[-1]] = el.text.strip()
        shared = []
        if "xl/sharedStrings.xml" in names:
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root:
                if si.tag.endswith("}si"):
                    shared.append("".join(el.text for el in si.iter() if el.tag.endswith("}t") and el.text))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        r2t = {}
        for rel in rels:
            t = rel.attrib.get("Target", "").lstrip("/")
            if t and not t.startswith("xl/"):
                t = "xl/" + t
            r2t[rel.attrib.get("Id")] = t
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        smap = {}
        for sh in wb.iter():
            if sh.tag.endswith("}sheet"):
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                if rid in r2t:
                    smap[r2t[rid]] = sh.attrib.get("name", "Sheet")
        for sf in sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)]):
            sn = smap.get(sf, os.path.basename(sf))
            grid = {}
            root = ET.fromstring(zf.read(sf))
            for c_el in root.iter():
                if not c_el.tag.endswith("}c"):
                    continue
                ref = c_el.attrib.get("r", "")
                if not ref:
                    continue
                r, c = parse_ref(ref)
                ct = c_el.attrib.get("t", "")
                ft, vt, ist = None, None, None
                for ch in c_el:
                    tg = ch.tag.split("}")[-1]
                    if tg == "f" and ch.text:
                        ft = ch.text.strip()
                    elif tg == "v" and ch.text is not None:
                        vt = ch.text
                    elif tg == "is":
                        ist = "".join(e.text for e in ch.iter() if e.tag.endswith("}t") and e.text)
                val = None
                if ct == "s" and vt is not None:
                    val = shared[int(vt)] if int(vt) < len(shared) else vt
                elif ct == "inlineStr":
                    val = ist
                elif ct == "str":
                    val = vt
                elif vt is not None:
                    try:
                        val = float(vt)
                    except Exception:
                        val = vt
                if val is not None:
                    grid[(r, c)] = (val, ft)
            sheets[sn] = grid
    return core, sheets


def dump_rows(grid, r0, r1, c0, c1, label=""):
    print(f"  -- {label} --")
    for r in range(r0, r1 + 1):
        vals = []
        for c in range(c0, c1 + 1):
            v = grid.get((r, c))
            if v is None:
                vals.append("")
            else:
                val, ft = v
                if isinstance(val, float):
                    s = f"{val:.6g}"
                else:
                    s = str(val)[:28]
                if ft:
                    s += f" [F:{ft}]"
                vals.append(f"{col_l(c)}{r+1}={s}")
        if any(vals):
            print("    " + " | ".join(vals))


def inspect_pmc11176302():
    print("\n================ 1. JSU Huo/Yan PMC11176302 (10.1038/s41467-024-49511-7) ================")
    fp = [p for p in MAN["PMC11176302"]["excel_files"] if p.endswith(".xlsx")][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    sh = sheets["Fig 2e"]
    dump_rows(sh, 0, 8, 0, 12, "Fig 2e headers & first rows (A..M)")
    # Compute exact fractional differences between F (col 5) and H (col 7)
    diffs = []
    tail_eq = []
    for r in range(0, 3000):
        vf = sh.get((r, 5), (None, None))[0]
        vh = sh.get((r, 7), (None, None))[0]
        if isinstance(vf, (int, float)) and isinstance(vh, (int, float)):
            d = vh - vf
            diffs.append((r + 1, vf, vh, d))
            if abs((vf - math.floor(vf)) - (vh - math.floor(vh))) < 1e-6:
                tail_eq.append((r + 1, vf, vh, d))
    print(f"  Fig 2e F vs H: total={len(diffs)}, exact same fractional tail={len(tail_eq)}")
    for x in tail_eq[:10]:
        print(f"    row {x[0]}: F={x[1]:.6f}, H={x[2]:.6f}, diff={x[3]:+.6f}")
    # Also check constant ratio across ALL pairs of non-A columns in Fig 2e
    cols = {}
    for (r, c), (v, f) in sh.items():
        if isinstance(v, (int, float)) and c >= 1:
            cols.setdefault(c, {})[r] = v
    c_keys = sorted(cols)
    for i in range(len(c_keys)):
        for j in range(i + 1, len(c_keys)):
            c1, c2 = c_keys[i], c_keys[j]
            common = sorted(set(cols[c1]) & set(cols[c2]))
            if len(common) < 20:
                continue
            a = np.array([cols[c1][r] for r in common])
            b = np.array([cols[c2][r] for r in common])
            if np.std(a) < 1e-6 or np.std(b) < 1e-6:
                continue
            corr = float(np.corrcoef(a, b)[0, 1])
            if abs(corr) > 0.9999:
                sl, it = np.polyfit(a, b, 1)
                resid = float(np.max(np.abs(b - (sl * a + it))) / np.std(b))
                if resid < 1e-3:
                    print(f"  RATIO/AFFINE Fig 2e {col_l(c1)} vs {col_l(c2)}: n={len(common)} r={corr:.9f} slope={sl:.6f} int={it:.6f} max_rel_resid={resid:.2e}")


def inspect_pmc13376423():
    print("\n================ 2. NFU Xiaofei Yang PMC13376423 (10.1038/s41467-026-73187-w) ================")
    fp = [p for p in MAN["PMC13376423"]["excel_files"] if p.endswith(".xlsx")][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    s27 = sheets.get("Supplementary Fig. 27", {})
    s30 = sheets.get("Supplementary Fig. 30", {})
    dump_rows(s27, 0, 8, 0, 6, "Supp Fig 27 (A..G)")
    dump_rows(s30, 0, 8, 0, 6, "Supp Fig 30 (A..G)")
    a, b = [], []
    for r in range(2, 1000):
        va = s27.get((r, 3), (None, None))[0]
        vb = s30.get((r, 3), (None, None))[0]
        if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
            a.append(va)
            b.append(vb)
    if len(a) >= 10:
        aa, bb = np.array(a), np.array(b)
        sl, it = np.polyfit(aa, bb, 1)
        res = bb - (sl * aa + it)
        print(f"  Supp27!D vs Supp30!D: n={len(a)}, r={np.corrcoef(aa,bb)[0,1]:.10f}, slope={sl:.8f}, int={it:.8f}, max_abs_resid={np.max(np.abs(res)):.2e}, rel_resid={np.max(np.abs(res))/np.std(bb):.2e}")
        print(f"    sample 0..4 a={aa[:5].tolist()}")
        print(f"    sample 0..4 b={bb[:5].tolist()}")
        print(f"    noise check (b - (sl*a+it))[:5]={res[:5].tolist()}")


def inspect_pmc11880562():
    print("\n================ 3. HUBU Yi Liu PMC11880562 (10.1038/s42003-025-07806-5) ================")
    fp = [p for p in MAN["PMC11880562"]["excel_files"] if p.endswith(".xlsx")][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    s2 = sheets.get("Figure S2", {})
    dump_rows(s2, 0, 8, 12, 26, "Figure S2 cols M..AA")
    dump_rows(s2, 9, 14, 14, 24, "Figure S2 rows 10..15 cols O..Y")
    # Also check Figure 3b vs 3c
    s3b = sheets.get("Figure 3b", {})
    s3c = sheets.get("Figure 3c", {})
    dump_rows(s3b, 0, 7, 0, 6, "Figure 3b")
    dump_rows(s3c, 0, 7, 0, 6, "Figure 3c")


def inspect_pmc12855180():
    print("\n================ 4. HUBU Qiong Xing PMC12855180 (10.1038/s41467-025-67887-y) ================")
    fp = [p for p in MAN["PMC12855180"]["excel_files"] if p.endswith(".xlsx")][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    sh = sheets.get("Fig-7e", {})
    dump_rows(sh, 0, 10, 19, 26, "Fig-7e cols T..AA")


def inspect_pmc12820365():
    print("\n================ 5. HUBU Jing Luo PMC12820365 (10.1038/s42003-025-09352-6) ================")
    fp = [p for p in MAN["PMC12820365"]["excel_files"] if "MOESM4" in p][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    sh = sheets.get("Fig6a-d", {})
    dump_rows(sh, 34, 52, 6, 12, "Fig6a-d rows 35..53 cols G..M")


def inspect_pmc11747271():
    print("\n================ 6. SWMU Ligang Chen PMC11747271 (10.1038/s42003-025-07526-w) ================")
    fp = [p for p in MAN["PMC11747271"]["excel_files"] if p.endswith(".xlsx")][0]
    core, sheets = load_wb(fp)
    print("core:", core)
    sh = sheets.get("Fig. S2", {})
    dump_rows(sh, 0, 8, 0, 8, "Fig. S2 A..I")
    dump_rows(sh, 0, 8, 15, 25, "Fig. S2 P..Z")


def inspect_pmc13043700():
    print("\n================ 7. Defu Zeng (China-coauth) PMC13043700 (10.1038/s41467-026-69975-z) ================")
    for fp in sorted(MAN["PMC13043700"]["excel_files"]):
        core, sheets = load_wb(fp)
        print(f"File={os.path.basename(fp)} | core={core} | sheets={list(sheets.keys())}")
    fp = [p for p in MAN["PMC13043700"]["excel_files"] if "MOESM6" in p][0]
    _, sheets = load_wb(fp)
    dump_rows(sheets.get("Fig.4", {}), 90, 99, 12, 18, "Fig.4 M..S r91..100")
    dump_rows(sheets.get("Fig.4", {}), 167, 176, 23, 31, "Fig.4 X..AF r168..177")


def inspect_pmc11045766_and_13454610():
    for pmc in ["PMC11045766", "PMC13454610"]:
        if pmc not in MAN:
            continue
        print(f"\n================ 8. {pmc} ({MAN[pmc]['cohort']} | {MAN[pmc]['pi_name']}) ================")
        for fp in MAN[pmc]["excel_files"][:2]:
            if fp.endswith(".xlsx"):
                core, sheets = load_wb(fp)
                print(f"File={os.path.basename(fp)} | core={core} | n_sheets={len(sheets)} | sample={list(sheets.keys())[:8]}")


inspect_pmc11176302()
inspect_pmc13376423()
inspect_pmc11880562()
inspect_pmc12855180()
inspect_pmc12820365()
inspect_pmc11747271()
inspect_pmc13043700()
inspect_pmc11045766_and_13454610()
