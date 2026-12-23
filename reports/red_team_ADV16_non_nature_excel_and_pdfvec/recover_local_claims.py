import json, os

BASE = r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec"
d = json.load(open(os.path.join(BASE, "adv16_manifest.json"), encoding="utf-8"))
targets = {p["doi"].lower(): p for p in d["papers"]}
hits = {k: [] for k in targets}

for root, dirs, files in os.walk(r"d:\coding\论文审查\reports"):
    if "red_team_ADV16" in root:
        continue
    for fn in files:
        if not (fn.endswith(".csv") or fn.endswith(".json") or fn.endswith(".md") or fn.endswith(".txt")):
            continue
        fp = os.path.join(root, fn)
        try:
            if os.path.getsize(fp) > 5_000_000:
                continue
            txt = open(fp, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        low = txt.lower()
        for doi in targets:
            if doi in low:
                pos = low.find(doi)
                snip = txt[max(0, pos - 120):min(len(txt), pos + 700)].replace("\n", " ")
                hits[doi].append({"file": os.path.relpath(fp, r"d:\coding\论文审查\reports"), "snip": snip})

out_p = os.path.join(BASE, "adv16_local_claim_recovery.json")
with open(out_p, "w", encoding="utf-8") as f:
    json.dump(hits, f, ensure_ascii=False, indent=2)

found = sum(1 for v in hits.values() if v)
print(f"Recovered local claims for {found}/{len(targets)} papers")
for p in d["papers"]:
    k = p["doi"].lower()
    if not p["evidence_brief"]:
        print(f"  [{p['idx']:2d}] {p['pub_group']:22s} {p['doi']} -> {len(hits[k])} local refs")
