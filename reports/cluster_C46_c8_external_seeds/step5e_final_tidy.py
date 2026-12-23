#!/usr/bin/env python3
"""
Step 5E: Ultra-fast 4-second tidy verification of the last 5 compact Excel files
+ all OMICS_WITHHELD papers (using exact key 'omics_compliance').
"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
HARVEST = OUT / "harvest"
RAW_JSON = OUT / "audit_results" / "c46_raw_forensics.json"
OUT_TXT = OUT / "audit_results" / "c46_step5e_tidy.txt"

data = json.loads(RAW_JSON.read_text(encoding="utf-8"))
NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

lines = []
def log(s=""):
    lines.append(str(s))

def read_raw_sheet(xlsx_path: Path, sheet_name: str):
    cells = {}
    try:
        with zipfile.ZipFile(xlsx_path, "r") as z:
            wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
            rels = {r.attrib["Id"]: r.attrib["Target"]
                    for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
            sheet_target = None
            for sh in wb_xml.findall(".//m:sheet", NS):
                if sh.attrib.get("name") == sheet_name:
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    sheet_target = ("xl/" + rels.get(rid, "").lstrip("/")).replace("xl/xl/", "xl/")
                    break
            if not sheet_target or sheet_target not in z.namelist():
                return None, f"sheet '{sheet_name}' not found"
            sst = []
            if "xl/sharedStrings.xml" in z.namelist():
                sst_xml = ET.fromstring(z.read("xl/sharedStrings.xml"))
                for si in sst_xml.findall(".//m:si", NS):
                    sst.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))
            sh_xml = ET.fromstring(z.read(sheet_target))
            for c in sh_xml.findall(".//m:c", NS):
                ref = c.attrib.get("r", "")
                m = re.match(r"^([A-Z]+)(\d+)$", ref)
                if not m:
                    continue
                col, row = m.group(1), int(m.group(2))
                t = c.attrib.get("t", "")
                vel = c.find("m:v", NS)
                fel = c.find("m:f", NS)
                vt = vel.text if vel is not None else None
                ft = fel.text if fel is not None else None
                if fel is not None and ft is None:
                    ft = f"SHARED_SI={fel.attrib.get('si','')}"
                if t == "s" and vt is not None and vt.isdigit():
                    idx = int(vt)
                    vt = f"STR:{sst[idx]}" if idx < len(sst) else f"STR_IDX:{idx}"
                elif t == "inlineStr":
                    vt = "STR:" + "".join(c.itertext())
                if vt is not None or ft is not None:
                    cells[(col, row)] = (vt, ft)
            return cells, None
    except Exception as e:
        return None, str(e)

def dump_grid(xlsx_path: Path, sheet_name: str, rows_list, cols_list, title=""):
    log(f"\n  [{title}] {xlsx_path.name} :: {sheet_name}")
    cells, err = read_raw_sheet(xlsx_path, sheet_name)
    if err:
        log(f"    ERROR: {err}")
        return
    for r in rows_list:
        parts = []
        for c in cols_list:
            if (c, r) in cells:
                v, f = cells[(c, r)]
                parts.append(f"{c}={v}[f={f}]" if f else f"{c}={v}")
        if parts:
            log(f"    R{r:3d}: " + " | ".join(parts))

def find_one(sub, key, substr=""):
    d = HARVEST / sub / key
    if not d.exists():
        return None
    for p in sorted(d.rglob("*.xlsx")):
        if not substr or substr in p.name:
            return p
    return None

log("=" * 95)
log("PART 1: LAST 5 COMPACT EXCEL CANDIDATES")
log("=" * 95)

# 1. PMC13717252 (Jun Zhu NEAR_LAST 8/9 | Cancer Sci 2026)
xf = find_one("C46_C_PKU_CancerHosp", "PMC13717252", "CAS-9999-0-s005")
if xf:
    dump_grid(xf, "sheet1", [1,2,3] + list(range(53, 66)), ["A","B","K","L","M","N","O"], "1. PMC13717252 Jun Zhu")

# 2. PMC9616088 (Ying Mao NEAR_LAST 12/13 | Brain Pathol 2022)
xf = find_one("C46_B_Fudan_Brain", "PMC9616088", "BPA-32-e13107")
if xf:
    dump_grid(xf, "Supplementary Table 7", [1,2,3,4,5,6,7,8,9,10,11,12], ["A","B","C","D","E"], "2. PMC9616088 Ying Mao")

# 3. PMC6085354 (Ying Mao MIDDLE 34/40 | Nat Commun 2018)
xf = find_one("C46_B_Fudan_Brain", "PMC6085354", "MOESM4")
if xf:
    dump_grid(xf, "文章 (2)", [1,2,3,4,5,6,7,8,9,17,18,19,20], ["A","B","C","D","E","F"], "3. PMC6085354 Ying Mao")

# 4. PMC12858947 (PKU Ring 3 | Nat Commun 2026)
xf = find_one("C46_C_PKU_CancerHosp_Ring3", "PMC12858947", "nat_41467_2025_67950_MOESM4")
if xf:
    dump_grid(xf, "Figure 2c+d", [1,2,35,36,37,38,39,45,46,47,48,49,67,68,69,70,71,94,95,96,97,98,104,105,106,107,108,153,154,155,156,157], ["A","B","C","D","E"], "4. PMC12858947 PKU Ring3")

# 5. PMC12783669 (Ying Mao LAST 11/11 | Blood Cancer J 2025)
xf = find_one("C46_B_Fudan_Brain", "PMC12783669", "nat_41408_2025_1421_MOESM7")
if xf:
    dump_grid(xf, "Sheet1", [1,2,28,29,30,31,32,33,34,53,54,55,56,57,62,63,64,65,66,72,73,74,75,76,77,78], ["A","B","G","H","I"], "5. PMC12783669 Ying Mao")

# 6. PMC13728116 (Hao Ying LAST 16/16 | NPJ Microgravity 2026)
xf = find_one("C46_A_SINH_CAS", "PMC13728116", "nat_41526_2026_632_MOESM2")
if xf:
    dump_grid(xf, "Data S1", [1,2,12,13,14,15,16,17,18,19,20,21,185,186,187,188,189,196,197,198,199,200], ["A","B","C","D","E","F"], "6a. PMC13728116 Data S1")
    dump_grid(xf, "Data S3", [1,2,4,5,6,7,8,9,10,11,12,13], ["A","B","C","D","E","F"], "6b. PMC13728116 Data S3")

# 7. Also check PMC8484272 Fig 1L vs Fig 4H ALL columns (n=8 mice?)
xf = find_one("C46_A_SINH_CAS", "PMC8484272", "nat_41467_2021_25967_MOESM4")
if xf:
    dump_grid(xf, "Fig1", [1,2,3,4,5,6,7,8], ["AA","AB","AC","AD","AE","AF","AG","AH","AI","AJ","AK","AL"], "7a. PMC8484272 Fig1L FULL")
    dump_grid(xf, "Fig4", [12,13,14,15,16,17,18,19], ["U","V","W","X","Y","Z","AA","AB","AC","AD","AE","AF"], "7b. PMC8484272 Fig4H FULL")

# ==============================================================================
# PART 2: ALL OMICS_WITHHELD PAPERS (EXACT KEY 'omics_compliance')
# ==============================================================================
log("\n" + "=" * 95)
log("PART 2: FULL VERIFICATION OF ALL OMICS_WITHHELD PAPERS")
log("=" * 95)
REPO_RE = re.compile(
    r"\b(?:GSE\d{4,}|GSM\d{4,}|SRP\d{5,}|SRR\d{5,}|PRJNA\d{4,}|PRJEB\d{4,}|PRJDB\d{4,}|"
    r"CRA\d{5,}|HRA\d{5,}|OMIX\d{5,}|PXD\d{5,}|IPX\d{6,}|OEP\d{5,}|CNP\d{5,}|MTBLS\d{3,}|"
    r"EGAS\d{8,}|EGAD\d{8,}|E-MTAB-\d{3,}|phs\d{6}|10\.5281/zenodo\.\d+|10\.6084/m9\.figshare|"
    r"10\.5061/dryad|github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+|ngdc\.cncb\.ac\.cn|"
    r"biosino\.org/node|proteomexchange|iprox\.cn|db\.cngb\.org|cncb\.ac\.cn|bigd\.big\.ac\.cn)\b",
    re.I,
)
OMICS_KW_RE = re.compile(
    r"(?:RNA[- ]?seq|scRNA|snRNA|ATAC[- ]?seq|ChIP[- ]?seq|CUT&Tag|whole[- ]?exome|"
    r"whole[- ]?genome|transcriptome sequencing|LC-MS/MS|mass spectrometry|proteomic[s]?|"
    r"metabolomic[s]?|lipidomic[s]?|16S rRNA|metagenomic)",
    re.I,
)

# Summarize omics_compliance status counts per subcluster!
sub_om = {}
cnt = 0
for r in data["paper_results"]:
    if r.get("is_trigger_seed"):
        continue
    om = r.get("omics_compliance") or {}
    st = om.get("status", "NONE")
    sub_om.setdefault(r["subcluster"], {})[st] = sub_om.get(r["subcluster"], {}).get(st, 0) + 1
    if st != "OMICS_WITHHELD":
        continue
    cnt += 1
    pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])) or "RING3"
    d = HARVEST / r["subcluster"] / r["key"]
    xmls = list(d.glob("*.xml")) if d.exists() else []
    ft = ""
    if xmls:
        root = ET.fromstring(xmls[0].read_bytes())
        ft = re.sub(r"\s+", " ", "".join(root.itertext())).strip()
    repos = sorted(set(REPO_RE.findall(ft)))
    das_m = re.search(r"(?:Data\s+[Aa]vailability(?:\s+[Ss]tatement)?|Availability\s+of\s+data\s+and\s+materials)(.{0,900})", ft)
    das_txt = das_m.group(0)[:500] if das_m else "(no explicit DAS match)"
    has_privacy = bool(re.search(r"privacy|ethical\s+restriction|patient\s+confidential|human\s+genetic|GSA-Human", das_txt, re.I))
    msents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", ft) if len(s) < 600 and OMICS_KW_RE.search(s)]
    gen_sents = [s for s in msents if re.search(r"Illumina|NovaSeq|HiSeq|Novogene|BGI|Orbitrap|Q[- ]?Exactive|LC-MS/MS|10x Genomics|library|sequenced|sequencing was performed|proteomic analysis was|metabolomic analysis was|lipidomic|prokaryotic transcriptome|spatio", s, re.I)]
    pub_sents = [s for s in msents if re.search(r"TCGA|GTEx|GEO|downloaded from|publicly available|previously published|re-?analy", s, re.I)]
    log(f"\n  [{cnt:2d}] {r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | {pis}")
    log(f"    Mods={om.get('omics_modalities')} | ReposInXML={repos[:5]} | Privacy={has_privacy}")
    log(f"    DAS: {das_txt}")
    log(f"    GenMeth({len(gen_sents)}): {[s[:200] for s in gen_sents[:2]]}")
    log(f"    PubReuse({len(pub_sents)}): {[s[:180] for s in pub_sents[:1]]}")

log("\n--- OMICS COMPLIANCE STATUS COUNTS BY SUBCLUSTER (NON-SEED) ---")
for sc, d_st in sorted(sub_om.items()):
    log(f"  {sc}: {d_st}")

OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {len(lines)} lines to {OUT_TXT} (withheld={cnt})")
