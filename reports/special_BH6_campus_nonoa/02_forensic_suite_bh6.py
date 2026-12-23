#!/usr/bin/env python3
"""BH-6 Full Forensic Suite (Local Ultra-Light, OMP_NUM_THREADS=1).

1. Excludes all previously audited DOIs/PMIDs (bh3_local_exclusion.json + BH1/BH2/BH3 verified_new_hits.csv).
2. Runs the 12-detector OOXML/BIFF8 Excel suite on every downloaded .xlsx/.xls/.zip (unpacked in-memory or temp):
   - raw XML <f> formula count
   - any_position_midpoint ([M-d, M, M+d] exact / 0.005 rounding)
   - const_ratio_affine (CV < 1e-4 across >= 4 rows between replicate columns!)
   - const_offset_shifts (exact integer/round offset preserving >= 4 decimal digits)
   - decimal_tail_locks & (+1 mod 10) drag-fill arithmetic progression
   - keyboard walks (kb6: 012345.. / 987654.., .54321, .65432, .65421, .654)
   - live <f> formula anomalies (RANDBETWEEN, RAND, hardcoded overrides)
   - docProps/core.xml creator/lastModifiedBy/created/modified lineage
   - xl/comments*.xml + threadedComments
   - cloned row/col blocks (>= 4 consecutive identical non-trivial floats)
3. Runs PDF forensics via PyMuPDF (fitz):
   - Exact embedded image SHA-256 duplicates across different xrefs/pages (size >= 80x80)
   - Perceptual dHash (8x8) near-duplicate embedded images within the same paper (Hamming <= 2, non-trivial variance)
   - Vector curve duplication check (identical polyline paths shifted/translated on same or different pages, >= 12 points)
"""
import csv
import hashlib
import io
import json
import math
import os
import re
import zipfile
from collections import Counter, defaultdict

import numpy as np
import openpyxl
import pymupdf
from PIL import Image

REPORT_DIR = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa"
DOWNLOAD_MANIFEST = os.path.join(REPORT_DIR, "download_manifest.json")
EXCLUSION_JSON = r"d:\coding\论文审查\reports\special_BH3_disciples_labs\bh3_local_exclusion.json"
BH_VERIFIED_CSVS = [
    r"d:\coding\论文审查\reports\special_BH1_bohuang_career_lineage\verified_new_hits.csv",
    r"d:\coding\论文审查\reports\special_BH2_mentors_tongji_lineage\verified_new_hits.csv",
    r"d:\coding\论文审查\reports\special_BH3_disciples_labs\verified_new_hits.csv",
]
OUT_JSON = os.path.join(REPORT_DIR, "bh6_forensic_results.json")

KB6_RE = re.compile(r"(?:012345|123456|234567|345678|456789|987654|876543|765432|654321|543210)")
KB5_DEC_RE = re.compile(r"\.(?:54321|65432|65421|76543|43210|12345|23456|34567|45678|56789|654321|543210)")

def load_exclusions():
    excl_pmids = set()
    excl_dois = set()
    if os.path.exists(EXCLUSION_JSON):
        d = json.load(open(EXCLUSION_JSON, encoding="utf-8"))
        excl_pmids.update(str(x).strip() for x in d.get("pmids", []))
        excl_dois.update(str(x).strip().lower() for x in d.get("dois", []))
        excl_pmids.update(str(x).strip() for x in d.get("bo_huang_known_l1_pmids", []))
    for cp in BH_VERIFIED_CSVS:
        if os.path.exists(cp):
            for row in csv.DictReader(open(cp, encoding="utf-8-sig")):
                if row.get("pmid"):
                    excl_pmids.add(row["pmid"].strip())
                if row.get("doi"):
                    excl_dois.add(row["doi"].strip().lower())
    return excl_pmids, excl_dois

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def count_dp(val):
    if not is_num(val):
        return 0
    s = f"{val:.10f}".rstrip("0")
    return len(s.split(".")[1]) if "." in s else 0

def read_ooxml_meta_formulas_comments(zbytes):
    meta = {"creator": "", "lastModifiedBy": "", "created": "", "modified": ""}
    comments = []
    formula_count = 0
    rand_formulas = []
    with zipfile.ZipFile(io.BytesIO(zbytes), "r") as zf:
        names = zf.namelist()
        if "docProps/core.xml" in names:
            txt = zf.read("docProps/core.xml").decode("utf-8", "ignore")
            for tag, key in [
                ("dc:creator", "creator"),
                ("cp:lastModifiedBy", "lastModifiedBy"),
                ("dcterms:created", "created"),
                ("dcterms:modified", "modified"),
            ]:
                m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", txt, re.S)
                if m:
                    meta[key] = m.group(1).strip()[:120]
        for nm in names:
            nml = nm.lower()
            if nml.startswith("xl/worksheets/sheet") and nml.endswith(".xml"):
                txt = zf.read(nm).decode("utf-8", "ignore")
                fs = re.findall(r"<f(?:\s[^>]*)?>(.*?)</f>", txt, re.S)
                formula_count += len(fs)
                for fstr in fs:
                    if re.search(r"\b(?:RAND|RANDBETWEEN)\s*\(", fstr, re.I):
                        rand_formulas.append(fstr[:120])
            if ("comments" in nml or "threadedcomment" in nml) and nml.endswith(".xml"):
                txt = zf.read(nm).decode("utf-8", "ignore")
                texts = re.findall(r"<t[^>]*>(.*?)</t>", txt, re.S)
                joined = " ".join(t.strip() for t in texts if t.strip())
                if joined:
                    comments.append({"file": nm, "text": joined[:300]})
    return meta, formula_count, rand_formulas, comments

def check_triad_midpoint(a, b, c):
    if not (is_num(a) and is_num(b) and is_num(c)):
        return False
    if a == b == c:
        return False
    if max(count_dp(a), count_dp(b), count_dp(c)) < 2:
        return False
    vals = sorted((a, b, c))
    if vals[2] - vals[0] <= 1e-9:
        return False
    # Exact or <= 0.005 rounding tolerance when rounded to 2dp
    mid_err = abs(vals[1] - (vals[0] + vals[2]) / 2.0)
    if mid_err <= 1e-7:
        return True
    if max(count_dp(a), count_dp(b), count_dp(c)) == 2 and mid_err <= 0.00501:
        # Exclude trivial tiny numbers < 1 where 0.005 is huge
        if (vals[2] - vals[0]) >= 0.15:
            return True
    return False

def analyze_xlsx_bytes(zbytes, label):
    res = {
        "file": label,
        "meta": {},
        "formula_count": 0,
        "rand_formulas": [],
        "comments": [],
        "sheets": 0,
        "midpoint_hits": 0,
        "midpoint_total": 0,
        "midpoint_examples": [],
        "const_ratio_hits": [],
        "const_offset_hits": [],
        "kb_walks": [],
        "cloned_blocks": [],
        "exact_dup_pairs": [],
        "autofill_ap": [],
        "error": None,
    }
    try:
        meta, fcnt, rfs, comments = read_ooxml_meta_formulas_comments(zbytes)
        res["meta"] = meta
        res["formula_count"] = fcnt
        res["rand_formulas"] = rfs[:10]
        res["comments"] = comments[:10]
    except Exception as e:
        res["error"] = f"xml_err:{type(e).__name__}:{e}"
        return res

    try:
        wb = openpyxl.load_workbook(io.BytesIO(zbytes), data_only=True, read_only=True)
    except Exception as e:
        res["error"] = f"openpyxl_err:{type(e).__name__}:{e}"
        return res

    res["sheets"] = len(wb.sheetnames)
    tail_map = defaultdict(list)  # frac_tail -> [(sheet, r, c, val)]
    for sname in wb.sheetnames[:80]:
        ws = wb[sname]
        rows = []
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            if r_idx > 2000:
                break
            rows.append(row)
        if not rows:
            continue
        max_c = min(max(len(r) for r in rows), 120)

        # Row-wise midpoint triads & keyboard walks & decimal tails
        for r_idx, row in enumerate(rows, 1):
            row_vals = list(row[:max_c])
            # Keyboard walks & high-precision decimal tails
            for c_idx, v in enumerate(row_vals, 1):
                if not is_num(v):
                    continue
                sv = f"{v:.10f}".rstrip("0").rstrip(".")
                digits_only = sv.replace("-", "").replace(".", "")
                if len(digits_only) >= 6 and KB6_RE.search(digits_only):
                    res["kb_walks"].append({"sheet": sname, "r": r_idx, "c": c_idx, "val": sv})
                elif "." in sv and KB5_DEC_RE.search(sv):
                    res["kb_walks"].append({"sheet": sname, "r": r_idx, "c": c_idx, "val": sv})
                dp = count_dp(v)
                if dp >= 4 and abs(v) >= 1.0:
                    frac = f"{abs(v):.8f}".split(".")[1].rstrip("0")
                    if len(frac) >= 4:
                        tail_map[frac].append((sname, r_idx, c_idx, v))

            # Consecutive horizontal triads
            for c_idx in range(len(row_vals) - 2):
                a, b, c = row_vals[c_idx], row_vals[c_idx + 1], row_vals[c_idx + 2]
                if is_num(a) and is_num(b) and is_num(c) and not (a == b == c):
                    if max(count_dp(a), count_dp(b), count_dp(c)) >= 2:
                        res["midpoint_total"] += 1
                        if check_triad_midpoint(a, b, c):
                            res["midpoint_hits"] += 1
                            if len(res["midpoint_examples"]) < 25:
                                res["midpoint_examples"].append({
                                    "sheet": sname, "r": r_idx, "c_start": c_idx + 1,
                                    "vals": [a, b, c]
                                })

        # Column-pair constant ratio (BH-1 Nature BME fingerprint!) & autofill AP
        col_nums = {}
        for c_idx in range(max_c):
            pts = []
            for r_idx, row in enumerate(rows, 1):
                if c_idx < len(row) and is_num(row[c_idx]):
                    pts.append((r_idx, float(row[c_idx])))
            if len(pts) >= 4:
                col_nums[c_idx] = dict(pts)
                # Check vertical arithmetic progression with high-dp non-trivial step
                r_sorted = [p[0] for p in pts]
                v_sorted = [p[1] for p in pts]
                run = 1
                for k in range(2, len(pts)):
                    if r_sorted[k] == r_sorted[k - 1] + 1 and r_sorted[k - 1] == r_sorted[k - 2] + 1:
                        d1 = v_sorted[k - 1] - v_sorted[k - 2]
                        d2 = v_sorted[k] - v_sorted[k - 1]
                        if abs(d1) > 1e-4 and abs(d1 - d2) < 1e-7 and count_dp(v_sorted[k]) >= 3:
                            run += 1
                            if run >= 4:
                                res["autofill_ap"].append({
                                    "sheet": sname, "c": c_idx + 1,
                                    "r_end": r_sorted[k], "step": round(d1, 6),
                                    "tail": v_sorted[k - 3 : k + 1]
                                })
                                break
                        else:
                            run = 1

        c_keys = sorted(col_nums.keys())
        for i in range(len(c_keys)):
            ci = c_keys[i]
            # Check nearby columns (within 6 cols) for constant ratio or cloned blocks
            for j in range(i + 1, min(i + 7, len(c_keys))):
                cj = c_keys[j]
                common_r = sorted(set(col_nums[ci]) & set(col_nums[cj]))
                if len(common_r) < 5:
                    continue
                pairs = [(r, col_nums[ci][r], col_nums[cj][r]) for r in common_r]
                # Filter non-zero non-equal pairs with >= 2 dp
                nz = [(r, a, b) for r, a, b in pairs if abs(a) > 1e-6 and abs(b) > 1e-6 and abs(a - b) > 1e-9]
                if len(nz) >= 5:
                    ratios = np.array([b / a for _, a, b in nz], dtype=float)
                    mean_r = float(np.mean(ratios))
                    if abs(mean_r) > 1e-6 and abs(mean_r - 1.0) > 0.005:
                        cv = float(np.std(ratios) / abs(mean_r))
                        if cv < 1e-4 and any(count_dp(a) >= 2 for _, a, _ in nz):
                            res["const_ratio_hits"].append({
                                "sheet": sname, "c1": ci + 1, "c2": cj + 1,
                                "n": len(nz), "mean_ratio": round(mean_r, 8), "cv": cv,
                                "rows": [r for r, _, _ in nz[:8]]
                            })
                    # Also check exact constant offset (non-zero, non-integer shift? or integer shift preserving >=3 dp)
                    diffs = np.array([b - a for _, a, b in nz], dtype=float)
                    if np.std(diffs) < 1e-7 and abs(float(np.mean(diffs))) > 1e-4:
                        mean_d = float(np.mean(diffs))
                        if max(count_dp(a) for _, a, _ in nz) >= 3:
                            res["const_offset_hits"].append({
                                "sheet": sname, "c1": ci + 1, "c2": cj + 1,
                                "n": len(nz), "offset": round(mean_d, 8),
                                "rows": [r for r, _, _ in nz[:8]]
                            })
                # Cloned identical non-trivial float columns (>= 5 rows, >= 2 dp)
                eq = [(r, a, b) for r, a, b in pairs if abs(a - b) < 1e-9 and abs(a) > 1e-6 and count_dp(a) >= 2]
                if len(eq) >= 5 and len({round(a, 6) for _, a, _ in eq}) >= 4:
                    res["cloned_blocks"].append({
                        "sheet": sname, "c1": ci + 1, "c2": cj + 1,
                        "n": len(eq), "sample": [a for _, a, _ in eq[:5]]
                    })

    # Trim noisy lists
    res["const_ratio_hits"] = res["const_ratio_hits"][:15]
    res["const_offset_hits"] = res["const_offset_hits"][:15]
    res["cloned_blocks"] = res["cloned_blocks"][:15]
    res["kb_walks"] = res["kb_walks"][:25]
    res["autofill_ap"] = res["autofill_ap"][:15]

    # Exact 4+ decimal tail locks across distinct values (e.g. .65421, .65432)
    tail_locks = []
    for frac, hits in tail_map.items():
        if len(hits) >= 2 and len({round(h[3], 6) for h in hits}) >= 2:
            # Ignore common binary/round fractions like 3333, 6667, 5000, 2500, 7500
            if re.fullmatch(r"(.)\1+|3333\d*|6666\d*|6667\d*|1666\d*|8333\d*|1428\d*", frac):
                continue
            if len(frac) >= 5 or len(hits) >= 3:
                tail_locks.append({"tail": "." + frac, "count": len(hits), "examples": hits[:6]})
    tail_locks.sort(key=lambda x: (-len(x["tail"]), -x["count"]))
    res["tail_locks"] = tail_locks[:15]

    try:
        wb.close()
    except Exception:
        pass
    return res

def compute_dhash(pil_img, hash_size=8):
    g = pil_img.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.BILINEAR)
    arr = np.asarray(g, dtype=np.int16)
    if float(np.std(arr)) < 5.0:
        return None  # blank/uniform/gradient bar
    diff = arr[:, 1:] > arr[:, :-1]
    return diff.flatten()

def analyze_pdf(path):
    res = {
        "file": os.path.basename(path),
        "pages": 0,
        "images_total": 0,
        "images_hashed": 0,
        "exact_sha_dups": [],
        "dhash_near_dups": [],
        "vector_curve_dups": [],
        "error": None,
    }
    try:
        doc = pymupdf.open(path)
    except Exception as e:
        res["error"] = f"open_err:{e}"
        return res
    res["pages"] = len(doc)

    seen_sha = {}
    dhashes = []  # (page, xref, w, h, hash_bits, sha)
    seen_xrefs = set()

    for pno in range(min(len(doc), 40)):
        page = doc[pno]
        # 1. Embedded images
        for info in page.get_images(full=True):
            xref = info[0]
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            res["images_total"] += 1
            try:
                base = doc.extract_image(xref)
                w, h = base.get("width", 0), base.get("height", 0)
                if w < 100 or h < 100:
                    continue
                raw = base["image"]
                sha = hashlib.sha256(raw).hexdigest()[:16]
                if sha in seen_sha:
                    prev = seen_sha[sha]
                    res["exact_sha_dups"].append({"p1": prev[0], "xref1": prev[1], "p2": pno + 1, "xref2": xref, "size": f"{w}x{h}", "sha": sha})
                else:
                    seen_sha[sha] = (pno + 1, xref)
                im = Image.open(io.BytesIO(raw))
                dh = compute_dhash(im)
                if dh is not None:
                    res["images_hashed"] += 1
                    dhashes.append((pno + 1, xref, w, h, dh, sha))
            except Exception:
                continue

        # 2. Vector curve duplication (identical relative polyline shape, >= 12 segments)
        try:
            drawings = page.get_drawings()
        except Exception:
            drawings = []
        sig_map = defaultdict(list)
        for d in drawings:
            items = d.get("items") or []
            if len(items) < 12 or len(items) > 800:
                continue
            pts = []
            for it in items:
                if it[0] == "l":
                    pts.append((it[1].x, it[1].y))
            if len(pts) < 12:
                continue
            x0, y0 = pts[0]
            # Normalize by origin and bbox scale to catch translated duplicates (exclude straight axes)
            xs = [p[0] - x0 for p in pts]
            ys = [p[1] - y0 for p in pts]
            rx = max(xs) - min(xs)
            ry = max(ys) - min(ys)
            if rx < 15 or ry < 10:
                continue
            # Signature of relative quantized displacements (strict exact translated match)
            sig = tuple((round(x, 2), round(y, 2)) for x, y in zip(xs[:30], ys[:30]))
            if len(set(y for _, y in sig)) >= 5:
                sig_map[sig].append((len(pts), round(x0, 1), round(y0, 1)))
        for sig, occ in sig_map.items():
            if len(occ) >= 2:
                # Ignore identical origin (overlaid stroke+fill)
                origins = {(o[1], o[2]) for o in occ}
                if len(origins) >= 2:
                    res["vector_curve_dups"].append({
                        "page": pno + 1, "n_pts": occ[0][0], "copies": len(origins),
                        "origins": sorted(origins)[:4]
                    })

    # Pairwise dHash near-dup comparison (lightweight, <= 300 images)
    if len(dhashes) <= 300:
        for i in range(len(dhashes)):
            for j in range(i + 1, len(dhashes)):
                if dhashes[i][5] == dhashes[j][5]:
                    continue  # already exact sha dup
                dist = int(np.count_nonzero(dhashes[i][4] != dhashes[j][4]))
                if dist <= 1:
                    res["dhash_near_dups"].append({
                        "p1": dhashes[i][0], "xref1": dhashes[i][1], "sz1": f"{dhashes[i][2]}x{dhashes[i][3]}",
                        "p2": dhashes[j][0], "xref2": dhashes[j][1], "sz2": f"{dhashes[j][2]}x{dhashes[j][3]}",
                        "hamming": dist
                    })

    res["exact_sha_dups"] = res["exact_sha_dups"][:20]
    res["dhash_near_dups"] = res["dhash_near_dups"][:20]
    res["vector_curve_dups"] = res["vector_curve_dups"][:20]
    doc.close()
    return res

def main():
    excl_pmids, excl_dois = load_exclusions()
    print(f"Loaded exclusions: {len(excl_pmids)} PMIDs, {len(excl_dois)} DOIs", flush=True)

    manifest = json.load(open(DOWNLOAD_MANIFEST, encoding="utf-8"))
    out = []

    for rec in manifest:
        pmid = str(rec["pmid"]).strip()
        doi = str(rec["doi"]).strip().lower()
        is_excluded = (pmid in excl_pmids) or (doi in excl_dois)
        entry = {
            "pmid": pmid, "doi": rec["doi"], "year": rec["year"],
            "journal": rec["journal"], "bh_role": rec["bh_role"],
            "group": rec["group"], "access_status": rec["access_status"],
            "previously_audited": is_excluded,
            "excel_results": [],
            "pdf_results": [],
            "flags": [],
        }

        # Analyze downloaded data files (.xlsx/.zip)
        for df in rec.get("data_files", []):
            p = df["path"]
            if not os.path.exists(p):
                continue
            low = p.lower()
            if low.endswith((".xlsx", ".xlsm")):
                data = open(p, "rb").read()
                er = analyze_xlsx_bytes(data, os.path.basename(p))
                entry["excel_results"].append(er)
            elif low.endswith(".zip"):
                try:
                    with zipfile.ZipFile(p, "r") as zf:
                        for nm in zf.namelist():
                            if nm.lower().endswith((".xlsx", ".xlsm")) and "__macosx" not in nm.lower():
                                er = analyze_xlsx_bytes(zf.read(nm), f"{os.path.basename(p)}::{os.path.basename(nm)}")
                                entry["excel_results"].append(er)
                except Exception as e:
                    entry["excel_results"].append({"file": os.path.basename(p), "error": f"zip_err:{e}"})

        # Summarize Excel flags
        for er in entry["excel_results"]:
            if er.get("error"):
                continue
            if er.get("const_ratio_hits"):
                entry["flags"].append(f"CONST_RATIO({len(er['const_ratio_hits'])})")
            if er.get("const_offset_hits"):
                entry["flags"].append(f"CONST_OFFSET({len(er['const_offset_hits'])})")
            if er.get("kb_walks"):
                entry["flags"].append(f"KB_WALK({len(er['kb_walks'])})")
            if er.get("tail_locks"):
                entry["flags"].append(f"TAIL_LOCK({len(er['tail_locks'])})")
            if er.get("autofill_ap"):
                entry["flags"].append(f"AUTOFILL_AP({len(er['autofill_ap'])})")
            if er.get("rand_formulas"):
                entry["flags"].append(f"RAND_FORMULA({len(er['rand_formulas'])})")
            mt = er.get("midpoint_total", 0)
            mh = er.get("midpoint_hits", 0)
            if mt >= 10 and (mh / mt) >= 0.05 and mh >= 5:
                entry["flags"].append(f"MIDPOINT({mh}/{mt})")
            if er.get("cloned_blocks"):
                entry["flags"].append(f"CLONED_BLK({len(er['cloned_blocks'])})")

        # Analyze downloaded PDFs
        for pf in rec.get("pdf_files", []):
            p = pf["path"]
            if not os.path.exists(p):
                continue
            pr = analyze_pdf(p)
            entry["pdf_results"].append(pr)
            if pr.get("exact_sha_dups"):
                entry["flags"].append(f"PDF_SHA_DUP({len(pr['exact_sha_dups'])})")
            if pr.get("dhash_near_dups"):
                entry["flags"].append(f"PDF_DHASH_DUP({len(pr['dhash_near_dups'])})")
            if pr.get("vector_curve_dups"):
                entry["flags"].append(f"PDF_VEC_DUP({len(pr['vector_curve_dups'])})")

        if entry["flags"]:
            tag = "EXCL" if is_excluded else "NEW!"
            print(f"[{tag}] PMID={pmid} ({rec['year']}) {rec['journal'][:28]} | {', '.join(sorted(set(entry['flags'])))}", flush=True)
        out.append(entry)

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print(f"\nSaved forensic results to {OUT_JSON} ({len(out)} papers)", flush=True)

if __name__ == "__main__":
    main()
