#!/usr/bin/env python3
"""Step 3b: Run statcheck (vector_excel/stat_forensics.py) across ALL Part-1 Cluster C41
PMC OA XML full texts, logging both all parsed NHST statistics and any decision-reversing
or gross p-value mismatches for manual verification."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, "/home/auditor/10T3/paper_audit/vector_excel")
import stat_forensics as sf

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")

def xml_to_plain_text(xml_path: Path) -> str:
    raw = xml_path.read_text(encoding="utf-8", errors="ignore")
    try:
        root = ET.fromstring(raw)
        # Extract body + abstract + fig captions (exclude references/back to avoid citing others' stats!)
        chunks = []
        for tag in ("abstract", "body"):
            for el in root.findall(f".//{tag}"):
                chunks.append(" ".join(t.strip() for t in el.itertext() if t and t.strip()))
        if chunks:
            return "\n".join(chunks)
        return " ".join(t.strip() for t in root.itertext() if t and t.strip())
    except ET.ParseError:
        return re.sub(r"<[^>]+>", " ", raw)

def main():
    p1 = json.loads((BASE / "metadata/part1_harvest_manifest.json").read_text(encoding="utf-8"))
    results = []
    by_lab = defaultdict(lambda: {"xml_audited": 0, "nhst_stats": 0, "mismatches": 0, "decision_errors": 0})

    for r in p1:
        xp = r.get("xml_path") or ""
        if not xp or not Path(xp).exists():
            continue
        txt = xml_to_plain_text(Path(xp))
        hits = sf.run_statcheck(txt, alpha=0.05)
        mismatches = [h for h in hits if h.get("is_mismatch") or h.get("error") or h.get("mismatch")]
        dec_errs = [h for h in hits if h.get("is_decision_error") or h.get("decision_error")]
        lab = by_lab[r["lab_id"]]
        lab["xml_audited"] += 1
        lab["nhst_stats"] += len(hits)
        lab["mismatches"] += len(mismatches)
        lab["decision_errors"] += len(dec_errs)
        results.append({
            "lab_id": r["lab_id"],
            "pmid": r["pmid"],
            "pmcid": r["pmcid"],
            "doi": r["doi"],
            "journal": r["journal"],
            "year": r["year"],
            "title": r["title"],
            "n_nhst": len(hits),
            "n_mismatch": len(mismatches),
            "n_decision_error": len(dec_errs),
            "mismatches": mismatches,
            "sample_keys": list(hits[0].keys()) if hits else [],
        })

    out = {"by_lab": dict(by_lab), "papers": results}
    (BASE / "results/part1_statcheck_audit.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("=== PART 1 STATCHECK SUMMARY ===")
    for lid, s in sorted(by_lab.items()):
        print(f"  {lid}: {s}")
    print("\n--- Papers with any statcheck mismatch ---")
    for r in results:
        if r["n_mismatch"] > 0 or r["n_decision_error"] > 0:
            print(f"  [{r['lab_id']}] {r['pmcid']} ({r['journal']} {r['year']}) n={r['n_nhst']} mis={r['n_mismatch']} dec={r['n_decision_error']}")
            for m in r["mismatches"][:5]:
                print(f"    -> {m}")

if __name__ == "__main__":
    main()
