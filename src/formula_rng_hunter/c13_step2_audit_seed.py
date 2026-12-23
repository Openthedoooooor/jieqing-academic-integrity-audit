#!/usr/bin/env python3
"""
Team C13 Step 2:
  1. Fix ESM regex & verify COMPLETE MOESM1..N list on Nature HTML for 10.1038/s43587-025-01028-4;
     download any missing .xlsx/.xls/.csv/.tsv into seed_pmc12823430/.
  2. Fetch exact full text / summary of the 2 prior errata of grant 82325017:
     - 10.1038/s41421-025-00782-4 (Cell Discovery 2025, correcting 10.1038/s41421-024-00706-8)
     - 10.1038/s41593-026-02356-3 (Nature Neuroscience 2026, correcting 10.1038/s41593-025-02137-4)
  3. Run COMPLETE full-paper forensic audit on ALL MOESM*.xlsx of PMC12823430:
     - excel_formula_rng_hunter.py (F1-F6, vertical + horizontal)
     - vector_excel/excel_forensics.py (if importable/callable)
     - Ultra-thorough within-sheet AND cross-sheet/cross-workbook horizontal & vertical
       exact-clone, constant-offset, and constant-ratio block detector
     - Full docProps provenance audit across all workbooks of PMC12823430
"""
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl
import requests

sys.path.insert(0, "/home/auditor/10T3/paper_audit/formula_rng_hunter")
import excel_formula_rng_hunter as hunter

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C13_hust_82325017")
SEED_DIR = OUT_DIR / "seed_pmc12823430"
SEED_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
}

def fetch_all_esm_for_article(article_slug: str):
    url = f"https://www.nature.com/articles/{article_slug}"
    r = requests.get(url, headers=HEADERS, timeout=45)
    r.raise_for_status()
    html = r.text
    # Proper whitespace exclusion!
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', html)))
    items = []
    for u in urls:
        fname = u.split("/")[-1]
        m = re.search(r"MOESM(\d+)", fname)
        moesm_num = int(m.group(1)) if m else 999
        idx = html.find(u)
        ctx = ""
        if idx != -1:
            sub = html[max(0, idx - 350): min(len(html), idx + 350)]
            ctx = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", sub)).strip()[:240]
        items.append({"moesm_num": moesm_num, "filename": fname, "url": u, "context": ctx})
    items.sort(key=lambda x: (x["moesm_num"], x["filename"]))
    return items

def fetch_correction_text(article_slug: str):
    url = f"https://www.nature.com/articles/{article_slug}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=45)
        html = r.text
        title_m = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
        title = re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else ""
        # Extract main article body
        body_m = re.search(r'<div[^>]*class="[^"]*c-article-body[^"]*"[^>]*>(.*?)</div>\s*</section>', html, re.S)
        if not body_m:
            body_m = re.search(r'<section[^>]*data-title="[^"]*"[^>]*>(.*?)</section>', html, re.S)
        body = ""
        if body_m:
            body = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_m.group(1))).strip()
        else:
            # Fallback: grab paragraphs inside main
            ps = re.findall(r"<p[^>]*>(.*?)</p>", html, re.S)
            clean_ps = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p)).strip() for p in ps]
            clean_ps = [p for p in clean_ps if len(p) > 40 and not p.startswith("Thank you for visiting")]
            body = " | ".join(clean_ps[:8])
        return {"url": url, "status": r.status_code, "title": title, "body": body[:2500]}
    except Exception as e:
        return {"url": url, "error": str(e)}

def extract_docprops(xlsx_path: Path):
    info = {}
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            for member in ("docProps/core.xml", "docProps/app.xml"):
                if member in zf.namelist():
                    root = ET.fromstring(zf.read(member))
                    for el in root.iter():
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            info[f"{member.split('/')[-1]}:{tag}"] = el.text.strip()
    except Exception as e:
        info["error"] = str(e)
    return info

def parse_sheet_matrix(ws, max_rows=500, max_cols=100):
    """Returns 2D list of raw values (capped)."""
    rows = []
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=max_rows, max_col=max_cols, values_only=True), start=1):
        rows.append(list(row))
    return rows

def is_float_val(v):
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return math.isfinite(float(v))
    return False

def is_trivial_sequence(arr):
    """True if arr is constant, linear arithmetic progression (step 0, 1, 2, 0.5, etc.), or monotonic index."""
    if len(arr) < 4:
        return True
    if np.nanstd(arr) < 1e-9:
        return True
    diffs = np.diff(arr)
    if np.nanstd(diffs) < 1e-6:
        return True
    # Strict monotonic integer or simple grid
    if np.all(diffs >= 0) or np.all(diffs <= 0):
        # Allow monotonic biological curves ONLY if non-linear and high decimal precision
        frac_non_int = np.mean(np.abs(arr - np.round(arr)) > 1e-4)
        if frac_non_int < 0.3:
            return True
    return False

def scan_workbook_deep_blocks(xlsx_path: Path):
    """
    Deep within-sheet AND cross-sheet exact-clone / constant-offset / constant-ratio scanner
    for both horizontal rows and vertical columns.
    Returns (sheet_summaries, within_hits, extracted_vectors_for_cross_matching).
    """
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    sheet_summaries = []
    within_hits = []
    vectors = []  # (file, sheet, orient, idx, label, vals_array, col_or_row_positions)

    for sname in wb.sheetnames:
        ws = wb[sname]
        mat = parse_sheet_matrix(ws, max_rows=500, max_cols=100)
        nrows = len(mat)
        ncols = max((len(r) for r in mat), default=0)
        sheet_summaries.append({"sheet": sname, "nrows": nrows, "ncols": ncols})

        # 1. Extract horizontal numeric rows (length >= 6)
        row_vecs = []
        for r_i, row in enumerate(mat):
            pos_vals = [(c_i, float(v)) for c_i, v in enumerate(row) if is_float_val(v)]
            if len(pos_vals) < 6:
                continue
            vals = np.array([v for _, v in pos_vals], dtype=float)
            if is_trivial_sequence(vals):
                continue
            # Label from first non-numeric string cell(s) in row
            lbl_parts = [str(v).strip() for v in row[:5] if isinstance(v, str) and v.strip()]
            label = " | ".join(lbl_parts[:2])[:50]
            pos_dict = {c_i: v for c_i, v in pos_vals}
            row_vecs.append((r_i + 1, label, pos_dict))
            vectors.append((xlsx_path.name, sname, "ROW", r_i + 1, label, pos_vals))

        # Compare all row pairs within this sheet
        for i in range(len(row_vecs)):
            r1, lbl1, d1 = row_vecs[i]
            for j in range(i + 1, len(row_vecs)):
                r2, lbl2, d2 = row_vecs[j]
                common_c = sorted(set(d1.keys()) & set(d2.keys()))
                if len(common_c) < 6:
                    continue
                v1 = np.array([d1[c] for c in common_c], dtype=float)
                v2 = np.array([d2[c] for c in common_c], dtype=float)
                if is_trivial_sequence(v1) or is_trivial_sequence(v2):
                    continue
                # Skip if both are pure integers with small range (e.g. counts 0..10) unless len >= 10
                non_int1 = np.mean(np.abs(v1 - np.round(v1)) > 1e-4)
                non_int2 = np.mean(np.abs(v2 - np.round(v2)) > 1e-4)
                if non_int1 < 0.25 and non_int2 < 0.25 and len(common_c) < 10:
                    continue
                if np.std(v1) < 1e-6 or np.std(v2) < 1e-6:
                    continue

                # Check constant offset: diff = v2 - v1
                diffs = np.round(v2 - v1, 5)
                cnt = Counter(diffs)
                mode_d, mode_n = cnt.most_common(1)[0]
                frac = mode_n / len(common_c)
                if mode_n >= 6 and frac >= 0.72:
                    # Also check if unique values in v1 is >= 5 (not binary/constant)
                    if len(set(np.round(v1, 4))) >= 5:
                        kind = "ROW_EXACT_CLONE" if abs(mode_d) < 1e-6 else "ROW_CONST_OFFSET"
                        within_hits.append({
                            "file": xlsx_path.name,
                            "sheet": sname,
                            "kind": kind,
                            "pair": f"Row {r1} ({lbl1}) vs Row {r2} ({lbl2})",
                            "n_common": len(common_c),
                            "n_match": mode_n,
                            "frac": round(frac, 4),
                            "delta": float(mode_d),
                            "v1_sample": [round(x, 4) for x in v1[:8]],
                            "v2_sample": [round(x, 4) for x in v2[:8]],
                        })
                        continue

                # Check constant multiplicative ratio: v2 / v1
                nz = np.abs(v1) > 1e-6
                if np.sum(nz) >= 6:
                    ratios = np.round(v2[nz] / v1[nz], 5)
                    rcnt = Counter(ratios)
                    mode_r, r_n = rcnt.most_common(1)[0]
                    rfrac = r_n / int(np.sum(nz))
                    if r_n >= 6 and rfrac >= 0.80 and abs(mode_r - 1.0) > 1e-4 and abs(mode_r) > 1e-4:
                        if len(set(np.round(v1[nz], 4))) >= 5:
                            within_hits.append({
                                "file": xlsx_path.name,
                                "sheet": sname,
                                "kind": "ROW_CONST_RATIO",
                                "pair": f"Row {r1} ({lbl1}) vs Row {r2} ({lbl2})",
                                "n_common": int(np.sum(nz)),
                                "n_match": r_n,
                                "frac": round(rfrac, 4),
                                "ratio": float(mode_r),
                                "v1_sample": [round(x, 4) for x in v1[:8]],
                                "v2_sample": [round(x, 4) for x in v2[:8]],
                            })

        # 2. Extract vertical numeric columns (length >= 6)
        col_vecs = []
        for c_i in range(ncols):
            pos_vals = []
            lbl_parts = []
            for r_i, row in enumerate(mat):
                if c_i < len(row):
                    v = row[c_i]
                    if is_float_val(v):
                        pos_vals.append((r_i, float(v)))
                    elif r_i < 5 and isinstance(v, str) and v.strip():
                        lbl_parts.append(v.strip())
            if len(pos_vals) < 6:
                continue
            vals = np.array([v for _, v in pos_vals], dtype=float)
            if is_trivial_sequence(vals):
                continue
            label = " | ".join(lbl_parts[:2])[:50]
            pos_dict = {r_i: v for r_i, v in pos_vals}
            col_vecs.append((c_i + 1, label, pos_dict))
            vectors.append((xlsx_path.name, sname, "COL", c_i + 1, label, pos_vals))

        # Compare all column pairs within this sheet
        for i in range(len(col_vecs)):
            c1, lbl1, d1 = col_vecs[i]
            for j in range(i + 1, len(col_vecs)):
                c2, lbl2, d2 = col_vecs[j]
                common_r = sorted(set(d1.keys()) & set(d2.keys()))
                if len(common_r) < 6:
                    continue
                v1 = np.array([d1[r] for r in common_r], dtype=float)
                v2 = np.array([d2[r] for r in common_r], dtype=float)
                if is_trivial_sequence(v1) or is_trivial_sequence(v2):
                    continue
                non_int1 = np.mean(np.abs(v1 - np.round(v1)) > 1e-4)
                non_int2 = np.mean(np.abs(v2 - np.round(v2)) > 1e-4)
                if non_int1 < 0.25 and non_int2 < 0.25 and len(common_r) < 10:
                    continue
                if np.std(v1) < 1e-6 or np.std(v2) < 1e-6:
                    continue

                diffs = np.round(v2 - v1, 5)
                cnt = Counter(diffs)
                mode_d, mode_n = cnt.most_common(1)[0]
                frac = mode_n / len(common_r)
                if mode_n >= 6 and frac >= 0.72 and len(set(np.round(v1, 4))) >= 5:
                    kind = "COL_EXACT_CLONE" if abs(mode_d) < 1e-6 else "COL_CONST_OFFSET"
                    within_hits.append({
                        "file": xlsx_path.name,
                        "sheet": sname,
                        "kind": kind,
                        "pair": f"Col {c1} ({lbl1}) vs Col {c2} ({lbl2})",
                        "n_common": len(common_r),
                        "n_match": mode_n,
                        "frac": round(frac, 4),
                        "delta": float(mode_d),
                        "v1_sample": [round(x, 4) for x in v1[:8]],
                        "v2_sample": [round(x, 4) for x in v2[:8]],
                    })
                    continue

                nz = np.abs(v1) > 1e-6
                if np.sum(nz) >= 6:
                    ratios = np.round(v2[nz] / v1[nz], 5)
                    rcnt = Counter(ratios)
                    mode_r, r_n = rcnt.most_common(1)[0]
                    rfrac = r_n / int(np.sum(nz))
                    if r_n >= 6 and rfrac >= 0.80 and abs(mode_r - 1.0) > 1e-4 and abs(mode_r) > 1e-4:
                        if len(set(np.round(v1[nz], 4))) >= 5:
                            within_hits.append({
                                "file": xlsx_path.name,
                                "sheet": sname,
                                "kind": "COL_CONST_RATIO",
                                "pair": f"Col {c1} ({lbl1}) vs Col {c2} ({lbl2})",
                                "n_common": int(np.sum(nz)),
                                "n_match": r_n,
                                "frac": round(rfrac, 4),
                                "ratio": float(mode_r),
                                "v1_sample": [round(x, 4) for x in v1[:8]],
                                "v2_sample": [round(x, 4) for x in v2[:8]],
                            })

    wb.close()
    return sheet_summaries, within_hits, vectors

def cross_sheet_match(all_vectors):
    """
    Find exact-clone or constant-offset numeric vectors across DIFFERENT sheets or DIFFERENT workbooks
    within PMC12823430 using first-difference signature hashing (translation-invariant!).
    """
    # Hash contiguous 6-element first-difference windows (rounded to 3 decimals)
    index = defaultdict(list)
    for vid, (fname, sname, orient, idx, label, pos_vals) in enumerate(all_vectors):
        vals = [v for _, v in pos_vals]
        if len(vals) < 6:
            continue
        arr = np.array(vals, dtype=float)
        # Skip mostly integer short vectors
        if np.mean(np.abs(arr - np.round(arr)) > 1e-4) < 0.35 and len(vals) < 10:
            continue
        # Only take contiguous windows of 6
        for start in range(0, min(len(vals) - 5, 30)):
            w = arr[start:start + 6]
            if len(set(np.round(w, 3))) < 5:
                continue
            d = tuple(np.round(np.diff(w), 3))
            # Ignore flat or strictly constant-step windows
            if len(set(d)) < 4:
                continue
            index[d].append((vid, start))

    cross_hits = []
    seen_pairs = set()
    for d, occs in index.items():
        if len(occs) < 2 or len(occs) > 40:
            continue
        for i in range(len(occs)):
            vid1, st1 = occs[i]
            f1, s1, o1, idx1, l1, pv1 = all_vectors[vid1]
            for j in range(i + 1, len(occs)):
                vid2, st2 = occs[j]
                f2, s2, o2, idx2, l2, pv2 = all_vectors[vid2]
                if f1 == f2 and s1 == s2:
                    continue  # already handled in within-sheet
                pkey = tuple(sorted([(f1, s1, o1, idx1), (f2, s2, o2, idx2)]))
                if pkey in seen_pairs:
                    continue
                seen_pairs.add(pkey)
                w1 = np.array([v for _, v in pv1[st1:st1 + 6]])
                w2 = np.array([v for _, v in pv2[st2:st2 + 6]])
                deltas = np.round(w2 - w1, 4)
                if np.std(deltas) < 2e-3:
                    delta_val = float(np.median(deltas))
                    # Check full overlap length starting at st1, st2
                    max_k = min(len(pv1) - st1, len(pv2) - st2)
                    a1 = np.array([v for _, v in pv1[st1:st1 + max_k]])
                    a2 = np.array([v for _, v in pv2[st2:st2 + max_k]])
                    n_match = int(np.sum(np.abs((a2 - a1) - delta_val) < 2e-3))
                    cross_hits.append({
                        "kind": "CROSS_SHEET_EXACT" if abs(delta_val) < 1e-4 else "CROSS_SHEET_OFFSET",
                        "src1": f"{f1} :: {s1} :: {o1} {idx1} ({l1})",
                        "src2": f"{f2} :: {s2} :: {o2} {idx2} ({l2})",
                        "n_match": n_match,
                        "n_compared": max_k,
                        "delta": round(delta_val, 5),
                        "w1": [round(x, 4) for x in w1],
                        "w2": [round(x, 4) for x in w2],
                    })
    return cross_hits

def main():
    print("[1/4] Fetching COMPLETE MOESM list for 10.1038/s43587-025-01028-4...")
    esm_items = fetch_all_esm_for_article("s43587-025-01028-4")
    print(f"  Total ESM links found: {len(esm_items)}")
    existing_wave1 = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/wave1_papers/PMC12823430/suppl")
    for item in esm_items:
        fn = item["filename"]
        print(f"    MOESM{item['moesm_num']:2d} | {fn} | {item['context'][:95]}")
        if fn.lower().endswith((".xlsx", ".xls", ".xlsm", ".csv", ".tsv")):
            dst = SEED_DIR / fn
            src = existing_wave1 / fn
            if not dst.exists():
                if src.exists() and src.stat().st_size > 1000:
                    shutil.copy2(src, dst)
                    item["status"] = "copied_wave1"
                else:
                    print(f"      -> Downloading NEW spreadsheet {fn} ...")
                    rr = requests.get(item["url"], headers=HEADERS, timeout=60)
                    rr.raise_for_status()
                    dst.write_bytes(rr.content)
                    item["status"] = "downloaded_new"
            else:
                item["status"] = "present"

    print("\n[2/4] Fetching exact texts of the 2 prior errata of NSFC Jieqing 82325017...")
    err1 = fetch_correction_text("s41421-025-00782-4")
    err2 = fetch_correction_text("s41593-026-02356-3")
    print("  Erratum 1 (Cell Discov 2025):", err1.get("title"), "|", err1.get("body", "")[:350])
    print("  Erratum 2 (Nat Neurosci 2026):", err2.get("title"), "|", err2.get("body", "")[:350])

    print("\n[3/4] Running FULL-PAPER forensic audit across ALL PMC12823430 spreadsheets...")
    xlsx_files = sorted(SEED_DIR.glob("*.xls*"))
    print(f"  Total spreadsheets in seed_pmc12823430/: {len(xlsx_files)}")

    per_file_audit = []
    all_within_hits = []
    all_vectors = []
    all_hunter_findings = []

    for xp in xlsx_files:
        dp = extract_docprops(xp)
        h_res = hunter.scan_file(str(xp))
        h_findings = h_res.get("findings", [])
        l12 = [f for f in h_findings if f.get("severity") in ("L1_SMOKING_GUN", "L2_NEEDS_INSPECTION")]
        sheets, whits, vecs = scan_workbook_deep_blocks(xp)
        all_within_hits.extend(whits)
        all_vectors.extend(vecs)
        all_hunter_findings.extend(l12)
        per_file_audit.append({
            "file": xp.name,
            "size": xp.stat().st_size,
            "docprops": dp,
            "sheets": sheets,
            "hunter_stats": h_res.get("stats", {}),
            "hunter_l12_count": len(l12),
            "hunter_l12": l12,
            "deep_within_hits_count": len(whits),
            "deep_within_hits": whits,
        })
        print(f"  {xp.name}: {len(sheets)} sheets | formulas={h_res.get('stats', {}).get('formulas_total', 0)} | hunter_L1/L2={len(l12)} | deep_within={len(whits)} | creator={dp.get('core.xml:creator')} | mod={dp.get('core.xml:modified')}")

    print("\n[4/4] Running cross-sheet & cross-workbook numeric block matching across ALL PMC12823430 sheets...")
    cross_hits = cross_sheet_match(all_vectors)
    print(f"  Total cross-sheet/cross-workbook hits: {len(cross_hits)}")

    # Also test vector_excel/excel_forensics.py interface via subprocess on seed_pmc12823430
    ve_script = Path("/home/auditor/10T3/paper_audit/vector_excel/excel_forensics.py")
    ve_help = ""
    if ve_script.exists():
        p = subprocess.run(
            ["/home/auditor/10T3/paper_audit/formula_rng_hunter/venv/bin/python", str(ve_script), "--help"],
            capture_output=True, text=True, timeout=15
        )
        ve_help = (p.stdout + "\n" + p.stderr)[:1200]

    report = {
        "seed_doi": "10.1038/s43587-025-01028-4",
        "seed_pmcid": "PMC12823430",
        "esm_items": esm_items,
        "prior_errata_82325017": {"erratum_1_cell_discov": err1, "erratum_2_nat_neurosci": err2},
        "total_xlsx_audited": len(xlsx_files),
        "per_file_audit": per_file_audit,
        "total_deep_within_hits": len(all_within_hits),
        "cross_sheet_hits_count": len(cross_hits),
        "cross_sheet_hits": cross_hits,
        "vector_excel_help": ve_help,
    }
    out_json = OUT_DIR / "step2_seed_full_audit.json"
    out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {out_json}")

    print("\n================ ALL DEEP WITHIN-SHEET HITS IN PMC12823430 ================")
    by_sheet = defaultdict(list)
    for h in all_within_hits:
        by_sheet[(h["file"], h["sheet"])].append(h)
    for (fn, sh), lst in sorted(by_sheet.items()):
        print(f"\n--- {fn} :: {sh} ({len(lst)} hits) ---")
        for h in lst[:15]:
            extra = f"delta={h['delta']}" if "delta" in h else f"ratio={h.get('ratio')}"
            print(f"  [{h['kind']}] {h['pair']} | match={h['n_match']}/{h['n_common']} ({h['frac']}) | {extra}")
            print(f"     v1={h['v1_sample']}  v2={h['v2_sample']}")
        if len(lst) > 15:
            print(f"  ... (+{len(lst) - 15} more in this sheet)")

    print("\n================ ALL HUNTER L1/L2 FINDINGS IN PMC12823430 ================")
    for f in all_hunter_findings:
        print(f"  [{f['severity']}][{f['detector']}] {Path(f['file']).name} :: {f['sheet']} :: {f['location']} | {f['summary']}")

    print("\n================ CROSS-SHEET / CROSS-WORKBOOK HITS IN PMC12823430 ================")
    for ch in cross_hits[:40]:
        print(f"  [{ch['kind']}] {ch['src1']}  <==>  {ch['src2']} | match={ch['n_match']}/{ch['n_compared']} delta={ch['delta']}")
        print(f"     w1={ch['w1']}  w2={ch['w2']}")

    print("\n================ vector_excel/excel_forensics.py --help ================")
    print(ve_help[:600])

if __name__ == "__main__":
    main()
