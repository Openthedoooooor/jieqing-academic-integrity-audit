import json, os, re, zipfile, requests
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((BASE / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((BASE / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
PM_META = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}
XML_BY_PMID = S2.get("pmc_xmls", {})

def get_files(pmid):
    return [Path(fp) for fp in S2["final_disk_by_pmid"].get(pmid, {}).get("files", [])]

def get_file(pmid, substr):
    for fp in get_files(pmid):
        if f"{substr}_" in fp.name or fp.name.startswith(substr):
            return fp
    for fp in get_files(pmid):
        if substr in fp.name:
            return fp
    return None

def raw_sheet_cells(xlsx_path, sheet_name):
    with zipfile.ZipFile(xlsx_path) as z:
        wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
              "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
        rid = None
        for sh in wb_xml.findall(".//m:sheet", ns):
            if sh.attrib.get("name") == sheet_name:
                rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
        target = None
        for rel in rels_xml:
            if rel.attrib.get("Id") == rid:
                target = "xl/" + rel.attrib["Target"].lstrip("/")
                if target.startswith("xl/xl/"): target = target[3:]
        sh_xml = ET.fromstring(z.read(target))
        out = {}
        for c in sh_xml.findall(".//m:c", ns):
            ref = c.attrib.get("r")
            f_el = c.find("m:f", ns)
            v_el = c.find("m:v", ns)
            out[ref] = (f_el.text if f_el is not None else None, v_el.text if v_el is not None else None)
        return out

lines = []

# 1. PMID 41951736 OT103 vs OT108 across all files + XML
lines.append("=== 1. PMID 41951736 (Jia Chen, Nature 2026) OT103 vs OT108 ===")
for f in get_files("41951736"):
    if f.suffix.lower() != ".xlsx":
        continue
    wb = openpyxl.load_workbook(f, data_only=True, read_only=True)
    for sh in wb.sheetnames:
        ws = wb[sh]
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            for cell in row[:4]:
                if isinstance(cell, str) and (cell.strip() in ("OT103", "OT108") or "OT103" in cell or "OT108" in cell):
                    lines.append(f"  {f.name}::{sh}!R{r_idx}: {[x for x in row[:14] if x is not None]}")
                    break
    wb.close()
xp = XML_BY_PMID.get("41951736")
if xp and os.path.exists(xp):
    txt = open(xp, encoding="utf-8", errors="ignore").read()
    for term in ["OT103", "OT108", "off-target", "Supplementary Table"]:
        ms = [m.start() for m in re.finditer(re.escape(term), txt, re.I)]
        lines.append(f"  XML '{term}' hits={len(ms)}: " + str([re.sub(r'<[^>]+>', ' ', txt[max(0,i-80):i+180]).strip() for i in ms[:2]]))
f1 = get_file("41951736", "MOESM3")
if f1:
    rc = raw_sheet_cells(f1, "Fig.1")
    r165 = {k: rc.get(f"{k}165") for k in "BCDEFGHIJK"}
    r170 = {k: rc.get(f"{k}170") for k in "BCDEFGHIJK"}
    lines.append(f"  RAW XML Fig.1 R165: {r165}")
    lines.append(f"  RAW XML Fig.1 R170: {r170}")
# Check if MOESM1/MOESM2 on nature.com has Supplementary Tables for 41951736
try:
    r_nat = requests.get("https://www.nature.com/articles/s41586-026-10342-5", headers={"User-Agent":"Mozilla/5.0"}, timeout=15)
    moesms = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\s<>]+', r_nat.text)))
    lines.append(f"  Nature ESM URLs for 41951736: {moesms}")
except Exception as e:
    lines.append(f"  Nature ESM fetch err: {e}")

# 2. PMID 42115176 raw XML Fig. 5b, 5j, 5k + first author check
lines.append("\n=== 2. PMID 42115176 (Wenqing Shui / Beili Wu) Raw XML Fig. 5b/5j/5k ===")
f2 = get_file("42115176", "MOESM10")
if f2:
    wb = openpyxl.load_workbook(f2, data_only=True)
    for sh in ["Fig. 5b", "Fig. 5j", "Fig. 5k"]:
        if sh in wb.sheetnames:
            ws = wb[sh]
            lines.append(f"  Sheet {sh} (rows={ws.max_row}, cols={ws.max_column}):")
            for r in range(1, min(14, ws.max_row+1)):
                vals = [ws.cell(r, c).value for c in range(1, min(20, ws.max_column+1))]
                if any(v is not None for v in vals):
                    lines.append(f"    R{r:02d}: {vals}")
    wb.close()
    rc5b = raw_sheet_cells(f2, "Fig. 5b")
    lines.append("  RAW XML Fig. 5b Col D vs Col F (R2..R9):")
    for r in range(2, 10):
        lines.append(f"    R{r}: D={rc5b.get(f'D{r}')} | F={rc5b.get(f'F{r}')} | eq={rc5b.get(f'D{r}')==rc5b.get(f'F{r}')}")
    for sh in ["Fig. 5j", "Fig. 5k"]:
        rc = raw_sheet_cells(f2, sh)
        lines.append(f"  RAW XML {sh} Col L vs Col O (R2..R12):")
        for r in range(2, 13):
            if rc.get(f'L{r}') or rc.get(f'O{r}'):
                lines.append(f"    R{r}: L={rc.get(f'L{r}')} | O={rc.get(f'O{r}')} | eq={rc.get(f'L{r}')==rc.get(f'O{r}')}")

# Check ALL 22 ShanghaiTech Arm-1 papers' first/last primary aff
lines.append("\n=== 2b. Arm1 ShanghaiTech 22 Papers Primary Affiliation Audit ===")
st_pmids = [pmid for pmid, info in S2["final_disk_by_pmid"].items() if info.get("hub") == "C114_Arm1_ShanghaiTech"]
lines.append(f"  Total Arm1 ShanghaiTech PMIDs: {len(st_pmids)}")
for pmid in sorted(st_pmids):
    meta = PM_META.get(pmid, {})
    auths = meta.get("authors", [])
    fa = auths[0] if auths else {}
    la = auths[-1] if auths else {}
    fa_st = any("shanghaitech" in a.lower() for a in fa.get("affs", []))
    la_primary_st = bool(la.get("affs")) and ("shanghaitech" in la["affs"][0].lower())
    lines.append(f"  PMID {pmid} | LA={la.get('name')} | FA_ST={fa_st} | LA_primary_ST={la_primary_st} | LA_aff0={str(la.get('affs',[None])[0])[:80]}")

# 3. PMID 41730905 Supp Fig 11a/11b/13e headers + Fig 4a R30 vs Fig 4b R19/R23
lines.append("\n=== 3. PMID 41730905 (Jian Li) Supp Fig 11a/11b/13e & Fig 4a/4b ===")
f3 = get_file("41730905", "MOESM4")
if f3:
    wb = openpyxl.load_workbook(f3, data_only=True)
    for sh in ["Supplementary Figure 11a", "Supplementary Figure 11b", "Supplementary Figure 13e"]:
        if sh in wb.sheetnames:
            ws = wb[sh]
            lines.append(f"  Sheet {sh}:")
            for r in range(1, min(14, ws.max_row+1)):
                vals = [ws.cell(r, c).value for c in range(1, min(10, ws.max_column+1))]
                if any(v is not None for v in vals):
                    lines.append(f"    R{r:02d}: {vals}")
    for sh, rows_to_show in [("Figure 4a", [4,5,28,29,30,31]), ("Figure 4b", [4,5,18,19,20,21,22,23,24])]:
        if sh in wb.sheetnames:
            ws = wb[sh]
            lines.append(f"  Sheet {sh} selected rows:")
            for r in rows_to_show:
                if r <= ws.max_row:
                    lines.append(f"    R{r:02d}: {[ws.cell(r, c).value for c in range(1, 13)]}")
    wb.close()

# 4. PMID 38319415 (Duojiao Wu) Neutrophils-9 vs Neutrophils-12 across ALL sheets
lines.append("\n=== 4. PMID 38319415 (Duojiao Wu) Neutrophils-9 vs Neutrophils-12 across ALL sheets ===")
f4 = get_file("38319415", "MOESM1")
if f4:
    wb = openpyxl.load_workbook(f4, data_only=True, read_only=True)
    for sh in wb.sheetnames:
        ws = wb[sh]
        hdr = None
        n9, n12 = [], []
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            if r_idx <= 3 and hdr is None and any(row):
                hdr = [x for x in row[:6] if x is not None]
            s0 = str(row[0]).strip() if row and row[0] is not None else ""
            if s0 == "Neutrophils-9":
                n9.append((r_idx, [x for x in row[:10]]))
            elif s0 == "Neutrophils-12":
                n12.append((r_idx, [x for x in row[:10]]))
        if n9 or n12:
            eq_pairs = [a[1][1:] == b[1][1:] for a, b in zip(n9, n12)]
            lines.append(f"  {sh} | hdr={str(hdr)[:100]} | n9_rows={len(n9)} n12_rows={len(n12)} | exact_eq={eq_pairs}")
            if n9 and n12 and not all(eq_pairs):
                lines.append(f"    DIFF sample n9={n9[0]} vs n12={n12[0]}")
    wb.close()

# 5. Live publisher Retraction/Correction check on ALL candidate L1/L2 papers
lines.append("\n=== 5. Live Publisher Retraction/Correction Verification (ALL 14 L1/L2 Candidates) ===")
cands = [
    ("42248902", "10.1038/s41467-026-74087-9"),
    ("41730905", "10.1038/s41467-026-69968-y"),
    ("42115176", "10.1038/s41467-026-72728-7"),
    ("41951736", "10.1038/s41586-026-10342-5"),
    ("43079083", "10.1038/s41589-026-02267-7"),
    ("39122688", "10.1038/s41467-024-51182-3"),
    ("38342927", "10.1038/s41467-024-45520-8"),
    ("38071238", "10.1038/s42003-023-05645-w"),
    ("37903783", "10.1038/s41467-023-42665-w"),
    ("36050503", "10.1038/s42255-022-00627-4"),
    ("42230551", "10.1038/s41392-026-02677-6"),
    ("38319415", "10.1038/s41392-024-01746-y"),
    ("34887590", "10.1038/s41593-021-00971-w"),
    ("37157031", "10.1038/s42255-023-00796-w"),
]
sess = requests.Session()
sess.headers.update({"User-Agent": "Mozilla/5.0 (ForensicAudit/1.0)"})
for pmid, doi in cands:
    pm_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml"
    pm_flags = []
    try:
        r = sess.get(pm_url, timeout=15)
        if r.status_code == 200:
            root = ET.fromstring(r.text)
            for cc in root.findall(".//CommentsCorrections"):
                rt = cc.attrib.get("RefType", "")
                if any(k in rt.lower() for k in ["retract", "errat", "corrig", "concern"]):
                    pm_flags.append(f"{rt}:{cc.findtext('PMID') or cc.findtext('RefSource')}")
            for pt in root.findall(".//PublicationType"):
                if pt.text and any(k in pt.text.lower() for k in ["retract", "errat", "concern"]):
                    pm_flags.append(f"PT:{pt.text}")
    except Exception as e:
        pm_flags.append(f"PM_ERR:{e}")
    nat_flags = []
    try:
        slug = doi.split("/")[-1]
        r2 = sess.get(f"https://www.nature.com/articles/{slug}", timeout=15)
        if r2.status_code == 200:
            h = r2.text
            for pat, lbl in [
                (r"Author Correction to this article was published", "AUTHOR_CORRECTION"),
                (r"Publisher Correction to this article was published", "PUBLISHER_CORRECTION"),
                (r"This article has been retracted", "RETRACTED"),
                (r"Retraction Note", "RETRACTION_NOTE"),
                (r"Editor.?s Note", "EDITORS_NOTE"),
                (r"Expression of Concern", "EOC"),
            ]:
                if re.search(pat, h, re.I):
                    nat_flags.append(lbl)
        else:
            nat_flags.append(f"HTTP_{r2.status_code}")
    except Exception as e:
        nat_flags.append(f"NAT_ERR:{e}")
    lines.append(f"  PMID {pmid} ({doi}) | PubMed={pm_flags} | NatureLive={nat_flags}")

out_path = BASE / "step4e_micro_check.txt"
out_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {out_path} ({len(lines)} lines)")
