#!/usr/bin/env python3
import json, re, subprocess
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C59_hust_clst_tongji_r3")
S1 = json.loads((BASE / "step1_c59_enumerated.json").read_text(encoding="utf-8"))
S3 = json.loads((BASE / "step3_c59_sweep_results.json").read_text(encoding="utf-8"))
META = {str(p["pmid"]): p for plist in S1["hub_papers"].values() for p in plist}

for pmid, url in [
    ("39266583", "https://www.nature.com/articles/s41467-024-52418-y"),
    ("39737995", "https://www.nature.com/articles/s41467-024-55099-9"),
    ("39068220", "https://www.nature.com/articles/s41467-024-50611-7"),
    ("41286451", "https://www.nature.com/articles/s41593-025-02140-9"),
    ("37081014", "https://www.nature.com/articles/s41467-023-37809-x"),
    ("34225711", "https://bmcbiol.biomedcentral.com/articles/10.1186/s12915-021-01070-9"),
]:
    try:
        html = subprocess.check_output(["curl", "-sSL", "--http1.1", "-A", "Mozilla/5.0", url], timeout=25).decode("utf-8", "ignore")
        corr = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).strip() for c in re.findall(r'id="corresp-c\d+"[^>]*>.*?</li>', html, re.S)]
        has_corr = bool(re.search(r"Author Correction|Retraction Note|Editor.s Note|Expression of Concern", html))
        print(f"\n=== PMID {pmid} | len={len(html)} | notice={has_corr} | corresp={corr} ===")
        plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
        if pmid == "39266583":
            for m in re.finditer(r"Fig\.\s*6:", plain):
                print("  FIG6:", plain[m.start():m.start()+1000])
                break
            # also check mentions of Fig. 6c and 6d in main text
            for m in re.finditer(r"Fig\.\s*6[cd]", plain):
                print("  TEXT:", plain[max(0, m.start()-80):m.start()+180])
        if pmid == "41286451":
            for m in re.finditer(r"Fig\.\s*4:", plain):
                print("  FIG4:", plain[m.start():m.start()+1200])
                break
    except Exception as e:
        print(f"ERR {pmid}: {e}")

print("\n=== 39266583 Fig. 6c vs 6d full rows ===")
wb = openpyxl.load_workbook(BASE / "harvested_xlsx/HubC_HUST_CLST_Ring3_Baseline/39266583/41467_2024_52418_MOESM4_ESM.xlsx", data_only=True)
for sh in ["Fig. 6a", "Fig. 6b", "Fig. 6c", "Fig. 6d"]:
    ws = wb[sh]
    print(f"  {sh}:")
    for r in range(1, min(20, ws.max_row + 1)):
        row = [ws.cell(r, c).value for c in range(1, min(10, ws.max_column + 1))]
        if any(x is not None for x in row):
            print(f"    R{r:02d}: {row}")
wb.close()

print("\n=== ALL 23 HUB C AUDITED PAPERS: LAST AUTHOR AFFILIATION CHECK ===")
hubc_pmids = sorted(set(str(r["pmid"]) for r in S3["records"] if r["hub"] == "HubC_HUST_CLST_Ring3_Baseline"))
for pm in hubc_pmids:
    m = META[pm]
    last_a = m["authors"][-1]
    affs = " | ".join(last_a.get("affs", []))
    is_clst = bool(re.search(r"Life Science|Biomedical Engineering|Optoelectronics|Nanomedicine|Molecular Biophysics", affs, re.I)) and bool(re.search(r"Huazhong University", affs, re.I))
    print(f"  {pm} ({m['year']} {m['journal_iso']:13s}) last={last_a['full_name']:16s} | CLST_last={str(is_clst):5s} | {affs[:115]}")
