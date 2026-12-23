#!/usr/bin/env python3
"""
Cluster C82 Step 5 (Final Precision Pass): Resolve EVERY remaining candidate
and audit ALL 36 Hub B lockout Data Availability statements (0% FP mandate).
"""
import json, os, re, glob
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2")
MANIFEST = json.loads((BASE / "c82_phase2_harvest_manifest.json").read_text())
HUBB = json.loads((BASE / "c82_phase1_hubB_omics_w2.json").read_text())
AUDIT = json.loads((BASE / "c82_phase3_audit_raw.json").read_text())

def _as_path(x):
    if isinstance(x, str): return x
    if isinstance(x, dict): return x.get("path") or x.get("local_path") or x.get("file") or ""
    return ""

def find_xlsx(pmid, substr=""):
    pmid = str(pmid)
    hits = []
    for p in MANIFEST.get("papers", []):
        if str(p.get("pmid")) == pmid:
            for key in ("xlsx_files", "excel_files", "unpacked_xlsx", "files"):
                for f in p.get(key, []) or []:
                    fp = _as_path(f)
                    if fp and fp.lower().endswith(".xlsx") and os.path.exists(fp):
                        hits.append(fp)
    if not hits:
        hits = glob.glob(str(BASE / "**" / f"*{pmid}*" / "**" / "*.xlsx"), recursive=True)
    hits = sorted(set(hits))
    if substr:
        hits = [h for h in hits if substr.lower() in os.path.basename(h).lower()]
    return hits

def find_xml(pmid):
    pmid = str(pmid)
    for p in MANIFEST.get("papers", []):
        if str(p.get("pmid")) == pmid:
            xf = _as_path(p.get("xml_path") or p.get("xml_file") or "")
            if xf and os.path.exists(xf):
                return xf
    for f in glob.glob(str(BASE / "**" / f"*{pmid}*.xml"), recursive=True):
        return f
    return None

def psh(path, sheet, r1, r2, c1, c2, formulas=True):
    wb_v = openpyxl.load_workbook(path, read_only=False, data_only=True)
    wb_f = openpyxl.load_workbook(path, read_only=False, data_only=False) if formulas else None
    ws_v = wb_v[sheet]
    ws_f = wb_f[sheet] if wb_f else None
    print(f"  [{os.path.basename(path)} :: '{sheet}' R{r1}:{r2} C{c1}:{c2} (max {ws_v.max_row}x{ws_v.max_column})]")
    for r in range(r1, min(r2, ws_v.max_row) + 1):
        row_s = []
        for c in range(c1, min(c2, ws_v.max_column) + 1):
            v = ws_v.cell(r, c).value
            if formulas:
                f = ws_f.cell(r, c).value
                if isinstance(f, str) and f.startswith("="):
                    v = f"{v}[F:{f}]"
            if v is not None:
                s = repr(v) if isinstance(v, float) else str(v).replace("\n", " ")
                if len(s) > 38: s = s[:35] + "..."
                row_s.append(f"{openpyxl.utils.get_column_letter(c)}:{s}")
        if row_s:
            print(f"    R{r:03d}: " + " | ".join(row_s))
    wb_v.close()
    if wb_f: wb_f.close()

def xml_snip(pmid, kws, w=450):
    xf = find_xml(pmid)
    if not xf:
        print(f"  [XML] missing for {pmid}"); return
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", Path(xf).read_text(errors="ignore")))
    for kw in kws:
        ms = [m.start() for m in re.finditer(re.escape(kw), plain, re.I)]
        print(f"  [XML '{kw}' n={len(ms)}]")
        for i in ms[:3]:
            print("    ->", plain[max(0, i-120):min(len(plain), i+w)])

# =========================================================================
# 1. Hub A1 31266968: confirm Lingqiang Zhang corresponding author + Fig 2h details
# =========================================================================
print("=== 1. Hub_A1 31266968 (Lingqiang Zhang Nat Commun 2019) ===")
xf = find_xml("31266968")
if xf:
    raw = Path(xf).read_text(errors="ignore")
    for m in re.finditer(r"<corresp[^>]*>.*?</corresp>", raw, re.S):
        print("  CORRESP:", re.sub(r"<[^>]+>", " ", m.group(0)))
    xml_snip("31266968", ["Fig. 2h", "Cervical", "zhanglq"], 350)

# =========================================================================
# 2. Hub A1 39541295: check Table S1 for Igkv2-109 and NS row (proteomics shared peptide check)
# =========================================================================
print("\n=== 2. Hub_A1 39541295 (PLoS One 2024 Igkv2-109 vs NS in Table S1) ===")
for x in find_xlsx("39541295", "s002"):
    wb = openpyxl.load_workbook(x, read_only=True, data_only=True)
    ws = wb["Table S1"]
    hdr = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    print("  Table S1 hdr:", hdr[:15])
    hits = 0
    for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        s = " ".join(str(v) for v in row[:5] if v is not None)
        if "Igkv2-109" in s or (len(row) > 3 and any(isinstance(v, float) and abs(v - 1.4587172) < 1e-4 for v in row if isinstance(v, (int, float)))):
            print(f"    Table S1 R{idx}: {row[:12]}")
            hits += 1
            if hits > 10: break
    wb.close()

# =========================================================================
# 3. Hub A1 38806474 & 33299139 hidden rows/cols quick check
# =========================================================================
print("\n=== 3. Hub_A1 38806474 & 33299139 ===")
for x in find_xlsx("38806474", "Supplementary_Data_7"):
    psh(x, "Supplementary Data 7", 1, 20, 1, 16)
for x in find_xlsx("38806474", "Source_data"):
    psh(x, "Fig. 2e", 1360, 1390, 1, 6, False)
    psh(x, "Fig. 2e", 1820, 1830, 1, 6, False)
for x in find_xlsx("33299139", "MOESM15"):
    wb = openpyxl.load_workbook(x, read_only=False, data_only=True)
    ws = wb["2018前几次复诊总表"]
    print(f"  MOESM15::2018前几次复诊总表 auto_filter={ws.auto_filter.ref if ws.auto_filter else None}, max_r={ws.max_row}")
    psh(x, "2018前几次复诊总表", 1, 6, 1, 10, False)
    wb.close()

# =========================================================================
# 4. Hub A2 39762312 (Ying Jiang Nat Commun 2025) - Supp Fig 3h vs Fig 3e & Supp Fig 2 seq6!
# =========================================================================
print("\n=== 4. Hub_A2 39762312 (Ying Jiang Nat Commun 2025) ===")
for x in find_xlsx("39762312", "MOESM10"):
    psh(x, "Supplementary Fig.3 graphs", 1, 15, 18, 28)
    psh(x, "Supplementary Fig.2 graphs", 1, 15, 18, 28)
xml_snip("39762312", ["Supplementary Fig. 3h", "Fig. 3e", "Supplementary Fig. 2"], 350)

# =========================================================================
# 5. Hub A2 41004574 (Rong-Hua Yin Sci Adv 2025) - ALL sheets of data_s1 + table_s1 headers!
# =========================================================================
print("\n=== 5. Hub_A2 41004574 (Rong-Hua Yin Sci Adv 2025) ===")
for x in find_xlsx("41004574", "table_s1"):
    psh(x, "Table S1", 1, 8, 1, 15, False)
for x in find_xlsx("41004574", "data_s1"):
    wb = openpyxl.load_workbook(x, read_only=True, data_only=True)
    for sn in wb.sheetnames:
        psh(x, sn, 1, 50, 1, 15, True)
    wb.close()

# =========================================================================
# 6. Hub B 39747898 (Weifen Xie) - Fig 3 R44-R52 + Supp Fig 8 B14-B22 / D45-D64 / G14-H22
# =========================================================================
print("\n=== 6. Hub_B 39747898 (Weifen Xie Nat Commun 2025) ===")
for x in find_xlsx("39747898", "MOESM7"):
    psh(x, "Figure 3", 40, 53, 1, 10)
    psh(x, "Supplementary figure 8", 12, 22, 1, 10)
    psh(x, "Supplementary figure 8", 44, 65, 1, 10)

# =========================================================================
# 7. Hub B 40021646 (Pingyu Liu) - Figure 6r cols N-Z + full Supp Fig 6f
# =========================================================================
print("\n=== 7. Hub_B 40021646 (Pingyu Liu Nat Commun 2025) ===")
for x in find_xlsx("40021646", "MOESM7"):
    psh(x, "Figure 6", 18, 25, 7, 22)
    psh(x, "Supplementary Figure 6", 1, 7, 1, 16)
xml_snip("40021646", ["Fig. 6q", "Fig. 6r", "Supplementary Fig. 6f", "6f"], 400)

# =========================================================================
# 8. Hub B 40341440 (Jinliang Xing / Lele Ji) - Fig 2 vs supp Fig 2 + legends
# =========================================================================
print("\n=== 8. Hub_B 40341440 (Jinliang Xing / Lele Ji Nat Commun 2025) ===")
for x in find_xlsx("40341440", "MOESM7"):
    psh(x, "Fig. 2", 135, 149, 1, 20)
    psh(x, "supp Fig. 2", 115, 127, 1, 28)
xml_snip("40341440", ["Fig. 2l", "Fig. 2m", "Supplementary Fig. 2", "AAV-GFP"], 400)

# =========================================================================
# 9. Hub B 39548107 (Xu Nat Commun 2024) - Fig 2g vs Fig 3g ALL rows + Supp Fig 3/6/14!
# =========================================================================
print("\n=== 9. Hub_B 39548107 (Xu Nat Commun 2024) ===")
for x in find_xlsx("39548107", "MOESM7"):
    psh(x, "Figure 2g", 18, 34, 1, 6)
    psh(x, "Figure 3g", 17, 33, 1, 6)
    psh(x, "supplementary Fig.3b-e", 24, 34, 1, 8)
    psh(x, "supplementary Fig.3l-o", 24, 34, 1, 8)
    psh(x, "supplementary Fig.14d-f", 17, 27, 1, 8)
    psh(x, "supplementary Fig.6b-e", 24, 34, 1, 8)
    psh(x, "supplementary Fig.6g-j", 24, 34, 1, 8)
xml_snip("39548107", ["Fig. 2g", "Fig. 3g", "Ki67", "Data availability"], 400)

# =========================================================================
# 10. Hub B 38734724 (Liu Nat Commun 2024) - Figure 3c-d R28-R60!
# =========================================================================
print("\n=== 10. Hub_B 38734724 (Liu Nat Commun 2024) ===")
for x in find_xlsx("38734724", "MOESM20"):
    psh(x, "Figure 3c-d", 28, 60, 1, 8, False)
xml_snip("38734724", ["Fig. 3c", "Fig. 3d", "CCoAOMT", "Data availability"], 400)

# =========================================================================
# 11. Hub B 39256385 & 38877020 & 38714706 quick checks
# =========================================================================
print("\n=== 11. Hub_B 39256385, 38877020, 38714706 ===")
for x in find_xlsx("39256385", "MOESM4"):
    psh(x, "Figure 1", 20, 32, 1, 8, False)
    psh(x, "Figure 3", 66, 78, 1, 8, False)
    psh(x, "Figure S6", 1, 12, 1, 8, False)
    psh(x, "Figure S7", 1, 12, 1, 8, False)
for x in find_xlsx("38877020", "Fig._1"):
    psh(x, "Fig. 1j", 1, 10, 1, 8, False)
for x in find_xlsx("38877020", "Fig._4_"):
    psh(x, "Fig. 4o", 1, 10, 1, 8, False)
for x in find_xlsx("38877020", "Fig._7_"):
    psh(x, "Fig. 7a", 1, 10, 1, 8, False)
for x in find_xlsx("38877020", "Supplementary_Fig._8"):
    psh(x, "Supplementary Fig. 8g", 24, 32, 1, 10, False)
    psh(x, "Supplementary Fig. 8i", 24, 32, 1, 10, False)
for x in find_xlsx("38714706", "MOESM4"):
    psh(x, "fig S2", 65, 86, 1, 8, False)

# =========================================================================
# 12. ALL 36 HUB B LOCKOUT PAPERS: inspect exact keys & Data Availability!
# =========================================================================
print("\n=== 12. ALL 36 HUB B LOCKOUT PAPERS DATA AVAILABILITY AUDIT ===")
print("HUBB top keys:", list(HUBB.keys()))
lock_list = []
for p in MANIFEST.get("papers", []):
    if p.get("hub") == "Hub_B_Omics_Lockout_W2":
        lock_list.append(p)
print(f"Found {len(lock_list)} Hub_B_Omics_Lockout_W2 papers in MANIFEST")
# Build accession lookup from HUBB
hubb_by_pmid = {}
for k, v in HUBB.items():
    if isinstance(v, list) and v and isinstance(v[0], dict) and "pmid" in v[0]:
        for item in v:
            hubb_by_pmid[str(item["pmid"])] = item
for idx, p in enumerate(lock_list, 1):
    pmid = str(p.get("pmid"))
    hp = hubb_by_pmid.get(pmid, {})
    accs = p.get("lockout_accessions") or hp.get("lockout_accessions") or hp.get("hard_lockouts") or []
    xf = find_xml(pmid)
    print(f"\n[{idx:02d}] PMID={pmid} doi={p.get('doi')} yr={p.get('pub_year')} j={p.get('journal')} months={hp.get('months_since_pub')} accs={accs}")
    if xf:
        raw = Path(xf).read_text(errors="ignore")
        plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))
        # Corresponding authors
        corrs = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0))).strip() for m in re.finditer(r"<corresp[^>]*>.*?</corresp>", raw, re.S)]
        print("  CORR:", corrs[:3])
        m = re.search(r"Data availability.{0,1200}", plain, re.I)
        if m:
            print("  DA:", m.group(0)[:700])
        else:
            for a in accs:
                aid = a.get("accession") if isinstance(a, dict) else str(a)
                m2 = re.search(r".{0,150}" + re.escape(aid) + r".{0,250}", plain, re.I)
                if m2:
                    print(f"  CTX[{aid}]:", m2.group(0))
        mirrors = sorted(set(re.findall(r"\b(?:ST\d{6}|MSV\d{9}|OEP\d{6}|OMIX\d{6}|CRA\d{6}|HRA\d{6}|GSE\d{5,7}|PXD\d{6}|PRJNA\d{5,8}|MTBLS\d{3,6}|zenodo\.\d+|10\.6084/m9\.figshare\.\d+)\b", plain, re.I)))
        print("  ALL_IDS:", mirrors[:20])
