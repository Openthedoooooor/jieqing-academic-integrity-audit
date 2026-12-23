import csv, glob, json, os, re

dois, pmids = set(), set()
base = r"d:\coding\论文审查\reports"
for p in glob.glob(base + r"\special_BH*\*.csv") + glob.glob(base + r"\bohuang_complete_25yr_forensic_dossier\*.csv"):
    pl = p.lower()
    if "international" in pl or "homonym" in pl:
        continue
    with open(p, encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f):
            for k, v in r.items():
                if not v:
                    continue
                kl = (k or "").lower()
                if "doi" in kl:
                    m = re.search(r"10\.\d{4,9}/[^\s,;\"'<>\]\)]+", v)
                    if m:
                        dois.add(m.group(0).rstrip(".,;)]}").lower())
                if "pmid" in kl and re.fullmatch(r"\d{7,9}", v.strip()):
                    pmids.add(v.strip())

out = r"d:\coding\论文审查\reports\bohuang_complete_25yr_forensic_dossier\bh_local_seed_ids.json"
json.dump({"dois": sorted(dois), "pmids": sorted(pmids)}, open(out, "w", encoding="utf-8"), indent=2)
print(f"Collected {len(dois)} DOIs, {len(pmids)} PMIDs -> {out}")
