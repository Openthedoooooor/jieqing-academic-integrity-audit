#!/usr/bin/env python3
"""
M25 Step 2b: Top up Arm 1 to >=480 fresh Chinese OA papers:
  - Cancer Commun: fix PMC journal string ("Cancer Commun (Lond)"[Journal] / "Cancer Communications"[TA])
  - JHO: expand year window to 2021-2026 to top up to 80
  - Adv Sci (Weinh): 60 fresh 2024-2026 OA papers (high-impact Chinese OA!)
  - Mol Ther family: "Molecular Therapy"[TA] OR "Molecular Therapy. Nucleic Acids"[Journal] OR "Molecular Therapy. Oncolytics"[Journal] (40)
  - Cancer Lett: broader query (15)
Strict zero-overlap against global_exclusion_m25.json + existing manifest_m25.json.
"""
import importlib.util
import json
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "audit_M25_esm_blast_w9"
DL_DIR = BASE / "downloads"
MANIFEST_PATH = BASE / "manifest_m25.json"

spec = importlib.util.spec_from_file_location("m25", BASE / "02_discover_and_fetch_m25.py")
m25 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m25)

TOPUP_JOURNALS = [
    ("Cancer Commun", '("Cancer Commun (Lond)"[Journal] OR "Cancer Communications (London, England)"[Journal] OR "Cancer Communications"[TA])', ("2021", "2026"), 80),
    ("JHO", '"Journal of Hematology & Oncology"[Journal]', ("2020", "2026"), 80),
    ("Adv Sci", '("Adv Sci (Weinh)"[Journal] OR "Advanced Science"[Journal])', ("2024", "2026"), 60),
    ("Mol Ther", '("Molecular Therapy"[TA] OR "Mol Ther"[TA] OR "Molecular Therapy. Nucleic Acids"[Journal] OR "Molecular Therapy. Oncolytics"[Journal])', ("2023", "2026"), 50),
    ("Theranostics", '"Theranostics"[Journal]', ("2022", "2026"), 65),
]

def main():
    excl_dois, excl_pmids, excl_pmcids = m25.load_exclusion()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    seen_pmc = {m["pmcid"].upper() for m in manifest if m.get("pmcid")}
    seen_doi = {m25.norm_doi(m["doi"]) for m in manifest if m.get("doi")}
    seen_pmid = {str(m["pmid"]) for m in manifest if m.get("pmid")}
    journal_counts = {}
    for m in manifest:
        j = m.get("journal_key", "other")
        journal_counts[j] = journal_counts.get(j, 0) + 1

    print(f"Starting top-up from {len(manifest)} papers: {journal_counts}", flush=True)

    for jkey, jquery, (y0, y1), target in TOPUP_JOURNALS:
        have = journal_counts.get(jkey, 0)
        if have >= target:
            print(f"[{jkey}] already {have}/{target}", flush=True)
            continue
        allowed_years = {str(y) for y in range(int(y0), int(y1) + 1)}
        query = (
            f'{jquery} AND "China"[Affiliation] AND ("{y0}"[PDAT] : "{y1}"[PDAT]) '
            f'AND open access[filter] AND ("primer"[All Fields] OR "primers"[All Fields] '
            f'OR "shRNA"[All Fields] OR "siRNA"[All Fields] OR "sgRNA"[All Fields] OR "RT-qPCR"[All Fields])'
        )
        print(f"[{jkey}] Searching PMC {y0}-{y1} (have {have}/{target})...", flush=True)
        cand_ids = m25.esearch_pmc(query, retmax=500)
        time.sleep(0.45)
        filtered = [c for c in cand_ids if c.upper() not in excl_pmcids and c.upper() not in seen_pmc]
        print(f"  found {len(cand_ids)} raw, {len(filtered)} fresh", flush=True)
        needed = target - have
        added = 0
        for i in range(0, len(filtered), 20):
            if added >= needed:
                break
            batch = filtered[i : i + 20]
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml"
            raw = m25.fetch_url(url, retries=4, timeout=60)
            time.sleep(0.6)
            if not raw:
                continue
            try:
                root = ET.fromstring(raw)
            except Exception:
                continue
            articles = root.findall(".//article")
            if not articles and root.tag == "article":
                articles = [root]
            for art in articles:
                if added >= needed:
                    break
                meta = m25.parse_article_meta(art, fallback_journal=jkey)
                pmcid, doi, pmid = meta["pmcid"], meta["doi"], meta["pmid"]
                if not pmcid or pmcid in excl_pmcids or pmcid in seen_pmc:
                    continue
                if doi and (doi in excl_dois or doi in seen_doi):
                    continue
                if pmid and (pmid in excl_pmids or pmid in seen_pmid):
                    continue
                if not meta["is_china"]:
                    continue
                if meta["year"] not in allowed_years:
                    continue
                meta["journal_key"] = jkey
                xml_path = DL_DIR / f"{pmcid}.xml"
                xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
                xml_path.write_bytes(xml_bytes)
                meta["xml_path"] = str(xml_path)
                meta["xml_bytes"] = len(xml_bytes)
                manifest.append(meta)
                seen_pmc.add(pmcid)
                if doi: seen_doi.add(doi)
                if pmid: seen_pmid.add(pmid)
                added += 1
        journal_counts[jkey] = have + added
        print(f"  [{jkey}] added {added} (total {journal_counts[jkey]}/{target})", flush=True)
        MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    # Zero-overlap assertion
    m_dois = {m25.norm_doi(m.get("doi", "")) for m in manifest if m.get("doi")}
    m_pmids = {str(m.get("pmid", "")) for m in manifest if m.get("pmid")}
    m_pmcids = {str(m.get("pmcid", "")).upper() for m in manifest if m.get("pmcid")}
    assert len(m_dois & excl_dois) == 0, f"DOI overlap: {m_dois & excl_dois}"
    assert len(m_pmids & excl_pmids) == 0, f"PMID overlap: {m_pmids & excl_pmids}"
    assert len(m_pmcids & excl_pmcids) == 0, f"PMCID overlap: {m_pmcids & excl_pmcids}"

    print(f"\nTOP-UP DONE! Total fresh Arm 1 papers: {len(manifest)} (overlap=0/0/0)", flush=True)
    for k, v in sorted(journal_counts.items()):
        print(f"  {k}: {v}", flush=True)

if __name__ == "__main__":
    main()
