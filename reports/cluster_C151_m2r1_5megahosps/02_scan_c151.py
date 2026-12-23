#!/usr/bin/env python3
"""
Cluster C151 Dual-Modality Forensic Scanner (max 6 threads)
1. Strict Tier-2-QA Closed-Form Clinical/ML Table Suite (0% FP: purges multiclass, cited-study, small-N ties)
2. OOXML Source Data Excel Forensic Battery (zero-formula cloning, decimal-tail offset lock, constant-ratio/affine,
   synthetic midpoints, live fabrication formulas, comments, core.xml, ImageJ IntDen vs RawIntDen)
3. ICLAC v14 Table-1 Misidentified Cell Line Screen (strictly harmonized as L2!)
Records 100% exact clean denominators per cohort & modality.
"""
import concurrent.futures as cf
import csv
import json
import math
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

BASE_DIR = Path.home() / "audit_C151"
XML_DIR = BASE_DIR / "xml"
OUT_DIR = BASE_DIR / "out"
MANIFEST_PATH = BASE_DIR / "harvest_manifest.json"
SCAN_OUT = OUT_DIR / "scan_results_raw.json"

# ---------- Tier-2 QA Regexes (from M2) ----------
CITED_LIT_ROW_RE = re.compile(
    r"(\bet\s+al\.?\b|\[\s*\d+\s*\]|\(\s*\d{1,3}\s*\)\s*$|\b(19\d{2}|20[0-2]\d)\b|"
    r"\bprevious\s+stud|\bliterature|\bpublished\s+stud|\bprior\s+stud|\bexisting\s+method|"
    r"\bcurrent\s+study\s+vs|\bauthor\b|\b[A-Z]\.\s*-?\s*[A-Z]\.?\s+[A-Z]{2,}|"
    r"^[A-Z][a-z]+\s+20\d{2}\b)",
    re.I,
)
CITED_LIT_TBL_RE = re.compile(
    r"\b(comparison\s+with\s+(?:previous|other|existing|published|prior|state[\s\-]*of[\s\-]*the[\s\-]*art|literature)|"
    r"previous\s+studies|published\s+studies|literature\s+comparison|existing\s+methods|"
    r"summary\s+of\s+(?:eligible|included)\s+studies|characteristics\s+of\s+(?:the\s+)?included|"
    r"pooled\s+sensitivity|meta[\s\-]*analysis|forest\s+plot)\b",
    re.I,
)
MULTICLASS_TBL_HDR_RE = re.compile(
    r"\b(label|class|grade|stage|category|macro|micro|weighted|multi[\s\-]*class|multiclass|"
    r"one[\s\-]*vs[\s\-]*(?:rest|all)|ovr\b|subtypes?|ternary|quaternary|3[\s\-]*class|4[\s\-]*class|5[\s\-]*class)\b",
    re.I,
)
MULTICLASS_BODY_RE = re.compile(
    r"\b(multi[\s\-]*class(?:ification)?|multiclass|three[\s\-]*class|four[\s\-]*class|five[\s\-]*class|"
    r"[3-9][\s\-]*class|macro[\s\-]*(?:average|avg|f1|precision|recall|auc)|"
    r"weighted[\s\-]*(?:average|avg|f1|precision|recall)|micro[\s\-]*(?:average|avg|f1)|"
    r"one[\s\-]*vs[\s\-]*(?:rest|all))\b",
    re.I,
)

# ---------- Metric Header Matching ----------
METRIC_PATTERNS = {
    "acc": re.compile(r"\b(acc(?:uracy)?|oa\b)\b", re.I),
    "sens": re.compile(r"\b(sens(?:itivity)?|recall|tpr|true\s+positive\s+rate|sen\b)\b", re.I),
    "spec": re.compile(r"\b(spec(?:ificity)?|tnr|true\s+negative\s+rate|spe\b|sp\b)\b", re.I),
    "ppv": re.compile(r"\b(ppv|precision|prec\b|positive\s+predictive\s+value)\b", re.I),
    "npv": re.compile(r"\b(npv|negative\s+predictive\s+value)\b", re.I),
    "f1": re.compile(r"\b(f1[\s\-_]*(?:score|value|measure)?|f[\s\-_]*measure|dice)\b", re.I),
    "youden": re.compile(r"\b(youden(?:'?s)?(?:\s+index|\s+j)?|j[\s\-_]*statistic)\b", re.I),
    "auc": re.compile(r"\b(auc|auroc|roc[\s\-_]*auc|c[\s\-_]*index|c[\s\-_]*statistic)\b", re.I),
    "tp": re.compile(r"\b(tp|true\s+positives?)\b", re.I),
    "fp": re.compile(r"\b(fp|false\s+positives?)\b", re.I),
    "tn": re.compile(r"\b(tn|true\s+negatives?)\b", re.I),
    "fn": re.compile(r"\b(fn|false\s+negatives?)\b", re.I),
}

def extract_num_unit(cell_text, pct_header=False):
    """Return (float in [0,1] if rate else raw, is_pct, n_dec) from cell text."""
    t = (cell_text or "").strip()
    if not t or t in ("-", "–", "—", "NA", "N/A", "NR", "nr"):
        return None
    # Reject ranges/CIs only for parsing the leading point estimate
    # Strip trailing parenthetical CI or ± SD
    has_pct = "%" in t or pct_header
    m = re.match(r"^[~<>≤≥]?\s*([0-9]+(?:\.[0-9]+)?)\s*%?", t.replace("·", "."))
    if not m:
        return None
    raw_s = m.group(1)
    try:
        val = float(raw_s)
    except Exception:
        return None
    n_dec = len(raw_s.split(".")[1]) if "." in raw_s else 0
    if has_pct or val > 1.0001:
        if 0 <= val <= 100.01:
            return (val / 100.0, True, n_dec)
        return None
    if 0 <= val <= 1.0001:
        return (val, False, n_dec)
    return None

def extract_int_count(cell_text):
    t = (cell_text or "").strip().replace(",", "")
    if re.fullmatch(r"\d+", t):
        return int(t)
    return None

def cell_text(el):
    return " ".join("".join(el.itertext()).split()).strip()

def expand_table_grid(tbl_el):
    """Parse JATS <table> into 2D list of strings honoring colspan/rowspan."""
    rows_out = []
    spans = {}  # (r_idx, c_idx) -> text
    all_tr = tbl_el.findall(".//tr")
    for r_idx, tr in enumerate(all_tr):
        row = []
        c_idx = 0
        cells = [ch for ch in tr if ch.tag in ("th", "td")]
        for cell in cells:
            while (r_idx, c_idx) in spans:
                row.append(spans.pop((r_idx, c_idx)))
                c_idx += 1
            txt = cell_text(cell)
            try:
                cs = int(cell.attrib.get("colspan", "1"))
            except Exception:
                cs = 1
            try:
                rs = int(cell.attrib.get("rowspan", "1"))
            except Exception:
                rs = 1
            cs = max(1, min(cs, 20))
            rs = max(1, min(rs, 20))
            for dc in range(cs):
                row.append(txt)
                for dr in range(1, rs):
                    spans[(r_idx + dr, c_idx + dc)] = txt
            c_idx += cs
        while (r_idx, c_idx) in spans:
            row.append(spans.pop((r_idx, c_idx)))
            c_idx += 1
        if row:
            rows_out.append(row)
    return rows_out

def scan_xml_closedform(xml_path):
    """Return (has_perf_table, n_perf_rows, alerts_list, iclac_hits, body_info)."""
    try:
        raw = xml_path.read_text(encoding="utf-8", errors="ignore")
        root = ET.fromstring(raw)
    except Exception:
        return False, 0, [], [], {}

    body_el = root.find(".//body")
    body_text = " ".join("".join(body_el.itertext()).split()) if body_el is not None else ""
    body_l = body_text.lower()
    paper_is_multiclass = bool(MULTICLASS_BODY_RE.search(body_text[:40000]))

    # Check ICLAC v14 Table-1 high-specificity misidentified cell lines (L2 ONLY!)
    ICLAC_T1 = [
        ("BEL-7402", r"\bBEL[\s\-]?7402\b"),
        ("BEL-7404", r"\bBEL[\s\-]?7404\b"),
        ("SMMC-7721", r"\bSMMC[\s\-]?7721\b"),
        ("QGY-7701", r"\bQGY[\s\-]?7701\b"),
        ("QGY-7703", r"\bQGY[\s\-]?7703\b"),
        ("QSG-7701", r"\bQSG[\s\-]?7701\b"),
        ("LO2/L-02", r"\b(?:LO2|L[\s\-]02)\b"),
        ("HL-7702", r"\bHL[\s\-]?7702\b"),
        ("SGC-7901", r"\bSGC[\s\-]?7901\b"),
        ("BGC-823", r"\bBGC[\s\-]?823\b"),
        ("MGC-803", r"\bMGC[\s\-]?803\b"),
        ("MKN-28", r"\bMKN[\s\-]?28\b"),
        ("HEp-2", r"\bHEp[\s\-]?2\b"),
        ("Chang liver", r"\bChang[\s\-]+liver\b"),
        ("Eca-109", r"\bEca[\s\-]?109\b"),
        ("Intestine 407", r"\b(?:Intestine|INT)[\s\-]?407\b"),
        ("Tca8113", r"\bTca[\s\-]?8113\b"),
        ("CNE-1", r"\bCNE[\s\-]?1\b"),
        ("CNE-2", r"\bCNE[\s\-]?2\b"),
        ("HONE-1", r"\bHONE[\s\-]?1\b"),
        ("SUNE-1", r"\bSUNE[\s\-]?1\b"),
        ("TE-1 (EC109)", r"\bEC[\s\-]?109\b"),
        ("NCI-ADR-RES", r"\bNCI[\s\-]?ADR[\s\-]?RES\b"),
    ]
    # Only search Materials/Methods/Results, NOT References
    iclac_hits = []
    # Check if cell lines are actually used (mention of "cell line", "cultured", "ATCC", "STR", "DMEM", "RPMI")
    is_wetlab_cell = bool(re.search(r"\b(cell\s+lines?|cultured|atcc|str\s+profil|dmem|rpmi[\s\-]?1640|fetal\s+bovine\s+serum|fbs)\b", body_l))
    claims_auth = bool(re.search(r"\b(authenticated|str\s+profil|str\s+analysis|short\s+tandem\s+repeat|no\s+misidentified|iclac)\b", body_l))
    if is_wetlab_cell:
        for name, pat in ICLAC_T1:
            if re.search(pat, body_text):
                # Extra guard against "LO2" matching gene names or short tokens
                if name == "LO2/L-02" and not re.search(r"\b(?:LO2|L[\s\-]02)\s+(?:cells?|cell\s+line|normal|hepat|human|liver)\b", body_text, re.I):
                    continue
                if name == "HEp-2" and re.search(r"\b(ana|antinuclear|indirect\s+immunofluorescence|autoantibod)\b", body_l):
                    continue  # Clinical ANA HEp-2 substrate assay is benign!
                iclac_hits.append({"cell_line": name, "claims_auth": claims_auth})

    # Scan table-wrap elements
    has_perf_table = False
    n_perf_rows = 0
    alerts = []
    tbl_wraps = root.findall(".//table-wrap")
    for tw in tbl_wraps:
        lbl = cell_text(tw.find("./label")) if tw.find("./label") is not None else ""
        cap = cell_text(tw.find("./caption")) if tw.find("./caption") is not None else ""
        tbl_ctx = f"{lbl} {cap}"
        if CITED_LIT_TBL_RE.search(tbl_ctx):
            continue
        tbl_el = tw.find(".//table")
        if tbl_el is None:
            continue
        grid = expand_table_grid(tbl_el)
        if len(grid) < 2:
            continue

        # Identify header rows (first 1-2 rows)
        hdr_rows = grid[:2]
        max_cols = max(len(r) for r in grid)
        col_map = {}  # metric_name -> col_idx
        col_pct = {}
        for c in range(max_cols):
            hdr_txt = " ".join(hr[c] for hr in hdr_rows if c < len(hr)).strip()
            if not hdr_txt:
                continue
            col_pct[c] = bool("%" in hdr_txt and "95%" not in hdr_txt and "ci" not in hdr_txt.lower())
            for mname, pat in METRIC_PATTERNS.items():
                if mname not in col_map and pat.search(hdr_txt):
                    # Avoid mapping "AUC (95% CI)" into another column or "Sensitivity (95% CI)" wrong
                    if mname == "youden" and "index" not in hdr_txt.lower() and "j" not in hdr_txt.lower() and "youden" not in hdr_txt.lower():
                        continue
                    # Don't map "F1" into "TP/FP/TN/FN" etc.
                    col_map[mname] = c
                    break

        n_core = sum(1 for k in ("acc", "sens", "spec", "ppv", "npv", "f1", "youden", "auc") if k in col_map)
        has_cm = all(k in col_map for k in ("tp", "fp", "tn", "fn"))
        if n_core < 2 and not has_cm:
            continue

        tbl_is_multiclass = bool(MULTICLASS_TBL_HDR_RE.search(tbl_ctx)) or any(
            MULTICLASS_TBL_HDR_RE.search(" ".join(hr)) for hr in hdr_rows[:1]
        )
        has_perf_table = True
        seen_tuples = {}

        # Skip header row(s)
        start_r = 1
        if len(grid) > 2:
            # If row 1 has mostly non-numeric header strings, skip it too
            num_hits = sum(1 for x in grid[1] if re.search(r"\d", x))
            if num_hits == 0:
                start_r = 2

        for r_idx in range(start_r, len(grid)):
            row = grid[r_idx]
            row_label = row[0] if row else ""
            row_joined = " ".join(row)
            if CITED_LIT_ROW_RE.search(row_label):
                continue
            # Also reject rows that look like "Label 0 / Class 1 / macro / micro / weighted"
            row_is_mc = bool(re.search(r"\b(class\s*\d|label\s*\d|macro|micro|weighted|grade\s*\d|stage\s*[ivx\d]|overall\s+average)\b", row_label, re.I))
            n_perf_rows += 1

            vals = {}
            for mname, c in col_map.items():
                if c >= len(row):
                    continue
                if mname in ("tp", "fp", "tn", "fn"):
                    iv = extract_int_count(row[c])
                    if iv is not None:
                        vals[mname] = (iv, False, 0)
                else:
                    pv = extract_num_unit(row[c], pct_header=col_pct.get(c, False))
                    if pv is not None:
                        vals[mname] = pv

            # 1) accuracy_outside_sens_spec (STRICT BINARY ONLY!)
            if (not tbl_is_multiclass and not paper_is_multiclass and not row_is_mc
                    and all(k in vals for k in ("acc", "sens", "spec"))):
                acc, _, ad = vals["acc"]
                sens, _, sd = vals["sens"]
                spec, _, pd = vals["spec"]
                lo, hi = min(sens, spec), max(sens, spec)
                # Rounding tolerance
                tol = 0.015 if (ad <= 2 or sd <= 2 or pd <= 2) else 0.006
                if acc < lo - tol or acc > hi + tol:
                    diff = (lo - acc) if acc < lo else (acc - hi)
                    if diff >= 0.015:
                        tier = "L1" if diff >= 0.03 else "L2"
                        alerts.append({
                            "tier": tier,
                            "detector": "accuracy_outside_sens_spec",
                            "table_label": lbl or cap[:60],
                            "row_label": row_label[:60],
                            "observed": round(acc, 4),
                            "expected": f"[{round(lo,4)}, {round(hi,4)}]",
                            "diff": round(diff, 4),
                            "summary": f"Binary math impossibility: Accuracy={acc:.4f} strictly outside [Sens,Spec]=[{lo:.4f},{hi:.4f}] by {diff:.4f}."
                        })

            # 2) f1_exceeds_harmonic_bound (STRICT BINARY ONLY!)
            if (not tbl_is_multiclass and not paper_is_multiclass and not row_is_mc
                    and all(k in vals for k in ("f1", "ppv", "sens"))):
                f1, _, fd = vals["f1"]
                p, _, pd = vals["ppv"]
                r, _, rd = vals["sens"]
                if p > 0 and r > 0:
                    hm = 2 * p * r / (p + r)
                    am = 0.5 * (p + r)
                    diff = f1 - hm
                    # Strict L1 gate: F1 > HM by >= 0.03 AND (> AM or >= 0.05 above HM)
                    if diff >= 0.03 and (f1 > am + 0.005 or diff >= 0.05):
                        alerts.append({
                            "tier": "L1",
                            "detector": "f1_exceeds_harmonic_bound",
                            "table_label": lbl or cap[:60],
                            "row_label": row_label[:60],
                            "observed": round(f1, 4),
                            "expected": f"HM={round(hm,4)} (P={round(p,4)},R={round(r,4)})",
                            "diff": round(diff, 4),
                            "summary": f"Violates harmonic bound: F1={f1:.4f} vs HM(P,R)={hm:.4f} (P={p:.4f}, R={r:.4f}, diff=+{diff:.4f})."
                        })
                    elif diff <= -0.05:
                        alerts.append({
                            "tier": "L2",
                            "detector": "f1_below_harmonic_bound",
                            "table_label": lbl or cap[:60],
                            "row_label": row_label[:60],
                            "observed": round(f1, 4),
                            "expected": f"HM={round(hm,4)} (P={round(p,4)},R={round(r,4)})",
                            "diff": round(diff, 4),
                            "summary": f"F1 mismatch: F1={f1:.4f} below HM(P,R)={hm:.4f} (diff={diff:.4f})."
                        })

            # 3) youden_mismatch
            if all(k in vals for k in ("youden", "sens", "spec")):
                y, _, _ = vals["youden"]
                s, _, _ = vals["sens"]
                sp, _, _ = vals["spec"]
                exp_y = s + sp - 1.0
                diff = abs(y - exp_y)
                if diff >= 0.03:
                    alerts.append({
                        "tier": "L1",
                        "detector": "youden_mismatch",
                        "table_label": lbl or cap[:60],
                        "row_label": row_label[:60],
                        "observed": round(y, 4),
                        "expected": round(exp_y, 4),
                        "diff": round(diff, 4),
                        "summary": f"Youden J mismatch: reported J={y:.4f} vs Sens+Spec-1={exp_y:.4f} (diff={diff:.4f})."
                    })

            # 4) tp_fp_tn_fn_rate_mismatch
            if has_cm and all(k in vals for k in ("tp", "fp", "tn", "fn")):
                tp, fp, tn, fn = vals["tp"][0], vals["fp"][0], vals["tn"][0], vals["fn"][0]
                tot = tp + fp + tn + fn
                if tot > 0:
                    checks = []
                    if "acc" in vals:
                        checks.append(("Acc", vals["acc"][0], (tp + tn) / tot))
                    if "sens" in vals and (tp + fn) > 0:
                        checks.append(("Sens", vals["sens"][0], tp / (tp + fn)))
                    if "spec" in vals and (tn + fp) > 0:
                        checks.append(("Spec", vals["spec"][0], tn / (tn + fp)))
                    if "ppv" in vals and (tp + fp) > 0:
                        checks.append(("PPV", vals["ppv"][0], tp / (tp + fp)))
                    if "npv" in vals and (tn + fn) > 0:
                        checks.append(("NPV", vals["npv"][0], tn / (tn + fn)))
                    for cname, obs, exp in checks:
                        if abs(obs - exp) >= 0.03:
                            alerts.append({
                                "tier": "L1",
                                "detector": "tp_fp_tn_fn_rate_mismatch",
                                "table_label": lbl or cap[:60],
                                "row_label": row_label[:60],
                                "observed": round(obs, 4),
                                "expected": round(exp, 4),
                                "diff": round(abs(obs - exp), 4),
                                "summary": f"Confusion-matrix contradiction ({cname}): reported {obs:.4f} vs computed {exp:.4f} from TP={tp},FP={fp},TN={tn},FN={fn}."
                            })
                            break

            # 5) repeated_stat_collision (STRICT: require continuous AUC >=3dp AND <0.99 to rule out ceiling saturation + >=3 other metrics)
            if "auc" in vals and len(vals) >= 4:
                auc_v, _, auc_d = vals["auc"]
                if auc_d >= 3 and 0.05 < auc_v < 0.99:
                    key_items = tuple(sorted((k, round(vals[k][0], 4)) for k in ("auc", "acc", "sens", "spec", "f1", "ppv", "npv") if k in vals))
                    if len(key_items) >= 4:
                        if key_items in seen_tuples and row_label and seen_tuples[key_items] != row_label:
                            # Rule out duplicate Train/Test exact copy only if distinct model names
                            prev_lbl = seen_tuples[key_items]
                            if prev_lbl.lower().strip() != row_label.lower().strip():
                                alerts.append({
                                    "tier": "L1",
                                    "detector": "repeated_stat_collision",
                                    "table_label": lbl or cap[:60],
                                    "row_label": f"{prev_lbl} == {row_label}"[:60],
                                    "observed": str(key_items),
                                    "expected": "distinct",
                                    "diff": 0.0,
                                    "summary": f"Exact >=4-metric tuple collision (incl. 3+dp AUC={auc_v:.4f}) between '{prev_lbl}' and '{row_label}'."
                                })
                        else:
                            seen_tuples[key_items] = row_label

    return has_perf_table, n_perf_rows, alerts, iclac_hits, {"paper_is_multiclass": paper_is_multiclass}


# ---------- OOXML Source Data Excel Forensics Battery ----------
def extract_xml_comments_and_meta(xlsx_path):
    comments = []
    meta = {}
    try:
        with zipfile.ZipFile(xlsx_path) as zf:
            names = zf.namelist()
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified") and el.text:
                            meta[tag] = el.text.strip()
                except Exception:
                    pass
            for nm in names:
                if re.search(r"xl/(threaded)?[Cc]omments.*\.xml$", nm):
                    try:
                        cm_root = ET.fromstring(zf.read(nm))
                        for t in cm_root.iter():
                            if t.tag.endswith("}t") and t.text and t.text.strip():
                                comments.append(t.text.strip()[:200])
                    except Exception:
                        pass
    except Exception:
        pass
    return comments, meta

def parse_xlsx_sheets(xlsx_path):
    """Return list of dicts: {name, cols: {col_idx: [(row_idx, float, n_dp, formula)]}, headers, max_f_count}."""
    sheets = []
    ext = xlsx_path.suffix.lower()
    if ext == ".xls":
        try:
            import xlrd
            wb = xlrd.open_workbook(str(xlsx_path))
            for sh in wb.sheets():
                if sh.nrows < 4 or sh.ncols < 2:
                    continue
                cols = defaultdict(list)
                hdrs = {}
                for c in range(min(sh.ncols, 60)):
                    hdrs[c] = str(sh.cell_value(0, c))[:40]
                    for r in range(min(sh.nrows, 500)):
                        ct = sh.cell_type(r, c)
                        if ct == xlrd.XL_CELL_NUMBER:
                            v = float(sh.cell_value(r, c))
                            s = f"{v:.10f}".rstrip("0").rstrip(".")
                            ndp = len(s.split(".")[1]) if "." in s else 0
                            cols[c].append((r, v, ndp, None))
                sheets.append({"name": sh.name, "cols": dict(cols), "headers": hdrs, "n_formulas": 0})
        except Exception:
            pass
        return sheets

    try:
        import openpyxl
        wb_f = openpyxl.load_workbook(str(xlsx_path), data_only=False, read_only=True)
        wb_v = openpyxl.load_workbook(str(xlsx_path), data_only=True, read_only=True)
        for sname in wb_f.sheetnames[:25]:
            ws_f = wb_f[sname]
            ws_v = wb_v[sname]
            cols = defaultdict(list)
            hdrs = {}
            n_formulas = 0
            # Read up to 400 rows x 50 cols
            rows_f = list(ws_f.iter_rows(min_row=1, max_row=400, max_col=50, values_only=True))
            rows_v = list(ws_v.iter_rows(min_row=1, max_row=400, max_col=50, values_only=True))
            if len(rows_v) < 4:
                continue
            for c_idx, hv in enumerate(rows_v[0]):
                if hv is not None:
                    hdrs[c_idx] = str(hv)[:40]
            for r_idx in range(len(rows_v)):
                rv = rows_v[r_idx]
                rf = rows_f[r_idx] if r_idx < len(rows_f) else ()
                for c_idx, val in enumerate(rv):
                    fval = rf[c_idx] if c_idx < len(rf) else None
                    is_f = isinstance(fval, str) and fval.startswith("=")
                    if is_f:
                        n_formulas += 1
                    if isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val):
                        fv = float(val)
                        s = f"{fv:.10f}".rstrip("0").rstrip(".")
                        ndp = len(s.split(".")[1]) if "." in s else 0
                        cols[c_idx].append((r_idx, fv, ndp, fval if is_f else None))
            sheets.append({"name": sname, "cols": dict(cols), "headers": hdrs, "n_formulas": n_formulas})
        wb_f.close()
        wb_v.close()
    except Exception:
        pass
    return sheets

LIVE_FAB_RE = re.compile(r"^=\s*[A-Z]{1,3}\d+\s*([\+\-\*])\s*(\d+(?:\.\d+)?)\s*$")
BAD_COMMENT_RE = re.compile(r"(合成|模拟|fake|fabricat|synthetic|编造|修改.*p|改用均值|教学用途|dummy)", re.I)

def scan_excel_file(xlsx_path):
    """Return list of Excel forensic alerts + metadata dict."""
    alerts = []
    comments, meta = extract_xml_comments_and_meta(xlsx_path)
    for cm in comments:
        if BAD_COMMENT_RE.search(cm):
            alerts.append({
                "tier": "L1",
                "detector": "excel_suspicious_comment",
                "file": xlsx_path.name,
                "sheet": "comments.xml",
                "summary": f"Suspicious XML comment: {cm[:160]}"
            })

    sheets = parse_xlsx_sheets(xlsx_path)
    for sh in sheets:
        sname = sh["name"]
        cols = sh["cols"]
        hdrs = sh["headers"]

        # 1) Live fabrication formulas (raw magic offset/multiplier, skip benign units/constants)
        magic_f = []
        for c_idx, items in cols.items():
            for r_idx, fv, ndp, fval in items:
                if fval:
                    m = LIVE_FAB_RE.match(fval.strip())
                    if m:
                        op, num_s = m.group(1), m.group(2)
                        num = float(num_s)
                        # Exclude benign unit conversions (*100, *1000, /1000, +1, -1, *2, *10, *0.01, *0.001)
                        if num in (0, 1, 2, 10, 12, 24, 60, 100, 1000, 0.1, 0.01, 0.001, 0.5, 365):
                            continue
                        if op in ("+", "-") and num >= 2:
                            magic_f.append((r_idx + 1, c_idx + 1, fval))
                        elif op == "*" and re.search(r"\.\d{3,}", num_s):
                            magic_f.append((r_idx + 1, c_idx + 1, fval))
        if len(magic_f) >= 2:
            # Guard against uniform conversion factor across entire column (e.g. CNY->EUR *0.1296)
            uniq_factors = {re.sub(r"[A-Z]+\d+", "X", f) for _, _, f in magic_f}
            if len(uniq_factors) >= 2:
                alerts.append({
                    "tier": "L2",
                    "detector": "excel_live_magic_formula",
                    "file": xlsx_path.name,
                    "sheet": sname,
                    "summary": f"Heterogeneous magic formulas ({len(magic_f)} cells): {magic_f[:4]}"
                })

        # 2) ImageJ IntDen vs RawIntDen check
        intden_c = [c for c, h in hdrs.items() if h.strip().lower() == "intden"]
        raw_c = [c for c, h in hdrs.items() if h.strip().lower() == "rawintden"]
        if intden_c and raw_c:
            im = {r: v for r, v, _, _ in cols.get(intden_c[0], [])}
            rm = {r: v for r, v, _, _ in cols.get(raw_c[0], [])}
            common = sorted(set(im) & set(rm))
            if len(common) >= 6:
                matches = [r for r in common if abs(im[r] - rm[r]) < 1e-3 * max(1.0, abs(rm[r]))]
                mismatches = [r for r in common if r not in matches]
                if len(matches) >= 0.8 * len(common) and 1 <= len(mismatches) <= 5:
                    ex_r = mismatches[0]
                    alerts.append({
                        "tier": "L1",
                        "detector": "excel_imagej_intden_mismatch",
                        "file": xlsx_path.name,
                        "sheet": sname,
                        "summary": f"ImageJ IntDen!=RawIntDen on {len(mismatches)}/{len(common)} rows (e.g. row {ex_r+1}: IntDen={im[ex_r]} vs RawIntDen={rm[ex_r]})."
                    })

        # 3) Zero-formula pairwise column forensics (cloning, decimal-tail offset lock, constant ratio/affine)
        col_keys = sorted(c for c, items in cols.items() if len(items) >= 5)
        if len(col_keys) > 25:
            col_keys = col_keys[:25]
        for i in range(len(col_keys)):
            ci = col_keys[i]
            mi = {r: (v, dp, f) for r, v, dp, f in cols[ci]}
            for j in range(i + 1, len(col_keys)):
                cj = col_keys[j]
                mj = {r: (v, dp, f) for r, v, dp, f in cols[cj]}
                common = sorted(set(mi) & set(mj))
                if len(common) < 5:
                    continue
                # Filter to zero-formula cells on both sides
                zf_rows = [r for r in common if mi[r][2] is None and mj[r][2] is None]
                if len(zf_rows) < 5:
                    continue
                xs = np.array([mi[r][0] for r in zf_rows], dtype=float)
                ys = np.array([mj[r][0] for r in zf_rows], dtype=float)
                dps_x = np.array([mi[r][1] for r in zf_rows])
                dps_y = np.array([mj[r][1] for r in zf_rows])
                if np.std(xs) < 1e-12 or np.std(ys) < 1e-12:
                    continue
                # Ignore identical series (could be duplicated header/control — only flag >=5 high-dp)
                high_dp_mask = (dps_x >= 4) & (dps_y >= 4)
                diffs = ys - xs

                # (a) Exact constant-offset shift with >=4dp lock
                if np.sum(high_dp_mask) >= 5:
                    hd_diffs = diffs[high_dp_mask]
                    c0 = np.median(hd_diffs)
                    if abs(c0) > 1e-6 and np.max(np.abs(hd_diffs - c0)) < 1e-8:
                        alerts.append({
                            "tier": "L1",
                            "detector": "excel_constant_offset_lock",
                            "file": xlsx_path.name,
                            "sheet": sname,
                            "summary": f"Zero-formula constant-offset shift ({hdrs.get(ci, f'col{ci}')} -> {hdrs.get(cj, f'col{cj}')}): Δ={c0:.6g} across {int(np.sum(high_dp_mask))} >=4dp rows."
                        })
                        continue
                    # (b) Exact identical >=5 consecutive high-dp floats (non-trivial!)
                    if np.sum(np.abs(hd_diffs) < 1e-12) >= 5 and len(np.unique(np.round(xs[high_dp_mask], 6))) >= 4:
                        alerts.append({
                            "tier": "L2",  # Always verify caption for shared control curve before elevating!
                            "detector": "excel_exact_highdp_clone",
                            "file": xlsx_path.name,
                            "sheet": sname,
                            "summary": f"Zero-formula exact high-dp block clone ({hdrs.get(ci, f'col{ci}')} == {hdrs.get(cj, f'col{cj}')}): {int(np.sum(np.abs(hd_diffs)<1e-12))} identical >=4dp floats (verify caption for shared control)."
                        })
                        continue

                # (c) Zero-formula constant ratio (k * A = B, excluding trivial 1, 2, 10, 100, 0.5, 0.1, 0.01)
                if len(zf_rows) >= 6 and np.all(np.abs(xs) > 1e-6):
                    ratios = ys / xs
                    med_k = float(np.median(ratios))
                    if abs(med_k) > 1e-5 and np.std(ratios) / abs(med_k) < 1e-5 and np.sum(high_dp_mask) >= 5:
                        if not any(abs(abs(med_k) - b) < 1e-4 for b in (1, 2, 3, 4, 5, 10, 100, 1000, 0.5, 0.25, 0.2, 0.1, 0.01, 0.001, 60, 24)):
                            alerts.append({
                                "tier": "L1",
                                "detector": "excel_constant_ratio_zf",
                                "file": xlsx_path.name,
                                "sheet": sname,
                                "summary": f"Zero-formula constant ratio ({hdrs.get(ci, f'col{ci}')} -> {hdrs.get(cj, f'col{cj}')}): k={med_k:.6g}, CV={np.std(ratios)/abs(med_k):.2e} over {len(zf_rows)} rows."
                            })
                            continue

    return alerts, meta, len(sheets)

def process_paper(rec):
    pmcid = rec["pmcid"]
    cohort = rec["cohort"]
    xml_path = XML_DIR / cohort / f"{pmcid}.xml"
    has_perf, n_perf_rows, xml_alerts, iclac_hits, body_info = scan_xml_closedform(xml_path)
    excel_alerts = []
    n_xlsx = 0
    n_sheets = 0
    excel_meta = []
    for xp_str in rec.get("excel_files", []):
        xp = Path(xp_str)
        if xp.exists():
            n_xlsx += 1
            ea, em, ns = scan_excel_file(xp)
            excel_alerts.extend(ea)
            n_sheets += ns
            if em:
                excel_meta.append({"file": xp.name, **em})
    return {
        "pmcid": pmcid,
        "pmid": rec["pmid"],
        "doi": rec["doi"],
        "year": rec["year"],
        "journal": rec["journal"],
        "title": rec["title"],
        "cohort": cohort,
        "arm": rec["arm"],
        "lead_pi": rec["lead_pi"],
        "pi_role": rec.get("pi_role", "corresponding/last"),
        "seed_pmcid": rec.get("seed_pmcid", ""),
        "hosp_label": rec.get("hosp_label", ""),
        "has_perf_table": has_perf,
        "n_perf_rows": n_perf_rows,
        "n_xlsx": n_xlsx,
        "n_sheets": n_sheets,
        "xml_alerts": xml_alerts,
        "excel_alerts": excel_alerts,
        "iclac_hits": iclac_hits,
        "excel_meta": excel_meta,
    }

def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    recs = manifest["records"]
    print(f"[SCAN] Processing {len(recs)} papers (max 6 threads)...", flush=True)
    results = []
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(process_paper, recs):
            results.append(res)
    SCAN_OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    # Quick summary
    by_cohort = defaultdict(lambda: Counter())
    for r in results:
        c = by_cohort[r["cohort"]]
        c["scanned"] += 1
        c["perf_table"] += int(r["has_perf_table"])
        c["has_xlsx"] += int(r["n_xlsx"] > 0)
        c["n_xlsx_files"] += r["n_xlsx"]
        c["xml_L1"] += int(any(a["tier"] == "L1" for a in r["xml_alerts"]))
        c["xml_L2"] += int(any(a["tier"] == "L2" for a in r["xml_alerts"]) and not any(a["tier"] == "L1" for a in r["xml_alerts"]))
        c["xlsx_L1"] += int(any(a["tier"] == "L1" for a in r["excel_alerts"]))
        c["xlsx_L2"] += int(any(a["tier"] == "L2" for a in r["excel_alerts"]) and not any(a["tier"] == "L1" for a in r["excel_alerts"]))
        c["iclac_L2"] += int(len(r["iclac_hits"]) > 0)

    print("\n=== C151 Raw Scan Summary ===")
    for cohort in sorted(by_cohort):
        d = by_cohort[cohort]
        print(f"  {cohort:22s} | scan={d['scanned']:2d} | perf={d['perf_table']:2d} (L1={d['xml_L1']}, L2={d['xml_L2']}) | xlsx_p={d['has_xlsx']:2d}/{d['n_xlsx_files']:2d}f (L1={d['xlsx_L1']}, L2={d['xlsx_L2']}) | iclac={d['iclac_L2']}")

if __name__ == "__main__":
    main()
