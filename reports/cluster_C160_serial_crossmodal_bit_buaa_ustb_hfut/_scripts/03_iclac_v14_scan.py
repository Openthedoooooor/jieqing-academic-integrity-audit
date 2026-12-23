#!/usr/bin/env python3
"""Fast dedicated ICLAC v14 Table-1 body-only scanner for Cluster C160."""
import json, os, re, xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor, as_completed

BASE = os.path.expanduser("~/audit_C160")
ICLAC_PATH = "/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds/iclac_scanner_ready_v14.json"
OUT_PATH = os.path.join(BASE, "results", "iclac_v14_results.json")

# High-specificity filter to avoid common English word/gene FPs
STOP = {"http", "the register", "database", "unknown", "none", "cell line", "human", "mouse", "rat", "normal", "control", "model", "name", "type", "table", "version", "note", "notes", "date", "sheet", "index", "summary"}

def load_patterns():
    data = json.load(open(ICLAC_PATH, encoding="utf-8"))
    recs = data.get("records", [])
    pats = []
    seen = set()
    for r in recs:
        if r.get("iclac_table") != "no_authentic_stock":
            continue
        rid = str(r.get("registration_id", "")).strip()
        canon = str(r.get("canonical_name", "")).strip()
        if not canon or len(canon) > 28 or canon.count(" ") >= 3:
            continue
        contam = str(r.get("contaminating_cell_line", "")).strip()
        if not contam or len(contam) > 80:
            continue
        if contam.lower() == canon.lower() and not rid.startswith(("ICLAC", "CVCL")):
            continue
        variants = r.get("variants") or [canon]
        for v in variants:
            vs = str(v).strip()
            vl = vs.lower()
            if len(vs) < 3 or any(sw in vl for sw in STOP):
                continue
            # Require at least one digit or hyphen if length <= 4 to avoid generic acronyms (like "KB" without context)
            if len(vs) <= 4 and not re.search(r"[\d\-]", vs):
                continue
            if vs in seen:
                continue
            seen.add(vs)
            rgx = r"(?<![A-Za-z0-9\-])" + re.escape(vs) + r"(?![A-Za-z0-9\-])"
            pats.append((rid, canon, vs, contam, rgx))
    return pats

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
        text = re.sub(r"\s+", " ", "".join(body.itertext())).strip()
    except Exception:
        return None
    false_auth = bool(re.search(r"ATCC|STR.{0,20}(?:profil|authenticat|verif)|DNA fingerprint|no.{0,15}misidentif", text, re.I))
    hits = {}
    for rid, canon, vs, contam, rgx in pats:
        found = re.findall(rgx, text)
        if found:
            # Keep if mentioned >= 2 times (reduces stray 1-time mention noise)
            if len(found) >= 2:
                prev = hits.get(rid)
                if not prev or len(found) > prev["mentions"]:
                    # capture short snippet
                    m = re.search(rgx, text)
                    snip = text[max(0, m.start()-50):min(len(text), m.end()+70)] if m else ""
                    hits[rid] = {
                        "registration_id": rid,
                        "canonical_name": canon,
                        "matched_variant": vs,
                        "contaminating_cell_line": contam,
                        "mentions": len(found),
                        "false_auth_claim": false_auth,
                        "snippet": snip,
                    }
    if not hits:
        return None
    return {
        "hub_id": rec["hub_id"], "arm": rec["arm"],
        "pmcid": rec["pmcid"], "pmid": rec.get("pmid", ""),
        "doi": rec.get("doi", ""), "year": rec.get("year", ""),
        "journal": rec.get("journal", ""), "author": rec.get("last_author", ""),
        "hits": list(hits.values()),
    }

def main():
    pats = load_patterns()
    print(f"Loaded {len(pats)} validated ICLAC v14 Table-1 patterns")
    manifest = json.load(open(os.path.join(BASE, "harvest_manifest.json")))
    tasks = []
    for grp in (manifest["arm1"], manifest["arm2"]):
        for hid, recs in grp.items():
            for r in recs:
                tasks.append((r, pats))
    out = []
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(scan_one, t) for t in tasks]
        for fut in as_completed(futs):
            res = fut.result()
            if res:
                out.append(res)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"ICLAC v14 scan complete: {len(out)} papers with >=2 body mentions across {len(tasks)} papers")
    for row in out:
        for h in row["hits"]:
            print(f"  [{row['hub_id']}] {row['pmcid']} ({row['year']} {row['journal']}) {h['canonical_name']} ({h['matched_variant']} x{h['mentions']}, contam={h['contaminating_cell_line']}, auth={h['false_auth_claim']}) | {h['snippet'][:100]}")

if __name__ == "__main__":
    main()
