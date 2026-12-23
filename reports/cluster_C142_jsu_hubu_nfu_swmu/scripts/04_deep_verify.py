import json
import math
import os
import re
import zipfile
from collections import defaultdict
from xml.etree import ElementTree as ET
import numpy as np
from scipy import stats

WORK_DIR = os.path.expanduser("~/audit_C142")
with open(os.path.join(WORK_DIR, "03_triage.json"), "r", encoding="utf-8") as f:
    TRIAGE = json.load(f)
with open(os.path.join(WORK_DIR, "02_workbooks_manifest.json"), "r", encoding="utf-8") as f:
    MAN = {r["pmcid"]: r for r in json.load(f)}

flagged = sorted([r for r in TRIAGE if r["score"] >= 10], key=lambda x: (-x["score"], x["cohort"]))
print(f"Deep-verifying {len(flagged)} flagged papers...", flush=True)


def parse_cell_ref(ref):
    m = re.match(r"([A-Z]+)(\d+)", ref)
    if not m:
        return 0, 0
    col_s, row_s = m.group(1), m.group(2)
    c = 0
    for ch in col_s:
        c = c * 26 + (ord(ch) - 64)
    return int(row_s) - 1, c - 1


def col_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def decimal_places(x):
    if not math.isfinite(x):
        return 0
    s = f"{x:.10f}".rstrip("0")
    return len(s.split(".")[1]) if "." in s else 0


def load_sheet_grids(path):
    """Load sheet names, grids, core.xml, and formula counts for deep inspection."""
    meta = {"core": {}, "sheets": {}, "total_formulas": 0}
    with zipfile.ZipFile(path, "r") as zf:
        names = zf.namelist()
        if "docProps/core.xml" in names:
            try:
                root = ET.fromstring(zf.read("docProps/core.xml"))
                for el in root:
                    tag = el.tag.split("}")[-1]
                    if el.text and el.text.strip():
                        meta["core"][tag] = el.text.strip()
            except Exception:
                pass
        shared = []
        if "xl/sharedStrings.xml" in names:
            try:
                root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
                for si in root:
                    if si.tag.endswith("}si"):
                        shared.append("".join(el.text for el in si.iter() if el.tag.endswith("}t") and el.text))
            except Exception:
                pass
        sheet_map = {}
        if "xl/workbook.xml" in names and "xl/_rels/workbook.xml.rels" in names:
            try:
                rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
                r2t = {}
                for rel in rels:
                    rid = rel.attrib.get("Id")
                    tgt = rel.attrib.get("Target", "").lstrip("/")
                    if tgt and not tgt.startswith("xl/"):
                        tgt = "xl/" + tgt
                    if rid:
                        r2t[rid] = tgt
                wb = ET.fromstring(zf.read("xl/workbook.xml"))
                for sh in wb.iter():
                    if sh.tag.endswith("}sheet"):
                        nm = sh.attrib.get("name", "Sheet")
                        rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
                        if rid in r2t:
                            sheet_map[r2t[rid]] = nm
            except Exception:
                pass
        for sf in sorted([n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n, re.I)]):
            if zf.getinfo(sf).file_size > 18 * 1024 * 1024:
                continue
            sn = sheet_map.get(sf, os.path.basename(sf))
            grid = {}
            try:
                root = ET.fromstring(zf.read(sf))
            except Exception:
                continue
            for c_el in root.iter():
                if not c_el.tag.endswith("}c"):
                    continue
                ref = c_el.attrib.get("r", "")
                if not ref:
                    continue
                r, c = parse_cell_ref(ref)
                if r > 6000 or c > 150:
                    continue
                ct = c_el.attrib.get("t", "")
                ft, vt, ist = None, None, None
                for ch in c_el:
                    t = ch.tag.split("}")[-1]
                    if t == "f" and ch.text:
                        ft = ch.text.strip()
                        meta["total_formulas"] += 1
                    elif t == "v" and ch.text is not None:
                        vt = ch.text
                    elif t == "is":
                        ist = "".join(e.text for e in ch.iter() if e.tag.endswith("}t") and e.text)
                val = None
                if ct == "s" and vt is not None:
                    try:
                        val = shared[int(vt)]
                    except Exception:
                        val = vt
                elif ct == "inlineStr":
                    val = ist
                elif ct == "str":
                    val = vt
                elif vt is not None:
                    try:
                        fv = float(vt)
                        if math.isfinite(fv):
                            val = fv
                    except Exception:
                        val = vt
                if val is not None:
                    grid[(r, c)] = (val, ft)
            meta["sheets"][sn] = grid
    return meta


def get_col_header(grid, col, start_row):
    hdrs = []
    for r in range(max(0, start_row - 5), start_row):
        v = grid.get((r, col), (None, None))[0]
        if isinstance(v, str) and v.strip():
            hdrs.append(v.strip()[:60])
    return " / ".join(hdrs[-2:]) if hdrs else "(no_hdr)"


XAXIS_PAT = re.compile(
    r"(wavenumber|wavelength|time|min|sec|hour|day|2\s*theta|two\s*theta|theta|angle|potential|voltage|current|frequency|freq|hz|energy|ev|binding|shift|ppm|nm|cm-1|cm\^-1|m/z|mz|retention|rt|temp|temperature|position|distance|cycle|step|index|id|gene|sample|x\s*axis|binding\s*energy|raman)",
    re.I,
)


def is_monotonic(arr):
    if len(arr) < 5:
        return False
    d = np.diff(arr)
    return bool(np.all(d >= -1e-12) or np.all(d <= 1e-12))


def inspect_paper(rec):
    pmcid = rec["pmcid"]
    cohort = rec["cohort"]
    man_rec = MAN.get(pmcid, {})
    xl_map = {os.path.basename(p): p for p in man_rec.get("excel_files", [])}
    report = {
        "pmcid": pmcid,
        "doi": rec["doi"],
        "cohort": cohort,
        "year": rec["year"],
        "journal": rec["journal"],
        "pi_name": rec["pi_name"],
        "author_role": rec["author_role"],
        "has_china_coauthor": rec.get("has_china_coauthor"),
        "title": rec["title"],
        "high_conf_findings": [],
        "raw_meta": [],
    }
    for wb_res in rec.get("wb_results", []):
        fn = wb_res.get("file", "")
        fp = xl_map.get(fn)
        if not fp or not os.path.exists(fp):
            continue
        meta = load_sheet_grids(fp)
        report["raw_meta"].append({
            "file": fn,
            "core": meta["core"],
            "total_formulas": meta["total_formulas"],
            "n_sheets": len(meta["sheets"]),
        })

        # A. Check const_offset_tail_lock with headers!
        for item in wb_res.get("const_offset_tail_lock", [])[:12]:
            s1, s2 = item["s1"], item["s2"]
            c1_l, c2_l = item["c1"], item["c2"]
            g1 = meta["sheets"].get(s1, {})
            g2 = meta["sheets"].get(s2, {})
            _, c1 = parse_cell_ref(c1_l + "1")
            _, c2 = parse_cell_ref(c2_l + "1")
            h1 = get_col_header(g1, c1, 5)
            h2 = get_col_header(g2, c2, 5)
            # Check if both are x-axis
            if XAXIS_PAT.search(h1) and XAXIS_PAT.search(h2):
                continue
            # Also check actual column numbers
            vals1 = [v for (r, c), (v, f) in sorted(g1.items()) if c == c1 and isinstance(v, (int, float)) and f is None]
            vals2 = [v for (r, c), (v, f) in sorted(g2.items()) if c == c2 and isinstance(v, (int, float)) and f is None]
            n = min(len(vals1), len(vals2))
            if n < 4:
                continue
            a, b = np.array(vals1[:n]), np.array(vals2[:n])
            if is_monotonic(a) and is_monotonic(b):
                # Monotonic could be stacked spectra offset for plotting — flag clearly as STACKED_CHECK!
                mono_note = "MONOTONIC"
            else:
                mono_note = "NON_MONOTONIC"
            report["high_conf_findings"].append({
                "type": item["kind"],
                "file": fn,
                "s1": s1, "c1": c1_l, "h1": h1,
                "s2": s2, "c2": c2_l, "h2": h2,
                "n": n,
                "delta_or_tail": item.get("delta", item.get("n_tail_match")),
                "mono": mono_note,
                "sample_a": item["sample_a"],
                "sample_b": item["sample_b"],
                "formulas_wb": meta["total_formulas"],
            })

        # B. Check const_ratio_affine with headers & non-monotonicity!
        for item in wb_res.get("const_ratio_affine", [])[:12]:
            s1, s2 = item["s1"], item["s2"]
            c1_l, c2_l = item["c1"], item["c2"]
            g1 = meta["sheets"].get(s1, {})
            g2 = meta["sheets"].get(s2, {})
            _, c1 = parse_cell_ref(c1_l + "1")
            _, c2 = parse_cell_ref(c2_l + "1")
            h1 = get_col_header(g1, c1, 5)
            h2 = get_col_header(g2, c2, 5)
            if XAXIS_PAT.search(h1) and XAXIS_PAT.search(h2):
                continue
            vals1 = [v for (r, c), (v, f) in sorted(g1.items()) if c == c1 and isinstance(v, (int, float)) and f is None]
            vals2 = [v for (r, c), (v, f) in sorted(g2.items()) if c == c2 and isinstance(v, (int, float)) and f is None]
            n = min(len(vals1), len(vals2))
            if n < 6:
                continue
            a, b = np.array(vals1[:n]), np.array(vals2[:n])
            mono_note = "MONOTONIC" if (is_monotonic(a) and is_monotonic(b)) else "NON_MONOTONIC"
            report["high_conf_findings"].append({
                "type": item["kind"],
                "file": fn,
                "s1": s1, "c1": c1_l, "h1": h1,
                "s2": s2, "c2": c2_l, "h2": h2,
                "n": n,
                "r": item["r"],
                "slope": item["slope"],
                "intercept": item["intercept"],
                "ratio_cv": item["ratio_cv"],
                "max_rel_resid": item["max_rel_resid"],
                "mono": mono_note,
                "sample_a": item["sample_a"],
                "sample_b": item["sample_b"],
                "formulas_wb": meta["total_formulas"],
            })

        # C. Check exact_clones ONLY filtering out x-axes & monotonic arrays & identical headers!
        kept_clones = 0
        for item in wb_res.get("exact_clones", []):
            if kept_clones >= 6:
                break
            s1, s2 = item["s1"], item["s2"]
            r1_start, c1 = parse_cell_ref(item["ref1"].split(":")[0])
            r2_start, c2 = parse_cell_ref(item["ref2"].split(":")[0])
            g1 = meta["sheets"].get(s1, {})
            g2 = meta["sheets"].get(s2, {})
            h1 = get_col_header(g1, c1, r1_start)
            h2 = get_col_header(g2, c2, r2_start)
            if XAXIS_PAT.search(h1) or XAXIS_PAT.search(h2):
                continue
            smp = np.array(item["sample"], dtype=float)
            # Reject simple monotonic sequences (likely x-axes)
            if len(smp) >= 4 and (np.all(np.diff(smp) >= 0) or np.all(np.diff(smp) <= 0)):
                continue
            # Require non-trivial decimal precision
            if item.get("n_dp4", 0) < 3:
                continue
            kept_clones += 1
            report["high_conf_findings"].append({
                "type": "exact_clone_nonmono_hp",
                "file": fn,
                "s1": s1, "ref1": item["ref1"], "h1": h1,
                "s2": s2, "ref2": item["ref2"], "h2": h2,
                "sample": item["sample"],
                "formulas_wb": meta["total_formulas"],
            })

        # D. Keyboard walks, midpoints (if >= 8)
        for kw in wb_res.get("keyboard_walk", []):
            report["high_conf_findings"].append({"type": "keyboard_walk", "file": fn, **kw})
        if wb_res.get("n_midpoints", 0) >= 8:
            report["high_conf_findings"].append({
                "type": "many_midpoints",
                "file": fn,
                "n_midpoints": wb_res["n_midpoints"],
                "sample": wb_res["midpoints"][:5],
            })
    return report


reports = [inspect_paper(r) for r in flagged]
with open(os.path.join(WORK_DIR, "04_deep_verify.json"), "w", encoding="utf-8") as f:
    json.dump(reports, f, indent=2)

# Print concise high-signal summary!
print("=== DEEP VERIFIED HIGH-SIGNAL CANDIDATES ===", flush=True)
for rep in reports:
    hc = rep["high_conf_findings"]
    if not hc:
        continue
    # Prioritize non-monotonic ratios, offsets, exact clones
    n_off = sum(1 for x in hc if x["type"] in ("constant_offset", "decimal_tail_lock"))
    n_rat = sum(1 for x in hc if x["type"] in ("constant_ratio", "affine_1d"))
    n_clo = sum(1 for x in hc if x["type"] == "exact_clone_nonmono_hp")
    n_kw = sum(1 for x in hc if x["type"] == "keyboard_walk")
    n_mid = sum(1 for x in hc if x["type"] == "many_midpoints")
    if (n_off + n_rat + n_clo + n_kw + n_mid) == 0:
        continue
    print(f"\n>>> [{rep['cohort']}] {rep['pmcid']} | {rep['doi']} | {rep['year']} | {rep['pi_name']} | off={n_off} rat={n_rat} clo={n_clo} kw={n_kw} mid={n_mid}", flush=True)
    for m in rep["raw_meta"][:2]:
        cr = m["core"].get("creator", "")
        lm = m["core"].get("lastModifiedBy", "")
        md = m["core"].get("modified", "")
        print(f"    WB={m['file']} | f={m['total_formulas']} | sheets={m['n_sheets']} | creator='{cr}' | lastMod='{lm}' | mod='{md}'", flush=True)
    for x in hc[:6]:
        if x["type"] in ("constant_offset", "decimal_tail_lock"):
            print(f"    [{x['type']} {x['mono']}] {x['s1']}!{x['c1']}({x['h1'][:22]}) vs {x['s2']}!{x['c2']}({x['h2'][:22]}) n={x['n']} delta/tail={x['delta_or_tail']} a={x['sample_a'][:3]} b={x['sample_b'][:3]}", flush=True)
        elif x["type"] in ("constant_ratio", "affine_1d"):
            print(f"    [{x['type']} {x['mono']}] {x['s1']}!{x['c1']}({x['h1'][:22]}) vs {x['s2']}!{x['c2']}({x['h2'][:22]}) n={x['n']} r={x['r']} slope={x['slope']} int={x['intercept']} cv={x['ratio_cv']} a={x['sample_a'][:3]} b={x['sample_b'][:3]}", flush=True)
        elif x["type"] == "exact_clone_nonmono_hp":
            print(f"    [CLONE] {x['s1']}!{x['ref1']}({x['h1'][:24]}) == {x['s2']}!{x['ref2']}({x['h2'][:24]}) smp={x['sample']}", flush=True)
        elif x["type"] == "keyboard_walk":
            print(f"    [KBWALK] {x['sheet']} n={x['n_dp2']} asc={x['asc_pairs']}(p={x['p_asc']:.2e}) adj={x['adj_pairs']}(p={x['p_adj']:.2e})", flush=True)
        elif x["type"] == "many_midpoints":
            print(f"    [MIDPTS] n={x['n_midpoints']} smp={x['sample'][:2]}", flush=True)
