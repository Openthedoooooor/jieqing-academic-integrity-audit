#!/usr/bin/env python3
import json, re, subprocess
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((BASE / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}

fp392 = [r["path"] for r in S3["records"] if str(r["pmid"]) == "39266583"][0]
wb = openpyxl.load_workbook(fp392, data_only=True)
print("=== 1. 39266583 Fig. 6a/6b/6c/6d FULL ROWS ===")
for sh in ["Fig. 6a", "Fig. 6b", "Fig. 6c", "Fig. 6d"]:
    ws = wb[sh]
    print(f"  {sh}:")
    for r in range(1, min(20, ws.max_row + 1)):
        row = [ws.cell(r, c).value for c in range(1, min(8, ws.max_column + 1))]
        if any(x is not None for x in row):
            print(f"    R{r:02d}: {row}")
wb.close()

# Also check Fig 6c/6d image or text in 39266583 Nature HTML
html392 = subprocess.check_output(["curl", "-sSL", "--http1.1", "-A", "Mozilla/5.0", "https://www.nature.com/articles/s41467-024-52418-y"], timeout=25).decode("utf-8", "ignore")
plain392 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html392))
m6 = re.search(r"Fig\.\s*6[^A-Z]{0,10}[A-Z].{0,900}", plain392)
for hit in re.findall(r"Fig\.\s*6[^.]{0,120}\..{0,700}", plain392):
    if "EPI" in hit or "epinephrine" in hit or "NE" in hit:
        print("\n  39266583 Fig 6 caption:", hit[:700])
        break

# Check 41286451 Fig 4g/4h/4i/4j caption & MOESM5 values
html412 = subprocess.check_output(["curl", "-sSL", "--http1.1", "-A", "Mozilla/5.0", "https://www.nature.com/articles/s41593-025-02140-9"], timeout=25).decode("utf-8", "ignore")
plain412 = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html412))
for hit in re.findall(r"Fig\.\s*4[^.]{0,150}\..{0,1000}", plain412):
    if "vesicle" in hit.lower() or "probability" in hit.lower() or "fusion" in hit.lower():
        print("\n  41286451 Fig 4 caption:", hit[:900])
        break
fp412 = [r["path"] for r in S3["records"] if str(r["pmid"]) == "41286451" and "MOESM5" in r["file"]][0]
wb4 = openpyxl.load_workbook(fp412, data_only=True)
print("\n=== 2. 41286451 MOESM5 Fig4g/4h/4i/4j ===")
for sh in ["Fig4g", "Fig4h", "Fig4i", "Fig4j"]:
    ws = wb4[sh]
    print(f"  {sh}: R1={ws.cell(1,2).value!r} R2={[ws.cell(2,c).value for c in (2,6)]} R4={[round(ws.cell(4,c).value,4) if isinstance(ws.cell(4,c).value,float) else ws.cell(4,c).value for c in range(2,10)]}")
wb4.close()

# Check 39737995 exact corresp authors from full HTML (all corresp-c*)
html397 = subprocess.check_output(["curl", "-sSL", "--http1.1", "-A", "Mozilla/5.0", "https://www.nature.com/articles/s41467-024-55099-9"], timeout=25).decode("utf-8", "ignore")
m_cor = re.search(r"Correspondence to.*?(?:\.|</p>)", html397, re.S)
if m_cor:
    print("\n=== 3. 39737995 EXACT CORRESPONDENCE LINE ===")
    print(" ", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m_cor.group(0))))

print("\n=== 4. ALL 23 HUB C AUDITED PAPERS: LAST AUTHOR AFFILIATION CHECK ===")
hubc_pmids = sorted(set(str(r["pmid"]) for r in S3["records"] if r["hub"] == "HubC_HUST_CLST_Ring3_Baseline"))
for pm in hubc_pmids:
    m = META[pm]
    last_a = m["authors"][-1]
    affs = " | ".join(last_a.get("affs", []))
    is_clst = bool(re.search(r"Life Science|Biomedical Engineering|Optoelectronics|Nanomedicine|Molecular Biophysics", affs, re.I)) and bool(re.search(r"Huazhong University", affs, re.I))
    print(f"  {pm} ({m['year']} {m['journal_iso']:13s}) last={last_a['full_name']:16s} | CLST_last={str(is_clst):5s} | {affs[:115]}")

print("\n=== 5. ALL 22 HUB B AUDITED PAPERS: SUBLAB & LAST AUTHOR CHECK ===")
hubb_pmids = sorted(set(str(r["pmid"]) for r in S3["records"] if r["hub"] == "HubB_CongMa_KangNing_XinLiu_CLST"))
for pm in hubb_pmids:
    m = META[pm]
    last_a = m["authors"][-1]
    affs = " | ".join(last_a.get("affs", []))
    print(f"  {pm} ({m['year']} {m['journal_iso']:18s}) sublab={m.get('sublab',''):20s} last={last_a['full_name']:16s} | {affs[:90]}")
