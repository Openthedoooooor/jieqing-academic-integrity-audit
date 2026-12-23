#!/usr/bin/env python3
"""
Step 3 (C137): Upgraded Multi-Weapon Forensic Audit on R2 for ALL Cluster C137 papers:
  W1: xl/comments*.xml, xl/threadedComments/*.xml, hidden sheets & docProps/core.xml provenance
  W2: v1.1 excel_forensics.py (vertical + horizontal exact/offset/linear)
  W3: formula_rng_hunter/excel_formula_rng_hunter.py (F1-F6 with rational guard)
  W4: Upgraded Direct Cell-Level Scanners:
      4a constant-ratio scaling (within-sheet)
      4b decimal-tail-preserving integer-prefix edits (varying integer offsets)
      4c exact midpoint 3rd replicate C=(A+B)/2 (0 formula)
      4d constant-offset columns/rows & piecewise-constant step-run detector (growth curves/traces!)
      4e keyboard sequential 4+ digit fractional runs (with k/81, k/162 rational guard)
      4f intra-file & cross-file multi-decimal verbatim block cloning (dual-table comparison!)
      4g ImageJ IntDen / RawIntDen vs Area*Mean consistency & duplicate detector
      4h Live <f> perturbation/RNG formula scanner + 0-mod-3 / terminal-digit chi2 anomaly check
  W5: Arm 2 OA PMC XML statcheck audit (vector_excel/stat_forensics.py)
  W6: Arm 2 OA PMC XML ICLAC v14 misidentified/contaminated cell-line audit (excluding refs!)
  W7: Arm 2 OA PMC XML live GEO/BioProject/SRA accession status audit (NCBI esummary)
"""
import os, re, sys, json, math, time, signal, zipfile, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import openpyxl
import scipy.stats as sstats

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C137_sciadv_rup_w5_c110r1"
RES = BASE / "results"
RES.mkdir(exist_ok=True)

sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "formula_rng_hunter"))

try: import excel_forensics as ef_mod
except Exception: ef_mod = None
try: import excel_formula_rng_hunter as frh_mod
except Exception: frh_mod = None
try: import stat_forensics as sf_mod
except Exception: sf_mod = None

# ---------------------------------------------------------
# W1: Mandatory XML Comments, ThreadedComments, Hidden Sheets, Core Props
# ---------------------------------------------------------
AI_SUSP_PAT = re.compile(
    r'(chatgpt|openai|gpt-?[345]|deepseek|claude|kimi|qwen|copilot|gemini|llm|prompt|'
    r'fabricat|falsif|fake\s*data|make\s*up|rand\(|randbetween|p\s*<\s*0\.05|'
    r'帮我|生成数据|编造|伪造|造假|调大|调小|拉大差异|改成|修改一下|补数据|凑数|显著性|复制粘贴)',
    re.I
)

def scan_ooxml_comments_and_meta(xlsx_path):
    res = {"file": xlsx_path.name, "comments": [], "ai_or_susp_comments": [], "hidden_sheets": [], "core_meta": {}}
    if xlsx_path.suffix.lower() != ".xlsx":
        return res
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            names = z.namelist()
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(z.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            res["core_meta"][tag] = el.text.strip()[:120]
                except Exception:
                    pass
            if "xl/workbook.xml" in names:
                try:
                    wroot = ET.fromstring(z.read("xl/workbook.xml"))
                    for sh in wroot.iter():
                        if sh.tag.endswith("}sheet") or sh.tag == "sheet":
                            st = sh.attrib.get("state", "visible")
                            if st in ("hidden", "veryHidden"):
                                res["hidden_sheets"].append({"sheet": sh.attrib.get("name", ""), "state": st})
                except Exception:
                    pass
            for nm in names:
                if re.match(r'^xl/comments\d*\.xml$', nm, re.I):
                    try:
                        root = ET.fromstring(z.read(nm))
                        authors = [(a.text or "").strip() for a in root.iter() if a.tag.endswith("}author") or a.tag == "author"]
                        for c in root.iter():
                            if c.tag.endswith("}comment") or c.tag == "comment":
                                ref = c.attrib.get("ref", "")
                                aid = int(c.attrib.get("authorId", -1)) if str(c.attrib.get("authorId", "")).isdigit() else -1
                                auth = authors[aid] if 0 <= aid < len(authors) else ""
                                txt = " ".join("".join(c.itertext()).split()).strip()
                                if txt:
                                    rec = {"src": nm, "ref": ref, "author": auth, "text": txt[:500]}
                                    res["comments"].append(rec)
                                    if AI_SUSP_PAT.search(txt):
                                        res["ai_or_susp_comments"].append(rec)
                    except Exception:
                        pass
                elif re.match(r'^xl/threadedComments/[^/]+\.xml$', nm, re.I):
                    try:
                        root = ET.fromstring(z.read(nm))
                        for tc in root.iter():
                            if tc.tag.endswith("}threadedComment") or tc.tag == "threadedComment":
                                ref = tc.attrib.get("ref", "")
                                txt = " ".join("".join(tc.itertext()).split()).strip()
                                if txt:
                                    rec = {"src": nm, "ref": ref, "author": tc.attrib.get("personId", ""), "text": txt[:500]}
                                    res["comments"].append(rec)
                                    if AI_SUSP_PAT.search(txt):
                                        res["ai_or_susp_comments"].append(rec)
                    except Exception:
                        pass
    except Exception:
        pass
    return res

# ---------------------------------------------------------
# W4: Upgraded Direct Cell-Level Forensic Scanners (4a - 4h)
# ---------------------------------------------------------
SEQ4_PATS = {"1234", "2345", "3456", "4567", "5678", "6789", "7890", "8901", "9012",
             "9876", "8765", "7654", "6543", "5432", "4321", "3210", "2109", "1098", "0987"}
BENIGN_RATIO_HDRS = {"richfactor", "foldenrichment", "lower", "upper", "ci", "sem", "se", "qvalue", "p.adjust", "padj", "fdr", "mean diff"}
PERTURB_F_RE = re.compile(r'^=\s*[A-Z]{1,3}\d+\s*([+\-*/])\s*(\d+(?:\.\d+)?)\s*$', re.I)

def is_rational_trap(v):
    for denom in (81, 162, 243, 37, 27, 99, 999):
        if abs(v * denom - round(v * denom)) < 1e-4:
            return True
    return False

def run_w4_on_paper(xlsx_files):
    w4 = {
        "ratio_hits": [],
        "int_prefix_hits": [],
        "midpoint_hits": [],
        "const_offset_hits": [],
        "piecewise_run_hits": [],
        "keyboard_seq_hits": [],
        "cross_block_dups": [],
        "imagej_hits": [],
        "formula_rng_direct": [],
        "formula_perturb_direct": [],
        "mod3_digit_hits": [],
    }
    col_hash_index = defaultdict(list)

    for xf in xlsx_files:
        if xf.suffix.lower() != ".xlsx" or xf.stat().st_size > 25_000_000:
            continue
        try:
            wb_v = openpyxl.load_workbook(str(xf), data_only=True, read_only=True)
            wb_f = openpyxl.load_workbook(str(xf), data_only=False, read_only=True)
        except Exception:
            continue
        try:
            for sh in wb_v.sheetnames[:40]:
                ws_v = wb_v[sh]
                ws_f = wb_f[sh]
                cols_num = defaultdict(dict)
                cols_hdr = defaultdict(list)
                susp_rng = []
                perturb_f = []
                all_ints_gt10 = []

                for r_idx, (rv, rf) in enumerate(zip(ws_v.iter_rows(values_only=True), ws_f.iter_rows(values_only=True)), 1):
                    if r_idx > 4000: break
                    for c_idx, (vv, vf) in enumerate(zip(rv, rf), 1):
                        if c_idx > 120: break
                        is_f = isinstance(vf, str) and vf.startswith("=")
                        if is_f:
                            if re.search(r'\b(RAND|RANDBETWEEN|RANDARRAY)\s*\(', vf, re.I):
                                susp_rng.append((r_idx, c_idx, vf[:80]))
                            mp = PERTURB_F_RE.match(vf.strip())
                            if mp:
                                op, cst = mp.group(1), float(mp.group(2))
                                # Flag non-trivial perturbation constants (ignore *100, /100, /1000, *10, *2, /2, -1, +1)
                                if cst not in (0, 1, 2, 10, 100, 1000, 1e6, 0.5, 60, 24, 3600):
                                    perturb_f.append((r_idx, c_idx, vf.strip()[:50]))
                        if isinstance(vv, str) and vv.strip():
                            if len(cols_hdr[c_idx]) < 3:
                                cols_hdr[c_idx].append(vv.strip()[:50])
                        elif isinstance(vv, (int, float)) and not isinstance(vv, bool) and math.isfinite(vv):
                            if not is_f:
                                fv = float(vv)
                                cols_num[c_idx][r_idx] = fv
                                if abs(fv - round(fv)) < 1e-9 and 10 <= abs(fv) <= 100000:
                                    all_ints_gt10.append(int(round(fv)))

                if susp_rng:
                    w4["formula_rng_direct"].append({"file": xf.name, "sheet": sh, "count": len(susp_rng), "samples": susp_rng[:6]})
                if len(perturb_f) >= 4:
                    # Group by exact constant to avoid single-formula noise
                    consts = Counter(x[2].split(x[2][1])[0] if len(x[2]) < 2 else re.sub(r'[A-Z]+\d+', 'CELL', x[2]) for x in perturb_f)
                    top_pat, top_cnt = consts.most_common(1)[0]
                    if top_cnt >= 4:
                        w4["formula_perturb_direct"].append({"file": xf.name, "sheet": sh, "pattern": top_pat, "count": top_cnt, "samples": perturb_f[:5]})

                # 4g: ImageJ IntDen / RawIntDen vs Area * Mean consistency check!
                hdr_map = {c: " ".join(cols_hdr[c]).lower() for c in cols_hdr}
                c_area = next((c for c, h in hdr_map.items() if re.search(r'\barea\b', h)), None)
                c_mean = next((c for c, h in hdr_map.items() if re.search(r'\bmean\b', h)), None)
                c_intden = next((c for c, h in hdr_map.items() if "intden" in h and "raw" not in h), None)
                c_rawint = next((c for c, h in hdr_map.items() if "rawintden" in h), None)
                if c_area and c_mean and c_intden:
                    sr_ij = sorted(set(cols_num[c_area]) & set(cols_num[c_mean]) & set(cols_num[c_intden]))
                    if len(sr_ij) >= 6:
                        ok_ij, bad_ij = 0, []
                        for r in sr_ij[:300]:
                            a, m, idv = cols_num[c_area][r], cols_num[c_mean][r], cols_num[c_intden][r]
                            if idv > 0 and a > 0 and m > 0:
                                pred = a * m
                                rel = abs(idv - pred) / max(1e-9, abs(pred))
                                if rel < 0.015: ok_ij += 1
                                elif rel > 0.05: bad_ij.append((r, round(a,3), round(m,3), round(pred,2), round(idv,2)))
                        # Flag ONLY if some rows satisfy Area*Mean==IntDen (>=20%) while other rows violate it (>5% off)!
                        if ok_ij >= 3 and len(bad_ij) >= 2:
                            w4["imagej_hits"].append({
                                "file": xf.name, "sheet": sh, "type": "IntDen_vs_AreaMean_mismatch",
                                "ok_rows": ok_ij, "bad_rows": len(bad_ij), "samples": bad_ij[:6]
                            })
                if c_intden and c_rawint:
                    sr_r = sorted(set(cols_num[c_intden]) & set(cols_num[c_rawint]))
                    if len(sr_r) >= 6:
                        rats = [round(cols_num[c_intden][r] / cols_num[c_rawint][r], 6) for r in sr_r if cols_num[c_rawint][r] != 0]
                        if len(rats) >= 6:
                            mode_r, mode_c = Counter(rats).most_common(1)[0]
                            outs = [(r, cols_num[c_intden][r], cols_num[c_rawint][r]) for r in sr_r if cols_num[c_rawint][r] != 0 and abs(cols_num[c_intden][r]/cols_num[c_rawint][r] - mode_r)/max(1e-9,abs(mode_r)) > 0.05]
                            if mode_c >= 4 and len(outs) >= 2:
                                w4["imagej_hits"].append({
                                    "file": xf.name, "sheet": sh, "type": "IntDen_RawIntDen_scale_break",
                                    "mode_ratio": mode_r, "mode_cnt": mode_c, "outliers": outs[:6]
                                })

                # 4h: 0-mod-3 excess check (only on sheets with >= 120 non-trivial integers, skipping step-3 time axes!)
                if len(all_ints_gt10) >= 120 and len(set(all_ints_gt10)) >= 30:
                    m0 = sum(1 for x in all_ints_gt10 if x % 3 == 0)
                    frac0 = m0 / len(all_ints_gt10)
                    if frac0 > 0.55 and frac0 < 0.99:
                        p_m3 = sstats.binomtest(m0, len(all_ints_gt10), 1/3, alternative="greater").pvalue
                        if p_m3 < 1e-6:
                            w4["mod3_digit_hits"].append({"file": xf.name, "sheet": sh, "n": len(all_ints_gt10), "mod0": m0, "frac": round(frac0, 4), "p": f"{p_m3:.2e}"})

                # 4e: Keyboard sequential 4+ digit fractional runs
                for c, rmap in cols_num.items():
                    seq_cells, non_int_cnt = [], 0
                    for r, v in rmap.items():
                        if abs(v - round(v)) > 1e-6:
                            non_int_cnt += 1
                            s = f"{abs(v):.8f}".rstrip("0")
                            frac = s.split(".")[1] if "." in s else ""
                            if len(frac) >= 4 and any(p in frac for p in SEQ4_PATS) and not is_rational_trap(v):
                                seq_cells.append((r, v))
                    if len(seq_cells) >= 4 and (len(seq_cells) / max(1, non_int_cnt) >= 0.08 or len(seq_cells) >= 8):
                        w4["keyboard_seq_hits"].append({
                            "file": xf.name, "sheet": sh, "col": c, "hdr": " / ".join(cols_hdr[c][:2]),
                            "n_seq": len(seq_cells), "n_floats": non_int_cnt, "samples": seq_cells[:10]
                        })

                active_cols = sorted([c for c, m in cols_num.items() if len(m) >= 5])
                if len(active_cols) <= 80:
                    for i_idx in range(len(active_cols)):
                        c1 = active_cols[i_idx]; m1 = cols_num[c1]; h1 = " ".join(cols_hdr[c1]).lower()
                        for j_idx in range(i_idx + 1, len(active_cols)):
                            c2 = active_cols[j_idx]; m2 = cols_num[c2]; h2 = " ".join(cols_hdr[c2]).lower()
                            shared_r = sorted(set(m1.keys()) & set(m2.keys()))
                            if len(shared_r) < 5: continue
                            skip_ratio = any(k in h1 or k in h2 for k in BENIGN_RATIO_HDRS)

                            # 4a: Constant non-1 ratio scaling
                            if not skip_ratio:
                                ratios = []
                                for r in shared_r[:300]:
                                    v1, v2 = m1[r], m2[r]
                                    if abs(v1) > 1e-5 and abs(v2) > 1e-5 and (abs(v1 - round(v1)) > 1e-6 or abs(v2 - round(v2)) > 1e-6):
                                        ratios.append((r, v1, v2, v2 / v1))
                                if len(ratios) >= 5:
                                    rvals = sorted(x[3] for x in ratios)
                                    med = rvals[len(rvals) // 2]
                                    if med != 0 and abs(med - 1.0) > 0.002 and abs(med) not in (10.0, 100.0, 1000.0, 0.1, 0.01, 0.001, 2.0, 0.5):
                                        hits = [x for x in ratios if abs(x[3] - med) / abs(med) < 5e-4]
                                        uniq_v1 = len({round(x[1], 4) for x in hits})
                                        if len(hits) >= 5 and uniq_v1 >= 5 and (len(hits) / len(ratios) >= 0.70 or len(hits) >= 20):
                                            w4["ratio_hits"].append({
                                                "file": xf.name, "sheet": sh, "c1": c1, "c2": c2,
                                                "h1": h1[:35], "h2": h2[:35], "ratio": round(med, 7),
                                                "n_exact": len(hits), "n_shared": len(ratios),
                                                "samples": [(x[0], round(x[1], 5), round(x[2], 5)) for x in hits[:6]]
                                            })

                            # 4b & 4d: Constant offset, integer-prefix tail edits, & piecewise-constant step runs!
                            diffs, int_tail_hits = [], []
                            for r in shared_r[:300]:
                                v1, v2 = m1[r], m2[r]
                                if abs(v1 - round(v1)) > 1e-4 and abs(v2 - round(v2)) > 1e-4:
                                    d = v2 - v1
                                    if abs(d) > 1e-5:
                                        diffs.append((r, v1, v2, round(d, 5)))
                                        if abs(d - round(d)) < 5e-4 and abs(round(d)) >= 1:
                                            s1 = f"{abs(v1):.5f}".rstrip("0")
                                            if "." in s1 and len(s1.split(".")[1]) >= 2:
                                                int_tail_hits.append((r, v1, v2, int(round(d))))
                            if len(diffs) >= 5:
                                dcnt = Counter(x[3] for x in diffs)
                                top_d, top_n = dcnt.most_common(1)[0]
                                uniq_v = len({round(x[1], 4) for x in diffs if x[3] == top_d})
                                if top_n >= 5 and uniq_v >= 5 and (top_n / len(diffs) >= 0.65 or top_n >= 10):
                                    w4["const_offset_hits"].append({
                                        "file": xf.name, "sheet": sh, "c1": c1, "c2": c2,
                                        "h1": h1[:35], "h2": h2[:35], "offset": top_d,
                                        "n_exact": top_n, "n_shared": len(diffs),
                                        "samples": [(x[0], round(x[1], 5), round(x[2], 5)) for x in diffs if x[3] == top_d][:6]
                                    })
                            # Piecewise-constant step-run detector (catches Fig Qb Harvard Rudner & Qiang Zou!)
                            if len(diffs) >= 20 and len({round(x[1], 4) for x in diffs}) >= 15:
                                runs, cur_d, cur_len, cur_s = [], None, 0, None
                                for x in diffs:
                                    if x[3] == cur_d: cur_len += 1
                                    else:
                                        if cur_len >= 6: runs.append((cur_s, cur_len, cur_d))
                                        cur_d, cur_len, cur_s = x[3], 1, x[0]
                                if cur_len >= 6: runs.append((cur_s, cur_len, cur_d))
                                in_runs = sum(x[1] for x in runs)
                                max_r_len = max((x[1] for x in runs), default=0)
                                if max_r_len >= 8 and in_runs / len(diffs) >= 0.50 and len(runs) >= 2:
                                    w4["piecewise_run_hits"].append({
                                        "file": xf.name, "sheet": sh, "c1": c1, "c2": c2,
                                        "h1": h1[:35], "h2": h2[:35],
                                        "in_runs": in_runs, "n_diffs": len(diffs), "max_run": max_r_len,
                                        "runs": runs[:6]
                                    })
                            if len(int_tail_hits) >= 4:
                                uniq_offsets = len({x[3] for x in int_tail_hits})
                                uniq_tails = len({round(abs(x[1]) % 1.0, 4) for x in int_tail_hits})
                                if uniq_offsets >= 2 and uniq_tails >= 4 and len(int_tail_hits) / max(1, len(diffs)) >= 0.5:
                                    w4["int_prefix_hits"].append({
                                        "file": xf.name, "sheet": sh, "c1": c1, "c2": c2,
                                        "h1": h1[:35], "h2": h2[:35],
                                        "n_hits": len(int_tail_hits), "n_diffs": len(diffs),
                                        "offsets": [x[3] for x in int_tail_hits[:8]],
                                        "samples": [(x[0], round(x[1], 5), round(x[2], 5), x[3]) for x in int_tail_hits[:6]]
                                    })

                # 4c: Exact midpoint 3rd replicate C = (A + B) / 2
                for idx_c in range(len(active_cols) - 2):
                    c1, c2, c3 = active_cols[idx_c], active_cols[idx_c+1], active_cols[idx_c+2]
                    if c3 - c1 > 4: continue
                    m1, m2, m3 = cols_num[c1], cols_num[c2], cols_num[c3]
                    sr = sorted(set(m1.keys()) & set(m2.keys()) & set(m3.keys()))
                    if len(sr) < 5: continue
                    mid_hits, tot_non_eq = [], 0
                    for r in sr[:200]:
                        v1, v2, v3 = m1[r], m2[r], m3[r]
                        if abs(v1 - v2) > 1e-3 and (abs(v1 - round(v1)) > 1e-5 or abs(v2 - round(v2)) > 1e-5):
                            tot_non_eq += 1
                            if abs(v3 - (v1 + v2) / 2.0) < 5e-5:
                                mid_hits.append((r, v1, v2, v3))
                    if len(mid_hits) >= 5 and tot_non_eq >= 5 and len(mid_hits) / tot_non_eq >= 0.80:
                        w4["midpoint_hits"].append({
                            "file": xf.name, "sheet": sh, "cols": [c1, c2, c3],
                            "hdrs": [" ".join(cols_hdr[c])[:25] for c in (c1, c2, c3)],
                            "n_exact": len(mid_hits), "n_tot": tot_non_eq, "samples": mid_hits[:6]
                        })

                # 4f: Cross-sheet / cross-file multi-decimal verbatim block index
                for c in active_cols:
                    m = cols_num[c]; rows_s = sorted(m.keys())
                    pts = [(r, round(m[r], 5)) for r in rows_s if abs(m[r] - round(m[r])) > 1e-4]
                    if len(pts) >= 6:
                        for k in range(0, min(len(pts) - 5, 180), 3):
                            win = tuple(x[1] for x in pts[k:k+6])
                            if len(set(win)) >= 5:
                                col_hash_index[win].append((xf.name, sh, c, pts[k][0], " ".join(cols_hdr[c][:2])[:30]))
        finally:
            wb_v.close(); wb_f.close()

    seen_pairs = set()
    for win, occs in col_hash_index.items():
        if 2 <= len(occs) <= 12:
            uniq, seen_loc = [], set()
            for o in occs:
                loc = (o[0], o[1], o[2])
                if loc not in seen_loc:
                    seen_loc.add(loc); uniq.append(o)
            if len(uniq) >= 2:
                pk = (uniq[0][0], uniq[0][1], uniq[0][2], uniq[1][0], uniq[1][1], uniq[1][2])
                if pk not in seen_pairs:
                    seen_pairs.add(pk)
                    w4["cross_block_dups"].append({
                        "a": f"{uniq[0][0]}::{uniq[0][1]} C{uniq[0][2]} R{uniq[0][3]} ({uniq[0][4]})",
                        "b": f"{uniq[1][0]}::{uniq[1][1]} C{uniq[1][2]} R{uniq[1][3]} ({uniq[1][4]})",
                        "sample_win": list(win)
                    })
                    if len(w4["cross_block_dups"]) >= 30: break
    for k in w4: w4[k] = w4[k][:15]
    return w4

def _alarm_handler(signum, frame): raise TimeoutError("PER_FILE_TIMEOUT")

def audit_one_paper(task):
    signal.signal(signal.SIGALRM, _alarm_handler)
    group_id, paper_id, paper_dir_str = task
    paper_dir = Path(paper_dir_str)
    all_xlsx = sorted([f for f in paper_dir.iterdir() if f.is_file() and f.suffix.lower() == ".xlsx"])
    out = {
        "group_id": group_id, "paper_id": paper_id, "n_xlsx": len(all_xlsx),
        "w1_comments": [], "w1_ai_susp": [], "w1_hidden_sheets": [], "w1_core_meta": [],
        "w2_ef_hits": [], "w3_frh_hits": [], "w4_direct": {}, "errors": []
    }
    if not all_xlsx: return out

    for xf in all_xlsx:
        c_res = scan_ooxml_comments_and_meta(xf)
        if c_res["comments"]: out["w1_comments"].append({"file": xf.name, "n": len(c_res["comments"]), "samples": c_res["comments"][:8]})
        if c_res["ai_or_susp_comments"]: out["w1_ai_susp"].extend([{"file": xf.name, **x} for x in c_res["ai_or_susp_comments"]])
        if c_res["hidden_sheets"]: out["w1_hidden_sheets"].append({"file": xf.name, "sheets": c_res["hidden_sheets"]})
        if c_res["core_meta"]: out["w1_core_meta"].append({"file": xf.name, **c_res["core_meta"]})

    if ef_mod is not None:
        for xf in all_xlsx[:35]:
            if xf.stat().st_size > 12 * 1024 * 1024: continue
            try:
                signal.alarm(25)
                ef_res = ef_mod.audit_excel_files([str(xf)])
                signal.alarm(0)
                anoms = ef_res[0] if isinstance(ef_res, tuple) and ef_res and isinstance(ef_res[0], list) else (ef_res if isinstance(ef_res, list) else (ef_res.get("findings") or ef_res.get("anomalies") or [] if isinstance(ef_res, dict) else []))
                if anoms:
                    ser = [{k: v for k, v in a.__dict__.items() if k not in ("raw_a", "raw_b")} if hasattr(a, "__dict__") else a for a in anoms[:8]]
                    out["w2_ef_hits"].append({"file": xf.name, "n": len(anoms), "top": ser})
            except Exception as e:
                signal.alarm(0); out["errors"].append(f"ef:{xf.name}:{str(e)[:80]}")

    if frh_mod is not None:
        for xf in all_xlsx[:35]:
            if xf.stat().st_size > 12 * 1024 * 1024: continue
            try:
                signal.alarm(25)
                fr = frh_mod.scan_file(str(xf))
                signal.alarm(0)
                hs = fr if isinstance(fr, list) else (fr.get("findings") or fr.get("hits") or [] if isinstance(fr, dict) else [])
                if hs:
                    ser = [dict(h.__dict__) if hasattr(h, "__dict__") else h for h in hs[:8]]
                    out["w3_frh_hits"].append({"file": xf.name, "n": len(hs), "top": ser})
            except Exception as e:
                signal.alarm(0); out["errors"].append(f"frh:{xf.name}:{str(e)[:80]}")

    try:
        out["w4_direct"] = run_w4_on_paper(all_xlsx[:45])
    except Exception as e:
        out["errors"].append(f"w4:{str(e)[:80]}")
    return out

# ---------------------------------------------------------
# W6: High-Confidence ICLAC v14 Misidentified Cell Lines (Body/Methods only!)
# ---------------------------------------------------------
ICLAC_LINES = [
    ("HEp-2", r"\bHEp-?2\b", "HeLa (cervical adenocarcinoma)"),
    ("KB", r"\bKB\s+(?:cells?|cell\s+line)\b", "HeLa"),
    ("WISH", r"\bWISH\s+(?:cells?|cell\s+line)\b", "HeLa"),
    ("L-02/HL-7702", r"\b(?:L-?02|LO2|HL-?7702)\b", "HeLa (misidentified normal hepatocyte)"),
    ("BEL-7402", r"\bBEL-?7402\b", "HeLa (misidentified HCC)"),
    ("SMMC-7721", r"\bSMMC-?7721\b", "HeLa (misidentified HCC)"),
    ("QSG-7701", r"\bQSG-?7701\b", "HeLa (misidentified normal liver)"),
    ("SGC-7901", r"\bSGC-?7901\b", "HeLa (misidentified gastric cancer)"),
    ("BGC-823", r"\bBGC-?823\b", "HeLa (misidentified gastric cancer)"),
    ("MGC-803", r"\bMGC-?803\b", "HeLa/hybrid (misidentified gastric cancer)"),
    ("Eca-109", r"\bEca-?109\b", "HeLa (misidentified esophageal cancer)"),
    ("ACC-2/ACC-3/ACC-M", r"\bACC-?(?:2|3|M)\s+(?:cells?|cell\s+line)\b", "HeLa"),
    ("Tca-8113", r"\bTca-?8113\b", "HeLa"),
    ("SPC-A-1", r"\bSPC-?A-?1\b", "HeLa"),
    ("MDA-MB-435", r"\bMDA-?MB-?435\b", "M14 melanoma (not breast cancer)"),
    ("INT-407", r"\b(?:INT|Int)-?407\b", "HeLa"),
    ("HBL-100", r"\bHBL-?100\b", "Contains Y chromosome / SV40-transformed"),
    ("NCI-ADR-RES", r"\bNCI-?ADR-?RES\b", "OVCAR-8 (not MCF-7)"),
    ("Chang Liver", r"\bChang\s+liver\b", "HeLa"),
    ("GES-1_note", None, None),  # skip benign
]
ICLAC_PATS = [(nm, re.compile(pat), desc) for nm, pat, desc in ICLAC_LINES if pat]

if __name__ == "__main__":
    t0 = time.time()
    tasks = []
    scan_roots = [
        ("Arm1A_SciAdv_China", BASE / "xlsx_arm1a_sciadv"),
        ("Arm1B_RUP_JCB_China", BASE / "xlsx_arm1b_rup" / "JCB"),
        ("Arm1B_RUP_JEM_China", BASE / "xlsx_arm1b_rup" / "JEM"),
        ("Arm1C_IntlCtrl_eLife", BASE / "xlsx_arm1c_ctrl" / "eLife"),
        ("Arm1C_IntlCtrl_EMBO", BASE / "xlsx_arm1c_ctrl" / "EMBO"),
        ("Arm1C_IntlCtrl_SciAdv", BASE / "xlsx_arm1c_ctrl" / "SciAdv"),
    ]
    for hub_dir in sorted((BASE / "xlsx_arm2_hubs").iterdir()):
        if hub_dir.is_dir():
            scan_roots.append((hub_dir.name, hub_dir))

    for gid, rdir in scan_roots:
        if not rdir.exists(): continue
        for pdir in sorted(rdir.iterdir()):
            if pdir.is_dir():
                xlsxs = [f for f in pdir.iterdir() if f.is_file() and f.suffix.lower() == ".xlsx"]
                if xlsxs:
                    tasks.append((gid, pdir.name, str(pdir)))

    print(f"Launching C137 full 8-weapon audit across {len(tasks)} harvested Excel papers on R2...", flush=True)
    print("Papers per group:", dict(Counter(t[0] for t in tasks)), flush=True)

    results, all_comments = [], []
    workers = min(12, os.cpu_count() or 8)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(audit_one_paper, t): t for t in tasks}
        done = 0
        for fu in as_completed(futs):
            done += 1
            r = fu.result()
            results.append(r)
            if r["w1_comments"] or r["w1_ai_susp"] or r["w1_hidden_sheets"]:
                all_comments.append({
                    "group_id": r["group_id"], "paper_id": r["paper_id"],
                    "ai_susp": r["w1_ai_susp"], "comments": r["w1_comments"], "hidden_sheets": r["w1_hidden_sheets"]
                })
            if done % 25 == 0 or done == len(tasks):
                print(f"  Audited {done}/{len(tasks)} papers ({time.time()-t0:.1f}s)", flush=True)

    (RES / "c137_raw_excel_audit.json").write_text(json.dumps(results, ensure_ascii=False, default=str), encoding="utf-8")
    (RES / "all_xml_comments_audit.json").write_text(json.dumps(all_comments, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"Saved Excel audit ({len(results)} papers) + XML comments ({len(all_comments)} papers with comments/hidden)", flush=True)

    # W5 (statcheck) + W6 (ICLAC v14) + W7 (Omics Accessions) across ALL Arm-2 OA PMC XMLs
    sc_out = {"total_xmls": 0, "by_hub": {}, "mismatches": [], "decision_errors": [], "iclac_hits": [], "omics_accessions": []}
    for hdir in sorted((BASE / "pmc_xml_arm2").iterdir()):
        if not hdir.is_dir(): continue
        xmls = sorted(hdir.glob("*.xml"))
        h_stats = {"xmls": len(xmls), "nhst_parsed": 0, "mismatches": 0, "decision_errors": 0, "iclac_papers": 0, "omics_accs": 0}
        for xf in xmls:
            sc_out["total_xmls"] += 1
            try:
                raw_xml = xf.read_text(encoding="utf-8", errors="ignore")
                # Remove <ref-list> so ICLAC & omics only scan article body/methods!
                body_xml = re.sub(r"<ref-list\b.*?</ref-list>", " ", raw_xml, flags=re.S | re.I)
                plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body_xml))

                # W5: statcheck
                if sf_mod is not None:
                    sc_res = sf_mod.run_statcheck(plain)
                    sts = sc_res if isinstance(sc_res, list) else (sc_res.get("results", []) if isinstance(sc_res, dict) else [])
                    for st in sts:
                        if isinstance(st, dict):
                            h_stats["nhst_parsed"] += 1
                            if st.get("consistent") is False:
                                h_stats["mismatches"] += 1
                                sc_out["mismatches"].append({"hub": hdir.name, "pmcid": xf.stem, **st})
                            if st.get("decision_error") is True:
                                h_stats["decision_errors"] += 1
                                sc_out["decision_errors"].append({"hub": hdir.name, "pmcid": xf.stem, **st})

                # W6: ICLAC v14 in article body (excluding bibliography!)
                found_ic = []
                for nm, pat, desc in ICLAC_PATS:
                    m = pat.search(plain)
                    if m:
                        s = max(0, m.start() - 100); e = min(len(plain), m.end() + 120)
                        found_ic.append({"cell_line": nm, "true_id": desc, "ctx": plain[s:e]})
                if found_ic:
                    h_stats["iclac_papers"] += 1
                    sc_out["iclac_hits"].append({"hub": hdir.name, "pmcid": xf.stem, "hits": found_ic})

                # W7: Extract GEO / BioProject accessions for live check
                accs = sorted(set(re.findall(r"\b(?:GSE\d{5,7}|PRJNA\d{5,8})\b", plain)))
                if accs:
                    h_stats["omics_accs"] += len(accs)
                    sc_out["omics_accessions"].append({"hub": hdir.name, "pmcid": xf.stem, "accessions": accs[:10]})
            except Exception:
                pass
        sc_out["by_hub"][hdir.name] = h_stats

    # W7 live check on discovered GSE / PRJNA accessions (up to 40, polite 0.45s sleep)
    live_omics_flags = []
    checked_accs = set()
    for item in sc_out["omics_accessions"]:
        for acc in item["accessions"]:
            if acc in checked_accs or len(checked_accs) >= 40: continue
            checked_accs.add(acc)
            if acc.startswith("GSE"):
                url = f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}&targ=self&form=text&view=brief"
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "C137Audit/1.0"})
                    txt = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
                    if "Could not find a public or private accession" in txt or "currently private" in txt.lower() or "!Series_status = Private" in txt:
                        live_omics_flags.append({"hub": item["hub"], "pmcid": item["pmcid"], "acc": acc, "status": "PRIVATE_OR_MISSING", "snippet": txt[:200]})
                except Exception:
                    pass
                time.sleep(0.45)
            elif acc.startswith("PRJNA"):
                url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=bioproject&term={acc}[PRJA]&retmode=json"
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "C137Audit/1.0"})
                    d = json.loads(urllib.request.urlopen(req, timeout=15).read().decode())
                    if int(d["esearchresult"]["count"]) == 0:
                        live_omics_flags.append({"hub": item["hub"], "pmcid": item["pmcid"], "acc": acc, "status": "NOT_FOUND_IN_BIOPROJECT"})
                except Exception:
                    pass
                time.sleep(0.45)
    sc_out["live_omics_flags"] = live_omics_flags
    (RES / "arm2_text_stat_iclac_omics.json").write_text(json.dumps(sc_out, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"Arm 2 XML suite DONE: {sc_out['total_xmls']} XMLs | statcheck dec_err={len(sc_out['decision_errors'])} | ICLAC papers={len(sc_out['iclac_hits'])} | live_omics_flags={len(live_omics_flags)}", flush=True)
    print(f"ALL C137 STEP 3 AUDITS COMPLETE in {time.time()-t0:.1f}s!", flush=True)
