#!/usr/bin/env python3
"""Top up JECCR (target 100) and BJC_CGT (target 80) into manifest_m20.json using NLM TA/ISSN."""
import importlib.util
import json
import time
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path.home() / "audit_M20_esm_blast_w8"
spec = importlib.util.spec_from_file_location("d20", str(BASE / "02_discover_and_fetch_m20.py"))
d20 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d20)

TOPUP = [
    ("JECCR", '("J Exp Clin Cancer Res"[Journal] OR "J Exp Clin Cancer Res"[TA] OR "1756-9966"[ISSN])', 100),
    ("BJC_CGT", '("Br J Cancer"[TA] OR "1532-1827"[ISSN] OR "Cancer Gene Ther"[TA] OR "1476-5500"[ISSN])', 80),
]

def main():
    excl_dois, excl_pmids, excl_pmcids = d20.load_exclusion()
    manifest = json.loads(d20.MANIFEST_PATH.read_text(encoding="utf-8"))
    seen_pmc = {m["pmcid"].upper() for m in manifest if m.get("pmcid")}
    seen_doi = {d20.norm_doi(m["doi"]) for m in manifest if m.get("doi")}
    seen_pmid = {str(m["pmid"]) for m in manifest if m.get("pmid")}
    jc = {}
    for m in manifest:
        j = m.get("journal_key", "other")
        jc[j] = jc.get(j, 0) + 1

    for jkey, jquery, target in TOPUP:
        have = jc.get(jkey, 0)
        if have >= target:
            print(f"[{jkey}] already {have}/{target}", flush=True)
            continue
        query = (
            f'{jquery} AND "China"[Affiliation] AND ("2024"[PDAT] : "2026"[PDAT]) '
            f'AND open access[filter] AND ("primer"[All Fields] OR "primers"[All Fields] '
            f'OR "shRNA"[All Fields] OR "siRNA"[All Fields] OR "sgRNA"[All Fields] OR "RT-qPCR"[All Fields])'
        )
        print(f"[{jkey}] Top-up search (have {have}/{target})...", flush=True)
        cands = d20.esearch_pmc(query, retmax=500)
        time.sleep(0.4)
        filtered = [c for c in cands if c.upper() not in excl_pmcids and c.upper() not in seen_pmc]
        print(f"  found {len(cands)} raw, {len(filtered)} fresh", flush=True)
        needed = target - have
        added = 0
        for i in range(0, len(filtered), 20):
            if added >= needed:
                break
            batch = filtered[i:i+20]
            url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(batch)}&retmode=xml"
            raw = d20.fetch_url(url, retries=4, timeout=60)
            time.sleep(0.55)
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
                meta = d20.parse_article_meta(art, fallback_journal=jkey)
                pmcid, doi, pmid = meta["pmcid"], meta["doi"], meta["pmid"]
                if not pmcid or pmcid in excl_pmcids or pmcid in seen_pmc:
                    continue
                if doi and (doi in excl_dois or doi in seen_doi):
                    continue
                if pmid and (pmid in excl_pmids or pmid in seen_pmid):
                    continue
                if not meta["is_china"] or meta["year"] not in ("2024", "2025", "2026"):
                    continue
                meta["journal_key"] = jkey
                xml_path = d20.DL_DIR / f"{pmcid}.xml"
                xml_bytes = ET.tostring(art, encoding="utf-8", xml_declaration=True)
                xml_path.write_bytes(xml_bytes)
                meta["xml_path"] = str(xml_path)
                meta["xml_bytes"] = len(xml_bytes)
                manifest.append(meta)
                seen_pmc.add(pmcid)
                if doi: seen_doi.add(doi)
                if pmid: seen_pmid.add(pmid)
                added += 1
        jc[jkey] = have + added
        print(f"  [{jkey}] added {added} (total {jc[jkey]}/{target})", flush=True)
        d20.MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"\nTOPUP DONE! Total manifest papers: {len(manifest)}", flush=True)
    for k in sorted(jc):
        print(f"  {k}: {jc[k]}", flush=True)

if __name__ == "__main__":
    main()
