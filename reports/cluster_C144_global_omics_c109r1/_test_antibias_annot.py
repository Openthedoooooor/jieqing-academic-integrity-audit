import json
import requests

# Known LOCKED HTTP-401 China papers from C109
locked_pmcids = [
    "PMC7738848", "PMC9381558", "PMC10086589", "PMC12714712",
    "PMC7966368", "PMC7969606", "PMC8032704", "PMC8428131",
    "PMC8571369", "PMC8607208", "PMC8789853", "PMC8935750",
    "PMC8978406", "PMC9085760", "PMC9153149", "PMC9191665",
]
# Known PUBLIC HTTP-200 China papers from C109 (seeds!)
public_pmcids = ["PMC10457452", "PMC10676405", "PMC9018700", "PMC12686445"]

def check_group(name, pmcids):
    ids = ",".join(f"PMC:{p}" for p in pmcids)
    r = requests.get(
        "https://www.ebi.ac.uk/europepmc/annotations_api/annotationsByArticleIds",
        params={"articleIds": ids, "type": "Accession Numbers", "format": "JSON"},
        timeout=20
    )
    arr = r.json()
    found = 0
    for e in arr:
        if not isinstance(e, dict): continue
        anns = e.get("annotations", [])
        if not isinstance(anns, list): continue
        ms = [a.get("exact") for a in anns if isinstance(a, dict) and "MTBLS" in str(a.get("exact", "")).upper()]
        if ms:
            found += 1
        print(f"  [{name}] {e.get('pmcid')}: MTBLS_in_annot={ms}")
    print(f"==> [{name}] RECALL IN ANNOTATIONS API: {found}/{len(pmcids)}\n")

check_group("LOCKED_401_CHINA", locked_pmcids)
check_group("PUBLIC_200_CHINA", public_pmcids)
