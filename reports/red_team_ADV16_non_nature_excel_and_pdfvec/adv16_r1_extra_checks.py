#!/usr/bin/env python3
"""Check [33] Correction text (10.1126/sciadv.aem7165 / PMID 42962043), [38] real PMID, and [39] Neuron Fig 8K XML."""
import json, os, re, urllib.request, xml.etree.ElementTree as ET
from scipy import stats

BASE = os.path.expanduser("~/adv16_non_nature_excel_pdfvec")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}

def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="ignore")

out = {}

# [33] Correction PMID 42962043
try:
    x = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42962043&retmode=xml")
    root = ET.fromstring(x)
    title = "".join(root.find(".//ArticleTitle").itertext()) if root.find(".//ArticleTitle") is not None else ""
    abs_txt = " ".join("".join(el.itertext()) for el in root.findall(".//AbstractText"))
    pmcid = ""
    for aid in root.findall(".//PubmedArticle/PubmedData/ArticleIdList/ArticleId"):
        if aid.attrib.get("IdType") == "pmc" and aid.text:
            pmcid = aid.text.strip()
    out["33_correction"] = {"pmid": "42962043", "pmcid": pmcid, "title": title, "abstract": abs_txt}
    if pmcid:
        pmc_num = re.sub(r"\D", "", pmcid)
        px = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml")
        body = re.sub(r"<[^>]+>", " ", px)
        body = re.sub(r"\s+", " ", body)
        out["33_correction"]["pmc_text_snip"] = body[:2500]
except Exception as e:
    out["33_err"] = str(e)[:150]

# [38] Real PMID for 10.1016/j.apsb.2023.05.017
try:
    j = json.loads(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=10.1016%2Fj.apsb.2023.05.017%5BDOI%5D&retmode=json"))
    ids = j.get("esearchresult", {}).get("idlist", [])
    out["38_real_pmids"] = ids
    if ids:
        x = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={ids[0]}&retmode=xml")
        root = ET.fromstring(x)
        title = "".join(root.find(".//ArticleTitle").itertext()) if root.find(".//ArticleTitle") is not None else ""
        pmcid = ""
        for aid in root.findall(".//PubmedArticle/PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "pmc" and aid.text:
                pmcid = aid.text.strip()
        out["38_real_info"] = {"pmid": ids[0], "pmcid": pmcid, "title": title}
except Exception as e:
    out["38_err"] = str(e)[:150]

# [39] Neuron Fig 8K statcheck (F(1,30)=3.740 -> exact P)
out["39_statcheck"] = {
    "Fig8K_F_1_30_3.740_p": float(1 - stats.f.cdf(3.740, 1, 30)),
    "Fig8C_F_1_66_1.842_p": float(1 - stats.f.cdf(1.842, 1, 66)),
}
# Check if Neuron XML has any xlsx/xls/zip
xp = os.path.join(BASE, "pmc_xml", "PMC12581905.xml")
if os.path.exists(xp):
    xt = open(xp, encoding="utf-8", errors="ignore").read()
    out["39_xml_supp"] = sorted(set(re.findall(r'xlink:href="([^"]+\.(?:xlsx|xls|zip))"', xt, re.I)))
    m = re.search(r"3\.740", xt)
    out["39_xml_3740_ctx"] = re.sub(r"<[^>]+>", " ", xt[max(0, m.start()-180):m.end()+220]) if m else "NOT FOUND"

# Also check Paper [2] source data MOESM4/MOESM6 against p7 Fig 3i claim (920.81 vs 876.05)
out["2_moesm_check"] = {}
try:
    import openpyxl
    d2 = os.path.join(BASE, "raw", "02_10.1038_s41467-022-34253-1")
    for fn in sorted(os.listdir(d2)):
        if "41467_2022_34253" in fn and fn.endswith(".xlsx"):
            wb = openpyxl.load_workbook(os.path.join(d2, fn), data_only=True, read_only=True)
            info = {"sheets": wb.sheetnames, "hits": []}
            for sn in wb.sheetnames:
                ws = wb[sn]
                for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
                    for c_idx, val in enumerate(row, 1):
                        if isinstance(val, (int, float)) and (abs(val - 920.81) < 20 or abs(val - 876.05) < 20):
                            info["hits"].append((sn, r_idx, c_idx, val))
                            if len(info["hits"]) >= 15:
                                break
                    if len(info["hits"]) >= 15:
                        break
            out["2_moesm_check"][fn] = info
            wb.close()
except Exception as e:
    out["2_moesm_err"] = str(e)[:150]

with open(os.path.join(BASE, "adv16_extra_checks.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False, indent=2)[:3500])
