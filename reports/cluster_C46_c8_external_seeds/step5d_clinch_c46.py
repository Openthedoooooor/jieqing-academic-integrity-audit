#!/usr/bin/env python3
"""
Step 5D: Final clincher verification script for Cluster C46.
- Fetches 2 Nature correction notices + 1 Nature Materials ED Fig 1 caption
- Dumps exact headers/cells for all remaining Excel candidates
- Prints exact raw-XML + full-XML Omics-Withheld verification for all 25 papers
"""
import json
import re
import time
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from openpyxl.utils import get_column_letter

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
HARVEST = OUT / "harvest"
RAW_JSON = OUT / "audit_results" / "c46_raw_forensics.json"
OUT_TXT = OUT / "audit_results" / "c46_step5d_clinch.txt"

data = json.loads(RAW_JSON.read_text(encoding="utf-8"))
by_key = {r["key"]: r for r in data["paper_results"]}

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

def read_jats(sub, key):
    d = HARVEST / sub / key
    xmls = list(d.glob("*.xml")) if d.exists() else []
    if not xmls:
        return None
    root = ET.fromstring(xmls[0].read_bytes())
    def txt(el):
        return re.sub(r"\s+", " ", "".join(el.itertext())).strip() if el is not None else ""
    figs = {}
    for fg in root.findall(".//fig"):
        lbl = txt(fg.find("label")) or fg.attrib.get("id", "fig")
        figs[lbl] = txt(fg.find("caption"))
    return {
        "title": txt(root.find(".//article-title")),
        "figs": figs,
        "full_text": txt(root),
        "corresp": [txt(c) for c in root.findall(".//corresp")],
    }

def fetch_url_text(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; AcademicAudit/1.0)"})
        html = urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
        text = re.sub(r"<script[^>]*>.*?</script>", " ", html, flags=re.S | re.I)
        text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text
    except Exception as e:
        return f"FETCH_ERR: {e}"

# ==============================================================================
# PART 1: FETCH NATURE ERRATA TEXTS + PMID_41775900 ED FIG 1 CAPTION
# ==============================================================================
log("=" * 95)
log("PART 1: NATURE CORRECTION NOTICES & PMID_41775900 EXTENDED DATA FIG 1 CAPTION")
log("=" * 95)

for label, url, kw in [
    ("PMC11638077 Correction (10.1038/s41594-024-01410-7)", "https://www.nature.com/articles/s41594-024-01410-7", "Correction"),
    ("PMC8484272 Correction (10.1038/s41467-021-26376-8)", "https://www.nature.com/articles/s41467-021-26376-8", "Correction"),
    ("PMID_41775900 Nat Mater 2026 (10.1038/s41563-026-02506-9)", "https://www.nature.com/articles/s41563-026-02506-9", "Extended Data Fig. 1"),
]:
    t = fetch_url_text(url)
    log(f"\n>>> {label}")
    if t.startswith("FETCH_ERR"):
        log(f"  {t}")
    else:
        idx = t.lower().find(kw.lower())
        if "Correction" in label:
            # Find 'Correction to:' or 'In the version'
            m = re.search(r"(?:Correction to:|In the version|The original article|In this Article|originally published).{0,1500}", t, re.I)
            log("  " + (m.group(0) if m else t[:1200]))
        else:
            # Find Extended Data Fig. 1
            for m in re.finditer(r"Extended Data Fig\.?\s*1\b.{0,1200}", t, re.I):
                log("  MATCH: " + m.group(0)[:1000])
                break
            else:
                log("  (no ED Fig 1 match in HTML; snippet: " + t[:800] + ")")
    time.sleep(0.4)

# ==============================================================================
# PART 2: CLINCH ALL HIGH-PRIORITY EXCEL CANDIDATES
# ==============================================================================
log("\n" + "=" * 95)
log("PART 2: CLINCHING HEADERS, FULL CAPTIONS & CELLS FOR ALL PRIORITY EXCEL CANDIDATES")
log("=" * 95)

# 2.1 PMC11638077 full Fig 5 caption
j = read_jats("C46_B_Fudan_Brain", "PMC11638077")
if j:
    log("\n>>> 2.1 PMC11638077 FULL Fig. 5 caption:")
    for k, v in j["figs"].items():
        if "5" in k:
            log(f"  [{k}]: {v}")

# 2.2 PMC5965899 full Fig 2 & Fig 6 captions
j = read_jats("C46_A_SINH_CAS", "PMC5965899")
if j:
    log("\n>>> 2.2 PMC5965899 FULL Fig 2 caption:")
    for k, v in j["figs"].items():
        if "2" in k:
            log(f"  [{k}]: {v}")

# 2.3 PMID_32694659 MOESM19 R35..R44 ALL cols A..Z
xf = find_one("C46_A_SINH_CAS", "PMID_32694659", "MOESM19")
if xf:
    log("\n>>> 2.3 PMID_32694659 MOESM19 R35..R44 FULL COLS A..Z:")
    dump_grid(xf, "工作表1", list(range(35, 45)), [get_column_letter(i) for i in range(1, 27)], "MOESM19 GTT FULL")

# 2.4 PMC9613917 Fig 2 R26..35 & Fig 3 R32..41 ALL cols A..T
xf = find_one("C46_A_SINH_CAS", "PMC9613917", "nat_41467_2022_34258_MOESM8")
if xf:
    log("\n>>> 2.4 PMC9613917 Fig 2 & Fig 3 FULL HEADERS & COLS:")
    dump_grid(xf, "Fig 2", list(range(26, 36)), [get_column_letter(i) for i in range(1, 21)], "PMC9613917 Fig 2 oGTT")
    dump_grid(xf, "Fig 3", list(range(32, 42)), [get_column_letter(i) for i in range(1, 15)], "PMC9613917 Fig 3 oGTT")

# 2.5 PMC8484272 full Fig 1 & Fig 4 captions + mentions of Fig 4H / Sup F2 / SE+veh
j = read_jats("C46_A_SINH_CAS", "PMC8484272")
if j:
    log("\n>>> 2.5 PMC8484272 FULL Fig 1 & Fig 4 captions + shared-control mentions:")
    for k, v in j["figs"].items():
        if k in ("Fig. 1", "Fig. 4") or "1" == k[-1:] or "4" == k[-1:]:
            log(f"  [{k}]: {v}")
    for m in re.finditer(r"[^.]*(?:Fig\.?\s*1[Ll]|Fig\.?\s*4[Hh]|Supplementary Fig\.?\s*2|same\s+control|shared\s+control)[^.]*\.", j["full_text"], re.I):
        log(f"  TEXT: {m.group(0)[:260]}")

# 2.6 PMC8373378 EEG sheet: dump Col N, AS, BX across ALL rows 1..95!
xf = find_one("C46_B_Fudan_Brain", "PMC8373378", "supp1")
if xf:
    log("\n>>> 2.6 PMC8373378 (Ti-Fei Yuan eLife 2021) EEG Cols A, B, N(ch13 t1), AS(ch13 t2), BX(ch13 t3) ALL BANDS:")
    dump_grid(xf, "EEG", list(range(1, 95)), ["A", "B", "M", "N", "O", "AS", "BX"], "PMC8373378 EEG ch13 across bands")

# 2.7 PMC11399312 ALL sheets of MOESM1, MOESM2, MOESM3 + collision summary!
log("\n>>> 2.7 PMC11399312 (Ti-Fei Yuan Neuropsychopharm 2024) FULL AUDIT OF MOESM1/2/3:")
j = read_jats("C46_B_Fudan_Brain", "PMC11399312")
if j:
    log(f"  Title: {j['title']} | Corresp: {j['corresp']}")
    for m in re.finditer(r"[^.]*(?:Fig(?:ure|\.)?\s*S2|Fig(?:ure|\.)?\s*2E|CPP\s+score)[^.]*\.", j["full_text"], re.I):
        log(f"  TEXT: {m.group(0)[:260]}")
d_113 = HARVEST / "C46_B_Fudan_Brain" / "PMC11399312"
for xf in sorted(d_113.rglob("*.xlsx")):
    if xf.name.startswith("s3_"):
        continue
    with zipfile.ZipFile(xf, "r") as z:
        wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
        shs = [sh.attrib.get("name") for sh in wb_xml.findall(".//m:sheet", NS)]
    log(f"  FILE {xf.name}: sheets={shs}")
    for sn in shs:
        cells, err = read_raw_sheet(xf, sn)
        if err or not cells:
            continue
        # Count numeric values (with >=2 decimal digits, abs>1) that repeat verbatim or negated across cells in rows 1..15!
        val_locs = {}
        for (c, r), (v, f) in cells.items():
            if f is not None or v is None or v.startswith("STR:") or r > 35:
                continue
            try:
                fv = float(v)
            except Exception:
                continue
            if abs(fv) < 1.0 or abs(fv - round(fv)) < 1e-4:
                continue
            k = round(abs(fv), 2)
            val_locs.setdefault(k, []).append((f"{c}{r}", round(fv, 4)))
        dups = {k: locs for k, locs in val_locs.items() if len(locs) >= 2}
        if len(dups) >= 3:
            log(f"    SHEET {sn} ABS-VAL COLLISIONS ({len(dups)} distinct values repeated):")
            for k, locs in sorted(dups.items()):
                log(f"      |v|={k}: {locs}")

# 2.8 PMC12864746 (PKU Ring 3) Extended Data Fig 1 i vs k caption / text
j = read_jats("C46_C_PKU_CancerHosp_Ring3", "PMC12864746")
if j:
    log("\n>>> 2.8 PMC12864746 (PKU Ring 3) Extended Data Fig 1 i vs k text mentions:")
    for k, v in j["figs"].items():
        if "1" in k:
            log(f"  FIG [{k}]: {v[:500]}")
    for m in re.finditer(r"[^.]*(?:Extended Data Fig\.?\s*1|NC-R|BNCT-R)[^.]*\.", j["full_text"], re.I):
        log(f"  TEXT: {m.group(0)[:260]}")

# 2.9 PMC13243562 (SINH Ring 3 Feifan Guo) check Figure 4F, Supp Fig6B, Supp Fig6E
xf = find_one("C46_A_SINH_CAS_Ring3", "PMC13243562", "nat_41467_2026_71581_MOESM4")
if xf:
    log("\n>>> 2.9 PMC13243562 EXTRA SHEETS (Figure 4F, Supplementary Fig6B, Supplementary Fig6E):")
    dump_grid(xf, "Figure 4F", [1,2,3,4,5,6,7,8], ["A","B","I","J","K","L","M","N","O","P"], "PMC13243562 Fig 4F")
    dump_grid(xf, "Supplementary Fig6B", [1,2,3,4,5,6], ["A","B","C","N","O","P","Q"], "PMC13243562 SFig6B")
    dump_grid(xf, "Supplementary Fig6E", [1,2,3,4,5,6,7], ["A","B","C","D","R","S","T","U","V","W","X","Y","Z"], "PMC13243562 SFig6E")

# 2.10 PMC13503949 (Fudan Ring 3) & PMC13691064 (PKU Ring 3) & PMC9594942 (Jun Zhu) COL_RATIO/FRAC check!
log("\n>>> 2.10 PMC13503949 (Fudan Ring 3), PMC13691064 (PKU Ring 3), PMC9594942 (Jun Zhu) COL_RATIO/FRAC CHECK:")
xf = find_one("C46_B_Fudan_Brain_Ring3", "PMC13503949", "nat_41467_2026_75822_MOESM6")
if xf:
    dump_grid(xf, "Fig.3", list(range(1, 18)), ["A","I","J","K","S","T","U"], "PMC13503949 Fig.3 J vs T")
    dump_grid(xf, "Fig.S3", [1,2,27,28,29,30,52,53,54,55], ["A","B","C","F","G","H","I","J"], "PMC13503949 Fig.S3 R29 vs R54")
xf = find_one("C46_C_PKU_CancerHosp_Ring3", "PMC13691064", "nat_41467_2026_77546_MOESM12")
if xf:
    dump_grid(xf, "Fig2G", list(range(1, 18)), ["A","F","G","H","J","K","L"], "PMC13691064 Fig2G")
    dump_grid(xf, "Suppl. Fig5C", list(range(1, 24)), ["A","H","I","J","K"], "PMC13691064 SFig5C")
xf = find_one("C46_C_PKU_CancerHosp", "PMC9594942", "12916_2022_2562_MOESM1")
if xf:
    dump_grid(xf, "Table S4", [1,2,3,4,5,6], ["A","G","I","J","K","L","N","AC","AD"], "PMC9594942 Table S4")

# ==============================================================================
# PART 3: COMPACT REMAINING PAPERS (PRINT EXACT JSON KEYS & TOP FINDINGS)
# ==============================================================================
log("\n" + "=" * 95)
log("PART 3: EXACT JSON FINDINGS OF REMAINING COMPACT PAPERS")
log("=" * 95)
rem_keys = [
    "PMC13728116", "PMC7181788", "PMC10154316", "PMC9616088",
    "PMC6085354", "PMC12783669", "PMC12858947", "PMC13000204", "PMC13717252",
]
for rk in rem_keys:
    r = by_key.get(rk)
    if not r:
        continue
    pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])) or "RING3"
    log(f"\n  [{r['subcluster']}] {rk} | {r['journal']} ({r['year']}) | {r['doi']} | {pis} | raw={r.get('excel_v11_total_l1_l2')}")
    for f in r.get("excel_v11_findings", [])[:6]:
        log(f"    {json.dumps(f, ensure_ascii=False)[:280]}")

# ==============================================================================
# PART 4: STRICT AUDIT OF ALL OMICS_WITHHELD PAPERS
# ==============================================================================
log("\n" + "=" * 95)
log("PART 4: STRICT FULL-XML VERIFICATION OF ALL OMICS_WITHHELD PAPERS")
log("=" * 95)
# Discover exact key name for omics
sample_keys = [k for k in data["paper_results"][0].keys() if "omic" in k.lower()]
log(f"  Omics JSON keys in paper_results: {sample_keys}")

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

cnt_withheld = 0
for r in data["paper_results"]:
    if r.get("is_trigger_seed"):
        continue
    om = r.get("omics") or r.get("omics_audit") or {}
    if om.get("status") != "OMICS_WITHHELD":
        continue
    cnt_withheld += 1
    pis = "; ".join(f"{m['pi']}({m['role']})" for m in r.get("matched_pis", [])) or "RING3"
    j = read_jats(r["subcluster"], r["key"])
    ft = j["full_text"] if j else ""
    repos = sorted(set(REPO_RE.findall(ft)))
    das_m = re.search(r"(?:Data\s+[Aa]vailability(?:\s+[Ss]tatement)?|Availability\s+of\s+data\s+and\s+materials)(.{0,900})", ft)
    das_txt = das_m.group(0)[:550] if das_m else "(no explicit DAS match)"
    has_privacy = bool(re.search(r"privacy|ethical\s+restriction|patient\s+confidential|human\s+genetic|GSA-Human", das_txt, re.I))
    msents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", ft) if len(s) < 600 and OMICS_KW_RE.search(s)]
    gen_sents = [s for s in msents if re.search(r"Illumina|NovaSeq|HiSeq|Novogene|BGI|Orbitrap|Q[- ]?Exactive|LC-MS/MS|10x Genomics|library|sequenced|sequencing was performed|proteomic analysis was|metabolomic analysis was|lipidomic", s, re.I)]
    pub_sents = [s for s in msents if re.search(r"TCGA|GTEx|GEO|downloaded from|publicly available|previously published|re-?analy", s, re.I)]
    log(f"\n  [{cnt_withheld:2d}] {r['subcluster']} | {r['key']} | {r['journal']} ({r['year']}) | {r['doi']} | {pis}")
    log(f"    Mods={om.get('omics_modalities')} | ReposInXML={repos[:5]} | Privacy={has_privacy}")
    log(f"    DAS: {das_txt}")
    log(f"    GenMeth({len(gen_sents)}): {[s[:210] for s in gen_sents[:2]]}")
    log(f"    PubReuse({len(pub_sents)}): {[s[:180] for s in pub_sents[:1]]}")

OUT_TXT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {len(lines)} lines to {OUT_TXT} (withheld={cnt_withheld})")
