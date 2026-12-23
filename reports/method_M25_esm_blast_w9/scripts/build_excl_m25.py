#!/usr/bin/env python3
"""Build global_exclusion_m25.json on R1 from all prior waves & master ledgers."""
import json
import re
from pathlib import Path


def ndoi(d):
    if not d:
        return ""
    d = str(d).strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;)]}")


def main():
    dois, pmids, pmcids = set(), set(), set()

    def add_obj(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                kl = k.lower()
                if kl in ("dois", "doi") and isinstance(v, list):
                    for x in v:
                        if x:
                            dois.add(ndoi(x))
                elif kl in ("pmids", "pmid") and isinstance(v, list):
                    for x in v:
                        if x and str(x).strip().isdigit():
                            pmids.add(str(x).strip())
                elif kl in ("pmcids", "pmcid") and isinstance(v, list):
                    for x in v:
                        if x and str(x).strip().upper().startswith("PMC"):
                            pmcids.add(str(x).strip().upper())
                elif kl == "doi" and isinstance(v, str) and "10." in v:
                    dois.add(ndoi(v))
                elif kl == "pmid" and v and str(v).strip().isdigit():
                    pmids.add(str(v).strip())
                elif kl == "pmcid" and isinstance(v, str) and v.strip().upper().startswith("PMC"):
                    pmcids.add(v.strip().upper())
                elif isinstance(v, (dict, list)):
                    add_obj(v)
        elif isinstance(obj, list):
            for item in obj:
                if isinstance(item, (dict, list)):
                    add_obj(item)

    home = Path.home()
    sources = [
        home / "audit_M25_esm_blast_w9/local_excl_m25.json",
        home / "audit_M20_esm_blast_w8/global_exclusion_m20.json",
        home / "audit_M20_esm_blast_w8/manifest_m20.json",
    ]
    for d in [home / "audit_M10_blast_w7", home / "audit_M19_global_blast_rct", home / "audit_M20_esm_blast_w8"]:
        if d.exists():
            for p in sorted(d.glob("*.json")):
                if any(k in p.name.lower() for k in ("manifest", "exclusion", "candidate", "verified", "summary")):
                    sources.append(p)

    seen = set()
    for s in sources:
        if s in seen or not s.exists():
            continue
        seen.add(s)
        try:
            data = json.loads(s.read_text(encoding="utf-8", errors="ignore"))
            add_obj(data)
            print(f"Loaded {s.relative_to(home)}: dois={len(dois)} pmids={len(pmids)} pmcids={len(pmcids)}")
        except Exception as e:
            print(f"Skip {s}: {e}")

    # Explicitly exclude Yan Wang seeds
    pmcids.update(["PMC13247160", "PMC13713549"])
    pmids.update(["41388188", "42778664"])
    dois.update(["10.1038/s41418-025-01642-0", "10.1038/s41388-026-03972-w"])

    out = home / "audit_M25_esm_blast_w9/global_exclusion_m25.json"
    out.write_text(
        json.dumps({"dois": sorted(dois), "pmids": sorted(pmids), "pmcids": sorted(pmcids)}),
        encoding="utf-8",
    )
    print(f"Wrote {out} ({out.stat().st_size} bytes): dois={len(dois)} pmids={len(pmids)} pmcids={len(pmcids)}")


if __name__ == "__main__":
    main()
