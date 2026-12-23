import csv, json, re
from pathlib import Path

OUT = Path(r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40")
REPORTS = Path(r"d:\coding\论文审查\reports")
mf = list(csv.DictReader((OUT / "adv9_sample40_manifest.csv").open(encoding="utf-8-sig")))

recovered = {}
for r in mf:
    if r["evidence_brief"].strip():
        continue
    aid = r["adv9_id"]
    doi = r["doi"].strip().lower()
    pmid = str(r["pmid"]).strip()
    clusters = [c.strip() for c in str(r["clusters"]).split(";") if c.strip() and c.strip() != "nan"]
    hits = []
    search_dirs = [REPORTS / c for c in clusters if (REPORTS / c).exists()]
    if not search_dirs:
        search_dirs = list(REPORTS.glob("cluster_*"))
    for d in search_dirs:
        for f in d.rglob("*"):
            if not f.is_file(): continue
            if f.suffix.lower() not in (".csv", ".md", ".json", ".txt"): continue
            if f.stat().st_size > 15_000_000: continue
            try:
                txt = f.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if doi in txt.lower() or (pmid and len(pmid) >= 6 and pmid in txt):
                for line in txt.splitlines():
                    if doi in line.lower() or (pmid and len(pmid) >= 6 and pmid in line):
                        hits.append({"file": str(f.relative_to(REPORTS)), "line": line.strip()[:500]})
                        if len(hits) >= 4:
                            break
            if len(hits) >= 4:
                break
        if len(hits) >= 4:
            break
    recovered[aid] = {"doi": r["doi"], "pmid": pmid, "clusters": clusters, "hits": hits}

(OUT / "adv9_recovered_blank_claims.json").write_text(json.dumps(recovered, ensure_ascii=False, indent=2), encoding="utf-8")
for k, v in sorted(recovered.items()):
    print(f"=== {k} {v['doi']} ({len(v['hits'])} hits) ===")
    for h in v["hits"][:2]:
        print(f"  [{h['file']}] {h['line'][:260]}")
