import importlib.util
import json
import requests

libs = ["requests", "openpyxl", "xlrd", "scipy", "numpy", "pandas", "bs4", "lxml"]
for m in libs:
    print(f"LIB {m}: {importlib.util.find_spec(m) is not None}")

tests = [
    ("MTBLS_1948_locked", "https://www.ebi.ac.uk/metabolights/ws/studies/MTBLS1948"),
    ("MTBLS_1_public", "https://www.ebi.ac.uk/metabolights/ws/studies/MTBLS1"),
    ("PRIDE_PXD000001", "https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD000001"),
    ("PC_PXD000001", "https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD000001&outputMode=JSON"),
    ("IPROX_PROXI_PXD000001", "https://www.iprox.cn/proxi/v0.1/datasets/PXD000001"),
    ("IPROX_PROXI_IPX_TEST", "https://www.iprox.cn/proxi/v0.1/datasets/PXD036045"),
]

for name, url in tests:
    try:
        r = requests.get(url, timeout=12, headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
        snippet = r.text[:180].replace("\n", " ")
        print(f"API {name}: HTTP {r.status_code} | {snippet}")
    except Exception as e:
        print(f"API {name}: ERR {e}")
