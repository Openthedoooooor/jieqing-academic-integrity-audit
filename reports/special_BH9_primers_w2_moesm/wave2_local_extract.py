import fitz, os, re, json, zipfile, math, collections
import xml.etree.ElementTree as ET
import openpyxl

base = r"d:\coding\论文审查\data\bohuang_campus_downloads\wave2_browser"
outdir = r"d:\coding\论文审查\reports\special_BH9_primers_w2_moesm"
os.makedirs(outdir, exist_ok=True)

# 1. Extract text from 4 Wave-2 PDFs
pdf_summary = {}
extracted_oligos = []
for fn in ["mmc1_4.pdf", "mmc3_1.pdf", "mmc1_5.pdf", "mmc2_1.pdf"]:
    p = os.path.join(base, fn)
    doc = fitz.open(p)
    pages_txt = []
    oligo_pages = []
    n_seqs_total = 0
    for i, pg in enumerate(doc):
        txt = pg.get_text("text")
        pages_txt.append(txt)
        seqs = re.findall(r"\b[ACGTUacgtu]{15,65}\b", txt)
        # also catch spaced sequences like 5'-GAT CCA ...-3'
        spaced = re.findall(r"5['′’]?\s*[-–—]?\s*([ACGTUacgtu\s]{16,80}?)\s*[-–—]?\s*3['′’]", txt)
        if seqs or spaced or any(k in txt.lower() for k in ["primer", "shrna", "sirna", "sgrna", "oligo", "key resources", "cell line", "table s", "table 1", "patient", "cohort", "ic50", "survival"]):
            oligo_pages.append({"page": i+1, "n_seqs": len(seqs), "n_spaced": len(spaced), "preview": re.sub(r"\s+", " ", txt[:220])})
        for s in seqs:
            su = s.upper().replace("U", "T")
            if len(set(su)) >= 3:
                n_seqs_total += 1
                idx = txt.find(s)
                ctx = re.sub(r"\s+", " ", txt[max(0, idx-120):min(len(txt), idx+len(s)+120)])
                extracted_oligos.append({"file": fn, "page": i+1, "seq": su, "raw": s, "ctx": ctx})
        for sp in spaced:
            clean = re.sub(r"\s+", "", sp).upper().replace("U", "T")
            if 15 <= len(clean) <= 65 and set(clean) <= set("ACGT") and len(set(clean)) >= 3:
                if not any(x["seq"] == clean and x["file"] == fn and x["page"] == i+1 for x in extracted_oligos):
                    n_seqs_total += 1
                    idx = txt.find(sp)
                    ctx = re.sub(r"\s+", " ", txt[max(0, idx-120):min(len(txt), idx+len(sp)+120)])
                    extracted_oligos.append({"file": fn, "page": i+1, "seq": clean, "raw": sp, "ctx": ctx})
    with open(os.path.join(outdir, f"wave2_{fn}.txt"), "w", encoding="utf-8") as f:
        for i, t in enumerate(pages_txt):
            f.write(f"\n=== PAGE {i+1} ===\n{t}")
    pdf_summary[fn] = {
        "n_pages": len(doc),
        "meta": doc.metadata,
        "text_len": sum(len(t) for t in pages_txt),
        "n_oligo_or_table_pages": len(oligo_pages),
        "n_seqs_extracted": n_seqs_total,
        "pages": oligo_pages[:40]
    }
    print(f"[PDF] {fn}: {len(doc)} pages, {sum(len(t) for t in pages_txt)} chars, {n_seqs_total} seqs, {len(oligo_pages)} table/oligo pages")
    for op in oligo_pages[:15]:
        print(f"   p{op['page']} (seqs={op['n_seqs']}, spaced={op['n_spaced']}): {op['preview'][:110]}")

with open(os.path.join(outdir, "wave2_pdf_summary.json"), "w", encoding="utf-8") as f:
    json.dump(pdf_summary, f, indent=2, ensure_ascii=False)
with open(os.path.join(outdir, "wave2_extracted_oligos.json"), "w", encoding="utf-8") as f:
    json.dump(extracted_oligos, f, indent=2, ensure_ascii=False)

# 2. Full 12-detector OOXML forensic battery on mmc2_2.xlsx
xp = os.path.join(base, "mmc2_2.xlsx")
print(f"\n=== OOXML FORENSIC BATTERY: {xp} ===")
xlsx_report = {"file": "mmc2_2.xlsx", "core_xml": {}, "app_xml": {}, "sheets": []}
with zipfile.ZipFile(xp, "r") as z:
    names = z.namelist()
    xlsx_report["zip_entries"] = names
    for meta_name in ["docProps/core.xml", "docProps/app.xml"]:
        if meta_name in names:
            raw = z.read(meta_name).decode("utf-8", errors="replace")
            xlsx_report[meta_name.split("/")[1].replace(".xml", "_xml")] = raw
            print(f"[{meta_name}] {raw[:500]}")
    # Count raw <f> tags across all worksheets
    f_total = 0
    for n in names:
        if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
            data = z.read(n).decode("utf-8", errors="replace")
            f_cnt = len(re.findall(r"<f[\s>]", data))
            f_total += f_cnt
            print(f"  {n}: {f_cnt} <f> formula tags, {len(data)} bytes")
    xlsx_report["total_formula_tags"] = f_total

wb = openpyxl.load_workbook(xp, data_only=True)
wb_f = openpyxl.load_workbook(xp, data_only=False)
for sname in wb.sheetnames:
    ws = wb[sname]
    ws_f = wb_f[sname]
    rows = list(ws.iter_rows(values_only=True))
    n_num = 0
    n_str = 0
    n_form = 0
    last_digits = collections.Counter()
    decimals = collections.Counter()
    col_vals = collections.defaultdict(list)
    tail_locks = []
    for r_idx, row in enumerate(rows, 1):
        for c_idx, val in enumerate(row, 1):
            fval = ws_f.cell(r_idx, c_idx).value
            if isinstance(fval, str) and fval.startswith("="):
                n_form += 1
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                n_num += 1
                s = f"{val:.10g}"
                if "." in s:
                    dec = s.split(".")[1]
                    decimals[len(dec)] += 1
                    last_digits[dec[-1]] += 1
                col_vals[c_idx].append((r_idx, val))
            elif isinstance(val, str) and val.strip():
                n_str += 1
    # Check column clones / exact duplicates / midpoints
    col_sigs = {}
    dup_cols = []
    for c_idx, vals in col_vals.items():
        if len(vals) >= 4:
            sig = tuple(round(v, 8) for _, v in vals)
            if sig in col_sigs:
                dup_cols.append((col_sigs[sig], c_idx, len(vals)))
            else:
                col_sigs[sig] = c_idx
    # Check repeated identical floats (>=3 times in same col if high precision)
    rep_vals = []
    for c_idx, vals in col_vals.items():
        cnt = collections.Counter(round(v, 6) for _, v in vals if isinstance(v, float) and "." in f"{v:.8g}" and len(f"{v:.8g}".split(".")[1]) >= 2)
        for v, c in cnt.items():
            if c >= 4:
                rep_vals.append({"col": c_idx, "val": v, "count": c})
    # Check midpoint triplets
    header = [str(x)[:40] if x is not None else "" for x in (rows[0] if rows else [])]
    sinfo = {
        "sheet": sname,
        "dims": f"{ws.max_row}x{ws.max_column}",
        "header_preview": header[:12],
        "n_num": n_num,
        "n_str": n_str,
        "n_formulas": n_form,
        "decimal_len_dist": dict(sorted(decimals.items())),
        "last_digit_dist": dict(sorted(last_digits.items())),
        "dup_cols": dup_cols,
        "rep_vals_top10": sorted(rep_vals, key=lambda x: -x["count"])[:10],
    }
    xlsx_report["sheets"].append(sinfo)
    print(f"[SHEET] {sname} ({sinfo['dims']}): num={n_num}, str={n_str}, form={n_form}, dup_cols={len(dup_cols)}, rep_vals={len(rep_vals)}")
    print(f"   header: {header[:8]}")
    if dup_cols:
        print(f"   DUP_COLS: {dup_cols}")
    if rep_vals:
        print(f"   REP_VALS: {sinfo['rep_vals_top10'][:5]}")

with open(os.path.join(outdir, "wave2_mmc2_2_ooxml.json"), "w", encoding="utf-8") as f:
    json.dump(xlsx_report, f, indent=2, ensure_ascii=False)
print("DONE wave2_local_extract.py")
