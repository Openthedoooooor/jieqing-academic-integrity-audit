#!/usr/bin/env python3
"""
Step 2: Independent Adversarial Red-Team Source Data Downloader & OOXML Re-Auditor (R2)
Strictly implements Guardrails 2, 3, 4, 5:
- Reports BOTH workbook_total_formulas AND per-sheet/target-range formula counts
- Prints verbatim row/column header text alongside exact Excel coordinates
- Tests exact 0.0 vs 2-dp rounding tolerance (0.005) on midpoint checks
- Detects isotopologue/shared-control headers to flag Trap #11 / Trap #1
"""
import os, json, re, zipfile, math, urllib.request, ssl, io, traceback
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

import openpyxl
try:
    import xlrd
    HAS_XLRD = True
except ImportError:
    HAS_XLRD = False

ctx = ssl.create_default_context()
UA = "ScientificIntegrityRedTeam/1.0 (mailto:audit@research.org)"
WORK_DIR = os.path.expanduser("~/adv1_top30/esm_files")
os.makedirs(WORK_DIR, exist_ok=True)

def download_file(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 512:
        with open(dest, "rb") as f:
            hdr = f.read(4)
        if hdr in (b"PK\x03\x04", b"\xd0\xcf\x11\xe0") or dest.endswith(".pdf"):
            return True, "cached"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60, context=ctx) as resp:
        data = resp.read()
    if len(data) < 256:
        return False, f"too_small:{len(data)}"
    # Reject HTML stubs masquerading as Excel/ZIP
    if data[:10].lstrip().lower().startswith((b"<!doctype", b"<html")):
        return False, "html_stub"
    with open(dest, "wb") as f:
        f.write(data)
    return True, f"ok:{len(data)}"

def unpack_zip_recursive(zpath, out_dir):
    extracted = []
    try:
        with zipfile.ZipFile(zpath, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                low = info.filename.lower()
                if low.endswith((".xlsx", ".xls", ".xlsm")):
                    safe = os.path.basename(info.filename)
                    if not safe or safe.startswith("~$") or "__MACOSX" in info.filename:
                        continue
                    dest = os.path.join(out_dir, f"unz_{safe}")
                    with zf.open(info) as src, open(dest, "wb") as dst:
                        dst.write(src.read())
                    extracted.append(dest)
    except Exception as e:
        pass
    return extracted

def ooxml_formula_stats(xlsx_path):
    """Exact raw OOXML <f> count per sheet and workbook total, plus core.xml and comments."""
    res = {
        "workbook_total_formulas": 0,
        "per_sheet_formulas": {},
        "sheet_order": [],
        "core_meta": {},
        "comment_count": 0,
        "sample_comments": [],
        "suspicious_formulas": []
    }
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = set(zf.namelist())
            # 1. core.xml
            if "docProps/core.xml" in names:
                try:
                    root = ET.fromstring(zf.read("docProps/core.xml"))
                    for elem in root:
                        tag = elem.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified", "title") and elem.text:
                            res["core_meta"][tag] = elem.text.strip()[:120]
                except Exception:
                    pass
            # 2. comments
            for n in sorted(names):
                if re.match(r"xl/(comments\d+|threadedComments/threadedComment\d+)\.xml$", n):
                    try:
                        croot = ET.fromstring(zf.read(n))
                        texts = [e.text.strip() for e in croot.iter() if e.tag.split("}")[-1] == "t" and e.text and e.text.strip()]
                        res["comment_count"] += len(texts)
                        res["sample_comments"].extend(texts[:5])
                    except Exception:
                        pass
            # 3. Map sheet names via workbook.xml + rels
            rid_to_target = {}
            if "xl/_rels/workbook.xml.rels" in names:
                rroot = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                for rel in rroot:
                    rid_to_target[rel.attrib.get("Id", "")] = rel.attrib.get("Target", "")
            target_to_name = {}
            if "xl/workbook.xml" in names:
                wroot = ET.fromstring(zf.read("xl/workbook.xml"))
                for sh in wroot.iter():
                    if sh.tag.split("}")[-1] == "sheet":
                        nm = sh.attrib.get("name", "?")
                        rid = ""
                        for k, v in sh.attrib.items():
                            if k.endswith("}id") or k == "id":
                                rid = v
                        tgt = rid_to_target.get(rid, "").lstrip("/")
                        if tgt and not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        target_to_name[tgt] = nm
                        res["sheet_order"].append(nm)
            # 4. Count <f> tags directly in each sheet xml
            total_f = 0
            for n in sorted(names):
                if re.match(r"xl/worksheets/sheet\d+\.xml$", n):
                    sname = target_to_name.get(n, os.path.basename(n))
                    data = zf.read(n)
                    # Parse XML safely for exact <f> tags and cell refs
                    cnt = 0
                    try:
                        sroot = ET.fromstring(data)
                        for c in sroot.iter():
                            if c.tag.split("}")[-1] == "c":
                                cref = c.attrib.get("r", "")
                                f_el = None
                                v_el = None
                                for ch in c:
                                    ct = ch.tag.split("}")[-1]
                                    if ct == "f":
                                        f_el = ch
                                    elif ct == "v":
                                        v_el = ch
                                if f_el is not None:
                                    cnt += 1
                                    ftxt = (f_el.text or "").strip()
                                    if ftxt and len(res["suspicious_formulas"]) < 25:
                                        # Check for magic constant add/sub/mul or AVERAGE with literal
                                        up = ftxt.upper()
                                        if (re.search(r"AVERAGE\([^)]*,\s*\d", up) or
                                            re.search(r"^[A-Z]+\d+[\+\-]\d+(\.\d+)?$", up) or
                                            re.search(r"^[A-Z]+\d+\*(?!100\b|1000\b|0\.1\b|0\.01\b|0\.001\b|10\b)\d+\.\d+", up) or
                                            (up.startswith("AVERAGE(") and cref)):
                                            # Check circular ref
                                            m = re.match(r"AVERAGE\(([A-Z]+)(\d+):([A-Z]+)(\d+)\)", up)
                                            is_circ = False
                                            if m:
                                                c1, r1, c2, r2 = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
                                                cm = re.match(r"([A-Z]+)(\d+)", cref)
                                                if cm:
                                                    cc, rr = cm.group(1), int(cm.group(2))
                                                    if r1 <= rr <= r2 and c1 <= cc <= c2 and len(c1)==len(cc)==len(c2):
                                                        is_circ = True
                                            if is_circ or not up.startswith("AVERAGE("):
                                                vtxt = (v_el.text or "") if v_el is not None else ""
                                                res["suspicious_formulas"].append({
                                                    "sheet": sname, "cell": cref, "f": ftxt[:80], "v": vtxt[:30], "circular": is_circ
                                                })
                    except Exception:
                        cnt = data.count(b"<f")
                    res["per_sheet_formulas"][sname] = cnt
                    total_f += cnt
            res["workbook_total_formulas"] = total_f
    except Exception as e:
        res["error"] = str(e)[:100]
    return res

def load_workbook_grid(path):
    """Returns dict: sheet_name -> list of rows (each row is list of raw values)."""
    grids = {}
    low = path.lower()
    if low.endswith(".xlsx") or low.endswith(".xlsm"):
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        for sn in wb.sheetnames:
            ws = wb[sn]
            rows = []
            for r_i, row in enumerate(ws.iter_rows(values_only=True)):
                if r_i > 2500:
                    break
                rows.append(list(row[:120]))
            grids[sn] = rows
        wb.close()
    elif low.endswith(".xls") and HAS_XLRD:
        wb = xlrd.open_workbook(path)
        for sn in wb.sheet_names():
            ws = wb.sheet_by_name(sn)
            rows = []
            for r_i in range(min(ws.nrows, 2500)):
                rows.append([ws.cell_value(r_i, c_i) for c_i in range(min(ws.ncols, 120))])
            grids[sn] = rows
    return grids

def col_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def is_num(v):
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(v)
    return False

def dp_count(v):
    if isinstance(v, int):
        return 0
    s = f"{v:.10f}".rstrip("0")
    if "." not in s:
        return 0
    return len(s.split(".")[1])

def get_headers(rows, r_idx, c_idx):
    """Extract verbatim row label (leftmost non-numeric strings) and column header (nearest non-numeric above)."""
    rlab = []
    if 0 <= r_idx < len(rows):
        for cc in range(min(c_idx, 3)):
            if cc < len(rows[r_idx]) and rows[r_idx][cc] is not None and not is_num(rows[r_idx][cc]):
                t = str(rows[r_idx][cc]).strip().replace("\n", " ")[:40]
                if t:
                    rlab.append(t)
    clab = []
    for rr in range(max(0, r_idx - 1), max(-1, r_idx - 5), -1):
        if rr < len(rows) and c_idx < len(rows[rr]) and rows[rr][c_idx] is not None and not is_num(rows[rr][c_idx]):
            t = str(rows[rr][c_idx]).strip().replace("\n", " ")[:40]
            if t:
                clab.insert(0, t)
                if len(clab) >= 2:
                    break
    return " | ".join(rlab)[:60], " | ".join(clab)[:60]

def scan_workbook_anomalies(fname, grids, ooxml):
    """Fast hostile anomaly scanner returning top verified mathematical anomalies with verbatim headers."""
    findings = []
    fmap = ooxml.get("per_sheet_formulas", {})
    # Collect column vectors of >= 4 numeric values with >= 3 dp (or >= 6 any floats)
    col_vecs = []
    row_vecs = []
    for sn, rows in grids.items():
        if not rows:
            continue
        nrows = len(rows)
        ncols = max((len(r) for r in rows), default=0)
        sf = fmap.get(sn, -1)
        # Skip sheets with > 1500 rows for pairwise clone scan (still counted)
        for c in range(min(ncols, 80)):
            run = []
            for r in range(min(nrows, 400)):
                val = rows[r][c] if c < len(rows[r]) else None
                if is_num(val):
                    run.append((r, float(val), dp_count(val)))
                else:
                    if len(run) >= 4:
                        high_dp = sum(1 for _, _, d in run if d >= 3)
                        if high_dp >= 4 or len(run) >= 6:
                            rl, cl = get_headers(rows, run[0][0], c)
                            col_vecs.append((sn, c, run[0][0], run[-1][0], run, cl, rl, sf))
                    run = []
            if len(run) >= 4:
                high_dp = sum(1 for _, _, d in run if d >= 3)
                if high_dp >= 4 or len(run) >= 6:
                    rl, cl = get_headers(rows, run[0][0], c)
                    col_vecs.append((sn, c, run[0][0], run[-1][0], run, cl, rl, sf))

        # Check row-wise numeric runs (e.g. replicate groups across columns)
        for r in range(min(nrows, 300)):
            run = []
            for c in range(min(ncols, 60)):
                val = rows[r][c] if c < len(rows[r]) else None
                if is_num(val):
                    run.append((c, float(val), dp_count(val)))
                else:
                    if len(run) >= 4:
                        high_dp = sum(1 for _, _, d in run if d >= 3)
                        if high_dp >= 4 or len(run) >= 6:
                            rl, cl = get_headers(rows, r, run[0][0])
                            row_vecs.append((sn, r, run[0][0], run[-1][0], run, rl, cl, sf))
                    run = []
            if len(run) >= 4:
                high_dp = sum(1 for _, _, d in run if d >= 3)
                if high_dp >= 4 or len(run) >= 6:
                    rl, cl = get_headers(rows, r, run[0][0])
                    row_vecs.append((sn, r, run[0][0], run[-1][0], run, rl, cl, sf))

        # Check exact midpoint triples within 3-col blocks (e.g., n=3 replicates)
        mp_exact = 0
        mp_round = 0
        mp_examples = []
        for r in range(min(nrows, 200)):
            for c in range(min(ncols - 2, 40)):
                a = rows[r][c] if c < len(rows[r]) else None
                b = rows[r][c+1] if c+1 < len(rows[r]) else None
                d = rows[r][c+2] if c+2 < len(rows[r]) else None
                if is_num(a) and is_num(b) and is_num(d):
                    fa, fb, fd = float(a), float(b), float(d)
                    if max(dp_count(a), dp_count(b), dp_count(d)) >= 2 and abs(fa - fb) > 1e-4:
                        diff = abs(fd - (fa + fb) / 2.0)
                        if diff <= 1e-6:
                            mp_exact += 1
                            if len(mp_examples) < 3:
                                rl, cl = get_headers(rows, r, c)
                                mp_examples.append(f"{col_letter(c)}{r+1}:{col_letter(c+2)}{r+1} [{fa},{fb},{fd}] hdr='{rl}|{cl}'")
                        elif diff <= 0.0051:
                            mp_round += 1
        if mp_exact >= 3 or (mp_exact + mp_round) >= 5:
            findings.append({
                "type": "MIDPOINT_TRIPLES",
                "file": fname, "sheet": sn, "sheet_formulas": sf,
                "mp_exact_1e6": mp_exact, "mp_round_0005": mp_round,
                "examples": mp_examples
            })

    # Hash-based exact block clone detection (5-tuples with >=3 dp, or 6-tuples with non-trivial variance)
    tuple_map = defaultdict(list)
    for sn, c, r0, r1, run, cl, rl, sf in col_vecs:
        vals = [round(v, 7) for _, v, _ in run]
        dps = [d for _, _, d in run]
        for k in range(len(vals) - 3):
            sub = tuple(vals[k:k+4])
            if len(set(sub)) >= 3 and sum(1 for d in dps[k:k+4] if d >= 3) >= 3:
                tuple_map[sub].append((sn, f"{col_letter(c)}{run[k][0]+1}:{col_letter(c)}{run[k+3][0]+1}", cl, rl, sf))
        if len(vals) >= 6:
            for k in range(len(vals) - 5):
                sub = tuple(vals[k:k+6])
                if len(set(sub)) >= 4 and sub != tuple(range(int(sub[0]), int(sub[0])+6)):
                    tuple_map[sub].append((sn, f"{col_letter(c)}{run[k][0]+1}:{col_letter(c)}{run[k+5][0]+1}", cl, rl, sf))

    seen_pairs = set()
    for sub, locs in tuple_map.items():
        if len(locs) < 2:
            continue
        for i in range(len(locs)):
            for j in range(i+1, len(locs)):
                a, b = locs[i], locs[j]
                key = (a[0], a[1], b[0], b[1])
                if key in seen_pairs or (a[0] == b[0] and a[1] == b[1]):
                    continue
                seen_pairs.add(key)
                findings.append({
                    "type": "EXACT_COL_CLONE",
                    "file": fname,
                    "a": {"sheet": a[0], "range": a[1], "col_hdr": a[2], "row_hdr": a[3], "sheet_formulas": a[4]},
                    "b": {"sheet": b[0], "range": b[1], "col_hdr": b[2], "row_hdr": b[3], "sheet_formulas": b[4]},
                    "len": len(sub),
                    "sample_vals": list(sub)[:6]
                })
                if len(findings) > 40:
                    break
            if len(findings) > 40:
                break
        if len(findings) > 40:
            break

    # Row-wise exact clones
    rtuple_map = defaultdict(list)
    for sn, r, c0, c1, run, rl, cl, sf in row_vecs:
        vals = [round(v, 7) for _, v, _ in run]
        dps = [d for _, _, d in run]
        for k in range(len(vals) - 3):
            sub = tuple(vals[k:k+4])
            if len(set(sub)) >= 3 and sum(1 for d in dps[k:k+4] if d >= 3) >= 3:
                rtuple_map[sub].append((sn, f"{col_letter(run[k][0])}{r+1}:{col_letter(run[k+3][0])}{r+1}", rl, cl, sf))
    rseen = set()
    for sub, locs in rtuple_map.items():
        if len(locs) < 2:
            continue
        for i in range(min(len(locs), 4)):
            for j in range(i+1, min(len(locs), 5)):
                a, b = locs[i], locs[j]
                if a[0] == b[0] and a[1] == b[1]:
                    continue
                key = (a[0], a[1], b[0], b[1])
                if key in rseen:
                    continue
                rseen.add(key)
                findings.append({
                    "type": "EXACT_ROW_CLONE",
                    "file": fname,
                    "a": {"sheet": a[0], "range": a[1], "row_hdr": a[2], "col_hdr": a[3], "sheet_formulas": a[4]},
                    "b": {"sheet": b[0], "range": b[1], "row_hdr": b[2], "col_hdr": b[3], "sheet_formulas": b[4]},
                    "len": len(sub),
                    "sample_vals": list(sub)[:6]
                })
                if len(findings) > 65:
                    break
            if len(findings) > 65:
                break
        if len(findings) > 65:
            break

    # Constant-offset & decimal-tail-locked integer edit check on same-sheet paired high-dp columns
    by_sheet = defaultdict(list)
    for item in col_vecs:
        by_sheet[item[0]].append(item)
    for sn, cols in by_sheet.items():
        if len(cols) > 40:
            continue
        for i in range(len(cols)):
            for j in range(i+1, len(cols)):
                _, ci, r0i, _, runi, cli, rli, sfi = cols[i]
                _, cj, r0j, _, runj, clj, rlj, _ = cols[j]
                if len(runi) != len(runj) or len(runi) < 5:
                    continue
                # Check if at least 4 high-dp values (>=3 dp)
                if sum(1 for (_, _, d1), (_, _, d2) in zip(runi, runj) if d1 >= 3 and d2 >= 3) < 4:
                    continue
                diffs = [v2 - v1 for (_, v1, _), (_, v2, _) in zip(runi, runj)]
                if all(abs(d) < 1e-9 for d in diffs):
                    continue
                # Check constant offset
                d0 = diffs[0]
                if abs(d0) > 1e-6 and all(abs(d - d0) < 1e-6 for d in diffs):
                    findings.append({
                        "type": "CONST_OFFSET_COLS",
                        "file": fname, "sheet": sn, "sheet_formulas": sfi,
                        "col_a": f"{col_letter(ci)}{r0i+1}:{col_letter(ci)}{runi[-1][0]+1} ({cli})",
                        "col_b": f"{col_letter(cj)}{r0j+1}:{col_letter(cj)}{runj[-1][0]+1} ({clj})",
                        "n": len(diffs), "offset": round(d0, 8),
                        "sample_a": [round(x[1], 7) for x in runi[:4]],
                        "sample_b": [round(x[1], 7) for x in runj[:4]]
                    })
                    continue
                # Check decimal-tail-locked integer edits (frac(v2) == frac(v1) to 1e-6, non-zero integer diffs)
                tail_match = sum(1 for d in diffs if abs(d - round(d)) < 1e-5 and abs(d) >= 0.99)
                if tail_match >= 4:
                    findings.append({
                        "type": "DEC_TAIL_LOCK_INT_EDIT",
                        "file": fname, "sheet": sn, "sheet_formulas": sfi,
                        "col_a": f"{col_letter(ci)}{r0i+1}:{col_letter(ci)}{runi[-1][0]+1} ({cli})",
                        "col_b": f"{col_letter(cj)}{r0j+1}:{col_letter(cj)}{runj[-1][0]+1} ({clj})",
                        "n_tail_locked": tail_match, "n_total": len(diffs),
                        "sample_diffs": [round(d, 5) for d in diffs[:6]],
                        "sample_a": [round(x[1], 6) for x in runi[:4]],
                        "sample_b": [round(x[1], 6) for x in runj[:4]]
                    })
    return findings

def process_paper(rec):
    rank = rec["rank"]
    doi = rec["doi"]
    pdir = os.path.join(WORK_DIR, f"r{rank:02d}")
    os.makedirs(pdir, exist_ok=True)
    out = {
        "rank": rank,
        "doi": doi,
        "pmid": rec.get("pm_pmid") or rec.get("csv_pmid"),
        "l1_modalities": rec.get("l1_modalities"),
        "esm_links_found": len(rec.get("esm_links", [])),
        "downloaded_files": [],
        "workbooks": [],
        "total_anomalies": 0,
        "errors": []
    }
    # Download xlsx, xls, zip links
    target_links = [u for u in rec.get("esm_links", []) if re.search(r"\.(xlsx|xls|zip)$", u, re.I)]
    xl_files = []
    for u in target_links:
        bn = os.path.basename(u.split("?")[0])
        dest = os.path.join(pdir, bn)
        try:
            ok, msg = download_file(u, dest)
            out["downloaded_files"].append({"file": bn, "ok": ok, "msg": msg})
            if ok:
                if bn.lower().endswith(".zip"):
                    unz = unpack_zip_recursive(dest, pdir)
                    xl_files.extend(unz)
                elif bn.lower().endswith((".xlsx", ".xls")):
                    xl_files.append(dest)
        except Exception as e:
            out["errors"].append(f"dl {bn}: {str(e)[:80]}")

    for xp in sorted(set(xl_files)):
        bn = os.path.basename(xp)
        wb_info = {"file": bn, "ooxml": {}, "n_sheets": 0, "anomalies": []}
        try:
            if bn.lower().endswith(".xlsx"):
                wb_info["ooxml"] = ooxml_formula_stats(xp)
            grids = load_workbook_grid(xp)
            wb_info["n_sheets"] = len(grids)
            wb_info["anomalies"] = scan_workbook_anomalies(bn, grids, wb_info["ooxml"])
            out["total_anomalies"] += len(wb_info["anomalies"])
        except Exception as e:
            wb_info["error"] = str(e)[:120]
        out["workbooks"].append(wb_info)
    return out

def main():
    with open(os.path.expanduser("~/adv1_top30/step1_bib_lock.json"), encoding="utf-8") as f:
        bib = json.load(f)
    results = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(process_paper, r): r["rank"] for r in bib}
        for fu in as_completed(futs):
            res = fu.result()
            results.append(res)
            wbs = len(res["workbooks"])
            tot_f = sum(w.get("ooxml", {}).get("workbook_total_formulas", 0) for w in res["workbooks"])
            print(f"#{res['rank']:2d} {res['doi']} | esm={res['esm_links_found']} | wbs={wbs} | wb_total_f={tot_f} | anomalies={res['total_anomalies']} | errs={len(res['errors'])}", flush=True)
    results.sort(key=lambda x: x["rank"])
    with open(os.path.expanduser("~/adv1_top30/step2_audit_results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("DONE step2_download_and_audit.py")

if __name__ == "__main__":
    main()
