#!/usr/bin/env python3
"""ADV-16 Step 3: Deep OOXML & Numeric Forensic Audit across ALL downloaded raw Excel workbooks on R1.
Enforces ALL 8 Adversarial-Review Hardened Guardrails (SKILL.md Section 5):
- Separate workbook_total_formulas vs target_sheet/range formulas (Rule #2)
- Verbatim row/column header extraction (Rule #3)
- Precision-aware midpoint & rounding tolerance (Rule #5)
- Partial-group fixed-delta sensitivity >= 70% (Rule #7)
"""
import json, math, os, re, zipfile
from collections import Counter, defaultdict
import openpyxl

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
RAW = os.path.join(BASE, "raw")
BIB = json.load(open(os.path.join(BASE, "adv16_bib_lock.json"), encoding="utf-8"))
FULL_ROWS = json.load(open(os.path.join(BASE, "adv16_full_verified_rows.json"), encoding="utf-8"))

def ooxml_meta(path):
    res = {"workbook_total_formulas": 0, "per_sheet_formulas": {}, "comments": [], "creator": "", "lastModifiedBy": ""}
    try:
        with zipfile.ZipFile(path, "r") as z:
            names = z.namelist()
            if "docProps/core.xml" in names:
                cxml = z.read("docProps/core.xml").decode("utf-8", errors="ignore")
                for tag in ("creator", "lastModifiedBy"):
                    m = re.search(rf"<[^:>]*:?{tag}[^>]*>(.*?)</", cxml, re.S)
                    if m:
                        res[tag] = m.group(1).strip()[:100]
            for n in names:
                if "comments" in n.lower() and n.endswith(".xml"):
                    txt = z.read(n).decode("utf-8", errors="ignore")
                    ts = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S) if x.strip()]
                    res["comments"].extend(ts[:10])
            # Sheet map
            smap = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                wb_xml = z.read("xl/workbook.xml").decode("utf-8", errors="ignore")
                rel_xml = z.read("xl/_rels/workbook.xml.rels").decode("utf-8", errors="ignore")
                rels = {}
                for m in re.finditer(r'Id="([^"]+)"[^>]*Target="([^"]+)"', rel_xml):
                    rels[m.group(1)] = m.group(2).lstrip("/")
                for m in re.finditer(r'Target="([^"]+)"[^>]*Id="([^"]+)"', rel_xml):
                    rels[m.group(2)] = m.group(1).lstrip("/")
                for m in re.finditer(r'<sheet\s+[^>]*name="([^"]+)"[^>]*r:id="([^"]+)"', wb_xml):
                    tgt = rels.get(m.group(2), "")
                    if tgt and not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    smap[tgt] = m.group(1)
            tot = 0
            for n in sorted(names):
                if re.match(r"^xl/worksheets/sheet\d+\.xml$", n):
                    sxml = z.read(n).decode("utf-8", errors="ignore")
                    fm = re.findall(r"<f(?:\s[^>]*)?>([^<]*)</f>", sxml)
                    fs = len(re.findall(r"<f(?:\s[^>]*)?/>", sxml))
                    c = len(fm) + fs
                    tot += c
                    sn = smap.get(n, os.path.basename(n))
                    res["per_sheet_formulas"][sn] = {"count": c, "sample": [x for x in fm if x.strip()][:5]}
            res["workbook_total_formulas"] = tot
    except Exception as e:
        res["error"] = str(e)[:100]
    return res

def n_decimals(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return 0
    if not math.isfinite(v):
        return 0
    s = f"{v:.10f}".rstrip("0")
    if "." in s:
        return len(s.split(".")[1])
    return 0

def scan_workbook_anomalies(path):
    """Lightweight deterministic scan returning top reproducible hits + verbatim headers."""
    meta = ooxml_meta(path)
    out = {
        "file": os.path.basename(path),
        "size": os.path.getsize(path),
        "workbook_total_formulas": meta["workbook_total_formulas"],
        "sheets_with_formulas": {k: v["count"] for k, v in meta["per_sheet_formulas"].items() if v["count"] > 0},
        "formula_samples": {k: v["sample"] for k, v in meta["per_sheet_formulas"].items() if v["sample"]},
        "creator": meta["creator"],
        "lastModifiedBy": meta["lastModifiedBy"],
        "comments": meta["comments"][:5],
        "sheet_names": list(meta["per_sheet_formulas"].keys()),
        "exact_col_dups": [],
        "offset_col_pairs": [],
        "ratio_col_pairs": [],
        "midpoints": [],
        "dup_rows": [],
    }
    try:
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    except Exception as e:
        out["load_err"] = str(e)[:80]
        return out

    col_sigs = {}  # sig -> (sheet, col_idx, header, vals)
    for sn in wb.sheetnames[:80]:  # cap giant 200-sheet workbooks
        ws = wb[sn]
        rows = []
        try:
            for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
                rows.append(row)
                if r_i >= 400:
                    break
        except Exception:
            continue
        if not rows:
            continue
        max_c = min(max((len(r) for r in rows), default=0), 60)

        # Duplicate exact rows (for clinical tables / qPCR row clones)
        seen_r = {}
        for r_i, r in enumerate(rows):
            nums = [x for x in r if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)]
            if len(nums) >= 4:
                has_dec = any(n_decimals(x) >= 3 for x in nums)
                key = tuple(round(x, 8) for x in nums[:10])
                if key in seen_r and (has_dec or len(nums) >= 6):
                    hdr0 = str(r[0])[:40] if r and r[0] is not None else ""
                    prev_i, prev_h = seen_r[key]
                    if len(out["dup_rows"]) < 8:
                        out["dup_rows"].append({"sheet": sn, "rows": [prev_i, r_i + 1], "labels": [prev_h, hdr0], "sample": list(key[:5])})
                else:
                    hdr0 = str(r[0])[:40] if r and r[0] is not None else ""
                    seen_r[key] = (r_i + 1, hdr0)

        # Extract numeric column vectors (with verbatim header!)
        cols = []
        for c_i in range(max_c):
            hdr = ""
            vals = []
            for r_i, r in enumerate(rows):
                v = r[c_i] if c_i < len(r) else None
                if r_i < 4 and isinstance(v, str) and v.strip():
                    hdr = (hdr + " | " + v.strip()).strip(" |")[:60]
                if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                    vals.append((r_i + 1, float(v)))
            if len(vals) >= 3:
                cols.append((c_i + 1, hdr, vals))
                # Check exact multi-decimal column signature across sheets too
                sig_vals = tuple(round(v, 6) for _, v in vals[:12])
                if len(sig_vals) >= 4 and any(n_decimals(v) >= 3 for _, v in vals[:12]):
                    if sig_vals in col_sigs:
                        prev = col_sigs[sig_vals]
                        if len(out["exact_col_dups"]) < 10 and (prev[0] != sn or prev[1] != c_i + 1):
                            out["exact_col_dups"].append({
                                "a": {"sheet": prev[0], "col": prev[1], "hdr": prev[2]},
                                "b": {"sheet": sn, "col": c_i + 1, "hdr": hdr},
                                "n": len(sig_vals),
                                "sample": list(sig_vals[:5]),
                            })
                    else:
                        col_sigs[sig_vals] = (sn, c_i + 1, hdr)

        # Pairwise within-sheet offset (partial >=70%, >=4 decimals preserved) & constant ratio
        for i in range(len(cols)):
            c1, h1, v1 = cols[i]
            m1 = {r: v for r, v in v1}
            for j in range(i + 1, len(cols)):
                c2, h2, v2 = cols[j]
                m2 = {r: v for r, v in v2}
                common = sorted(set(m1) & set(m2))
                if len(common) < 4:
                    continue
                diffs = [round(m2[r] - m1[r], 6) for r in common]
                if all(abs(d) < 1e-9 for d in diffs):
                    if any(n_decimals(m1[r]) >= 3 for r in common) and len(out["exact_col_dups"]) < 10:
                        out["exact_col_dups"].append({
                            "a": {"sheet": sn, "col": c1, "hdr": h1},
                            "b": {"sheet": sn, "col": c2, "hdr": h2},
                            "n": len(common),
                            "sample": [round(m1[r], 6) for r in common[:5]],
                        })
                    continue
                # Offset tail-lock (partial >=70%)
                dc = Counter(diffs)
                top_d, top_cnt = dc.most_common(1)[0]
                if top_cnt >= max(4, int(math.ceil(0.7 * len(common)))) and abs(top_d) > 1e-5:
                    if any(n_decimals(m1[r]) >= 3 for r in common) and len(out["offset_col_pairs"]) < 6:
                        out["offset_col_pairs"].append({
                            "sheet": sn, "cols": [c1, c2], "hdrs": [h1, h2],
                            "delta": top_d, "matched": f"{top_cnt}/{len(common)}",
                            "sample_a": [round(m1[r], 6) for r in common[:4]],
                            "sample_b": [round(m2[r], 6) for r in common[:4]],
                        })
                # Constant ratio
                ratios = [round(m2[r] / m1[r], 5) for r in common if abs(m1[r]) > 1e-9]
                if len(ratios) >= 4:
                    rc = Counter(ratios)
                    top_r, r_cnt = rc.most_common(1)[0]
                    if r_cnt >= max(4, int(math.ceil(0.8 * len(ratios)))) and abs(top_r - 1.0) > 1e-4 and abs(top_r) > 1e-4:
                        # exclude trivial small integer ratios? still log if non-trivial decimals
                        if any(n_decimals(m1[r]) >= 3 for r in common) and top_r not in (0.5, 2.0, 10.0, 100.0, 1000.0) and len(out["ratio_col_pairs"]) < 6:
                            out["ratio_col_pairs"].append({
                                "sheet": sn, "cols": [c1, c2], "hdrs": [h1, h2],
                                "ratio": top_r, "matched": f"{r_cnt}/{len(ratios)}",
                            })

        # Symmetric midpoints (for triplicates per row, precision-aware)
        mp_hits = 0
        mp_examples = []
        for r_i, r in enumerate(rows):
            for c_i in range(len(r) - 2):
                a, b, c = r[c_i], r[c_i + 1], r[c_i + 2]
                if all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in (a, b, c)):
                    if a == b == c or (a == 0 and b == 0 and c == 0):
                        continue
                    svals = sorted([a, b, c])
                    if svals[2] - svals[0] > 1e-4 and abs((svals[0] + svals[2]) / 2.0 - svals[1]) < 1e-6:
                        if any(n_decimals(x) >= 2 for x in svals):
                            mp_hits += 1
                            if len(mp_examples) < 3:
                                mp_examples.append({"row": r_i + 1, "vals": [round(x, 6) for x in (a, b, c)]})
        if mp_hits >= 4 and len(out["midpoints"]) < 5:
            out["midpoints"].append({"sheet": sn, "count": mp_hits, "examples": mp_examples})

    wb.close()
    return out

summary = []
for rec in BIB:
    idx = rec["idx"]
    doi = rec["doi"]
    pdir = os.path.join(RAW, f"{idx:02d}_{re.sub(r'[^a-zA-Z0-9._-]+', '_', doi)[:50]}")
    xlsx_files = []
    if os.path.isdir(pdir):
        for root, _, files in os.walk(pdir):
            if "__MACOSX" in root:
                continue
            for fn in sorted(files):
                if fn.lower().endswith(".xlsx") and not fn.startswith("._") and not fn.startswith("~$"):
                    xlsx_files.append(os.path.join(root, fn))
    wbs = []
    for fp in xlsx_files[:15]:  # cap per paper for speed
        wbs.append(scan_workbook_anomalies(fp))
    summary.append({
        "idx": idx,
        "doi": doi,
        "api_pmid": rec.get("api_pmid"),
        "api_pmcid": rec.get("api_pmcid"),
        "live_status": rec.get("live_status"),
        "n_xlsx_found": len(xlsx_files),
        "workbooks": wbs,
    })
    has_sig = sum(len(w["exact_col_dups"]) + len(w["offset_col_pairs"]) + len(w["ratio_col_pairs"]) + len(w["midpoints"]) + len(w["dup_rows"]) for w in wbs)
    tot_f = sum(w["workbook_total_formulas"] for w in wbs)
    print(f"[{idx:2d}] {doi:28s} | xlsx={len(xlsx_files):2d} | tot_f={tot_f:4d} | sig_hits={has_sig:3d}", flush=True)

with open(os.path.join(BASE, "adv16_deep_audit.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
print("DONE adv16_r1_deep_audit.py")
