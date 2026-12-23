import sys, shutil, requests

for mod in ["requests", "openpyxl", "scipy", "lxml", "numpy", "xlrd", "bs4"]:
    try:
        __import__(mod)
        print(f"DEP {mod}: OK")
    except Exception as e:
        print(f"DEP {mod}: MISSING ({e})")

for cmd in ["unzip", "unrar", "7z"]:
    print(f"BIN {cmd}: {shutil.which(cmd)}")

tests = [
    ("NCBI_ESUM_GDS", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gds&term=GSE200000[ACCN]&retmode=json"),
    ("NCBI_ESEARCH_GDS", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gds&term=GSE200000[ACCN]&retmode=json"),
    ("GEO_SOFT", "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE200000&targ=self&form=text&view=brief"),
    ("GSA_CRA", "https://ngdc.cncb.ac.cn/gsa/browse/CRA000001"),
    ("GSA_SEARCH", "https://ngdc.cncb.ac.cn/gsa/search?searchTerm=CRA000001"),
    ("NGDC_PRJCA", "https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA000001"),
    ("NGDC_HRA", "https://ngdc.cncb.ac.cn/gsa-human/browse/HRA000001"),
    ("EPMC", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMC10000000&format=json&pageSize=1"),
]
hdrs = {"User-Agent": "Mozilla/5.0 (compatible; AcademicIntegrityAudit/1.0)"}
for name, url in tests:
    try:
        r = requests.get(url, headers=hdrs, timeout=15)
        snippet = r.text[:160].replace("\n", " ").replace("\r", " ")
        print(f"HTTP {name}: {r.status_code} len={len(r.text)} | {snippet}")
    except Exception as e:
        print(f"HTTP {name}: ERR {e}")
