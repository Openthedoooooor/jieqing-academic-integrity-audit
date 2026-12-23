#!/usr/bin/env python3
"""
Cluster C82 Step 5: Deep cell-by-cell & XML verification of ALL remaining
Hub A1, Hub A2, Hub A3, and Hub B candidates (0% FP mandate).
"""
import json, os, re, glob, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C82_lifeomics_zju_omics_w2")
AUDIT = json.loads((BASE / "c82_phase3_audit_raw.json").read_text())
HUBB = json.loads((BASE / "c82_phase1_hubB_omics_w2.json").read_text())
MANIFEST = json.loads((BASE / "c82_phase2_harvest_manifest.json").read_text())

def _as_path(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return x.get("path") or x.get("local_path") or x.get("file") or ""
    return ""

def find_xlsx_for_pmid(pmid):
    pmid = str(pmid)
    hits = []
    for p in MANIFEST.get("papers", []):
        if str(p.get("pmid")) == pmid:
            for key in ("xlsx_files", "xls_files", "excel_files", "unpacked_xlsx", "files"):
                for f in p.get(key, []) or []:
                    fp = _as_path(f)
                    if fp and fp.lower().endswith(".xlsx") and os.path.exists(fp):
                        hits.append(fp)
    if not hits:
        for f in glob.glob(str(BASE / "**" / f"*{pmid}*" / "**" / "*.xlsx"), recursive=True):
            hits.append(f)
        for f in glob.glob(str(BASE / "**" / f"*{pmid}*" / "*.xlsx"), recursive=True):
            hits.append(f)
    return sorted(set(hits))

def find_xml_for_pmid(pmid):
    pmid = str(pmid)
    for p in MANIFEST.get("papers", []):
        if str(p.get("pmid")) == pmid:
            xf = _as_path(p.get("xml_path") or p.get("xml_file") or "")
            if xf and os.path.exists(xf):
                return xf
    for d in ["hubB_xml", "hubA_xml", "harvest_xml", "xml"]:
        for f in glob.glob(str(BASE / d / f"*{pmid}*.xml")):
            return f
    for f in glob.glob(str(BASE / "**" / f"*{pmid}*.xml"), recursive=True):
        return f
    return None

def get_audit_entry(pmid):
    pmid = str(pmid)
    for p in AUDIT.get("paper_results", []):
        if str(p.get("pmid")) == pmid:
            return p
    return None

def dump_xml_snippets(pmid, keywords, window=450):
    xf = find_xml_for_pmid(pmid)
    if not xf:
        print(f"  [XML] NOT FOUND for {pmid}")
        return
    txt = Path(xf).read_text(errors="ignore")
    plain = re.sub(r"<[^>]+>", " ", txt)
    plain = re.sub(r"\s+", " ", plain)
    for kw in keywords:
        matches = [m.start() for m in re.finditer(re.escape(kw), plain, re.I)]
        print(f"  [XML kw='{kw}'] count={len(matches)}")
        for idx in matches[:3]:
            s = max(0, idx - 120)
            e = min(len(plain), idx + window)
            print(f"    -> {plain[s:e]}")

def wb_meta(path):
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=False)
        p = wb.properties
        sheets = wb.sheetnames
        meta = f"creator={p.creator!r}, modBy={p.lastModifiedBy!r}, created={p.created}, modified={p.modified}, sheets={sheets}"
        wb.close()
        return meta
    except Exception as e:
        return f"ERR: {e}"

def count_formulas_in_sheet(path, sheet_name):
    wb = openpyxl.load_workbook(path, read_only=False, data_only=False)
    ws = wb[sheet_name]
    fcnt = 0
    f_examples = []
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith("="):
                fcnt += 1
                if len(f_examples) < 10:
                    f_examples.append((cell.coordinate, cell.value))
    wb.close()
    return fcnt, f_examples

def print_sheet_region(path, sheet_name, r1, r2, c1, c2, show_formulas=False):
    wb_v = openpyxl.load_workbook(path, read_only=False, data_only=True)
    wb_f = openpyxl.load_workbook(path, read_only=False, data_only=False) if show_formulas else None
    ws_v = wb_v[sheet_name]
    ws_f = wb_f[sheet_name] if wb_f else None
    print(f"  --- Sheet '{sheet_name}' R{r1}:R{r2} C{c1}:C{c2} (max_r={ws_v.max_row}, max_c={ws_v.max_column}) ---")
    for r in range(r1, min(r2, ws_v.max_row) + 1):
        vals = []
        nonempty = False
        for c in range(c1, min(c2, ws_v.max_column) + 1):
            v = ws_v.cell(r, c).value
            if show_formulas:
                f = ws_f.cell(r, c).value
                if isinstance(f, str) and f.startswith("="):
                    v = f"{v} [F:{f}]"
            if v is not None:
                nonempty = True
            col_let = openpyxl.utils.get_column_letter(c)
            if v is not None:
                s = repr(v) if isinstance(v, float) else str(v)
                if len(s) > 42:
                    s = s[:39] + "..."
                vals.append(f"{col_let}:{s}")
        if nonempty:
            print(f"    R{r:03d}: " + " | ".join(vals))
    wb_v.close()
    if wb_f:
        wb_f.close()

def show_raw_audit_findings(pmid):
    pmid = str(pmid)
    print(f"\n==================== PMID {pmid} ====================")
    xlsx_list = [x for x in find_xlsx_for_pmid(pmid) if x.lower().endswith(".xlsx")]
    print(f"  XLSX files ({len(xlsx_list)}):")
    for x in xlsx_list:
        print(f"    - {os.path.basename(x)} ({os.path.getsize(x)//1024} KB) | {wb_meta(x)}")
    rec = get_audit_entry(pmid)
    if rec:
        print(f"  meta: hub={rec.get('hub')} pi={rec.get('pi_name')} yr={rec.get('pub_year')} j={rec.get('journal')} doi={rec.get('doi')}")
        print(f"  title: {rec.get('title')}")
        print(f"  n_core={rec.get('n_core_alerts')} n_ext={rec.get('n_ext_alerts')} iclac={rec.get('iclac_hits')}")
        if rec.get("core_findings"):
            print("  core_findings:")
            for cf in rec["core_findings"][:15]:
                print("   ", json.dumps(cf, ensure_ascii=False)[:350])
        if rec.get("ext_findings"):
            print("  ext_findings:")
            ef = rec["ext_findings"]
            if isinstance(ef, dict):
                for ek, ev in ef.items():
                    if ev:
                        print(f"    {ek}: {json.dumps(ev, ensure_ascii=False)[:400]}")
            elif isinstance(ef, list):
                for item in ef[:15]:
                    print("   ", json.dumps(item, ensure_ascii=False)[:350])

def dump_audit_for(pmid):
    pass  # already printed by show_raw_audit_findings

# =========================================================================
# 1. HUB A1: Lingqiang Zhang candidates
# =========================================================================
print("\n\n################ HUB A1: LINGQIANG ZHANG ################")
# 1a. 31266968 (Nat Commun 2019 MOESM4)
show_raw_audit_findings("31266968")
dump_audit_for("31266968")
for xf in find_xlsx_for_pmid("31266968"):
    if "MOESM4" in xf or True:
        wb = openpyxl.load_workbook(xf, read_only=True)
        for sn in wb.sheetnames:
            if sn in ("Figure 1", "Figure 2") or "Fig" in sn:
                fc, fex = count_formulas_in_sheet(xf, sn)
                print(f"  [{os.path.basename(xf)}::{sn}] formulas={fc} {fex[:3]}")
        if "Figure 1" in wb.sheetnames:
            print_sheet_region(xf, "Figure 1", 40, 62, 1, 10, show_formulas=True)
        if "Figure 2" in wb.sheetnames:
            print_sheet_region(xf, "Figure 2", 1, 40, 1, 16, show_formulas=True)
        wb.close()
dump_xml_snippets("31266968", ["Fig. 1", "Fig. 2", "Figure 1", "Figure 2"], 400)

# 1b. 39541295 (PLoS One 2024 s008.xlsx)
show_raw_audit_findings("39541295")
for xf in find_xlsx_for_pmid("39541295"):
    if "s008" in xf:
        print_sheet_region(xf, "Fig 1D", 1, 30, 1, 15, show_formulas=True)
        wb = openpyxl.load_workbook(xf, read_only=True)
        if "Fig 4A" in wb.sheetnames:
            print_sheet_region(xf, "Fig 4A", 1, 30, 1, 15, show_formulas=True)
        wb.close()
dump_xml_snippets("39541295", ["Igkv2-109", "Fig 1D", "Fig. 1", "SHAM"], 350)

# 1c. 36932056 (Nat Commun 2023 Figure S4)
show_raw_audit_findings("36932056")
dump_audit_for("36932056")
for xf in find_xlsx_for_pmid("36932056"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "S4" in sn or "s4" in sn:
            print_sheet_region(xf, sn, 1, 20, 1, 20, show_formulas=True)
    wb.close()

# 1d. 38806474 (Nat Commun 2024)
show_raw_audit_findings("38806474")
dump_audit_for("38806474")
for xf in find_xlsx_for_pmid("38806474"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "2e" in sn.lower() or "fig. 2" in sn.lower() or "fig 2" in sn.lower():
            print_sheet_region(xf, sn, 1, 35, 1, 15, show_formulas=True)
    wb.close()

# 1e. 33299139 (Cell Res 2021 MOESM19)
show_raw_audit_findings("33299139")
dump_audit_for("33299139")
for xf in find_xlsx_for_pmid("33299139"):
    if "MOESM19" in xf or "19" in os.path.basename(xf):
        wb = openpyxl.load_workbook(xf, read_only=True)
        for sn in wb.sheetnames[:3]:
            print_sheet_region(xf, sn, 1, 25, 1, 12, show_formulas=True)
        wb.close()

# =========================================================================
# 2. HUB A2: Lifeomics Ring-3 Baseline candidates
# =========================================================================
print("\n\n################ HUB A2: LIFEOMICS RING-3 ################")
for pmid in ["39762312", "37428911", "38081814", "38286993", "41004574"]:
    show_raw_audit_findings(pmid)
    dump_audit_for(pmid)

# 39762312 (Ying Jiang)
for xf in find_xlsx_for_pmid("39762312"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "Fig. 3" in sn or "Fig.3" in sn or "Fig 3" in sn:
            print_sheet_region(xf, sn, 1, 25, 1, 12, show_formulas=True)
    wb.close()
dump_xml_snippets("39762312", ["Fig. 3", "Supplementary Fig. 3", "3h"], 350)

# 37428911 (Aihua Sun)
for xf in find_xlsx_for_pmid("37428911"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if any(k in sn for k in ["LYZ", "Main", "Sheet1"]):
            print_sheet_region(xf, sn, 1, 25, 1, 14, show_formulas=True)
    wb.close()

# 38081814 (Cheng Chang)
for xf in find_xlsx_for_pmid("38081814"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "SVM" in sn:
            print_sheet_region(xf, sn, 1, 50, 1, 10, show_formulas=True)
    wb.close()

# 38286993
for xf in find_xlsx_for_pmid("38286993"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "BLF" in sn:
            print_sheet_region(xf, sn, 1, 25, 1, 10, show_formulas=True)
    wb.close()

# 41004574 (Rong-Hua Yin)
for xf in find_xlsx_for_pmid("41004574"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "5" in sn:
            print_sheet_region(xf, sn, 1, 30, 1, 10, show_formulas=True)
    wb.close()

# =========================================================================
# 3. HUB B: Cross-Modal Lockout + Excel Candidates
# =========================================================================
print("\n\n################ HUB B: CROSS-MODAL CANDIDATES ################")
# 3a. 39747898 (Weifen Xie)
show_raw_audit_findings("39747898")
for xf in find_xlsx_for_pmid("39747898"):
    if "MOESM7" in xf:
        fc3, _ = count_formulas_in_sheet(xf, "Figure 3")
        print(f"  Figure 3 formulas={fc3}")
        print_sheet_region(xf, "Figure 3", 50, 66, 1, 10, show_formulas=True)
        wb = openpyxl.load_workbook(xf, read_only=True)
        for sn in wb.sheetnames:
            if "8" in sn and "Supp" in sn:
                fc8, _ = count_formulas_in_sheet(xf, sn)
                print(f"  {sn} formulas={fc8}")
                print_sheet_region(xf, sn, 1, 15, 30, 62, show_formulas=True)
        wb.close()
dump_xml_snippets("39747898", ["CYR61", "S127A", "R124F", "SGC7901", "MTBLS11903"], 350)

# 3b. 40021646 (Pingyu Liu)
show_raw_audit_findings("40021646")
for xf in find_xlsx_for_pmid("40021646"):
    if "MOESM7" in xf:
        wb = openpyxl.load_workbook(xf, read_only=True)
        for sn in wb.sheetnames:
            if "Figure 6" in sn or "Supplementary Figure 6" in sn:
                fc, fex = count_formulas_in_sheet(xf, sn)
                print(f"  [{sn}] formulas={fc} {fex[:3]}")
                print_sheet_region(xf, sn, 1, 35, 1, 14, show_formulas=True)
        wb.close()
dump_xml_snippets("40021646", ["Y22AL25A", "K36R", "Fig. 6", "Supplementary Fig. 6", "MTBLS12215"], 400)

# 3c. 40341440 (Jinliang Xing / Lele Ji)
show_raw_audit_findings("40341440")
for xf in find_xlsx_for_pmid("40341440"):
    if "MOESM7" in xf:
        wb = openpyxl.load_workbook(xf, read_only=True)
        print("  40341440 sheets:", wb.sheetnames)
        for sn in wb.sheetnames:
            if "supp Fig. 3" in sn:
                print_sheet_region(xf, sn, 1, 55, 1, 20, show_formulas=True)
            if sn == "Fig. 2":
                print_sheet_region(xf, sn, 136, 150, 1, 10, show_formulas=True)
            if sn == "supp Fig. 2":
                print_sheet_region(xf, sn, 118, 132, 13, 22, show_formulas=True)
            if "Fig. 3" in sn and "supp" not in sn:
                print_sheet_region(xf, sn, 1, 12, 1, 10, show_formulas=True)
                print_sheet_region(xf, sn, 55, 68, 22, 30, show_formulas=True)
        wb.close()
dump_xml_snippets("40341440", ["Supplementary Fig. 3", "MTBLS12350", "Data availability"], 400)

# 3d. 38734724, 39548107, 38649359, 39256385, 38877020, 38714706
for pmid in ["38734724", "39548107", "38649359", "39256385", "38877020", "38714706"]:
    show_raw_audit_findings(pmid)
    dump_audit_for(pmid)

for xf in find_xlsx_for_pmid("38734724"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "3c" in sn.lower() or "fig 3" in sn.lower() or "figure 3" in sn.lower():
            print_sheet_region(xf, sn, 1, 30, 1, 14, show_formulas=True)
    wb.close()

for xf in find_xlsx_for_pmid("39548107"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if any(k in sn.lower() for k in ["2g", "3g", "figure 2", "figure 3"]):
            print_sheet_region(xf, sn, 1, 25, 1, 14, show_formulas=True)
    wb.close()

for xf in find_xlsx_for_pmid("38649359"):
    wb = openpyxl.load_workbook(xf, read_only=True)
    for sn in wb.sheetnames:
        if "membrane" in sn.lower():
            print_sheet_region(xf, sn, 1, 30, 1, 12, show_formulas=True)
    wb.close()

dump_xml_snippets("39256385", ["Fig. 1", "Fig. 3", "MTBLS9299", "ST003425"], 350)
dump_xml_snippets("38877020", ["Fig. 4o", "Fig. 7a", "Fig. 6p", "4o", "7a"], 350)
dump_xml_snippets("38714706", ["MTBLS4554", "MTBLS9583", "Data availability"], 500)

# =========================================================================
# 4. ALL 36 HUB B LOCKOUT PAPERS: Verify author-generated vs third-party & public mirrors
# =========================================================================
print("\n\n################ HUB B: ALL 36 LOCKOUT PAPERS DATA AVAILABILITY AUDIT ################")
lockout_papers = HUBB.get("lockout_papers", [])
print(f"Total Hub B lockout_papers in JSON: {len(lockout_papers)}")
for idx, lp in enumerate(lockout_papers, 1):
    pmid = str(lp.get("pmid"))
    accs = lp.get("lockout_accessions", [])
    xf = find_xml_for_pmid(pmid)
    print(f"\n[{idx:02d}] PMID={pmid} yr={lp.get('pub_year')} months={lp.get('months_since_pub')} j={lp.get('journal')} accs={accs}")
    if xf:
        txt = Path(xf).read_text(errors="ignore")
        plain = re.sub(r"<[^>]+>", " ", txt)
        plain = re.sub(r"\s+", " ", plain)
        # Look for Data availability section
        m = re.search(r"Data availability.{0,1200}", plain, re.I)
        if m:
            print("  DA:", m.group(0)[:700])
        else:
            for a in accs:
                aid = a.get("accession") if isinstance(a, dict) else str(a)
                m2 = re.search(r".{0,180}" + re.escape(aid) + r".{0,250}", plain, re.I)
                if m2:
                    print(f"  CTX[{aid}]:", m2.group(0))
        # Check mirror IDs
        mirrors = sorted(set(re.findall(r"\b(?:ST\d{6}|MSV\d{9}|OEP\d{6}|OMIX\d{6}|CRA\d{6}|HRA\d{6}|GSE\d{5,7}|PXD\d{6}|PRJNA\d{5,8}|MTBLS\d{3,6}|zenodo\.\d+)\b", plain, re.I)))
        print("  ALL_IDS_IN_XML:", mirrors[:20])

