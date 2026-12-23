#!/usr/bin/env python3
"""Independent R1 raw PDF-Vector verification for the 2 PDF-Vector L1 papers in ADV-16."""
import json, math, os, re, urllib.request
import fitz  # PyMuPDF

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
out = {}

# --- Paper [1]: 10.1038/s41467-026-78361-8 (PMC13731645) ---
p1 = os.path.join(RAW, "01_10.1038_s41467-026-78361-8", "PMC13731645.pdf")
res1 = {"doi": "10.1038/s41467-026-78361-8", "pdf_exists": os.path.exists(p1), "matches": []}
if os.path.exists(p1):
    doc = fitz.open(p1)
    res1["pages"] = len(doc)
    # Collect vector polyline curves with >= 20 points across pages
    def norm_curve(pts):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        dx, dy = max(xs) - min(xs), max(ys) - min(ys)
        if dx < 5 or dy < 3:
            return None
        return [((x - min(xs)) / dx, (y - min(ys)) / dy) for x, y in pts]

    curves = []
    for pno in range(len(doc)):
        page = doc[pno]
        for dr in page.get_drawings():
            col = dr.get("color")
            if not col:
                continue
            pts = []
            for it in dr.get("items", []):
                if it[0] == "l":
                    if not pts:
                        pts.append((it[1].x, it[1].y))
                    pts.append((it[2].x, it[2].y))
            if len(pts) >= 40:
                nc = norm_curve(pts)
                if nc is not None:
                    curves.append({
                        "page": pno + 1,
                        "n": len(pts),
                        "color": tuple(round(c, 2) for c in col),
                        "rect": tuple(round(v, 1) for v in dr["rect"]),
                        "nc": nc,
                    })
    res1["total_long_polylines"] = len(curves)
    # Compare cross-color identical normalized curves (same n, max L_inf err < 1e-3)
    by_n = {}
    for c in curves:
        by_n.setdefault(c["n"], []).append(c)
    for n, grp in sorted(by_n.items()):
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                a, b = grp[i], grp[j]
                if a["color"] == b["color"] and a["page"] == b["page"]:
                    continue
                err = max(max(abs(a["nc"][k][0] - b["nc"][k][0]), abs(a["nc"][k][1] - b["nc"][k][1])) for k in range(n))
                if err < 5e-3:
                    res1["matches"].append({
                        "n_vertices": n,
                        "max_norm_err": round(err, 7),
                        "curve_a": {k: v for k, v in a.items() if k != "nc"},
                        "curve_b": {k: v for k, v in b.items() if k != "nc"},
                    })
    doc.close()
out["10.1038/s41467-026-78361-8"] = res1
print("Paper 1 matches:", len(res1["matches"]))
for m in res1["matches"][:10]:
    print(" ", m)

# --- Paper [2]: 10.1038/s41467-022-34253-1 (PMC9630274) ---
p2 = os.path.join(RAW, "02_10.1038_s41467-022-34253-1", "PMC9630274.pdf")
res2 = {"doi": "10.1038/s41467-022-34253-1", "pdf_exists": os.path.exists(p2)}
if os.path.exists(p2):
    doc = fitz.open(p2)
    res2["pages"] = len(doc)
    # Check page 7 text and red strokes/paths (Fig 3i)
    if len(doc) >= 7:
        pg = doc[6]
        res2["p7_text_mentions_fig3i"] = bool(re.search(r"\b3i\b|\bi\b", pg.get_text(), re.I))
        red_paths = []
        for dr in pg.get_drawings():
            col = dr.get("color") or dr.get("fill")
            if col and len(col) == 3 and col[0] > 0.7 and col[1] < 0.35 and col[2] < 0.35:
                if dr["rect"].width > 10 or dr["rect"].height > 10:
                    red_paths.append({"n_items": len(dr.get("items", [])), "rect": tuple(round(v, 1) for v in dr["rect"]), "col": tuple(round(c, 2) for c in col)})
        res2["p7_red_paths_count"] = len(red_paths)
        res2["p7_red_paths_sample"] = red_paths[:10]
    doc.close()
out["10.1038/s41467-022-34253-1"] = res2
print("Paper 2 p7:", {k: v for k, v in res2.items() if k != "p7_red_paths_sample"})

# Also grab paper 2 Source Data from nature.com HTML if not yet downloaded
d2 = os.path.join(RAW, "02_10.1038_s41467-022-34253-1")
try:
    req = urllib.request.Request("https://www.nature.com/articles/s41467-022-34253-1", headers={"User-Agent": "Mozilla/5.0"})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="ignore")
    sd_links = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\']+\.(?:xlsx|xls|zip)', html)))
    out["10.1038/s41467-022-34253-1"]["nature_sd_links"] = sd_links
    for u in sd_links:
        fn = os.path.basename(u)
        dest = os.path.join(d2, fn)
        if not os.path.exists(dest):
            req2 = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req2, timeout=30).read()
            open(dest, "wb").write(data)
            print("  Downloaded P2 SD:", fn, len(data))
except Exception as e:
    out["10.1038/s41467-022-34253-1"]["nature_sd_err"] = str(e)[:120]

with open(os.path.join(BASE, "adv16_pdfvec_verify.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("Saved adv16_pdfvec_verify.json")
