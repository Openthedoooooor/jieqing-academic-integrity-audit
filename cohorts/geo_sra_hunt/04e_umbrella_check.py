#!/usr/bin/env python3
"""Final umbrella & elink sanity check on candidate L2 BioProjects (so umbrella projects or linked sub-projects are never false-positived!)."""
import json, time, requests
from xml.etree import ElementTree as ET

S = requests.Session()
S.headers.update({"User-Agent": "JieqingGeoSraAudit/1.0"})
RES = json.loads(open("/home/auditor/10T3/paper_audit/cohort_geo_hunt/results/stage4d_bioproject_verdicts.json").read())

TARGETS = [r for r in RES if r.get("verdict", "").startswith("CONFIRMED_L2") or r["accession"] == "PRJNA786258"]
out = []
for r in TARGETS:
    acc = r["accession"]
    uid = r["ncbi_bp_ids"][0] if r.get("ncbi_bp_ids") else ""
    info = {"accession": acc, "prev_verdict": r["verdict"], "pmid": r.get("pmid"), "age_mo": r.get("paper_age_months"), "grants": r.get("jieqing_grants"), "pi": r.get("pi_last_author"), "journal": r.get("journal"), "title": r.get("title"), "context": r.get("context")}
    if uid:
        time.sleep(0.5)
        # Fetch full BioProject XML to see if it's an umbrella project or PrimarySubmission!
        rx = S.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", params={"db": "bioproject", "id": uid, "retmode": "xml"}, timeout=30)
        xml_txt = rx.text
        info["is_umbrella"] = ("Umbrella" in xml_txt or "<ProjectLinks>" in xml_txt or "Hierarchical" in xml_txt)
        # Check elink to sra, gds, bioproject, nuccore, assembly, biosample
        links = {}
        for tdb in ("sra", "bioproject", "gds", "biosample", "nuccore", "assembly"):
            time.sleep(0.45)
            rl = S.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi", params={"dbfrom": "bioproject", "db": tdb, "id": uid, "retmode": "xml"}, timeout=30)
            try:
                root = ET.fromstring(rl.content)
                ids_l = [el.text for el in root.findall(".//LinkSetDb/Link/Id") if el.text]
            except Exception:
                ids_l = []
            links[tdb] = len(ids_l)
        info["elink_counts"] = links
    else:
        # Check ENA browser xml & NCBI SRA direct search with [BioProject]
        info["is_umbrella"] = False
        info["elink_counts"] = {}
        try:
            re_x = S.get(f"https://www.ebi.ac.uk/ena/browser/api/xml/{acc}", timeout=20)
            info["ena_xml_status"] = re_x.status_code
            info["ena_xml_snippet"] = re_x.text[:250].replace("\n", " ")
        except Exception as e:
            info["ena_xml_status"] = str(e)
    out.append(info)
    print(f"  {acc:14s} | {r['verdict']:36s} | umb={info.get('is_umbrella')} | elinks={info.get('elink_counts')} | ena={info.get('ena_xml_status','-')} | PMID={r.get('pmid')}", flush=True)

open("/home/auditor/10T3/paper_audit/cohort_geo_hunt/results/stage4e_umbrella_check.json", "w").write(json.dumps(out, indent=2, ensure_ascii=False))
