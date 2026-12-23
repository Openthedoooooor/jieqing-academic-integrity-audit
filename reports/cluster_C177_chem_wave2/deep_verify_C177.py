#!/usr/bin/env python3
"""
Cluster C177 Deep OOXML + Crossref + Full-Column Mathematical Verifier on R1.
Inspects exact headers (rows 1-6 + neighbor columns), formula counts in raw XML & target columns,
and full-column numerical equality / ratio / offset stats.
"""
import json, math, re, time, zipfile
from pathlib import Path
import numpy as np
import openpyxl
import requests

BASE = Path.home() / "audit_C177_chem_wave2"
WB_DIR = BASE / "workbooks"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0 (mailto:research-audit@example.org)"}

def safe_slug(doi):
    return re.sub(r"[^a-zA-Z0-9._-]", "_", doi)

def find_wb(doi, wb_name):
    pdir = WB_DIR / safe_slug(doi)
    for p in sorted(pdir.rglob("*.xlsx")):
        if p.name == wb_name and not p.name.startswith("~$"):
            return p
    for p in sorted(pdir.rglob("*.xlsx")):
        if not p.name.startswith("~$") and "__macosx" not in str(p).lower():
            return p
    return None

def get_sheet_slice(wb_path, sname, col_idx_1based, max_rows=3000):
    wb_f = openpyxl.load_workbook(wb_path, read_only=True, data_only=False)
    wb_v = openpyxl.load_workbook(wb_path, read_only=True, data_only=True)
    if sname not in wb_v.sheetnames:
        wb_f.close(); wb_v.close()
        return None
    ws_f = wb_f[sname]
    ws_v = wb_v[sname]
    rows_v = []
    rows_f = []
    for i, rv in enumerate(ws_v.iter_rows(values_only=True)):
        if i >= max_rows:
            break
        rows_v.append(rv)
    for i, rf in enumerate(ws_f.iter_rows(values_only=True)):
        if i >= min(max_rows, 200):
            break
        rows_f.append(rf)
    wb_f.close(); wb_v.close()

    ci = col_idx_1based - 1
    hdrs = []
    for r in range(min(6, len(rows_v))):
        row = rows_v[r]
        val = row[ci] if ci < len(row) else None
        left = row[ci - 1] if ci > 0 and ci - 1 < len(row) else None
        right = row[ci + 1] if ci + 1 < len(row) else None
        if val is not None or left is not None:
            hdrs.append(f"R{r+1}[L={repr(left)[:25]} | C={repr(val)[:40]} | R={repr(right)[:20]}]")

    col_formulas = 0
    for rf in rows_f:
        if ci < len(rf) and isinstance(rf[ci], str) and rf[ci].startswith("="):
            col_formulas += 1

    vals = []
    for rv in rows_v:
        if ci < len(rv):
            v = rv[ci]
            if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
                vals.append(float(v))
    return {"hdrs": hdrs, "col_formulas": col_formulas, "vals": vals}

def count_wb_xml_formulas(wb_path):
    total = 0
    try:
        with zipfile.ZipFile(wb_path, "r") as zf:
            for n in zf.namelist():
                nl = n.lower()
                if nl.startswith("xl/worksheets/sheet") and nl.endswith(".xml"):
                    txt = zf.read(n).decode("utf-8", errors="ignore")
                    total += len(re.findall(r"<f(?:\s[^>]*)?>", txt))
    except Exception:
        return -1
    return total

def check_crossref(doi):
    try:
        r = requests.get(f"https://api.crossref.org/works/{doi}", headers=HEADERS, timeout=15)
        if r.status_code != 200:
            return f"HTTP {r.status_code}"
        msg = r.json().get("message", {})
        upd = msg.get("updated-by") or []
        pub = msg.get("published", {}).get("date-parts", [[]])[0]
        pub_s = "-".join(str(x) for x in pub)
        title = (msg.get("title") or [""])[0][:100]
        if upd:
            return f"pub={pub_s} | UPDATED_BY={[u.get('type') for u in upd]} | {title}"
        return f"pub={pub_s} | unretracted | {title}"
    except Exception as e:
        return f"err={e}"

def main():
    TARGETS = [
        # (doi, wb_hint, s1, c1, s2, c2, tag)
        ("10.1038/s41467-026-72337-4", "", "Figure S13", 2, "Figure S14", 2, "THU_72337_PTeSiO_C12_vs_C8"),
        ("10.1038/s41467-026-72337-4", "", "Figure S11", 2, "Figure S12", 2, "THU_72337_S11_vs_S12"),
        ("10.1038/s41467-026-72337-4", "", "Figure S5", 6, "Figure S8", 2, "THU_72337_S5_vs_S8"),
        ("10.1038/s41467-026-72518-1", "", "Figure S4", 9, "Figure S15", 2, "NJU_72518_LiOH_CH3OH_vs_LiOH"),
        ("10.1038/s41467-026-72518-1", "", "Figure 4", 2, "Figure S18", 50, "NJU_72518_Fig4_vs_S18"),
        ("10.1038/s41467-026-72987-4", "", "Figure 2d", 2, "Figure S6", 2, "THU_72987_CuOAg_vs_S6"),
        ("10.1038/s41467-026-72987-4", "", "Figure 2d", 3, "Figure S8", 2, "THU_72987_Ag_vs_S8"),
        ("10.1038/s41467-024-53344-9", "", "S3", 2, "S5", 16, "R1_TingweiHe_S3_vs_S5"),
        ("10.1038/s41467-024-53344-9", "", "4a", 5, "S28", 8, "R1_TingweiHe_4a_vs_S28"),
        ("10.1038/s41467-026-74340-1", "", "Fig. 4d", 8, "Fig. 4e", 8, "R1_Chao_Fig4d_vs_4e"),
        ("10.1038/s41467-025-59069-7", "", "Fig. S35", 2, "Fig. S36", 2, "R1_Chao_S35_vs_S36"),
        ("10.1038/s41467-026-72309-8", "", "Figure 4b", 2, "Figure 4c", 2, "R1_Yu_Fig4b_vs_4c"),
        ("10.1038/s41467-026-72309-8", "", "Figure 4b", 6, "SI 12a", 4, "R1_Yu_Fig4b_vs_SI12a"),
        ("10.1038/s41467-025-67625-4", "", "Fig.2a", 2, "Fig. S12", 2, "NJU_67625_Fig2a_vs_S12"),
        ("10.1038/s41467-025-67625-4", "", "Fig. S19a", 2, "Fig. S20a", 2, "NJU_67625_S19a_vs_S20a"),
        ("10.1038/s41467-026-75847-3", "", "Fig. S9", 2, "Fig. S35", 2, "THU_75847_S9_vs_S35"),
        ("10.1038/s41467-026-79390-z", "", "Figure 2c", 2, "Figure 4f", 2, "XMU_79390_Fig2c_vs_4f"),
        ("10.1038/s41467-026-78111-w", "", "FigS3", 3, "FigS3", 7, "XMU_78111_FigS3_C3_C7"),
        ("10.1038/s41467-026-78111-w", "", "Fig5", 14, "Fig5", 18, "XMU_78111_Fig5_C14_C18"),
        ("10.1038/s41467-026-78574-x", "", "Fig.S10", 1, "Fig.S10", 5, "NJU_78574_Ig27_vs_A339"),
        ("10.1038/s41467-026-78657-9", "", "Fig. S50", 6, "Fig. S50", 28, "NJU_78657_S50_C6_C28"),
        ("10.1038/s41467-026-69790-6", "", "Figure 4d", 8, "Supplementary Fig. 49e", 16, "PKU_69790_Fig4d_vs_S49e"),
        ("10.1038/s41467-026-74059-z", "", "Figure 2e", 1, "Figure 2h", 1, "PKU_74059_Fig2e_vs_2h"),
    ]
    cr_cache = {}
    for doi, wb_hint, s1, c1, s2, c2, tag in TARGETS:
        if doi not in cr_cache:
            cr_cache[doi] = check_crossref(doi)
            time.sleep(0.15)
        wb_path = find_wb(doi, wb_hint)
        print("=" * 100)
        print(f"[{tag}] {doi} | {cr_cache[doi]}")
        if not wb_path:
            print("  [MISS] WB not found")
            continue
        f_xml = count_wb_xml_formulas(wb_path)
        print(f"  WB: {wb_path.name} | raw_OOXML_formulas={f_xml}")
        d1 = get_sheet_slice(wb_path, s1, c1)
        d2 = get_sheet_slice(wb_path, s2, c2)
        if not d1 or not d2:
            print(f"  [MISS] sheet missing: {s1} ({bool(d1)}) / {s2} ({bool(d2)})")
            continue
        print(f"  S1='{s1}' C{c1} (col_f={d1['col_formulas']}): " + " ; ".join(d1["hdrs"][:4]))
        print(f"  S2='{s2}' C{c2} (col_f={d2['col_formulas']}): " + " ; ".join(d2["hdrs"][:4]))
        n = min(len(d1["vals"]), len(d2["vals"]))
        if n < 10:
            print(f"  [LOW_N] n={n}")
            continue
        x = np.array(d1["vals"][:n], dtype=np.float64)
        y = np.array(d2["vals"][:n], dtype=np.float64)
        diff = y - x
        print(f"  MATH (n={n}, len1={len(d1['vals'])}, len2={len(d2['vals'])}): max_abs_diff={np.max(np.abs(diff)):.4g}, exact_eq={int(np.sum(np.abs(diff) < 1e-12))}/{n}, std_x={np.std(x):.4g}")
        print(f"    sample x[:6] = {[round(v, 5) for v in x[:6]]}")
        print(f"    sample y[:6] = {[round(v, 5) for v in y[:6]]}")

if __name__ == "__main__":
    main()
