import re
x = open("/home/auditor/audit_M8_crosspaper_stat_collision/xml/PMC11708065.xml", encoding="utf-8", errors="replace").read()
for m in re.finditer(r"<table-wrap[^>]*>.*?</table-wrap>", x, re.S):
    if "Table 4" in m.group(0)[:200]:
        for rm in re.finditer(r"<tr[^>]*>(.*?)</tr>", m.group(0), re.S):
            cs = [re.sub(r"<[^>]+>", " ", c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", rm.group(1), re.S)]
            print(" | ".join(re.sub(r"\s+", " ", c) for c in cs))
print("=== PMC10007818 check ===")
import urllib.request
try:
    req = urllib.request.Request("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10007818&retmode=xml", headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
    txt = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
    plain = re.sub(r"<[^>]+>", " ", txt)
    plain = re.sub(r"\s+", " ", plain)
    print("LEN:", len(txt))
    for needle in ["1.981", "3.115", "1.198", "3.991", "6.120", "6.12", "0.9504", "0.9527"]:
        for m in re.finditer(re.escape(needle), plain):
            print(f"  [{needle}] {plain[max(0,m.start()-90):min(len(plain),m.end()+140)]}")
except Exception as e:
    print("ERR:", e)
