import json, os, csv

BASE = r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec"
manifest = json.load(open(os.path.join(BASE, "adv16_manifest.json"), encoding="utf-8"))
targets = {p["doi"].lower(): p for p in manifest["papers"]}

# Walk only verified*.csv to pull FULL exact row for each DOI
rows_by_doi = {k: [] for k in targets}
for root, _, files in os.walk(r"d:\coding\论文审查\reports"):
    if "red_team_ADV16" in root: continue
    for fn in files:
        if fn.lower().endswith(".csv") and ("verified" in fn.lower() or "hits" in fn.lower() or "ring2_ring3" in fn.lower()):
            fp = os.path.join(root, fn)
            try:
                with open(fp, encoding="utf-8-sig", errors="ignore") as f:
                    for row in csv.DictReader(f):
                        blob = " ".join(str(v) for v in row.values()).lower()
                        for doi in targets:
                            if doi in blob:
                                rows_by_doi[doi].append({
                                    "file": os.path.relpath(fp, r"d:\coding\论文审查\reports"),
                                    "row": {k: v for k, v in row.items() if v}
                                })
            except Exception:
                pass

out_p = os.path.join(BASE, "adv16_full_verified_rows.json")
with open(out_p, "w", encoding="utf-8") as f:
    json.dump(rows_by_doi, f, ensure_ascii=False, indent=2)

print("Recovered full verified CSV rows:")
for p in manifest["papers"]:
    k = p["doi"].lower()
    print(f"  [{p['idx']:2d}] {p['pub_group']:22s} {p['doi']:30s} -> {len(rows_by_doi[k])} verified rows")
