import json
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path.home() / "audit_C153_materials_chem_w2"
arm1 = json.loads((BASE / "arm1_scan_results.json").read_text(encoding="utf-8"))
arm2 = json.loads((BASE / "arm2_scan_results.json").read_text(encoding="utf-8"))
excl = json.loads((BASE / "exclusions.json").read_text(encoding="utf-8"))
excl_dois = set(d.lower() for d in excl["dois"])

all_r = arm1 + arm2
dois = [r["doi"].lower() for r in all_r]
assert len(dois) == len(set(dois)), "Internal duplicate DOI!"
overlap = set(dois) & excl_dois
assert len(overlap) == 0, f"Overlap found: {overlap}"

# Per-hub / per-journal breakdown
stats = {}
for r in all_r:
    hid = r["hub_id"]
    if hid not in stats:
        stats[hid] = {
            "arm": r["arm"],
            "hub_id": hid,
            "manifest": 0,
            "scanned_with_wb": 0,
            "total_workbooks": 0,
            "role_last_corr": 0,
            "role_co_senior": 0,
            "role_middle": 0,
            "dois": [],
        }
    s = stats[hid]
    s["manifest"] += 1
    if r["n_workbooks"] > 0:
        s["scanned_with_wb"] += 1
    s["total_workbooks"] += r["n_workbooks"]
    role = r.get("author_role", "")
    if "last" in role and "second" not in role:
        s["role_last_corr"] += 1
    elif "second" in role:
        s["role_co_senior"] += 1
    else:
        s["role_middle"] += 1
    s["dois"].append(r["doi"])

out = {
    "doi_overlap": len(overlap),
    "excluded_doi_count": len(excl_dois),
    "arm1_manifest": len(arm1),
    "arm1_scanned_wb": sum(1 for r in arm1 if r["n_workbooks"] > 0),
    "arm1_workbooks": sum(r["n_workbooks"] for r in arm1),
    "arm2_manifest": len(arm2),
    "arm2_scanned_wb": sum(1 for r in arm2 if r["n_workbooks"] > 0),
    "arm2_workbooks": sum(r["n_workbooks"] for r in arm2),
    "total_manifest": len(all_r),
    "total_scanned_wb": sum(1 for r in all_r if r["n_workbooks"] > 0),
    "total_workbooks": sum(r["n_workbooks"] for r in all_r),
    "by_hub": stats,
}
(BASE / "denominators_c153.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k != "by_hub"}, indent=2))
for hid, s in sorted(stats.items()):
    print(f"  {hid}: manifest={s['manifest']}, scanned_wb={s['scanned_with_wb']}, wbs={s['total_workbooks']}, last={s['role_last_corr']}, co_sen={s['role_co_senior']}, mid={s['role_middle']}")
