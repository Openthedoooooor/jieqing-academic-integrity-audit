import requests, re

hdrs = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

for term in ["CRA000001", "CRA010000", "CRA999999"]:
    r = requests.get(f"https://ngdc.cncb.ac.cn/gsa/search?searchTerm={term}", headers=hdrs, timeout=20)
    txt = re.sub(r"<script.*?</script>", " ", r.text, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    print(f"\n=== GSA_SEARCH {term} (HTTP {r.status_code}, raw={len(r.text)}) ===")
    print(txt[:700])

for acc in ["PRJCA015000", "PRJCA999999"]:
    r = requests.get(f"https://ngdc.cncb.ac.cn/bioproject/browse/{acc}", headers=hdrs, timeout=20)
    txt = re.sub(r"<script.*?</script>", " ", r.text, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    print(f"\n=== PRJCA {acc} (HTTP {r.status_code}, raw={len(r.text)}) ===")
    print(txt[:700])
