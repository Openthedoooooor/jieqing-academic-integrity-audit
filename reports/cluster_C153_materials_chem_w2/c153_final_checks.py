import json, re
from pathlib import Path
import numpy as np, openpyxl, requests, fitz

BASE = Path.home() / "audit_C153_materials_chem_w2"
DATA = BASE / "data"
EV = BASE / "evidence"
HEADERS = {"User-Agent": "ScientificIntegrityAudit/1.0"}

# 1) Check ALL Arm 2 papers for any non-monotonic exact_block_copy with >= 50 identical points
res = json.loads((BASE / "arm2_scan_results.json").read_text(encoding="utf-8"))
print("=== CHECKING NON-MONOTONIC EXACT_BLOCK_COPY ACROSS ALL 113 ARM 2 PAPERS ===")
def is_mono_sample(detail):
    m = re.search(r"sample=\[([^\]]+)\]", detail)
    if not m:
        return False
    try:
        vals = [float(x) for x in m.group(1).split(",")]
        if len(vals) >= 3:
            if (vals[0] < vals[1] < vals[2]) or (vals[0] > vals[1] > vals[2]):
                # check approximately linear step
                d1, d2 = vals[1]-vals[0], vals[2]-vals[1]
                if abs(d1) > 1e-12 and abs(d2 - d1) / max(abs(d1), 1e-12) < 0.05:
                    return True
            if vals[0] == vals[1] == vals[2]:
                return False
    except Exception:
        pass
    return False

n_shown = 0
for r in res:
    for f in r["findings"]:
        if f["type"] != "exact_block_copy":
            continue
        txt = (f.get("col_a","") + " " + f.get("col_b","")).lower()
        if any(k in txt for k in ["theta", "wavelength", "wavenumber", "binding energy", "raman shift", "voltage", "time", "energy", "axis", "path", "beam", "backgnd", "fit", "model", "actual", "substracted", "subtracted"]):
            continue
        if is_mono_sample(f.get("detail","")):
            continue
        if f.get("n_pts", 0) >= 30:
            print(f"  [{r['journal']}] {r['doi']} | {f.get('workbook')} [{f.get('sheet')}] | {f.get('col_a')} vs {f.get('col_b')} | {f.get('detail')}")
            n_shown += 1
            if n_shown >= 30:
                break

# 2) Quick check of 10.1038/s41557-026-02283-7 FigS23 (Nature Chemistry) — shared 15nm control vs duplicate?
print("\n=== CHECKING 10.1038/s41557-026-02283-7 FigS23 ===")
m = requests.get("https://www.nature.com/articles/s41557-026-02283-7", headers=HEADERS, timeout=20).text
si_links = [lk.replace("&amp;", "&") for lk in re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+MOESM1_ESM\.pdf', m)]
if si_links:
    p = DATA / "10.1038_s41557-026-02283-7/MOESM1_ESM.pdf"
    if not p.exists():
        p.write_bytes(requests.get(si_links[0], headers=HEADERS, timeout=45).content)
    doc = fitz.open(str(p))
    for i in range(len(doc)):
        txt = doc[i].get_text()
        if re.search(r"Supplementary Fig\.\s*23\b", txt, re.I):
            print(f"  SI page {i+1}:", re.sub(r"\s+", " ", txt)[:400])
            break
    doc.close()
print("\n=== CHECKING 10.1038/s41929-026-01585-w Fig_3d (affine_1d ratio) ===")
p9 = DATA / "10.1038_s41929-026-01585-w/41929_2026_1585_MOESM9_ESM.xlsx"
if p9.exists():
    wb = openpyxl.load_workbook(p9, read_only=True, data_only=True)
    ws = wb["Fig_3d"]
    vals = []
    for row in ws.iter_rows(min_row=2, max_row=1750, min_col=32, max_col=33, values_only=True):
        if row[0] is not None and row[1] is not None:
            try:
                vals.append((float(row[0]), float(row[1])))
            except Exception:
                pass
    arr = np.array(vals)
    x, y = arr[:,0], arr[:,1]
    slope, intercept = np.polyfit(x, y, 1)
    resid = y - (slope * x + intercept)
    print(f"  n={len(x)}, slope={slope:.8f}, intercept={intercept:.3e}, max_resid={np.max(np.abs(resid)):.3e}, std_y={np.std(y):.3e}, r={np.corrcoef(x,y)[0,1]:.10f}")
    # check adjacent cols 31 vs 32 and 33 vs 34
    wb.close()
