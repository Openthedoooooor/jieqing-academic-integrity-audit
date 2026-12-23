import requests, json

hdrs = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

urls = [
    ("PRJCA_BROWSE", "https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA000001"),
    ("PRJCA_API_1", "https://ngdc.cncb.ac.cn/bioproject/api/detail?accession=PRJCA000001"),
    ("GSA_SEARCH_CRA", "https://ngdc.cncb.ac.cn/gsa/search?searchTerm=CRA000001"),
    ("NGDC_SEARCH_API", "https://ngdc.cncb.ac.cn/search/api/search?db=gsa&q=CRA000001"),
    ("NGDC_SEARCH_GSA", "https://ngdc.cncb.ac.cn/search/?dbId=gsa&q=CRA000001"),
    ("GSA_BROWSE_XML", "https://ngdc.cncb.ac.cn/gsa/export?accession=CRA000001"),
    ("GSA_HUMAN_SEARCH", "https://ngdc.cncb.ac.cn/gsa-human/search?searchTerm=HRA000001"),
    ("NGDC_SEARCH_ALL", "https://ngdc.cncb.ac.cn/search/api/result?q=CRA000001"),
    ("CNCB_BIOPROJ_PUB", "https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA015000"),
    ("GSA_CRA_15000", "https://ngdc.cncb.ac.cn/gsa/search?searchTerm=CRA010000"),
    ("GSA_FTP_META", "https://download.cncb.ac.cn/gsa/CRA000001/"),
    ("NGDC_OMIX_SEARCH", "https://ngdc.cncb.ac.cn/search/?dbId=gsa-human&q=HRA000001"),
    ("GSA_API_V2", "https://ngdc.cncb.ac.cn/gsa/api/browse/CRA000001"),
    ("EBI_ENA_PRJCA", "https://www.ebi.ac.uk/ena/portal/api/search?result=study&query=accession=%22PRJCA000001%22&format=json"),
]

for name, u in urls:
    try:
        r = requests.get(u, headers=hdrs, timeout=15)
        txt = r.text.replace("\n", " ").replace("\r", " ")
        has_sc = "SecurityCheck" in txt
        print(f"{name}: HTTP {r.status_code} len={len(txt)} SC={has_sc} | {txt[:140]}")
    except Exception as e:
        print(f"{name}: ERR {e}")
