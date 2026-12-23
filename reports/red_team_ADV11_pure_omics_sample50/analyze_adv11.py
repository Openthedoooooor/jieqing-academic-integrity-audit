import csv
import json
import math
import os
import collections

OUTDIR = os.path.dirname(os.path.abspath(__file__))
RAW_JSON = os.path.join(OUTDIR, "adv11_raw_results.json")


def wilson_ci(k, n, z=1.959963984540054):
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / denom
    return [round(max(0.0, center - half), 4), round(min(1.0, center + half), 4)]


with open(RAW_JSON, "r", encoding="utf-8") as f:
    data = json.load(f)

res = data["results"]
print(f"Total results: {len(res)}")

for grp in ["MTBLS", "GSE/PRJNA", "PXD/IPX"]:
    sub = [r for r in res if r.get("repo_group") == grp]
    print(f"\n================ {grp} (n={len(sub)}) ================")
    for r in sub:
        doi = r.get("doi", "")
        pmcid = r.get("pmcid", "") or "NO_PMC"
        months = r.get("months_since_pub")
        ret = int(bool(r.get("crossref", {}).get("has_retraction_rel") or r.get("pubmed", {}).get("is_retracted")))
        err = int(bool(r.get("crossref", {}).get("has_correction_rel") or r.get("pubmed", {}).get("has_erratum")))
        xml_ok = int(bool(r.get("pmc_xml", {}).get("available")))
        ctrl = int(bool(r.get("pmc_xml", {}).get("mentions_controlled_in_das")))
        emb = int(bool(r.get("pmc_xml", {}).get("mentions_embargo_in_das")))
        locs = r.get("pmc_xml", {}).get("acc_locations", {})
        probes = r.get("repo_probes", [])
        probe_str = ", ".join(f"{p['accession']}:{p['status']}" for p in probes) if probes else "NO_PROBE"
        loc_str = ", ".join(
            f"{a}(D={int(v['in_das'])},M={int(v['in_methods'])},B={int(v['in_body'])},R={int(v['in_ref'])})"
            for a, v in locs.items()
        ) if locs else "NO_XML_LOC"
        print(f"  {doi:30s} | {pmcid:11s} | m={str(months):5s} | ret={ret} err={err} | xml={xml_ok} ctrl={ctrl} emb={emb} | [{probe_str}] | [{loc_str}]")
