import json, os, sys
import fitz  # PyMuPDF
import openpyxl
import numpy as np

os.makedirs("/home/auditor/rt_work/rt14", exist_ok=True)
out = {}

# --- Paper 1: 10.1038/s41467-026-78361-8 (PMC13731645.pdf) ---
pdf1 = "/home/auditor/adv16_non_nature_excel_pdfvec/raw/01_10.1038_s41467-026-78361-8/PMC13731645.pdf"
doc1 = fitz.open(pdf1)
p4 = doc1[3] # 0-indexed page 4

# Render full page 4 and crops of the two duplicated regions
pix1 = p4.get_pixmap(dpi=150)
pix1.save("/home/auditor/rt_work/rt14/p1_page4.png")

# Crop around y=220..320 (top curve region) and y=580..680 (bottom curve region)
clip_a = fitz.Rect(200, 180, 420, 320)
clip_b = fitz.Rect(200, 540, 420, 680)
p4.get_pixmap(dpi=250, clip=clip_a).save("/home/auditor/rt_work/rt14/p1_crop_top.png")
p4.get_pixmap(dpi=250, clip=clip_b).save("/home/auditor/rt_work/rt14/p1_crop_bot.png")

# Inspect vector paths in detail
drawings = p4.get_drawings()
long_paths = []
for d in drawings:
    pts = []
    for it in d["items"]:
        if it[0] == "l":
            if not pts:
                pts.append((it[1].x, it[1].y))
            pts.append((it[2].x, it[2].y))
        elif it[0] == "c":
            if not pts:
                pts.append((it[1].x, it[1].y))
            pts.append((it[4].x, it[4].y))
    if len(pts) >= 30:
        col = tuple(round(c, 3) for c in (d["color"] or ()))
        rect = tuple(round(v, 2) for v in d["rect"])
        long_paths.append({"n": len(pts), "color": col, "rect": rect, "pts": pts})

# Compare pairs with same n and different y
matches = []
for i in range(len(long_paths)):
    for j in range(i+1, len(long_paths)):
        a, b = long_paths[i], long_paths[j]
        if a["n"] == b["n"] and abs(a["rect"][1] - b["rect"][1]) > 50:
            pa = np.array(a["pts"])
            pb = np.array(b["pts"])
            dx = pb[:,0] - pa[:,0]
            dy = pb[:,1] - pa[:,1]
            # Check raw translation residual
            resid = float(np.max(np.hypot(dx - np.median(dx), dy - np.median(dy))))
            matches.append({
                "n": a["n"],
                "color_a": a["color"], "rect_a": a["rect"],
                "color_b": b["color"], "rect_b": b["rect"],
                "median_dx": round(float(np.median(dx)), 4),
                "median_dy": round(float(np.median(dy)), 4),
                "max_translation_resid_pt": round(resid, 6),
                "sample_a": [[round(x,2), round(y,2)] for x,y in a["pts"][:4]],
                "sample_b": [[round(x,2), round(y,2)] for x,y in b["pts"][:4]],
            })

# Extract text labels near those y regions and Fig 2 caption
p4_text = p4.get_text("text")
out["s41467-026-78361-8"] = {
    "pages": len(doc1),
    "page4_long_paths_ge30": len(long_paths),
    "exact_translation_matches": matches,
    "p4_text_excerpt": p4_text[:3000],
}

# Check Fig 2 legend for shared control/trace mention!
fig2_mentions = []
for pi in range(len(doc1)):
    t = doc1[pi].get_text("text")
    if "Fig. 2" in t and ("trace" in t.lower() or "current" in t.lower() or "control" in t.lower() or "d–" in t or "k," in t or "reuse" in t.lower() or "same" in t.lower()):
        fig2_mentions.append({"page": pi+1, "snippet": t[:2000]})
out["s41467-026-78361-8"]["fig2_pages"] = [m["page"] for m in fig2_mentions]
out["s41467-026-78361-8"]["page4_full_text"] = p4_text

# --- Paper 2: 10.1038/s41467-022-34253-1 (PMC9630274.pdf + MOESM6_ESM.xlsx) ---
pdf2 = "/home/auditor/adv16_non_nature_excel_pdfvec/raw/02_10.1038_s41467-022-34253-1/PMC9630274.pdf"
doc2 = fitz.open(pdf2)
p7 = doc2[6]
# Find which pages mention Fig. 3i and Fig. 5e
p_fig3 = []
p_fig5 = []
for pi in range(len(doc2)):
    t = doc2[pi].get_text("text")
    if "Fig. 3" in t:
        p_fig3.append(pi+1)
    if "Fig. 5" in t:
        p_fig5.append(pi+1)

# Render page 7 and check if PDF vector curve duplication actually exists in PMC9630274.pdf
all_p_long = []
for pi in range(len(doc2)):
    dr = doc2[pi].get_drawings()
    for d in dr:
        pts = []
        for it in d["items"]:
            if it[0] == "l":
                if not pts:
                    pts.append((it[1].x, it[1].y))
                pts.append((it[2].x, it[2].y))
            elif it[0] == "c":
                if not pts:
                    pts.append((it[1].x, it[1].y))
                pts.append((it[4].x, it[4].y))
        if len(pts) >= 40:
            all_p_long.append((pi+1, len(pts), tuple(round(v,1) for v in d["rect"]), tuple(round(c,2) for c in (d["color"] or ()))))

# Check MOESM6_ESM.xlsx for Fig 3i vs Fig 5e!
xlsx_path = "/home/auditor/adv16_non_nature_excel_pdfvec/raw/02_10.1038_s41467-022-34253-1/41467_2022_34253_MOESM6_ESM.xlsx"
wb_f = openpyxl.load_workbook(xlsx_path, data_only=False)
wb_v = openpyxl.load_workbook(xlsx_path, data_only=True)
sheets = wb_v.sheetnames

# Count formulas across workbook and in Fig 3i / Fig 5e
total_formulas = 0
sheet_info = {}
for sn in sheets:
    ws_f = wb_f[sn]
    ws_v = wb_v[sn]
    fcnt = 0
    for row in ws_f.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith("="):
                fcnt += 1
    total_formulas += fcnt
    sheet_info[sn] = {"rows": ws_v.max_row, "cols": ws_v.max_column, "formulas": fcnt}

# Dump Fig 3i and Fig 5e if present
fig3i_data = []
fig5e_data = []
for sn in sheets:
    if "3i" in sn.lower() or "fig 3i" in sn.lower() or sn.strip().lower() in ("fig. 3i", "fig 3i", "figure 3i"):
        ws_v = wb_v[sn]
        ws_f = wb_f[sn]
        fig3i_data.append({"sheet": sn, "values": [[ws_v.cell(r,c).value for c in range(1, min(ws_v.max_column+1, 20))] for r in range(1, min(ws_v.max_row+1, 30))], "formulas": [[ws_f.cell(r,c).value for c in range(1, min(ws_f.max_column+1, 20))] for r in range(1, min(ws_f.max_row+1, 30)) if any(isinstance(ws_f.cell(r,c).value, str) and ws_f.cell(r,c).value.startswith("=") for c in range(1, min(ws_f.max_column+1, 20)))]})
    if "5e" in sn.lower() or "fig 5e" in sn.lower() or sn.strip().lower() in ("fig. 5e", "fig 5e", "figure 5e"):
        ws_v = wb_v[sn]
        ws_f = wb_f[sn]
        fig5e_data.append({"sheet": sn, "values": [[ws_v.cell(r,c).value for c in range(1, min(ws_v.max_column+1, 20))] for r in range(1, min(ws_v.max_row+1, 30))], "formulas": [[ws_f.cell(r,c).value for c in range(1, min(ws_f.max_column+1, 20))] for r in range(1, min(ws_f.max_row+1, 30)) if any(isinstance(ws_f.cell(r,c).value, str) and ws_f.cell(r,c).value.startswith("=") for c in range(1, min(ws_f.max_column+1, 20)))]})

# Find page of Fig. 3i and Fig. 5e legends in PDF to check for legitimate shared control disclosure!
fig3_caption = ""
fig5_caption = ""
for pi in range(len(doc2)):
    t = doc2[pi].get_text("text")
    if "Fig. 3 |" in t or "Fig. 3|" in t:
        fig3_caption += f"\n--- PAGE {pi+1} ---\n" + t
        doc2[pi].get_pixmap(dpi=120).save(f"/home/auditor/rt_work/rt14/p2_fig3_p{pi+1}.png")
    if "Fig. 5 |" in t or "Fig. 5|" in t:
        fig5_caption += f"\n--- PAGE {pi+1} ---\n" + t
        doc2[pi].get_pixmap(dpi=120).save(f"/home/auditor/rt_work/rt14/p2_fig5_p{pi+1}.png")

out["s41467-022-34253-1"] = {
    "pages": len(doc2),
    "long_paths_ge40_count": len(all_p_long),
    "long_paths_sample": all_p_long[:20],
    "xlsx_total_formulas": total_formulas,
    "xlsx_sheets": sheet_info,
    "fig3i_data": fig3i_data,
    "fig5e_data": fig5e_data,
    "fig3_caption_excerpt": fig3_caption[:4000],
    "fig5_caption_excerpt": fig5_caption[:4000],
}

with open("/home/auditor/rt_work/rt14/pdfvec_check.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("DONE pdfvec_check.json")
