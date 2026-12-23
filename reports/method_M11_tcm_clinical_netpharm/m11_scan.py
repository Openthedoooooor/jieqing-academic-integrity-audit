#!/usr/bin/env python3
"""
Method Wave M11 Complete Forensic Scanner:
  1. Exact M1/M9 8 Closed-Form Table & Text Rules (reuses m9_scan.py directly)
  2. Within-paper & Cross-paper Verbatim Multi-Decimal Row Cloning
  3. ICLAC v14 Table-1 Misidentified Cell Lines (strict body-text experiment gate, L2)
Uses max 8 worker processes.
"""
import hashlib
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

WORK_DIR = Path.home() / "audit_M11_tcm_clinical_netpharm"
XML_DIR = WORK_DIR / "xmls"
MANIFEST_JSON = WORK_DIR / "cohort_manifest.json"
ICLAC_JSON = Path.home() / "10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"

sys.path.insert(0, str(Path.home() / "audit_M9_provincial_hosp_closedform"))
import m9_scan  # exact M1/M9 8 closed-form rules

MAX_WORKERS = 8

def norm_text(s):
    if not s:
        return ""
    s = s.replace("\xa0", " ").replace("\u2009", " ").replace("\u202f", " ").replace("\u200b", "")
    return re.sub(r"\s+", " ", s).strip()

def elem_text(el):
    return norm_text("".join(el.itertext())) if el is not None else ""

# ---------- ICLAC v14 Loader & Strict Matcher ----------
# High-precision curated ambiguous/short exclusions
BAD_ICLAC_TOKENS = {
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n",
    "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",
    "sp", "pc", "ms", "kb", "hep", "ht", "ec", "sc", "hs", "cc", "mc",
    "rc", "lc", "nc", "uc", "tc", "bc", "kc", "fc", "dc", "gc", "hc",
    "normal", "control", "model", "human", "mouse", "rat", "cell", "line",
    "cells", "tumor", "cancer", "lung", "liver", "gastric", "colon",
    "breast", "ovarian", "brain", "glioma", "chang", "mccoy", "hela",
    "mcf", "hepg2", "wish", "fl", "kb", "l", "293", "sw",
    "int", "max", "min", "std", "var", "cor", "val", "ref", "raw",
    "c1", "c2", "c3", "m1", "m2", "t1", "t2", "p1", "p2", "s1", "s2",
    "a1", "a2", "b1", "b2", "h1", "h2", "k1", "k2", "n1", "n2",
}

def load_iclac_patterns():
    data = json.loads(ICLAC_JSON.read_text(encoding="utf-8"))
    recs = data.get("records", data) if isinstance(data, dict) else data
    patterns = []
    seen_canon = set()
    for rec in recs:
        if not isinstance(rec, dict):
            continue
        canon = str(rec.get("canonical_name") or "").strip()
        reg_id = str(rec.get("registration_id") or "").strip()
        if not canon or canon.startswith("http") or reg_id.startswith("http"):
            continue
        # Only Table-1 (commonly ICLAC-xxxx) — check if table/status field exists
        table_flag = str(rec.get("table") or rec.get("category") or rec.get("status") or "").lower()
        if "table 2" in table_flag or "table2" in table_flag or "partly" in table_flag:
            continue
        # Collect variants
        raw_vars = [canon] + [str(v).strip() for v in (rec.get("variants") or []) if v]
        # Clean variants
        good_vars = []
        for v in raw_vars:
            vl = v.lower().strip()
            if len(vl) < 4:
                continue
            if vl in BAD_ICLAC_TOKENS:
                continue
            # Avoid pure digits or bare single word that looks like English
            if re.fullmatch(r"\d+", vl):
                continue
            if re.fullmatch(r"[a-z]+", vl) and vl not in {
                "smmc", "sgc", "bgc", "mgc", "spca", "sune", "hone", "skov",
            } and len(vl) < 6:
                continue
            # Specific safe exclusions for false matches inside TCM papers
            if vl in {"chang", "chang liver", "wish", "fl-amnio", "int 407", "int407", "hep-2", "hep2"}:
                if vl in {"chang", "wish", "fl-amnio"}:
                    continue
            if vl not in {x.lower() for x in good_vars}:
                good_vars.append(v)
        if not good_vars or canon.lower() in seen_canon:
            continue
        seen_canon.add(canon.lower())
        # Build strict boundary regex
        escaped = sorted((re.escape(v) for v in good_vars), key=len, reverse=True)
        # Allow optional hyphen/space variation for well-known Chinese lines
        pat = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(escaped) + r")(?![A-Za-z0-9])")
        patterns.append({
            "reg_id": reg_id,
            "canonical": canon,
            "contaminant": str(rec.get("contaminant") or rec.get("actual_identity") or rec.get("misidentified_as") or ""),
            "variants": good_vars,
            "regex": pat,
        })
    return patterns

# Well-known high-signal Chinese ICLAC v14 Table-1 lines (extra explicit check for hyphen/alias variants)
EXTRA_CN_TABLE1 = [
    ("L-02 / LO2 / HL-7702", "HeLa", r"(?<![A-Za-z0-9])(L-?02|LO2|HL-?7702)(?![A-Za-z0-9])"),
    ("BGC-823", "HeLa", r"(?<![A-Za-z0-9])BGC-?823(?![A-Za-z0-9])"),
    ("MGC-803", "HeLa", r"(?<![A-Za-z0-9])MGC-?803(?![A-Za-z0-9])"),
    ("SGC-7901", "HeLa", r"(?<![A-Za-z0-9])SGC-?7901(?![A-Za-z0-9])"),
    ("SMMC-7721", "HeLa", r"(?<![A-Za-z0-9])SMMC-?7721(?![A-Za-z0-9])"),
    ("BEL-7402", "HeLa", r"(?<![A-Za-z0-9])BEL-?7402(?![A-Za-z0-9])"),
    ("BEL-7404", "HeLa", r"(?<![A-Za-z0-9])BEL-?7404(?![A-Za-z0-9])"),
    ("QSG-7701", "HeLa", r"(?<![A-Za-z0-9])QSG-?7701(?![A-Za-z0-9])"),
    ("QGY-7701", "HeLa", r"(?<![A-Za-z0-9])QGY-?7701(?![A-Za-z0-9])"),
    ("QGY-7703", "HeLa", r"(?<![A-Za-z0-9])QGY-?7703(?![A-Za-z0-9])"),
    ("SPC-A1", "HeLa", r"(?<![A-Za-z0-9])SPC-?A-?1(?![A-Za-z0-9])"),
    ("CNE-1", "HeLa", r"(?<![A-Za-z0-9])CNE-?1(?![A-Za-z0-9])"),
    ("CNE-2", "HeLa", r"(?<![A-Za-z0-9])CNE-?2(?![A-Za-z0-9])"),
    ("HONE-1", "HeLa", r"(?<![A-Za-z0-9])HONE-?1(?![A-Za-z0-9])"),
    ("SUNE-1", "HeLa", r"(?<![A-Za-z0-9])SUNE-?1(?![A-Za-z0-9])"),
    ("HO-8910", "HeLa", r"(?<![A-Za-z0-9])HO-?8910(?![A-Za-z0-9])"),
    ("Tca-8113", "HeLa", r"(?<![A-Za-z0-9])Tca-?8113(?![A-Za-z0-9])"),
    ("EC-9706", "HeLa", r"(?<![A-Za-z0-9])EC-?9706(?![A-Za-z0-9])"),
    ("WRL-68", "HeLa", r"(?<![A-Za-z0-9])WRL-?68(?![A-Za-z0-9])"),
    ("QBC-939", "HeLa", r"(?<![A-Za-z0-9])QBC-?939(?![A-Za-z0-9])"),
    ("MKN28", "MKN74", r"(?<![A-Za-z0-9])MKN-?28(?![A-Za-z0-9])"),
    ("HEp-2", "HeLa", r"(?<![A-Za-z0-9])HEp-?2(?![A-Za-z0-9])"),
    ("Eca-109 (Table-2 info)", "Table2_partial", r"(?<![A-Za-z0-9])Eca-?109(?![A-Za-z0-9])"),
    ("U-87 MG (Table-2 info)", "Table2_partial", r"(?<![A-Za-z0-9])U-?87\s*MG(?![A-Za-z0-9])"),
]
EXTRA_CN_COMPILED = [(n, c, re.compile(p, re.I)) for n, c, p in EXTRA_CN_TABLE1]

METHODS_HEAD_RE = re.compile(r"\b(materials?|methods?|experimental|cell\s+culture|cell\s+lines?|results?|in\s+vitro)\b", re.I)
NON_METHODS_HEAD_RE = re.compile(r"\b(introduction|background|discussion|conclusion|references?|acknowledg|abbreviations?|funding)\b", re.I)
DISCLOSURE_RE = re.compile(
    r"\b(misidentif|cross-contaminat|contaminat\w+\s+with\s+hela|hela\s+derivative|"
    r"derivative\s+of\s+hela|iclac\s+register|known\s+to\s+be\s+contaminated|"
    r"mkn74\s+derivative|same\s+as\s+mkn74)\b",
    re.I,
)
FALSE_CLEAN_ICLAC_RE = re.compile(
    r"\b(none\s+of\s+the\s+cell\s+lines.{0,40}iclac|"
    r"not\s+(listed|included|appear)\s+in\s+the\s+iclac|"
    r"no\s+misidentified\s+cell\s+lines|"
    r"free\s+of\s+mycoplasma\s+and\s+misidentif)\b",
    re.I,
)
ATCC_RE = re.compile(r"\b(ATCC|American\s+Type\s+Culture\s+Collection)\b", re.I)
STR_RE = re.compile(r"\bSTR\s+(profiling|authentication|analysis|verified|authenticated|fingerprinting)\b", re.I)
CULTURE_CTX_RE = re.compile(
    r"\b(cell\s+line|cells?\s+were\s+(cultured|purchased|obtained|maintained|grown|seeded|treated|transfected|incubated)|"
    r"DMEM|RPMI|FBS|fetal\s+bovine\s+serum|CCK-?8|MTT|Western\s+blot|apoptosis|transwell|colony\s+formation|"
    r"scratch\s+assay|flow\s+cytometry|qRT-?PCR|RT-?qPCR|xenograft|37\s*°?C|5%\s*CO2)\b",
    re.I,
)
# Exclude false positive like "LO2" in chemistry? L-02/LO2 next to "cells" or "hepatocytes" is required.
def extract_methods_results_text(body):
    if body is None:
        return "", ""
    mr_parts = []
    full_parts = []
    for sec in body.findall(".//sec"):
        # Only leaf-ish or top-level sections
        title_el = sec.find("title")
        title = elem_text(title_el) if title_el is not None else ""
        # Check direct paragraphs + immediate child sec text only if matched
        if title and NON_METHODS_HEAD_RE.search(title) and not METHODS_HEAD_RE.search(title):
            continue
        if title and METHODS_HEAD_RE.search(title):
            mr_parts.append(elem_text(sec))
    for p in body.findall(".//p"):
        full_parts.append(elem_text(p))
    full_text = " \n ".join(full_parts)
    mr_text = " \n ".join(mr_parts)
    return mr_text, full_text

def scan_iclac(body, iclac_patterns):
    mr_text, full_text = extract_methods_results_text(body)
    if not full_text:
        return []
    search_text = mr_text if len(mr_text) > 200 else full_text
    has_culture = bool(CULTURE_CTX_RE.search(search_text))
    if not has_culture:
        return []

    has_atcc = bool(ATCC_RE.search(full_text))
    has_str = bool(STR_RE.search(full_text))
    has_false_clean = bool(FALSE_CLEAN_ICLAC_RE.search(full_text))
    has_disclosure = bool(DISCLOSURE_RE.search(full_text))

    hits = []
    seen_lines = set()
    # Check curated CN Table-1/2 first (handles hyphen variants like L-02/LO2/HL-7702)
    for cname, contam, rx in EXTRA_CN_COMPILED:
        m = rx.search(search_text)
        if not m:
            continue
        # Local context gate: avoid passing mentions or chemical acronyms
        start = max(0, m.start() - 120)
        end = min(len(search_text), m.end() + 120)
        ctx = search_text[start:end]
        if not re.search(r"(cell|hepatocyt|gastric|liver|lung|carcinoma|cancer|line|culture|dmem|rpmi|fbs|purchased|obtained|cck|mtt|western)", ctx, re.I):
            continue
        # Guard against "L02" when it means something like "LO2" in unrelated context
        if cname.startswith("L-02") and re.search(r"\b(oxygen|partial|pao2|sao2|spo2)\b", ctx, re.I):
            continue
        # Guard against "McCoy's"
        if "mccoy" in ctx.lower() and cname.lower().startswith("mc"):
            continue
        is_t2 = contam == "Table2_partial"
        # Check if disclosed locally
        local_disclosed = bool(re.search(r"(misidentif|contaminat|derivative|same as|hela)", ctx, re.I)) and not has_false_clean
        key = cname.lower()
        if key in seen_lines:
            continue
        seen_lines.add(key)
        hits.append({
            "rule": "iclac_v14_table2_info" if is_t2 else "iclac_v14_table1",
            "cell_line": cname,
            "matched_text": m.group(0),
            "contaminant": contam,
            "disclosed": local_disclosed,
            "has_atcc_claim": has_atcc,
            "has_str_claim": has_str,
            "has_false_clean_iclac": has_false_clean,
            "has_global_disclosure": has_disclosure,
            "context": norm_text(ctx)[:280],
        })
    return hits

# ---------- Multi-Decimal Row Cloning Signature Extractor ----------
NUM_DEC_RE = re.compile(r"(?<![A-Za-z0-9/])-?\d+\.\d+(?![A-Za-z0-9/])")
PVAL_COL_RE = re.compile(r"^(p|p[- ]?value|adj\.?\s*p|fdr|q[- ]?value)$", re.I)

def extract_row_signatures(tables, pmcid):
    sigs = []
    within_paper_map = defaultdict(list)
    within_paper_clones = []
    for t_idx, tw in enumerate(tables):
        label_el = tw.find("label")
        tlabel = elem_text(label_el) or f"Table_{t_idx+1}"
        table_el = tw.find(".//table")
        if table_el is None:
            continue
        thead, tbody = m9_scan.parse_table_grid(table_el)
        if not tbody:
            continue
        headers = [norm_text(h) for h in (thead[-1] if thead else [])]
        for r_idx, row in enumerate(tbody):
            if len(row) < 3:
                continue
            row_label = norm_text(row[0])[:60]
            # Extract numeric decimal tokens across non-label, non-p-value cells
            decs = []
            for c_idx, cell in enumerate(row[1:], start=1):
                if c_idx < len(headers) and PVAL_COL_RE.match(headers[c_idx].strip()):
                    continue
                ct = norm_text(cell)
                if not ct or ct in ("-", "—", "NA", "N/A"):
                    continue
                # Extract decimals with >= 1 decimal place
                for m in NUM_DEC_RE.finditer(ct):
                    val = m.group(0)
                    # Skip bare 0.0 / 0.00 / 1.00 / 100.00 style trivial constants
                    if val in ("0.0", "0.00", "0.000", "1.0", "1.00", "1.000", "100.0", "100.00", "0.05", "0.01", "0.001"):
                        continue
                    # Skip p-value-like "<0.001" already matched
                    if m.start() > 0 and ct[m.start()-1] in ("<", ">"):
                        continue
                    decs.append(val)
            # Require at least 4 non-trivial decimal numbers AND at least 2 distinct decimals AND at least 2 with >=2 dec places (high entropy!)
            n_ge2dp = sum(1 for d in decs if len(d.split(".")[1]) >= 2)
            if len(decs) >= 4 and len(set(decs)) >= 3 and n_ge2dp >= 2:
                sig_str = "|".join(decs[:12])
                sig_hash = hashlib.md5(sig_str.encode("utf-8")).hexdigest()[:16]
                rec = {
                    "pmcid": pmcid,
                    "table": tlabel,
                    "row_idx": r_idx,
                    "row_label": row_label,
                    "n_decs": len(decs),
                    "n_ge2dp": n_ge2dp,
                    "sig_str": sig_str,
                    "sig_hash": sig_hash,
                    "row_preview": " | ".join(norm_text(c)[:30] for c in row[:8]),
                }
                sigs.append(rec)
                # Within-paper clone check: same decimal sequence in a DIFFERENT row label or DIFFERENT table
                if sig_hash in within_paper_map:
                    for prev in within_paper_map[sig_hash]:
                        if prev["table"] != tlabel or (prev["row_label"] != row_label and abs(prev["row_idx"] - r_idx) >= 1):
                            within_paper_clones.append({
                                "rule": "within_paper_row_clone",
                                "sig_hash": sig_hash,
                                "sig_str": sig_str,
                                "n_decs": len(decs),
                                "n_ge2dp": n_ge2dp,
                                "a_table": prev["table"],
                                "a_row_label": prev["row_label"],
                                "a_preview": prev["row_preview"],
                                "b_table": tlabel,
                                "b_row_label": row_label,
                                "b_preview": rec["row_preview"],
                            })
                within_paper_map[sig_hash].append(rec)
    return sigs, within_paper_clones

# ---------- Worker ----------
def scan_one(rec):
    pmcid = rec["pmcid"]
    path = XML_DIR / f"{pmcid}.xml"
    if not path.exists():
        return {"pmcid": pmcid, "status": "missing_xml", "findings": [], "sigs": [], "iclac": []}
    try:
        root = ET.parse(path).getroot()
    except Exception as e:
        return {"pmcid": pmcid, "status": f"parse_err:{e}", "findings": [], "sigs": [], "iclac": []}

    findings = []
    tables = root.findall(".//table-wrap")
    for tw in tables:
        findings.extend(m9_scan.check_table(tw))
    body = root.find(".//body")
    if body is not None:
        bt = " \n ".join(t for t in (elem_text(p) for p in body.findall(".//p")) if t)
        findings.extend(m9_scan.check_text(bt))

    sigs, within_clones = extract_row_signatures(tables, pmcid)
    findings.extend(within_clones)

    iclac_hits = scan_iclac(body, None)

    meta_upd = {
        "pmcid": pmcid,
        "pmid": rec.get("pmid", ""),
        "doi": rec.get("doi", ""),
        "arm": rec["arm"],
        "institution": rec.get("institution", ""),
        "pub_year": rec.get("year", ""),
        "journal": rec.get("journal", ""),
        "title": rec.get("title", "")[:220],
        "aff_text": rec.get("aff_text", "")[:300],
    }
    for f in findings:
        f.update(meta_upd)
    for h in iclac_hits:
        h.update(meta_upd)

    return {
        "pmcid": pmcid,
        **{k: meta_upd[k] for k in ("pmid", "doi", "arm", "institution", "pub_year", "journal", "title")},
        "n_tables": len(tables),
        "status": "ok",
        "n_raw_findings": len(findings),
        "n_iclac_t1": sum(1 for h in iclac_hits if h["rule"] == "iclac_v14_table1" and not h["disclosed"]),
        "n_iclac_t2": sum(1 for h in iclac_hits if h["rule"] == "iclac_v14_table2_info"),
        "rules_hit": sorted({f["rule"] for f in findings}),
        "findings": findings,
        "iclac": iclac_hits,
        "sigs": sigs,
    }

def main():
    t0 = time.time()
    manifest = json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))
    records = manifest["records"]
    print(f"M11 scanning {len(records)} XML papers with {MAX_WORKERS} workers...", flush=True)

    all_findings = []
    all_iclac = []
    per_paper = []
    cross_hash_map = defaultdict(list)

    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futs = [pool.submit(scan_one, r) for r in records]
        for fut in as_completed(futs):
            res = fut.result()
            all_findings.extend(res["findings"])
            all_iclac.extend(res["iclac"])
            for s in res["sigs"]:
                cross_hash_map[s["sig_hash"]].append(s)
            per_paper.append({k: v for k, v in res.items() if k not in ("findings", "iclac", "sigs")})

    # Cross-paper verbatim multi-decimal row collision
    cross_collisions = []
    seen_pairs = set()
    for h, items in cross_hash_map.items():
        distinct_pmc = {x["pmcid"] for x in items}
        if len(distinct_pmc) < 2:
            continue
        # Only keep high-entropy rows (>= 4 decimals, >= 3 >=2dp) to kill benign coincidence
        if items[0]["n_ge2dp"] < 3 and items[0]["n_decs"] < 5:
            continue
        # Group by distinct pmcid (take first representative row per pmcid)
        by_p = {}
        for x in items:
            if x["pmcid"] not in by_p:
                by_p[x["pmcid"]] = x
        pmcs = sorted(by_p.keys())
        pair_key = (h, tuple(pmcs[:6]))
        if pair_key in seen_pairs:
            continue
        seen_pairs.add(pair_key)
        cross_collisions.append({
            "rule": "cross_paper_row_collision",
            "sig_hash": h,
            "sig_str": items[0]["sig_str"],
            "n_decs": items[0]["n_decs"],
            "n_ge2dp": items[0]["n_ge2dp"],
            "n_papers": len(pmcs),
            "papers": [by_p[p] for p in pmcs[:8]],
        })

    rule_counts = defaultdict(int)
    for f in all_findings:
        k = f"{f['rule']}:{f.get('subtype','')}" if f.get("subtype") else f["rule"]
        rule_counts[k] += 1

    (WORK_DIR / "m11_candidates.json").write_text(json.dumps({
        "elapsed_sec": round(time.time() - t0, 1),
        "total_papers": len(per_paper),
        "total_findings": len(all_findings),
        "total_iclac_hits": len(all_iclac),
        "total_cross_collisions": len(cross_collisions),
        "rule_counts": dict(sorted(rule_counts.items())),
        "findings": all_findings,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    (WORK_DIR / "m11_iclac_hits.json").write_text(json.dumps(all_iclac, ensure_ascii=False, indent=2), encoding="utf-8")
    (WORK_DIR / "m11_cross_collisions.json").write_text(json.dumps(cross_collisions, ensure_ascii=False, indent=2), encoding="utf-8")
    (WORK_DIR / "m11_per_paper.json").write_text(json.dumps(per_paper, ensure_ascii=False, indent=2), encoding="utf-8")

    n_flag = sum(1 for p in per_paper if p["n_raw_findings"] > 0)
    n_iclac_t1 = sum(1 for p in per_paper if p["n_iclac_t1"] > 0)
    n_iclac_t2 = sum(1 for p in per_paper if p["n_iclac_t2"] > 0)
    print(f"M11 SCAN DONE in {time.time()-t0:.1f}s | Papers={len(per_paper)} | ClosedForm+Clone Flagged={n_flag} | Raw={len(all_findings)}")
    print(f"  ICLAC Table-1 undisclosed papers={n_iclac_t1} | Table-2 info papers={n_iclac_t2} | Total ICLAC hits={len(all_iclac)}")
    print(f"  Cross-paper multi-decimal row collisions={len(cross_collisions)}")
    for k, v in sorted(rule_counts.items()):
        print(f"    {k}: {v}")

if __name__ == "__main__":
    main()
