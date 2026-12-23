import json
from pathlib import Path

base = Path.home() / "audit_C158"
c147 = Path.home() / "audit_C147"
local = json.loads((base / "_local_excl.json").read_text(encoding="utf-8"))
c147e = json.loads((c147 / "c147_exclusion.json").read_text(encoding="utf-8"))
c147m = json.loads((c147 / "meta/manifest.json").read_text(encoding="utf-8"))

dois = set(x.lower().strip() for x in local["dois"]) | set(x.lower().strip() for x in c147e["dois"])
pmids = set(str(x).strip() for x in local["pmids"]) | set(str(x).strip() for x in c147e["pmids"])
pmcids = set(str(x).upper().strip() for x in local["pmcids"]) | set(str(x).upper().strip() for x in c147e["pmcids"])

for h, plist in c147m.items():
    if isinstance(plist, list):
        for p in plist:
            if p.get("doi"): dois.add(p["doi"].lower().strip())
            if p.get("pmid"): pmids.add(str(p["pmid"]).strip())
            if p.get("pmcid"): pmcids.add(str(p["pmcid"]).upper().strip())

# Explicit seeds
dois.update(["10.1038/s42003-026-10332-7", "10.1038/s42255-026-01587-9"])
pmids.update(["42243457", "42711484"])
pmcids.update(["PMC13554194"])

out = {"dois": sorted(dois), "pmids": sorted(pmids), "pmcids": sorted(pmcids)}
(base / "c158_exclusion.json").write_text(json.dumps(out), encoding="utf-8")
print(f"Merged c158_exclusion.json: dois={len(dois)}, pmids={len(pmids)}, pmcids={len(pmcids)}")
