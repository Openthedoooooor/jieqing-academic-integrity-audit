#!/usr/bin/env python3
import importlib.util, json, sys, xml.etree.ElementTree as ET
spec = importlib.util.spec_from_file_location("disc", "/home/auditor/audit_C169_hnu_neu_buct_njtech/01_discover_oa.py")
disc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(disc)

q = f'{disc.HUB_QUERIES["HNU"]} AND ("2022/01/01"[PDAT] : "2026/12/31"[PDAT]) AND open access[filter] AND "Nature Communications"[Journal]'
ids = disc.esearch_pmc(q, retmax=5)
print("IDS:", ids)
xml_map = disc.efetch_pmc_xml_batch(ids[:3])
print("XML_MAP KEYS:", list(xml_map.keys()))
for pmcid, xb in xml_map.items():
    print(f"\n--- {pmcid} len={len(xb)} ---")
    print("HEAD:", xb[:600].decode("utf-8", "ignore"))
    root = ET.fromstring(xb)
    print("ROOT TAG:", root.tag)
    aids = [(a.attrib.get("pub-id-type"), a.text) for a in root.findall(".//{*}article-id")]
    print("ARTICLE IDS:", aids[:6])
    meta = root.find(".//{*}article-meta")
    print("META FOUND:", meta is not None)
    if meta is not None:
        print("YEAR:", [ET.tostring(pd, encoding="unicode")[:120] for pd in meta.findall("{*}pub-date")[:2]])
        print("CONTRIBS:", len(meta.findall(".//{*}contrib-group/{*}contrib")))
        print("AFFS:", len(meta.findall(".//{*}aff")))
        print("SM:", len(root.findall(".//{*}supplementary-material")), "EXT:", len(root.findall(".//{*}ext-link")))
        for sm in root.findall(".//{*}supplementary-material")[:5]:
            print("  SM:", sm.attrib, disc.get_text(sm)[:100])
        for ext in root.findall(".//{*}ext-link")[:5]:
            h = ext.attrib.get("{http://www.w3.org/1999/xlink}href", "")
            if any(k in h.lower() for k in ("xlsx", "xls", "zip", "springer", "source", "moesm")):
                print("  EXT:", h)
    m = disc.parse_article_meta(xb, "HNU")
    print("PARSED:", m is not None, m if m is None else {k: m[k] for k in ("pmcid","doi","year","pi_name","author_role","has_spreadsheet","si_links")})
