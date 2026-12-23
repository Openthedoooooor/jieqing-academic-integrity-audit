import json, urllib.request, ssl, xml.etree.ElementTree as ET

ctx = ssl.create_default_context()
UA = {"User-Agent": "RT11-RedTeam-Audit/1.0"}

def fetch_xml(pmid):
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id={pmid}"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
        return ET.fromstring(r.read())

pmids = [
    ("PNAS2026_10.1073/pnas.2504976123", "41984833"),
    ("CommBiol2022_10.1038/s42003-022-03597-1", "35752711"),
    ("Hep2023_10.1002/hep.32538", "35460276"),
    ("eLife2025_10.7554/elife.104028", "41042602"),
    ("NatCommun2013_10.1038/ncomms3508", "24149070"),
    ("NatCommun2012_10.1038/ncomms2282", "23250412"),
    ("STTT2026_10.1038/s41392-026-02641-4", "42045172"),
    ("STTT2023_10.1038/s41392-023-01634-x", "37816708"),
    ("CellDiscov2022_10.1038/s41421-022-00409-y", "35487885"),
]

out = {}
for label, pmid in pmids:
    root = fetch_xml(pmid)
    authors = []
    for a in root.findall(".//AuthorList/Author"):
        ln = a.findtext("LastName", "")
        fn = a.findtext("ForeName", "")
        afs = [el.text for el in a.findall("AffiliationInfo/Affiliation") if el.text]
        authors.append({"name": f"{fn} {ln}".strip(), "affs": afs})
    refs = []
    for cc in root.findall(".//CommentsCorrections"):
        refs.append({
            "reftype": cc.attrib.get("RefType", ""),
            "source": cc.findtext("RefSource", ""),
            "pmid": cc.findtext("PMID", ""),
        })
    print(f"\n=== {label} (PMID {pmid}) ===")
    print("  Authors total:", len(authors))
    for k, a in enumerate(authors):
        if k == 0 or k >= len(authors) - 3 or any("china" in af.lower() or "uiuc" in af.lower() or "illinois" in af.lower() or "tufts" in af.lower() or "nih" in af.lower() for af in a["affs"]):
            print(f"    [{k+1}/{len(authors)}] {a['name']}: {' | '.join(a['affs'])[:180]}")
    if refs:
        print("  CommentsCorrections:")
        for r in refs:
            print(f"    - {r['reftype']} | {r['source']} | PMID={r['pmid']}")
    out[label] = {"pmid": pmid, "authors": authors, "refs": refs}

with open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT11_visual_images42\_fp10_and_refs_detail.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
