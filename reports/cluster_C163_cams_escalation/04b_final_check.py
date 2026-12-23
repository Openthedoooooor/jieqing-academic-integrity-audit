import json, os, re, urllib.request, zipfile
import openpyxl
from scipy import stats

DL = os.path.expanduser("~/audit_C163_cams_escalation/downloads")

print("=== 1. Bing Cui 2023 Fig.5 R28:R38 C1:C14 ===")
p1 = os.path.join(DL, "arm1_bing_cui/PMC10667515/41467_2023_43548_MOESM4_ESM.xlsx")
wb = openpyxl.load_workbook(p1, data_only=True, read_only=True)
ws = wb["Fig.5"]
for i, r in enumerate(ws.iter_rows(values_only=True), 1):
    if 28 <= i <= 38:
        print(f"R{i:02d}:", [r[c] for c in range(min(14, len(r)))])
wb.close()

print("\n=== 2. Ye Zhang 2025 Qpcr raw <f> check ===")
p14 = os.path.join(DL, "arm2_cams_ibms_ring3/PMC12145428/42003_2025_8309_MOESM4_ESM.xlsx")
with zipfile.ZipFile(p14) as zf:
    f_cnt = 0
    for nm in zf.namelist():
        if nm.startswith("xl/worksheets/sheet") and nm.endswith(".xml"):
            c = zf.read(nm)
            f_cnt += c.count(b"<f")
    print(f"Total <f tags across entire MOESM4 workbook: {f_cnt}")
wb_f = openpyxl.load_workbook(p14, data_only=False, read_only=True)
ws_f = wb_f["Qpcr"]
for i, r in enumerate(ws_f.iter_rows(values_only=True), 1):
    if i in (1, 2, 15, 20, 22):
        print(f"Qpcr R{i:02d}:", list(r[:10]))
wb_f.close()

print("\n=== 3. Bing Cui 2023 Correction Notice ===")
req = urllib.request.Request("https://api.crossref.org/works/10.1038/s41467-023-43548-w", headers={"User-Agent": "Audit/1.0"})
d = json.loads(urllib.request.urlopen(req, timeout=15).read().decode())["message"]
upd = d.get("updated-by", [])
print("updated-by:", upd)
for u in upd:
    cdoi = u.get("DOI", "")
    if cdoi:
        try:
            r2 = urllib.request.urlopen(urllib.request.Request(f"https://www.nature.com/articles/{cdoi.split('/',1)[1]}", headers={"User-Agent": "Audit/1.0"}), timeout=15).read().decode("utf-8", "ignore")
            m = re.search(r'<div[^>]*c-article-body[^>]*>(.*?)</div>', r2, re.S)
            txt = re.sub(r"<[^>]+>", " ", m.group(1) if m else r2[:4000])
            print("CORR_BODY:", re.sub(r"\s+", " ", txt)[:600])
        except Exception as e:
            print("CORR_FETCH_ERR:", e)

print("\n=== 4. Exact Binom/t-test for Bing Cui 2023 MOESM4 & 2020 MOESM4 ===")
# Check Fig.5S & Fig.6S in Bing Cui 2023
wb = openpyxl.load_workbook(p1, data_only=True, read_only=True)
ws6s = wb["Fig.6S"]
print("Fig.6S R1:R8 C1:C10:")
for i, r in enumerate(ws6s.iter_rows(values_only=True), 1):
    if i <= 8:
        print(f"  R{i:02d}:", list(r[:10]))
wb.close()

print("\n=== 5. Check Ye Zhang 2025 core.xml ===")
with zipfile.ZipFile(p14) as zf:
    if "docProps/core.xml" in zf.namelist():
        print(zf.read("docProps/core.xml").decode("utf-8", "ignore"))
