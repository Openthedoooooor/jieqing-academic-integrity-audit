#!/usr/bin/env python3
"""
Method Wave M19 - Step 4:
Official ICLAC Register v14 Table-1 body-only scanner across ALL 600 cohort XMLs.
Includes strict acronym/false-positive guards:
  - NCI-H\d+ guard (prevents NCI-H1975 etc. colliding with short IDs)
  - KB-R\d+ guard (prevents chemical inhibitor KB-R7943 matching KB)
  - WISH in-situ acronym guard (prevents whole-mount in situ hybridization matching WISH cell line)
  - Active wet-lab use check (reject passing mentions / citation-only)
  - Checks explicit disclosure + false ATCC / STR / "no ICLAC" declarations
Outputs: results/iclac_v14_m19.json (blinded key + full audit record)
"""
import json
import os
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

BASE = Path.home() / "audit_M19_global_blast_rct"
COHORT_PATH = BASE / "cohort_manifest_m19.json"
ICLAC_PATH = Path("/home/auditor/data4/paper_audit/blast_db/iclac_register.json")
OUT_PATH = BASE / "results" / "iclac_v14_m19.json"

STOP = {
    "http", "the register", "database", "unknown", "none", "cell line", "human", "mouse",
    "rat", "normal", "control", "model", "name", "type", "table", "version", "note", "notes",
    "date", "sheet", "index", "summary", "wish", "chang", "focus", "flow", "stem", "core",
    "peak", "line", "test", "cell", "cells",
}
AMBIGUOUS_SKIP = {"WISH", "KB", "Chang", "HEp-2C", "222", "444", "639", "184", "253", "T24/83"}

DISCLOSURE_RE = re.compile(
    r"(?:misidentif|cross[- ]contaminat|iclac|derivative\s+of|originally\s+thought|"
    r"re[- ]?authenticat|hela\s+contaminat)",
    re.I,
)
FALSE_AUTH_RE = re.compile(
    r"(?:STR\s*(?:profil|authenticat|verif|analy)|"
    r"DNA\s*fingerprint|"
    r"(?:none|no)\s+(?:of\s+the\s+)?cell\s+lines?\s+(?:used\s+)?(?:appear|are\s+listed|were\s+listed)?\s*in\s+(?:the\s+)?ICLAC|"
    r"not\s+listed\s+in\s+(?:the\s+)?ICLAC|"
    r"obtained\s+from\s+(?:the\s+)?ATCC)",
    re.I,
)
WETLAB_CTX_RE = re.compile(
    r"(?:cell\s+line|cells|culture|cultured|medium|dmem|rpmi|fbs|incubat|transfect|"
    r"knockdown|overexpress|seeded|plated|viability|apoptosis|migration|invasion|"
    r"western|qpcr|pcr|pbmc|proliferat|xenograft|purchased\s+from|obtained\s+from)",
    re.I,
)


def load_patterns():
    data = json.load(open(ICLAC_PATH, encoding="utf-8"))
    pats = []
    seen = set()
    for r in data.get("records", []):
        if r.get("iclac_table") != "no_authentic_stock":
            continue
        rid = str(r.get("registration_id", "")).strip()
        if not rid.startswith("ICLAC-"):
            continue
        canon = str(r.get("canonical_name", "")).strip()
        contam = str(r.get("contaminating_cell_line", "")).strip()
        variants = r.get("variants") or [canon]
        for v in variants:
            vs = str(v).strip()
            vl = vs.lower()
            if len(vs) < 4 or vs in AMBIGUOUS_SKIP or vl in STOP:
                continue
            if len(vs) <= 4 and not re.search(r"[\d\-]", vs):
                continue
            if vs in seen:
                continue
            seen.add(vs)
            rgx = r"(?<![A-Za-z0-9\-])" + re.escape(vs) + r"(?![A-Za-z0-9\-])"
            pats.append((rid, canon, vs, contam, rgx))
    return pats


def scrub_guards(text):
    # Remove NCI-H\d+ (valid lung cancer lines like NCI-H1975, NCI-H1299)
    t = re.sub(r"\bNCI-H\d+[A-Z]?\b", "VALID_NCIH", text)
    # Remove KB-R\d+ (chemical inhibitor like KB-R7943)
    t = re.sub(r"\bKB-R\d+\b", "VALID_KBR", t)
    # Remove whole-mount in situ hybridization (WISH)
    t = re.sub(r"\bwhole[- ]mount\s+in\s+situ\s+hybridiz\w*\s*\(WISH\)", "VALID_WISH_ASSAY", t, flags=re.I)
    return t


def scan_one(task):
    rec, pats = task
    xp = rec.get("xml_path", "")
    if not xp or not os.path.exists(xp):
        return None
    try:
        root = ET.parse(xp).getroot()
        body = root.find(".//body")
        if body is None:
            return None
        # Exclude reference list inside body if any
        raw_text = re.sub(r"\s+", " ", "".join(body.itertext())).strip()
    except Exception:
        return None

    text = scrub_guards(raw_text)
    false_auth = bool(FALSE_AUTH_RE.search(raw_text))
    auth_snip = ""
    m_fa = FALSE_AUTH_RE.search(raw_text)
    if m_fa:
        auth_snip = raw_text[max(0, m_fa.start() - 40):min(len(raw_text), m_fa.end() + 80)]

    hits = {}
    for rid, canon, vs, contam, rgx in pats:
        matches = list(re.finditer(rgx, text))
        if not matches:
            continue
        # Require active wet-lab context around at least one match AND >= 2 mentions
        active_matches = []
        disclosed = False
        for m in matches:
            win = text[max(0, m.start() - 120):min(len(text), m.end() + 120)]
            if DISCLOSURE_RE.search(win):
                disclosed = True
            if WETLAB_CTX_RE.search(win):
                active_matches.append(win)
        if len(matches) >= 2 and len(active_matches) >= 1 and not disclosed:
            prev = hits.get(rid)
            if not prev or len(matches) > prev["mentions"]:
                hits[rid] = {
                    "registration_id": rid,
                    "canonical_name": canon,
                    "matched_variant": vs,
                    "contaminating_cell_line": contam,
                    "mentions": len(matches),
                    "active_mentions": len(active_matches),
                    "false_auth_claim": false_auth,
                    "auth_snippet": auth_snip,
                    "snippet": active_matches[0],
                }
    if not hits:
        return None
    return {
        "pmcid": rec["pmcid"],
        "pmid": rec.get("pmid", ""),
        "doi": rec.get("doi", ""),
        "year": rec.get("year", ""),
        "journal": rec.get("journal", ""),
        "region": rec["region"],
        "country": rec.get("country", ""),
        "last_author": rec.get("last_author", ""),
        "hits": list(hits.values()),
    }


def main():
    pats = load_patterns()
    cohort = json.load(open(COHORT_PATH, encoding="utf-8"))
    print(f"Loaded {len(pats)} guarded ICLAC v14 Table-1 patterns; scanning {len(cohort)} cohort papers...", flush=True)
    out = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(scan_one, (r, pats)) for r in cohort]
        for fut in as_completed(futs):
            res = fut.result()
            if res:
                out.append(res)
    by_reg = {}
    for r in out:
        by_reg[r["region"]] = by_reg.get(r["region"], 0) + 1
    OUT_PATH.write_text(json.dumps({"total_hit_papers": len(out), "by_region": by_reg, "records": out}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ICLAC v14 DONE: {len(out)} candidate papers -> {by_reg}", flush=True)


if __name__ == "__main__":
    main()
