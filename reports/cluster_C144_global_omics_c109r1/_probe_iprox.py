import requests

hdr = {"User-Agent": "ScientificIntegrityAudit/1.0", "Accept": "application/json"}
urls = [
    ("iprox_proxi_v01_all", "https://www.iprox.cn/proxi/v0.1/datasets?accession=PXD036045"),
    ("iprox_proxi_v01_list", "https://www.iprox.cn/proxi/v0.1/datasets/PXD036045"),
    ("iprox_rest_ipx", "https://www.iprox.cn/page/project.html?id=IPX0004839000"),
    ("iprox_api_project", "https://www.iprox.cn/page/DSV021.html?url=1660880000000"),
    ("iprox_proxi_root", "https://www.iprox.cn/proxi/datasets/PXD036045"),
    ("iprox_api_v1", "https://www.iprox.cn/api/v1/projects/IPX0004839000"),
    ("iprox_proxi_pxd_list", "https://www.iprox.cn/page/PDV014.html?projectId=IPX0004839000"),
]

# Also test an actual iProX-hosted PXD from ProteomeCentral search
for name, url in urls:
    try:
        r = requests.get(url, timeout=10, headers=hdr)
        print(f"{name}: HTTP {r.status_code} | {r.text[:160].replace(chr(10),' ')}")
    except Exception as e:
        print(f"{name}: ERR {e}")

# Check ProteomeCentral recent iProX dataset
try:
    r = requests.get("https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD040000&outputMode=JSON", timeout=10)
    print(f"PC_PXD040000: HTTP {r.status_code} | {r.text[:220].replace(chr(10),' ')}")
except Exception as e:
    print(f"PC_PXD040000: ERR {e}")

# Try fetching iProX ProXI Swagger or endpoint with exact iProX PXD
try:
    r = requests.get("https://www.iprox.cn/proxi/v0.1/datasets?accession=IPX0000001000", timeout=10, headers=hdr)
    print(f"iprox_proxi_query_ipx: HTTP {r.status_code} | {r.text[:220].replace(chr(10),' ')}")
except Exception as e:
    print(f"iprox_proxi_query_ipx: ERR {e}")

# Check standard iProX public API used by ProteomeXchange
try:
    r = requests.get("https://www.iprox.cn/page/home.html", timeout=10, headers=hdr)
    print(f"iprox_home: HTTP {r.status_code} len={len(r.text)}")
except Exception as e:
    print(f"iprox_home: ERR {e}")
