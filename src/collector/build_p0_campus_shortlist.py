import csv
import http.cookiejar
import os
import ssl
import time
import urllib.error
import urllib.request

os.makedirs(r"d:\coding\论文审查\data\institutional_drop", exist_ok=True)
MASTER_CSV = r"d:\coding\论文审查\ledger\macro_analysis\need_institutional_pdf_master.csv"
OUT_CSV = r"d:\coding\论文审查\ledger\macro_analysis\top100_p0_serial_labs.csv"
OUT_RIS = r"d:\coding\论文审查\ledger\macro_analysis\top100_p0_serial_labs.ris"

with open(MASTER_CSV, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

def valid_doi(r):
    d = (r.get("doi") or "").strip()
    if not d.startswith("10.") or "/" not in d:
        return False
    if d.count("(") != d.count(")"):
        return False
    return len(d) >= 10


p0 = [r for r in rows if "P0" in (r.get("priority_tier") or "").upper() and valid_doi(r)]

SERIAL_KW = [
    "lin", "sheng-cai", "chen-song", "changtao", "jiang", "yu-guo", "yuguo", "yun zhang", "cheng zhang",
    "yong liu", "ling zheng", "hong-bing", "jinfang", "haiming wei", "zhigang tian", "wei xiong",
    "jun zhou", "guozhi xiao", "jihui hao", "long zhang", "fangfang zhou", "zusen fan", "le kang",
    "peng-fei tu", "ke-wu zeng", "yong xu", "tianxin lin", "peng cao", "sanduo zheng", "xiaofei gao",
    "xianzhang bu", "zhenwei peng", "gang liu", "bo tang", "xuliang deng", "yuxia zhang", "deyin guo",
    "ti-fei yuan", "guoxiang cai", "huixiong xu", "wenjie zheng", "yuling jiao", "shuibin lin",
    "jiayang li", "xiangdong fu", "cao xu", "wei-cai yang", "yan wang", "de-yi luo", "xiao-dong zhang",
]


def score(r):
    s = 0
    pi = (r.get("authors_or_pi") or "").lower()
    j = (r.get("journal") or "").lower().strip()
    if any(k in pi for k in SERIAL_KW):
        s += 50
    try:
        s += int(r.get("cluster_count") or 1) * 15
    except Exception:
        pass
    if (r.get("has_erratum_or_seed") or "").lower() in ("true", "1", "yes"):
        s += 30
    if j in ("cell", "science", "nature"):
        s += 25
    elif j in (
        "molecular cell", "cell metabolism", "cancer cell", "immunity",
        "cell stem cell", "developmental cell", "cell research", "neuron",
    ):
        s += 18
    elif j == "pnas":
        s += 12
    try:
        y = int(r.get("pub_year") or 0)
        if y >= 2022:
            s += 10
        elif y >= 2019:
            s += 5
    except Exception:
        pass
    return s


p0_sorted = sorted(p0, key=score, reverse=True)
top100 = p0_sorted[:100]

with open(OUT_CSV, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(
        f,
        fieldnames=[
            "rank", "score", "doi", "pmid", "pub_year", "journal",
            "cluster_count", "clusters", "authors_or_pi", "doi_url", "title",
        ],
    )
    w.writeheader()
    for i, r in enumerate(top100, 1):
        doi = (r.get("doi") or "").strip()
        w.writerow({
            "rank": i,
            "score": score(r),
            "doi": doi,
            "pmid": r.get("pmid", ""),
            "pub_year": r.get("pub_year", ""),
            "journal": r.get("journal", ""),
            "cluster_count": r.get("cluster_count", ""),
            "clusters": r.get("clusters", ""),
            "authors_or_pi": r.get("authors_or_pi", ""),
            "doi_url": f"https://doi.org/{doi}" if doi else "",
            "title": r.get("title", ""),
        })

with open(OUT_RIS, "w", encoding="utf-8") as f:
    for r in top100:
        title = (r.get("title") or "").strip()
        journal = (r.get("journal") or "").strip()
        year = (r.get("pub_year") or "").strip()
        doi = (r.get("doi") or "").strip()
        pi = (r.get("authors_or_pi") or "").strip()
        cl = (r.get("clusters") or "").strip()
        f.write("TY  - JOUR\n")
        if title:
            f.write(f"TI  - {title}\n")
        if journal:
            f.write(f"JO  - {journal}\n")
        if year:
            f.write(f"PY  - {year}\n")
        if doi:
            f.write(f"DO  - {doi}\n")
            f.write(f"UR  - https://doi.org/{doi}\n")
        if pi or cl:
            f.write(f"N1  - PI/Cluster: {pi} ({cl})\n")
        f.write("ER  - \n\n")

print(f"Total P0={len(p0)} | Exported Top-100 CSV & RIS cleanly!")
for i, r in enumerate(top100[:10], 1):
    print(f"  #{i:2d} [{score(r)}] {r.get('pub_year','')} {r.get('journal','')} | {r.get('doi','')} | {str(r.get('authors_or_pi',''))[:38]}")

# Gentle 5-publisher legal campus IP connectivity check (1 valid DOI each, 2s apart, cookie-aware, zero bypass!)
cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(cj),
    urllib.request.HTTPSHandler(context=ssl.create_default_context()),
)
opener.addheaders = [
    ("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"),
    ("Accept", "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8"),
]

tests = []
for pub_name, pred in [
    ("SpringerNature", lambda r: (r.get("doi") or "").startswith("10.1038/")),
    ("Elsevier_Cell", lambda r: (r.get("doi") or "").startswith("10.1016/")),
    ("Wiley", lambda r: (r.get("doi") or "").startswith("10.1002/")),
    ("AAAS_Science", lambda r: (r.get("doi") or "").startswith("10.1126/")),
    ("PNAS", lambda r: (r.get("doi") or "").startswith("10.1073/")),
]:
    m = next((r for r in p0_sorted if pred(r)), None)
    if m:
        tests.append((pub_name, m["doi"].strip()))

print("\n--- Gentle Campus-IP Legal Access Probe (1 valid DOI/publisher, cookie-aware, zero bypass) ---")
for pub_name, doi in tests:
    url = f"https://doi.org/{doi}"
    try:
        resp = opener.open(urllib.request.Request(url), timeout=15)
        final_url = resp.geturl()
        raw = resp.read(200000)
        body = raw.decode("utf-8", "ignore").lower()
        has_pdf = ("download pdf" in body) or (".pdf" in body) or ("pdf-download" in body)
        has_si = ("moesm" in body) or ("mmc" in body) or ("source data" in body) or ("supplementary" in body)
        entitled = ("access through your institution" not in body) and ("buy or subscribe" not in body) and ("get access" not in body)
        print(f"  {pub_name:15s} ({doi}): HTTP {resp.status} -> {final_url[:65]} | pdf_link={has_pdf} | si_link={has_si} | looks_entitled={entitled}")
        if pub_name == "SpringerNature" and "nature.com/articles/" in final_url:
            pdf_url = final_url.split("?")[0].rstrip("/") + ".pdf"
            time.sleep(1.5)
            try:
                pr = opener.open(urllib.request.Request(pdf_url), timeout=15)
                head = pr.read(16)
                print(f"    -> Direct PDF check ({pdf_url[:65]}): HTTP {pr.status} | CT={pr.headers.get('Content-Type','')[:35]} | is_pdf={head[:4]==b'%PDF'}")
            except urllib.error.HTTPError as pe:
                print(f"    -> Direct PDF check: HTTP {pe.code} | server={pe.headers.get('Server','')}")
    except urllib.error.HTTPError as e:
        srv = e.headers.get("Server", "") if e.headers else ""
        cf = e.headers.get("cf-mitigated", "") if e.headers else ""
        print(f"  {pub_name:15s} ({doi}): HTTP {e.code} | server={srv} | cf={cf}")
    except Exception as e:
        print(f"  {pub_name:15s} ({doi}): ERR {type(e).__name__}: {str(e)[:80]}")
    time.sleep(2)
