#!/usr/bin/env python3
"""Export exact per-journal denominators, source channels, and zero-overlap assertions for M25."""
import json
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
m1 = {m["pmcid"]: m for m in json.loads((BASE / "manifest_m25.json").read_text(encoding="utf-8"))}
m2 = {m["pmcid"]: m for m in json.loads((BASE / "arm2_yanwang/manifest_yanwang.json").read_text(encoding="utf-8"))}
excl = json.loads((BASE / "global_exclusion_m25.json").read_text(encoding="utf-8"))
excl_dois = {d.lower() for d in excl["dois"]}
excl_pmids = {str(p) for p in excl["pmids"]}
excl_pmcids = {c.upper() for c in excl["pmcids"]}


def check_overlap(manifest, label):
    d = {m["doi"].lower() for m in manifest.values() if m.get("doi")}
    p = {str(m["pmid"]) for m in manifest.values() if m.get("pmid")}
    c = {m["pmcid"].upper() for m in manifest.values() if m.get("pmcid")}
    ov = (len(d & excl_dois), len(p & excl_pmids), len(c & excl_pmcids))
    print(f"OVERLAP [{label}]: doi={ov[0]} pmid={ov[1]} pmcid={ov[2]}")
    return ov


def stats(path, manifest, label):
    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    keys = list(lines[0].keys()) if lines else []
    ak = "assay_type" if "assay_type" in keys else "assay"
    sk = "source_channel" if "source_channel" in keys else ("source" if "source" in keys else "src")
    print(f"\n=== {label}: {len(lines)} records, keys={keys} ===")
    print("  assays:", dict(Counter(r.get(ak) for r in lines)))
    print("  sources:", dict(Counter(r.get(sk) for r in lines)))
    by_j = defaultdict(lambda: {"scanned": 0, "seq_papers": set(), "testable_papers": set(), "units": 0, "years": set()})
    for pmc, m in manifest.items():
        jk = m.get("journal_key", "other")
        by_j[jk]["scanned"] += 1
        if m.get("year"):
            by_j[jk]["years"].add(str(m["year"]))
    for r in lines:
        pmc = r["pmcid"]
        jk = manifest.get(pmc, {}).get("journal_key", "other")
        by_j[jk]["seq_papers"].add(pmc)
        if r.get(ak) in ("qPCR", "shRNA", "siRNA"):
            by_j[jk]["testable_papers"].add(pmc)
            by_j[jk]["units"] += 1
    rows = []
    for jk, d in sorted(by_j.items()):
        yrs = sorted(d["years"])
        yr_str = f"{yrs[0]}-{yrs[-1]}" if len(yrs) > 1 else (yrs[0] if yrs else "")
        row = {
            "hub": jk,
            "years": yr_str,
            "scanned_papers": d["scanned"],
            "any_oligo_papers": len(d["seq_papers"]),
            "testable_seq_papers": len(d["testable_papers"]),
            "testable_units": d["units"],
        }
        rows.append(row)
        print(f"  {jk:16s} | {yr_str:9s} | scanned={d['scanned']:3d} | any_oligo={len(d['seq_papers']):3d} | seq_papers={len(d['testable_papers']):3d} | units={d['units']:4d}")
    print(f"  TOTAL {label:10s} | scanned={sum(r['scanned_papers'] for r in rows):3d} | any_oligo={sum(r['any_oligo_papers'] for r in rows):3d} | seq_papers={sum(r['testable_seq_papers'] for r in rows):3d} | units={sum(r['testable_units'] for r in rows):4d}")
    return rows, dict(Counter(r.get(ak) for r in lines)), dict(Counter(r.get(sk) for r in lines))


ov1 = check_overlap(m1, "Arm1")
ov2 = check_overlap(m2, "Arm2_YanWang")
# Also check Arm 1 vs Arm 2 internal overlap
inter = len(set(m1) & set(m2))
print(f"OVERLAP [Arm1 vs Arm2]: pmcid={inter}")

r1, a1_assays, a1_srcs = stats(BASE / "results/extracted_oligos_m25.jsonl", m1, "ARM1")
r2, a2_assays, a2_srcs = stats(BASE / "arm2_yanwang/blast/results/extracted_oligos_yw.jsonl", m2, "ARM2_YW")

out = {
    "overlap_arm1_vs_excl": ov1,
    "overlap_arm2_vs_excl": ov2,
    "overlap_arm1_vs_arm2": inter,
    "excl_counts": {"dois": len(excl_dois), "pmids": len(excl_pmids), "pmcids": len(excl_pmcids)},
    "arm1_rows": r1,
    "arm1_assays": a1_assays,
    "arm1_sources": a1_srcs,
    "arm2_rows": r2,
    "arm2_assays": a2_assays,
    "arm2_sources": a2_srcs,
    "arm1_blast": json.loads((BASE / "results/blast_summary_m25.json").read_text(encoding="utf-8")),
    "arm2_blast": json.loads((BASE / "arm2_yanwang/blast/results/blast_summary_yw.json").read_text(encoding="utf-8")),
    "arm2_excel": json.loads((BASE / "arm2_yanwang/yanwang_excel_summary.json").read_text(encoding="utf-8")),
}
(BASE / "results/denominators_m25.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print("\nSaved denominators_m25.json")
