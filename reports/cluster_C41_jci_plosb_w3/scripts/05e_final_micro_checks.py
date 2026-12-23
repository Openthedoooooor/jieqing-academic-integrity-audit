#!/usr/bin/env python3
"""05e_final_micro_checks.py — 5-second resolution of last 4 micro-facts."""
import json, re
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
OUT = BASE / "results" / "verify_05e_micro.txt"
lines = []
def log(s=""):
    print(s, flush=True)
    lines.append(s)

def find_dir(pid):
    for r in [BASE / "xlsx_part1", BASE / "xlsx_part2"]:
        for d in r.rglob(pid):
            if d.is_dir(): return d
    return None

def load_pmc_xml(pid):
    for p in list((BASE / "pmc_xml_part1").rglob(f"{pid}.xml")) + [BASE / "cache_pmc_xml" / f"{pid}.xml"]:
        if p.exists() and p.stat().st_size > 500:
            return p.read_text(encoding="utf-8", errors="replace")
    return ""

# 1) Exact metadata from PMC XML for PMC9605972, PMC10761945, PMC9584821, PMC12827465
log("=== 1. PART-1 PMC XML TRUE METADATA (PMID/DOI/AUTHORS/CORRESP/GRANTS) ===")
for pid in ["PMC9605972", "PMC10761945", "PMC9584821", "PMC12827465"]:
    x = load_pmc_xml(pid)
    if not x:
        log(f"  {pid}: NO XML")
        continue
    root = ET.fromstring(x)
    title = " ".join("".join(root.find(".//article-title").itertext()).split()) if root.find(".//article-title") is not None else ""
    pmid = root.findtext(".//article-meta/article-id[@pub-id-type='pmid']") or ""
    doi = root.findtext(".//article-meta/article-id[@pub-id-type='doi']") or ""
    j = root.findtext(".//journal-title") or ""
    yr = root.findtext(".//article-meta/pub-date/year") or ""
    authors = []
    for c in root.findall(".//contrib[@contrib-type='author']"):
        gn = (c.findtext(".//given-names") or "").strip()
        sn = (c.findtext(".//surname") or "").strip()
        is_corr = c.attrib.get("corresp") == "yes" or c.find(".//xref[@ref-type='corresp']") is not None
        authors.append(f"{gn} {sn}{'*' if is_corr else ''}".strip())
    corresp = [" ".join("".join(el.itertext()).split()) for el in root.findall(".//corresp")]
    grants = [" ".join("".join(el.itertext()).split()) for el in root.findall(".//award-id")]
    log(f"  {pid} | PMID={pmid} | DOI={doi} | {j} {yr}")
    log(f"    Title: {title}")
    log(f"    Authors ({len(authors)}): {authors}")
    log(f"    Corresp: {corresp}")
    log(f"    Grants: {grants[:8]}")

# 2) PMC12875582 Panel I — check C/B and D/B across entire 3533 rows + check exact affine relation!
log("\n=== 2. PMC12875582 Panel I FULL AFFINE/RATIO ANALYSIS ===")
d = find_dir("PMC12875582")
wb = openpyxl.load_workbook(d / "pbio.3003609.s022.xlsx", data_only=True, read_only=True)
rows = list(wb["Panel I"].iter_rows(values_only=True))
wb.close()
t = np.array([float(r[0]) for r in rows[1:]])
B = np.array([float(r[1]) for r in rows[1:]])
C = np.array([float(r[2]) for r in rows[1:]])
D = np.array([float(r[3]) for r in rows[1:]])
E = np.array([float(r[4]) for r in rows[1:]])
F = np.array([float(r[5]) for r in rows[1:]])
# Fit C = a*B + b across ALL 3533 rows!
a_cb, b_cb = np.polyfit(B, C, 1)
res_cb = np.abs(C - (a_cb * B + b_cb))
log(f"  ALL 3533 pts linear fit C = {a_cb:.8f}*B + ({b_cb:.8f}): max_err={res_cb.max():.6f}, median_err={np.median(res_cb):.6f}, pct(|err|<0.001)={(res_cb<0.001).mean()*100:.2f}%")
# Check C/B ratio in blocks (pre-injection t<0, association, dissociation)
for label, mask in [("t < 0 (baseline)", t < 0), ("0 <= t < 120 (assoc)", (t >= 0) & (t < 120)), ("t >= 120 (dissoc)", t >= 120)]:
    sub_b, sub_c, sub_d = B[mask], C[mask], D[mask]
    m_nz = np.abs(sub_b) > 0.005
    r_cb = sub_c[m_nz] / sub_b[m_nz]
    r_db = sub_d[m_nz] / sub_b[m_nz]
    a1, b1 = np.polyfit(sub_b, sub_c, 1)
    r2_cb = np.corrcoef(sub_b, sub_c)[0, 1]**2
    r2_db = np.corrcoef(sub_b, sub_d)[0, 1]**2
    log(f"  Segment [{label:20s}] n={mask.sum():4d}: R2(B,C)={r2_cb:.7f} (slope={a1:.6f}, int={b1:.6f}), med(C/B)={np.median(r_cb):.6f} (iqr={np.percentile(r_cb,75)-np.percentile(r_cb,25):.6f}) | R2(B,D)={r2_db:.7f}, med(D/B)={np.median(r_db):.6f} (iqr={np.percentile(r_db,75)-np.percentile(r_db,25):.6f})")
# Print sample rows around t=0, t=50, t=120, t=250
for target_t in [-55.0, -5.0, 5.0, 50.0, 100.0, 150.0, 250.0]:
    idx = int(np.argmin(np.abs(t - target_t)))
    log(f"    R{idx+2:04d} t={t[idx]:6.2f}: B={B[idx]:.7f}, C={C[idx]:.7f} (C/B={C[idx]/B[idx]:.6f}), D={D[idx]:.7f} (D/B={D[idx]/B[idx]:.6f}), E={E[idx]:.7f}, F={F[idx]:.7f}")
# Check if Panel J (pbio.3003609.s023 or similar) ALSO has scaled SPR curves!
for fn in sorted(d.rglob("*.xlsx")):
    wb = openpyxl.load_workbook(fn, data_only=True, read_only=True)
    for sh in wb.sheetnames:
        if "panel" in sh.lower() or "spr" in sh.lower():
            ws = wb[sh]
            rs = [r for r in ws.iter_rows(values_only=True) if any(x is not None for x in r)]
            if len(rs) > 100:
                log(f"  Other big SPR sheet: {fn.name}::{sh} rows={len(rs)} hdr={rs[0][:8]}")
                arr2 = np.array([[float(r[k]) for k in range(1, min(6, len(r)))] for r in rs[1:] if len(r)>=4 and all(isinstance(r[k], (int, float)) for k in range(1, min(6, len(r))))])
                if len(arr2) > 50:
                    log(f"    Corr matrix:\n{np.round(np.corrcoef(arr2.T), 6)}")
                    # Check ratio of first 50 rows
                    for c1 in range(arr2.shape[1]):
                        for c2 in range(c1+1, arr2.shape[1]):
                            nz = np.abs(arr2[:50, c1]) > 1e-4
                            if nz.sum() >= 20:
                                rats = arr2[:50, c2][nz] / arr2[:50, c1][nz]
                                if np.std(rats) < 1e-3:
                                    log(f"    EXACT BASELINE SCALING in {fn.name}::{sh} Col {c2+2}/Col {c1+2} = {np.mean(rats):.6f} (std={np.std(rats):.2e})!")
    wb.close()

# 3) Check PMC10761945 SFig2 R15..22 vs SFig7 R8..15 AND PMC13221233 Fig 2H text
log("\n=== 3. PMC10761945 SFig2 R15:22 & PMC13221233 Fig 2H TEXT ===")
d107 = find_dir("PMC10761945")
fn107 = list(d107.rglob("*.xlsx"))[0]
wb = openpyxl.load_workbook(fn107, data_only=True, read_only=True)
ws2 = wb["Supplementary Figure2"]
for r_i, row in enumerate(ws2.iter_rows(values_only=True), 1):
    if 15 <= r_i <= 24 and any(x is not None for x in row):
        log(f"  SFig2 R{r_i:02d}: {[f'C{ci}={v}' for ci, v in enumerate(row, 1) if v is not None][:12]}")
wb.close()
x132 = load_pmc_xml("PMC13221233")
if x132:
    root = ET.fromstring(x132)
    for p in root.findall(".//body//p"):
        txt = " ".join("".join(p.itertext()).split())
        if "2H" in txt or "2, G and H" in txt or "2G" in txt or "TER119" in txt:
            log(f"  PMC13221233 text: {txt[:600]}")

# 4) Inspect the 5 unexamined ratio papers from step4b
log("\n=== 4. INSPECT 5 UNEXAMINED STEP4B RATIO PAPERS ===")
targets_r = [
    ("PMC13293388", "pbio.3003866.s035.xlsx", ["Fig 1F", "Fig 3D"]),
    ("PMC13193390", "pbio.3003797.s012.xlsx", ["Fig 1"]),
    ("PMC13293516", "pbio.3003868.s010.xlsx", ["S1B Fig"]),
    ("PMC13242688", "41592_2025_2900_MOESM6_ESM.xlsx", ["Sheet6", "Sheet7"]),
    ("PMC7853526", "pbio.3001044.s018.xlsx", ["LD-16°C"]),
]
for pid, fn_name, shs in targets_r:
    dd = find_dir(pid)
    if not dd: continue
    f = dd / fn_name
    if not f.exists(): continue
    wb_v = openpyxl.load_workbook(f, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(f, data_only=False, read_only=True)
    for sh in shs:
        if sh not in wb_v.sheetnames: continue
        log(f"  [{pid} :: {fn_name} :: {sh}]")
        for r_i, (rv, rf) in enumerate(zip(wb_v[sh].iter_rows(values_only=True), wb_f[sh].iter_rows(values_only=True)), 1):
            if r_i <= 10 and any(x is not None for x in rv):
                pts = []
                for ci, (vv, vf) in enumerate(zip(rv, rf), 1):
                    if vv is not None and ci <= 30:
                        s = f"C{ci}={repr(vv)[:20]}"
                        if isinstance(vf, str) and vf.startswith("="):
                            s += f"[F:{vf[:25]}]"
                        pts.append(s)
                log(f"    R{r_i:02d}: " + " | ".join(pts[:14]))
    wb_v.close(); wb_f.close()

OUT.write_text("\n".join(lines), encoding="utf-8")
log(f"\nDONE 05e! Saved {OUT}")
