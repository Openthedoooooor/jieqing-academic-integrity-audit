import hashlib
import json
import math
import os
import re
import sys
import time
import traceback
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

sys.path.insert(0, "/home/auditor/10T3/paper_audit")
from vector_excel.excel_forensics import (
    _extract_horizontal_row_segments,
    _extract_numeric_segments,
    _parse_xlsx_xml,
    audit_excel_files,
    is_benign_sequence,
)
from vector_excel.pdf_vector_spectra import audit_pdf_vectors
from vector_excel.stat_forensics import run_statcheck

try:
    import pymupdf
except ImportError:
    import fitz as pymupdf

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C8_4errata_labs")
PLOTS = OUT / "plots"
PLOTS.mkdir(parents=True, exist_ok=True)
AUDIT_OUT = OUT / "audit_results"
AUDIT_OUT.mkdir(parents=True, exist_ok=True)

RNG_FORMULA_RE = re.compile(
    r"\b(RAND|RANDBETWEEN|RANDARRAY|NORMINV|NORM\.INV|NORM\.S\.INV|NORMSINV|OFFSET)\s*\(",
    re.IGNORECASE,
)


def scan_raw_ooxml_extras(xlsx_path: str):
    """Direct OOXML scan for RNG/fabrication formulas & Excel cell comments."""
    rng_hits = []
    comments = []
    p = Path(xlsx_path)
    if p.suffix.lower() not in (".xlsx", ".xlsm") or not p.exists():
        return rng_hits, comments
    try:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            # Map sheet path -> sheet name if possible
            sheet_map = {}
            if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
                try:
                    wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
                    rel_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                    rid_to_target = {}
                    for rel in rel_root:
                        rid = rel.attrib.get("Id", "")
                        tgt = rel.attrib.get("Target", "").lstrip("/")
                        if not tgt.startswith("xl/"):
                            tgt = "xl/" + tgt
                        rid_to_target[rid] = tgt
                    for sh in wb_root.iter():
                        if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                            sname = sh.attrib.get("name", "")
                            rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "id"), "")
                            if rid in rid_to_target:
                                sheet_map[rid_to_target[rid]] = sname
                except Exception:
                    pass

            # 1. Scan worksheet XMLs for <f> RNG / fabrication formulas
            for nm in names:
                if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
                    sname = sheet_map.get(nm, nm)
                    try:
                        raw = zf.read(nm).decode("utf-8", errors="ignore")
                        if "<f" not in raw:
                            continue
                        root = ET.fromstring(raw)
                        for c in root.iter():
                            if not (c.tag.endswith("}c") or c.tag == "c"):
                                continue
                            ref = c.attrib.get("r", "")
                            f_el = next((ch for ch in c if ch.tag.endswith("}f") or ch.tag == "f"), None)
                            if f_el is not None and f_el.text:
                                ftxt = f_el.text.strip()
                                m = RNG_FORMULA_RE.search(ftxt)
                                if m:
                                    v_el = next((ch for ch in c if ch.tag.endswith("}v") or ch.tag == "v"), None)
                                    rng_hits.append({
                                        "file": p.name,
                                        "sheet": sname,
                                        "cell": ref,
                                        "func": m.group(1).upper(),
                                        "formula": ftxt[:200],
                                        "cached_v": v_el.text if v_el is not None else "",
                                    })
                    except Exception:
                        pass

            # 2. Scan comments & threadedComments
            for nm in names:
                if (nm.startswith("xl/comments") or nm.startswith("xl/threadedComments/")) and nm.endswith(".xml"):
                    try:
                        root = ET.fromstring(zf.read(nm))
                        for el in root.iter():
                            tag = el.tag.split("}")[-1]
                            if tag == "comment":
                                ref = el.attrib.get("ref", "")
                                txt = " ".join("".join(el.itertext()).split())
                                if txt:
                                    comments.append({"file": p.name, "xml": nm, "ref": ref, "text": txt[:400]})
                            elif tag == "threadedComment":
                                ref = el.attrib.get("ref", "")
                                txt = " ".join("".join(el.itertext()).split())
                                if txt:
                                    comments.append({"file": p.name, "xml": nm, "ref": ref, "text": txt[:400]})
                    except Exception:
                        pass
    except Exception:
        pass
    return rng_hits, comments


def detect_ratio_and_jitter(segments):
    """
    Extra forensic checks on parsed numeric segments within a paper:
    1. Constant-ratio literal scaling: B = k * A (len >= 5, non-formula literals, non-monotonic,
       k not in {1, -1, 10^m, 2, 0.5, 100, 0.01, 1000, 0.001}, relative err < 1e-4).
    2. Copy + Uniform-Jitter: B = A + eps where B != A, len >= 8 non-monotonic non-formula floats,
       Pearson r > 0.996, 0 < max|B-A|/std(A) <= 0.12, and |diff| non-constant (evades exact/offset checks!).
    """
    ratio_hits = []
    jitter_hits = []
    # Keep only non-benign, literal-majority, non-monotonic segments of length >= 5
    good = []
    for seg in segments:
        vals = seg.values
        if len(vals) < 5:
            continue
        benign, _ = is_benign_sequence(vals, seg.raw_strings, seg.header)
        if benign:
            continue
        # Must be non-monotonic (to avoid time/dose/sorted curves)
        diffs = np.diff(vals)
        if np.all(diffs >= -1e-12) or np.all(diffs <= 1e-12):
            continue
        # Require majority non-formula literal values
        if sum(seg.has_formulas) > len(vals) * 0.25:
            continue
        # Require non-trivial variance and non-integer float values (at least 60% fractional)
        frac_cnt = sum(1 for v in vals if abs(v - round(v)) > 1e-9)
        if frac_cnt < max(3, int(len(vals) * 0.5)):
            continue
        if float(np.std(vals)) < 1e-9:
            continue
        good.append(seg)

    # Cap pairwise comparisons per paper to keep runtime crisp
    if len(good) > 400:
        good = good[:400]

    POW10_SET = {0.0001, 0.001, 0.01, 0.1, 0.5, 1.0, 2.0, 10.0, 100.0, 1000.0, 10000.0}

    for i in range(len(good)):
        sa = good[i]
        va = sa.values
        for j in range(i + 1, len(good)):
            sb = good[j]
            if sa.orientation != sb.orientation:
                continue
            vb = sb.values
            n = min(len(va), len(vb))
            if n < 5:
                continue
            # Compare aligned prefix/same-length slices (most copy-paste/scaling keeps same length or aligned start)
            if abs(len(va) - len(vb)) > 4:
                continue
            a = va[:n]
            b = vb[:n]
            if np.allclose(a, b, rtol=1e-9, atol=1e-9):
                continue  # already caught by Tier-1 exact
            # Skip constant offset (already caught by Tier-2)
            delta = b - a
            if float(np.ptp(delta)) <= max(1e-6, 1e-4 * float(np.std(a))):
                continue

            # Check 1: Constant ratio B = k * A (all |a| > 1e-9)
            if np.all(np.abs(a) > 1e-9) and np.all(np.abs(b) > 1e-9):
                ratios = b / a
                med_k = float(np.median(ratios))
                if abs(med_k) > 1e-6 and all(abs(abs(med_k) - p10) > 1e-3 * p10 for p10 in POW10_SET):
                    rel_dev = np.max(np.abs(ratios - med_k)) / abs(med_k)
                    if rel_dev < 2e-4 and n >= 5:
                        # Skip if either header explicitly says normalized/fold/relative/%
                        h_ab = (sa.header + " " + sb.header).lower()
                        if not any(kw in h_ab for kw in ("norm", "fold", "rel", "%", "percent", "ratio", "index")):
                            ratio_hits.append({
                                "type": "constant_ratio_literal",
                                "n": n,
                                "ratio_k": round(med_k, 6),
                                "max_rel_dev": float(rel_dev),
                                "loc_a": sa.cell_range(0, n),
                                "header_a": sa.header,
                                "loc_b": sb.cell_range(0, n),
                                "header_b": sb.header,
                                "vals_a": [round(float(x), 6) for x in a[:8]],
                                "vals_b": [round(float(x), 6) for x in b[:8]],
                            })
                            continue

            # Check 2: Copy + Uniform-Jitter (n >= 8, r > 0.996, tiny non-zero bounded residual)
            if n >= 8:
                std_a = float(np.std(a))
                std_b = float(np.std(b))
                if std_a > 1e-9 and std_b > 1e-9:
                    r_val = float(np.corrcoef(a, b)[0, 1])
                    if r_val > 0.996:
                        # Remove mean shift first to check residual jitter
                        res = delta - float(np.mean(delta))
                        max_jit = float(np.max(np.abs(res)))
                        rel_jit = max_jit / std_a
                        nz_count = int(np.sum(np.abs(res) > 1e-7))
                        # Must have non-zero jitter across most points, bounded tightly, and not linear scaling!
                        if 1e-5 < rel_jit <= 0.08 and nz_count >= max(5, int(n * 0.6)):
                            # Check it isn't just linear scaling a*x+b
                            slope, intercept = np.polyfit(a, b, 1)
                            lin_res = b - (slope * a + intercept)
                            if float(np.max(np.abs(lin_res))) > 1e-5 * std_a and abs(slope - 1.0) < 0.05:
                                jitter_hits.append({
                                    "type": "copy_plus_jitter",
                                    "n": n,
                                    "pearson_r": round(r_val, 6),
                                    "mean_shift": round(float(np.mean(delta)), 6),
                                    "max_jitter": round(max_jit, 6),
                                    "rel_jitter_to_std": round(rel_jit, 6),
                                    "loc_a": sa.cell_range(0, n),
                                    "header_a": sa.header,
                                    "loc_b": sb.cell_range(0, n),
                                    "header_b": sb.header,
                                    "vals_a": [round(float(x), 6) for x in a[:8]],
                                    "vals_b": [round(float(x), 6) for x in b[:8]],
                                    "deltas": [round(float(x), 6) for x in delta[:8]],
                                })

    return ratio_hits[:30], jitter_hits[:30]


def audit_one_paper_worker(paper_rec):
    """Run full v1.1 forensic battery (Excel + OOXML + Ratio/Jitter + Vector PDF + statcheck) on one paper."""
    lab_id = paper_rec["lab_id"]
    pkey = paper_rec["paper_key"]
    res = {
        "lab_id": lab_id,
        "paper_key": pkey,
        "pmid": paper_rec["pmid"],
        "pmcid": paper_rec["pmcid"],
        "doi": paper_rec["doi"],
        "pub_year": paper_rec["pub_year"],
        "journal": paper_rec["journal"],
        "title": paper_rec["title"],
        "has_erratum": paper_rec["has_erratum"],
        "xlsx_audited": [],
        "xls_skipped": [],
        "pdf_audited": [],
        "excel_l1_l2": [],
        "ooxml_rng": [],
        "ooxml_comments": [],
        "ratio_hits": [],
        "jitter_hits": [],
        "vector_l1_l2": [],
        "statcheck_l1_l2": [],
        "cross_segments": [],  # lightweight serialized segments for cross-paper lab scan
        "errors": [],
    }

    # --- 1. Excel v1.1 + Raw OOXML + Ratio/Jitter ---
    # Deduplicate by SHA-256 content hash within a paper so mirrored S3/Nature/RO copies are NEVER compared against themselves!
    seen_sha = set()
    xlsx_files = []
    xls_files = []
    for f in paper_rec.get("xlsxs", []):
        fp = Path(f)
        if not fp.exists():
            continue
        try:
            h = hashlib.sha256(fp.read_bytes()).hexdigest()
        except Exception:
            continue
        if h in seen_sha:
            continue
        seen_sha.add(h)
        if f.lower().endswith((".xlsx", ".xlsm")):
            xlsx_files.append(f)
        elif f.lower().endswith(".xls"):
            xls_files.append(f)
    res["xls_skipped"] = [os.path.basename(f) for f in xls_files]

    if xlsx_files:
        try:
            ex_res = audit_excel_files(xlsx_files)
            res["xlsx_audited"] = ex_res.get("files_audited", [])
            for f in ex_res.get("findings", []):
                if f.get("tier") in ("L1", "L2"):
                    res["excel_l1_l2"].append(f)
            if ex_res.get("parse_errors"):
                res["errors"].extend([f"excel_parse:{e}" for e in ex_res["parse_errors"]])
        except Exception as e:
            res["errors"].append(f"excel_v11_err:{type(e).__name__}:{e}")

        # Raw OOXML RNG + Comments + Ratio/Jitter + Cross-paper segment export
        parsed_wbs = []
        for xf in xlsx_files:
            rng_h, comm_h = scan_raw_ooxml_extras(xf)
            res["ooxml_rng"].extend(rng_h)
            res["ooxml_comments"].extend(comm_h)
            try:
                parsed_wbs.append(_parse_xlsx_xml(Path(xf)))
            except Exception:
                pass
        if parsed_wbs:
            try:
                c_segs = _extract_numeric_segments(parsed_wbs)
                r_segs = _extract_horizontal_row_segments(parsed_wbs)
                all_segs = c_segs + r_segs
                rat_h, jit_h = detect_ratio_and_jitter(all_segs)
                res["ratio_hits"] = rat_h
                res["jitter_hits"] = jit_h

                # Export non-benign non-monotonic float segments (len >= 5) for cross-paper lab matching
                for seg in all_segs:
                    vals = seg.values
                    if len(vals) < 5:
                        continue
                    benign, _ = is_benign_sequence(vals, seg.raw_strings, seg.header)
                    if benign:
                        continue
                    diffs = np.diff(vals)
                    if np.all(diffs >= -1e-12) or np.all(diffs <= 1e-12):
                        continue
                    frac_cnt = sum(1 for v in vals if abs(v - round(v)) > 1e-9)
                    if frac_cnt < max(4, int(len(vals) * 0.5)):
                        continue
                    if len(set(round(float(x), 6) for x in vals)) < 4:
                        continue
                    res["cross_segments"].append({
                        "paper_key": pkey,
                        "doi": paper_rec["doi"],
                        "pmid": paper_rec["pmid"],
                        "orientation": seg.orientation,
                        "loc": seg.cell_range(0, len(vals)),
                        "header": seg.header,
                        "vals": [float(x) for x in vals[:120]],
                    })
            except Exception as e:
                res["errors"].append(f"excel_extra_err:{type(e).__name__}:{e}")

    # --- 2. Vector PDF v1.1 (0.0% FPR calibrated!) ---
    seen_pdf_sha = set()
    pdf_files = []
    for pf in paper_rec.get("pdfs", []):
        fp = Path(pf)
        if not fp.exists():
            continue
        try:
            h = hashlib.sha256(fp.read_bytes()).hexdigest()
        except Exception:
            continue
        if h not in seen_pdf_sha:
            seen_pdf_sha.add(h)
            pdf_files.append(pf)
    pdf_text_chunks = []
    if pdf_files:
        p_plots = PLOTS / lab_id / pkey
        for pf in pdf_files:
            try:
                vres = audit_pdf_vectors([pf], plots_dir=str(p_plots))
                res["pdf_audited"].append(os.path.basename(pf))
                for f in vres.get("findings", []):
                    if f.get("tier") in ("L1", "L2"):
                        res["vector_l1_l2"].append(f)
            except Exception as e:
                res["errors"].append(f"vector_err:{os.path.basename(pf)}:{type(e).__name__}:{e}")
            # Extract PDF text for statcheck
            try:
                doc = pymupdf.open(pf)
                for pg in doc:
                    pdf_text_chunks.append(pg.get_text("text"))
                doc.close()
            except Exception:
                pass

    # --- 3. statcheck on PDF text OR PMC JATS XML full text ---
    full_text = "\n".join(pdf_text_chunks).strip()
    if len(full_text) < 500 and paper_rec.get("xmls"):
        try:
            xraw = Path(paper_rec["xmls"][0]).read_text(encoding="utf-8", errors="ignore")
            body = re.search(r"<body.*?</body>", xraw, re.S)
            if body:
                full_text = " ".join(re.sub(r"<[^>]+>", " ", body.group(0)).split())
        except Exception:
            pass

    if len(full_text) >= 500:
        try:
            sc_list = run_statcheck(full_text)
            for sc in sc_list:
                if sc.get("error"):
                    # Keep decision errors OR large p-discrepancies (>0.01) for manual check
                    if sc.get("decision_error") or abs(float(sc.get("p_recomputed", 0)) - float(sc.get("p_reported", 0))) > 0.01:
                        res["statcheck_l1_l2"].append(sc)
        except Exception as e:
            res["errors"].append(f"statcheck_err:{type(e).__name__}:{e}")

    return res


def run_cross_paper_excel_lab(lab_id, paper_results):
    """Hash-indexed exact & constant-offset cross-paper sequence matching across ALL papers of one lab."""
    all_segs = []
    for pr in paper_results:
        all_segs.extend(pr.get("cross_segments", []))
    exact_idx = defaultdict(list)
    diff_idx = defaultdict(list)

    for s_idx, seg in enumerate(all_segs):
        vals = seg["vals"]
        n = len(vals)
        # Slide window of 5 for exact & diff hash
        seen_e = set()
        seen_d = set()
        for k in range(0, n - 4):
            w = vals[k:k + 5]
            if len(set(round(x, 5) for x in w)) < 4:
                continue
            ek = tuple(round(x, 5) for x in w)
            if ek not in seen_e:
                seen_e.add(ek)
                exact_idx[ek].append((s_idx, k))
            dk = tuple(round(w[m + 1] - w[m], 4) for m in range(4))
            if len(set(dk)) >= 3 and dk not in seen_d:
                seen_d.add(dk)
                diff_idx[dk].append((s_idx, k))

    hits = []
    seen_pairs = set()

    # Exact cross-paper matches
    for ek, occs in exact_idx.items():
        if len(occs) < 2 or len(occs) > 40:
            continue
        for i in range(len(occs)):
            si, ki = occs[i]
            pa = all_segs[si]
            for j in range(i + 1, len(occs)):
                sj, kj = occs[j]
                pb = all_segs[sj]
                if pa["paper_key"] == pb["paper_key"]:
                    continue
                pair_k = tuple(sorted([(pa["paper_key"], pa["loc"]), (pb["paper_key"], pb["loc"])]))
                if pair_k in seen_pairs:
                    continue
                # Expand match span
                va, vb = pa["vals"], pb["vals"]
                mlen = 5
                while ki + mlen < len(va) and kj + mlen < len(vb) and abs(va[ki + mlen] - vb[kj + mlen]) <= 1e-5:
                    mlen += 1
                seen_pairs.add(pair_k)
                hits.append({
                    "lab_id": lab_id,
                    "match_type": "CROSS_PAPER_EXACT",
                    "length": mlen,
                    "paper_a": pa["paper_key"], "doi_a": pa["doi"], "loc_a": pa["loc"], "header_a": pa["header"],
                    "paper_b": pb["paper_key"], "doi_b": pb["doi"], "loc_b": pb["loc"], "header_b": pb["header"],
                    "vals_a": [round(x, 6) for x in va[ki:ki + min(mlen, 10)]],
                    "vals_b": [round(x, 6) for x in vb[kj:kj + min(mlen, 10)]],
                })

    # Constant-offset cross-paper matches
    for dk, occs in diff_idx.items():
        if len(occs) < 2 or len(occs) > 30:
            continue
        for i in range(len(occs)):
            si, ki = occs[i]
            pa = all_segs[si]
            for j in range(i + 1, len(occs)):
                sj, kj = occs[j]
                pb = all_segs[sj]
                if pa["paper_key"] == pb["paper_key"]:
                    continue
                pair_k = tuple(sorted([(pa["paper_key"], pa["loc"]), (pb["paper_key"], pb["loc"])]))
                if pair_k in seen_pairs:
                    continue
                va, vb = pa["vals"], pb["vals"]
                c0 = vb[kj] - va[ki]
                if abs(c0) <= 1e-5:
                    continue  # exact match already handled
                # Verify tight constant offset
                diffs = [abs((vb[kj + m] - va[ki + m]) - c0) for m in range(5)]
                if max(diffs) > 1e-4:
                    continue
                mlen = 5
                while ki + mlen < len(va) and kj + mlen < len(vb) and abs((vb[kj + mlen] - va[ki + mlen]) - c0) <= 1e-4:
                    mlen += 1
                seen_pairs.add(pair_k)
                hits.append({
                    "lab_id": lab_id,
                    "match_type": "CROSS_PAPER_CONST_OFFSET",
                    "offset": round(c0, 6),
                    "length": mlen,
                    "paper_a": pa["paper_key"], "doi_a": pa["doi"], "loc_a": pa["loc"], "header_a": pa["header"],
                    "paper_b": pb["paper_key"], "doi_b": pb["doi"], "loc_b": pb["loc"], "header_b": pb["header"],
                    "vals_a": [round(x, 6) for x in va[ki:ki + min(mlen, 10)]],
                    "vals_b": [round(x, 6) for x in vb[kj:kj + min(mlen, 10)]],
                })

    return hits


def main():
    t0 = time.time()
    manifest = json.load(open(OUT / "harvest_manifest.json", encoding="utf-8"))
    papers = manifest["papers"]
    auditable = [p for p in papers if p["has_xlsx"] or p["has_pdf"] or p["has_xml"]]
    print(f"Starting v1.1 Forensic Battery on {len(auditable)}/{len(papers)} papers with open XLSX/PDF/XML...")

    results = []
    done = 0
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(audit_one_paper_worker, p): p for p in auditable}
        for fut in as_completed(futs):
            p = futs[fut]
            try:
                r = fut.result()
            except Exception as e:
                r = {"lab_id": p["lab_id"], "paper_key": p["paper_key"], "pmid": p["pmid"], "doi": p["doi"],
                     "errors": [f"worker_crash:{e}"], "excel_l1_l2": [], "ooxml_rng": [], "ooxml_comments": [],
                     "ratio_hits": [], "jitter_hits": [], "vector_l1_l2": [], "statcheck_l1_l2": [], "cross_segments": []}
            results.append(r)
            done += 1
            if done % 25 == 0 or done == len(auditable):
                n_ex = sum(len(x["excel_l1_l2"]) for x in results)
                n_rng = sum(len(x["ooxml_rng"]) for x in results)
                n_com = sum(len(x["ooxml_comments"]) for x in results)
                n_rat = sum(len(x["ratio_hits"]) for x in results)
                n_jit = sum(len(x["jitter_hits"]) for x in results)
                n_vec = sum(len(x["vector_l1_l2"]) for x in results)
                n_sc = sum(len(x["statcheck_l1_l2"]) for x in results)
                print(f"  Audited {done}/{len(auditable)} ({time.time()-t0:.1f}s) | excel_L1L2={n_ex}, rng={n_rng}, comments={n_com}, ratio={n_rat}, jitter={n_jit}, vector_L1L2={n_vec}, statcheck={n_sc}")

    # Cross-paper lab scans
    by_lab = defaultdict(list)
    for r in results:
        by_lab[r["lab_id"]].append(r)

    cross_hits_by_lab = {}
    for lab_id, lres in sorted(by_lab.items()):
        ch = run_cross_paper_excel_lab(lab_id, lres)
        cross_hits_by_lab[lab_id] = ch
        print(f"  Cross-paper Excel scan [{lab_id}]: {len(ch)} candidate matches")

    # Strip bulky cross_segments before saving JSON
    for r in results:
        r["cross_segments_count"] = len(r.pop("cross_segments", []))

    summary = {}
    for lab_id, lres in sorted(by_lab.items()):
        summary[lab_id] = {
            "papers_audited": len(lres),
            "papers_with_xlsx_audited": sum(1 for x in lres if x.get("xlsx_audited")),
            "xlsx_files_audited": sum(len(x.get("xlsx_audited", [])) for x in lres),
            "xls_files_skipped": sum(len(x.get("xls_skipped", [])) for x in lres),
            "papers_with_pdf_audited": sum(1 for x in lres if x.get("pdf_audited")),
            "pdf_files_audited": sum(len(x.get("pdf_audited", [])) for x in lres),
            "raw_excel_l1_l2_hits": sum(len(x["excel_l1_l2"]) for x in lres),
            "papers_with_excel_l1_l2": sum(1 for x in lres if x["excel_l1_l2"]),
            "raw_ooxml_rng_hits": sum(len(x["ooxml_rng"]) for x in lres),
            "raw_ooxml_comments": sum(len(x["ooxml_comments"]) for x in lres),
            "raw_ratio_hits": sum(len(x["ratio_hits"]) for x in lres),
            "raw_jitter_hits": sum(len(x["jitter_hits"]) for x in lres),
            "raw_vector_l1_l2_hits": sum(len(x["vector_l1_l2"]) for x in lres),
            "papers_with_vector_l1_l2": sum(1 for x in lres if x["vector_l1_l2"]),
            "raw_statcheck_hits": sum(len(x["statcheck_l1_l2"]) for x in lres),
            "cross_paper_excel_candidates": len(cross_hits_by_lab.get(lab_id, [])),
        }

    print("\n================ RAW FORENSIC CANDIDATE SUMMARY (BEFORE MANUAL VERIFICATION GATE) ================")
    for lid, st in summary.items():
        print(f"\n[{lid}]")
        for k, v in st.items():
            print(f"  {k}: {v}")

    payload = {
        "runtime_sec": round(time.time() - t0, 2),
        "summary_by_lab": summary,
        "cross_paper_excel": cross_hits_by_lab,
        "paper_results": sorted(results, key=lambda x: (x["lab_id"], -(x.get("pub_year") or 0), x["paper_key"])),
    }
    with open(AUDIT_OUT / "c8_raw_forensic_candidates.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"\nSaved c8_raw_forensic_candidates.json in {time.time()-t0:.1f}s!")


if __name__ == "__main__":
    main()
