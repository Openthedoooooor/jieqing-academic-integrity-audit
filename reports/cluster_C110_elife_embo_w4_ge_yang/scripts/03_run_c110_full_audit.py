#!/usr/bin/env python3
"""
03_run_c110_full_audit.py
Comprehensive multi-weapon forensic audit on R2 for ALL Cluster C110 papers
(Arm 1A eLife China, Arm 1B EMBO China, Arm 1C US/EU Top-6 Control, Arm 2 Four Hubs):
  W1: Mandatory xl/comments*.xml, xl/threadedComments/*.xml, hidden sheets & docProps/core.xml audit
  W2: v1.1 excel_forensics.py (per-file safe invocation)
  W3: formula_rng_hunter/excel_formula_rng_hunter.py (F1-F6 with rational guard)
  W4: Direct cell-level scanners:
      4a constant-ratio scaling (within-sheet & cross-sheet)
      4b integer-prefix decimal-tail-preserving edits (varying integer offsets)
      4c midpoint synthetic 3rd replicate C=(A+B)/2 (0 formula)
      4d constant-offset columns/rows (+0.1/+0.2/+0.5/+1.0/+2.0) & arithmetic progressions
      4e keyboard sequential 4+ digit fractional runs (with k/81, k/162 rational guard)
      4f intra-file & cross-file multi-decimal verbatim block cloning
  W5: Arm 2 OA PMC XML statcheck audit (vector_excel/stat_forensics.py)
Runs parallelized across R2 CPU cores with per-paper JSON checkpointing!
"""
import os, re, sys, json, math, time, signal, zipfile, traceback
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import openpyxl

ROOT = Path("/home/auditor/10T3/paper_audit")
BASE = ROOT / "cluster_C110_elife_embo_w4_ge_yang"
RES = BASE / "results"
RES.mkdir(exist_ok=True)

sys.path.insert(0, str(ROOT / "vector_excel"))
sys.path.insert(0, str(ROOT / "formula_rng_hunter"))

try:
    import excel_forensics as ef_mod
except Exception:
    ef_mod = None

try:
    import excel_formula_rng_hunter as frh_mod
except Exception:
    frh_mod = None

try:
    import stat_forensics as sf_mod
except Exception:
    sf_mod = None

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
            # Core metadata
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(z.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if el.text and el.text.strip():
                            res["core_meta"][tag] = el.text.strip()[:120]
                except Exception:
                    pass
            # Hidden / veryHidden sheets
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
            # Legacy comments: xl/comments*.xml
            for nm in names:
                if re.match(r'^xl/comments\d*\.xml$', nm, re.I):
                    try:
                        root = ET.fromstring(z.read(nm))
                        authors = []
                        for a in root.iter():
                            if a.tag.endswith("}author") or a.tag == "author":
                                authors.append((a.text or "").strip())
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
                # Modern Excel 365 threaded comments: xl/threadedComments/*.xml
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
# W4: Fast Direct Cell-Level Forensic Scanners
# ---------------------------------------------------------
SEQ4_PATS = {"1234", "2345", "3456", "4567", "5678", "6789", "7890", "8901", "9012",
             "9876", "8765", "7654", "6543", "5432", "4321", "3210", "2109", "1098", "0987"}
BENIGN_RATIO_HDRS = {"richfactor", "foldenrichment", "lower", "upper", "ci", "sem", "se", "qvalue", "p.adjust", "padj", "fdr", "mean diff"}

def is_rational_trap(v):
    """Guard against k/81, k/162, k/999, k/37, k/27 decimal repeating cycles (e.g. 1/81 = 0.012345679)."""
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
        "keyboard_seq_hits": [],
        "cross_block_dups": [],
        "formula_rng_direct": [],
    }
    # Store column signatures across all sheets/files for cross-sheet/cross-file verbatim & ratio cloning!
    all_col_vecs = []  # (file, sheet, col_idx, header, [(r, val), ...])
    col_hash_index = defaultdict(list)  # tuple of 6+ rounded multi-dec floats -> list of (file, sheet, col_idx, start_r, header)

    for xf in xlsx_files:
        if xf.suffix.lower() != ".xlsx":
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
                cols_num = defaultdict(dict)   # c -> {r: float}
                cols_hdr = defaultdict(list)   # c -> list of string labels
                formula_cells = set()
                susp_formulas = []
                max_r = 0

                for r_idx, (rv, rf) in enumerate(zip(ws_v.iter_rows(values_only=True), ws_f.iter_rows(values_only=True)), 1):
                    if r_idx > 4000:
                        break
                    max_r = r_idx
                    for c_idx, (vv, vf) in enumerate(zip(rv, rf), 1):
                        if c_idx > 120:
                            break
                        is_f = isinstance(vf, str) and vf.startswith("=")
                        if is_f:
                            formula_cells.add((r_idx, c_idx))
                            if re.search(r'\b(RAND|RANDBETWEEN|RANDARRAY)\s*\(', vf, re.I):
                                susp_formulas.append((r_idx, c_idx, vf[:80]))
                        if isinstance(vv, str) and vv.strip():
                            if len(cols_hdr[c_idx]) < 3:
                                cols_hdr[c_idx].append(vv.strip()[:50])
                        elif isinstance(vv, (int, float)) and not isinstance(vv, bool) and math.isfinite(vv):
                            if not is_f:
                                cols_num[c_idx][r_idx] = float(vv)

                if susp_formulas:
                    w4["formula_rng_direct"].append({"file": xf.name, "sheet": sh, "count": len(susp_formulas), "samples": susp_formulas[:6]})

                # 4e: Keyboard sequential 4+ digit fractional runs per column
                for c, rmap in cols_num.items():
                    seq_cells = []
                    non_int_cnt = 0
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

                # Pre-filter active numeric columns for pairwise within-sheet scans
                active_cols = sorted([c for c, m in cols_num.items() if len(m) >= 5])
                if len(active_cols) <= 80:
                    for i_idx in range(len(active_cols)):
                        c1 = active_cols[i_idx]
                        m1 = cols_num[c1]
                        h1 = " ".join(cols_hdr[c1]).lower()
                        for j_idx in range(i_idx + 1, len(active_cols)):
                            c2 = active_cols[j_idx]
                            m2 = cols_num[c2]
                            h2 = " ".join(cols_hdr[c2]).lower()
                            shared_r = sorted(set(m1.keys()) & set(m2.keys()))
                            if len(shared_r) < 5:
                                continue

                            # Skip obvious benign derived columns for ratio
                            skip_ratio = any(k in h1 or k in h2 for k in BENIGN_RATIO_HDRS)

                            # 4a: Constant non-1 ratio scaling (e.g. 0.4804x, 0.8802x, 0.98x, 1.6276x)
                            if not skip_ratio:
                                ratios = []
                                for r in shared_r[:300]:
                                    v1, v2 = m1[r], m2[r]
                                    if abs(v1) > 1e-5 and abs(v2) > 1e-5 and (abs(v1 - round(v1)) > 1e-6 or abs(v2 - round(v2)) > 1e-6):
                                        ratios.append((r, v1, v2, v2 / v1))
                                if len(ratios) >= 5:
                                    # Cluster around median or mode ratio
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

                            # 4b & 4d: Constant non-zero offset AND varying integer-prefix decimal-tail-preserving edits!
                            diffs = []
                            int_tail_hits = []
                            for r in shared_r[:300]:
                                v1, v2 = m1[r], m2[r]
                                if abs(v1 - round(v1)) > 1e-4 and abs(v2 - round(v2)) > 1e-4:
                                    d = v2 - v1
                                    if abs(d) > 1e-5:
                                        diffs.append((r, v1, v2, round(d, 5)))
                                        if abs(d - round(d)) < 5e-4 and abs(round(d)) >= 1:
                                            # Check at least 2 decimal places preserved!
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

                # 4c: Exact midpoint 3rd replicate C = (A + B) / 2 (consecutive columns)
                for idx_c in range(len(active_cols) - 2):
                    c1, c2, c3 = active_cols[idx_c], active_cols[idx_c+1], active_cols[idx_c+2]
                    if c3 - c1 > 4: continue
                    m1, m2, m3 = cols_num[c1], cols_num[c2], cols_num[c3]
                    sr = sorted(set(m1.keys()) & set(m2.keys()) & set(m3.keys()))
                    if len(sr) < 5: continue
                    mid_hits = []
                    tot_non_eq = 0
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
                            "n_exact": len(mid_hits), "n_tot": tot_non_eq,
                            "samples": mid_hits[:6]
                        })

                # Index multi-decimal column windows (size 6) for cross-sheet / cross-file verbatim cloning (4f)
                for c in active_cols:
                    m = cols_num[c]
                    rows_s = sorted(m.keys())
                    # Extract non-integer floats with >= 2 decimals
                    pts = [(r, round(m[r], 5)) for r in rows_s if abs(m[r] - round(m[r])) > 1e-4]
                    if len(pts) >= 6:
                        # Use sliding step=3 windows of 6 unique floats
                        for k in range(0, min(len(pts) - 5, 180), 3):
                            win = tuple(x[1] for x in pts[k:k+6])
                            if len(set(win)) >= 5:
                                col_hash_index[win].append((xf.name, sh, c, pts[k][0], " ".join(cols_hdr[c][:2])[:30]))
        finally:
            wb_v.close()
            wb_f.close()

    # Aggregate 4f cross-sheet / cross-file / cross-column verbatim clones
    seen_pairs = set()
    for win, occs in col_hash_index.items():
        if len(occs) >= 2 and len(occs) <= 12:
            # Group unique (file, sheet, col)
            uniq = []
            seen_loc = set()
            for o in occs:
                loc = (o[0], o[1], o[2])
                if loc not in seen_loc:
                    seen_loc.add(loc); uniq.append(o)
            if len(uniq) >= 2:
                pair_key = (uniq[0][0], uniq[0][1], uniq[0][2], uniq[1][0], uniq[1][1], uniq[1][2])
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    w4["cross_block_dups"].append({
                        "a": f"{uniq[0][0]}::{uniq[0][1]} C{uniq[0][2]} R{uniq[0][3]} ({uniq[0][4]})",
                        "b": f"{uniq[1][0]}::{uniq[1][1]} C{uniq[1][2]} R{uniq[1][3]} ({uniq[1][4]})",
                        "sample_win": list(win)
                    })
                    if len(w4["cross_block_dups"]) >= 30:
                        break
    # Cap verbose lists per paper
    for k in w4:
        w4[k] = w4[k][:15]
    return w4

# ---------------------------------------------------------
# Combined per-paper worker (W1 + W2 + W3 + W4)
# ---------------------------------------------------------
def _alarm_handler(signum, frame):
    raise TimeoutError("PER_FILE_TIMEOUT")

def audit_one_paper(task):
    signal.signal(signal.SIGALRM, _alarm_handler)
    group_id, paper_id, paper_dir_str = task
    paper_dir = Path(paper_dir_str)
    # Prefer converted .xlsx over raw .xls so no duplicate scanning
    all_xlsx = sorted([f for f in paper_dir.iterdir() if f.is_file() and f.suffix.lower() == ".xlsx"])
    # Check if any unconverted .xls remained
    raw_xls = [f for f in paper_dir.iterdir() if f.is_file() and f.suffix.lower() == ".xls"]

    out = {
        "group_id": group_id,
        "paper_id": paper_id,
        "n_xlsx": len(all_xlsx),
        "n_raw_xls": len(raw_xls),
        "w1_comments": [],
        "w1_ai_susp": [],
        "w1_hidden_sheets": [],
        "w2_ef_hits": [],
        "w3_frh_hits": [],
        "w4_direct": {},
        "errors": []
    }
    if not all_xlsx:
        return out

    # W1: Comments & hidden sheets on EVERY workbook
    for xf in all_xlsx:
        c_res = scan_ooxml_comments_and_meta(xf)
        if c_res["comments"]:
            out["w1_comments"].append({"file": xf.name, "n": len(c_res["comments"]), "samples": c_res["comments"][:8]})
        if c_res["ai_or_susp_comments"]:
            out["w1_ai_susp"].extend([{"file": xf.name, **x} for x in c_res["ai_or_susp_comments"]])
        if c_res["hidden_sheets"]:
            out["w1_hidden_sheets"].append({"file": xf.name, "sheets": c_res["hidden_sheets"]})

    # W2: v1.1 excel_forensics.py::audit_excel_files per-file (skip giant > 12 MB files to avoid hangs)
    if ef_mod is not None:
        for xf in all_xlsx[:35]:
            if xf.stat().st_size > 12 * 1024 * 1024:
                continue
            try:
                signal.alarm(25)
                ef_res = ef_mod.audit_excel_files([str(xf)])
                signal.alarm(0)
                anoms = []
                if isinstance(ef_res, tuple) and len(ef_res) >= 1:
                    anoms = ef_res[0] if isinstance(ef_res[0], list) else []
                elif isinstance(ef_res, list):
                    anoms = ef_res
                elif isinstance(ef_res, dict):
                    anoms = ef_res.get("findings") or ef_res.get("anomalies") or ef_res.get("hits") or []
                if anoms:
                    ser = []
                    for a in anoms[:8]:
                        if hasattr(a, "__dict__"):
                            d_a = {k: v for k, v in a.__dict__.items() if k not in ("raw_a", "raw_b")}
                            ser.append(d_a)
                        else:
                            ser.append(a)
                    out["w2_ef_hits"].append({"file": xf.name, "n": len(anoms), "top": ser})
            except Exception as e:
                signal.alarm(0)
                out["errors"].append(f"ef:{xf.name}:{str(e)[:80]}")

    # W3: formula_rng_hunter::scan_file per-file (F1-F6 + comments!)
    if frh_mod is not None:
        for xf in all_xlsx[:35]:
            if xf.stat().st_size > 12 * 1024 * 1024:
                continue
            try:
                signal.alarm(25)
                fr = frh_mod.scan_file(str(xf))
                signal.alarm(0)
                hs = fr if isinstance(fr, list) else (fr.get("findings") or fr.get("hits") or [] if isinstance(fr, dict) else [])
                if hs:
                    ser = []
                    for h in hs[:8]:
                        if hasattr(h, "__dict__"):
                            ser.append(dict(h.__dict__))
                        else:
                            ser.append(h)
                    out["w3_frh_hits"].append({"file": xf.name, "n": len(hs), "top": ser})
            except Exception as e:
                signal.alarm(0)
                out["errors"].append(f"frh:{xf.name}:{str(e)[:80]}")

    # W4: Direct cell-level scanners across all workbooks of the paper
    try:
        out["w4_direct"] = run_w4_on_paper(all_xlsx[:45])
    except Exception as e:
        out["errors"].append(f"w4:{str(e)[:80]}")

    return out

if __name__ == "__main__":
    t0 = time.time()
    tasks = []
    # Collect ALL harvested paper dirs across Arm 1A, Arm 1B, Arm 1C (3 sub-cohorts), Arm 2 (4 hubs)
    scan_roots = [
        ("Arm1A_eLife_China", BASE / "xlsx_arm1_elife"),
        ("Arm1B_EMBO_China", BASE / "xlsx_arm1_embo"),
        ("Arm1C_IntlCtrl_JCI", BASE / "xlsx_arm1_intl_ctrl" / "JCI"),
        ("Arm1C_IntlCtrl_PLOSB", BASE / "xlsx_arm1_intl_ctrl" / "PLOS_Biology"),
        ("Arm1C_IntlCtrl_eLife_EMBO", BASE / "xlsx_arm1_intl_ctrl" / "eLife_EMBO"),
    ]
    for hub_dir in sorted((BASE / "xlsx_arm2_hubs").iterdir()):
        if hub_dir.is_dir():
            scan_roots.append((hub_dir.name, hub_dir))

    for gid, rdir in scan_roots:
        if not rdir.exists(): continue
        for pdir in sorted(rdir.iterdir()):
            if pdir.is_dir():
                xlsxs = [f for f in pdir.iterdir() if f.is_file() and f.suffix.lower() in (".xlsx", ".xls")]
                if xlsxs:
                    tasks.append((gid, pdir.name, str(pdir)))

    print(f"Launching full multi-weapon audit across {len(tasks)} harvested Excel papers on R2...", flush=True)
    by_grp_cnt = Counter(t[0] for t in tasks)
    print("Papers per group:", dict(by_grp_cnt), flush=True)

    results = []
    all_comments_dump = []
    workers = min(12, os.cpu_count() or 8)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(audit_one_paper, t): t for t in tasks}
        done = 0
        for fu in as_completed(futs):
            done += 1
            r = fu.result()
            results.append(r)
            if r["w1_comments"] or r["w1_ai_susp"] or r["w1_hidden_sheets"]:
                all_comments_dump.append({
                    "group_id": r["group_id"], "paper_id": r["paper_id"],
                    "ai_susp": r["w1_ai_susp"], "comments": r["w1_comments"], "hidden_sheets": r["w1_hidden_sheets"]
                })
            if done % 25 == 0 or done == len(tasks):
                print(f"  Audited {done}/{len(tasks)} papers ({time.time()-t0:.1f}s)", flush=True)

    (RES / "c110_raw_excel_audit.json").write_text(json.dumps(results, ensure_ascii=False, default=str), encoding="utf-8")
    (RES / "all_xml_comments_audit.json").write_text(json.dumps(all_comments_dump, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"Saved Excel audit ({len(results)} papers) + XML comments audit ({len(all_comments_dump)} papers with comments/hidden sheets)!", flush=True)

    # W5: Arm 2 OA PMC XML statcheck
    sc_out = {"total_xmls": 0, "by_hub": {}, "mismatches": [], "decision_errors": []}
    if sf_mod is not None:
        for hdir in sorted((BASE / "pmc_xml_arm2").iterdir()):
            if not hdir.is_dir(): continue
            xmls = sorted(hdir.glob("*.xml"))
            h_stats = {"xmls": len(xmls), "nhst_parsed": 0, "mismatches": 0, "decision_errors": 0}
            for xf in xmls:
                sc_out["total_xmls"] += 1
                try:
                    txt = xf.read_text(encoding="utf-8", errors="ignore")
                    # Strip XML tags cleanly for statcheck text
                    plain = re.sub(r'<[^>]+>', ' ', txt)
                    plain = re.sub(r'\s+', ' ', plain)
                    sc_res = sf_mod.run_statcheck(plain)
                    stats = sc_res if isinstance(sc_res, list) else (sc_res.get("results", []) if isinstance(sc_res, dict) else [])
                    for st in stats:
                        if isinstance(st, dict):
                            h_stats["nhst_parsed"] += 1
                            if st.get("consistent") is False:
                                h_stats["mismatches"] += 1
                                sc_out["mismatches"].append({"hub": hdir.name, "pmcid": xf.stem, **st})
                            if st.get("decision_error") is True:
                                h_stats["decision_errors"] += 1
                                sc_out["decision_errors"].append({"hub": hdir.name, "pmcid": xf.stem, **st})
                except Exception:
                    pass
            sc_out["by_hub"][hdir.name] = h_stats
    (RES / "arm2_statcheck_audit.json").write_text(json.dumps(sc_out, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"Arm 2 statcheck DONE: {sc_out['total_xmls']} XMLs, by_hub={sc_out['by_hub']}", flush=True)
    print(f"ALL STEP 4 AUDITS COMPLETE in {time.time()-t0:.1f}s!", flush=True)
