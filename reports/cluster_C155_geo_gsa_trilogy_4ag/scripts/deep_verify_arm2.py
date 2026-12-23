#!/usr/bin/env python3
"""Raw-cell 0.0% FP inspection of all 5 Arm 2 Excel alert papers + live PubMed status."""
import io, json, re, time, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

TARGETS = [
    ("SDAU", "42414892", "PMC13628865", "10.1186/s12870-026-09402-z", "12870_2026_9402_MOESM14_ESM.xlsx", ["Sheet1"]),
    ("AHAU", "43188001", "PMC13866352", "10.1186/s12870-026-10017-7", "12870_2026_10017_MOESM2_ESM.zip", ["tab7.xlsx", "tab2.xlsx"]),
    ("YZU",  "42733074", "PMC13572373", "10.1038/s41467-026-76563-8", "41467_2026_76563_MOESM7_ESM.zip", ["Source_Data_Fig3.xlsx", "Source_Data_Fig2.xlsx", "Source_Data_Fig1.xlsx"]),
    ("FAFU", "42209471", "PMC13389209", "10.1038/s41467-026-73656-2", "41467_2026_73656_MOESM4_ESM.xlsx", ["Figure 5b", "Figure 5d", "Figure 5e", "Figure 5f"]),
    ("AHAU", "43000427", "PMC13745463", "10.1038/s41467-026-78457-1", "41467_2026_78457_MOESM6_ESM.xlsx", ["Figure 5", "Supplementary Fig.14"]),
]

def check_pubmed_status(pmid):
    r = requests.get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json", headers=HEADERS, timeout=15)
    time.sleep(0.35)
    if r.status_code == 200:
        d = r.json().get("result", {}).get(pmid, {})
        return {
            "pubdate": d.get("pubdate"),
            "pubtype": d.get("pubtype"),
            "articleids": [a.get("idtype") for a in d.get("articleids", [])],
            "history": d.get("history", [])[:3],
            "has_retraction_ref": [x for x in d.get("references", []) if "retract" in str(x).lower() or "errat" in str(x).lower()],
        }
    return {"err": r.status_code}

def get_esm_url(doi, want_name):
    r = requests.get(f"https://doi.org/{doi}", headers=HEADERS, timeout=25, allow_redirects=True)
    if r.status_code != 200:
        return None
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|xlsm|zip)', r.text, re.I)))
    for u in urls:
        if want_name.lower() in u.lower():
            return u
    return None

def dump_xlsx(data, label, max_rows=18, max_cols=16, sheet_filter=None):
    zf = zipfile.ZipFile(io.BytesIO(data))
    names = zf.namelist()
    ss = []
    if "xl/sharedStrings.xml" in names:
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in root:
            if si.tag.split("}")[-1] == "si":
                ss.append("".join(si.itertext()))
    rels = {}
    if "xl/_rels/workbook.xml.rels" in names:
        for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels")):
            rels[rel.attrib.get("Id", "")] = rel.attrib.get("Target", "")
    snames = {}
    if "xl/workbook.xml" in names:
        for sh in ET.fromstring(zf.read("xl/workbook.xml")).iter():
            if sh.tag.split("}")[-1] == "sheet":
                nm = sh.attrib.get("name", "")
                rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "id"), "")
                tgt = rels.get(rid, "")
                if tgt:
                    if not tgt.startswith("xl/"): tgt = "xl/" + tgt.lstrip("/")
                    tgt = tgt.replace("xl/xl/", "xl/")
                    snames[tgt] = nm
    print(f"\n  --- WORKBOOK: {label} (sheets={list(snames.values())[:12]}) ---")
    for sf in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        sn = snames.get(sf, Path(sf).stem)
        if sheet_filter and not any(f.lower() in sn.lower() for f in sheet_filter):
            continue
        root = ET.fromstring(zf.read(sf))
        rows = {}
        f_count = 0
        for row_el in root.iter():
            if row_el.tag.split("}")[-1] != "row": continue
            for c_el in row_el:
                if c_el.tag.split("}")[-1] != "c": continue
                ref = c_el.attrib.get("r", "")
                m = re.match(r"^([A-Z]+)(\d+)$", ref)
                if not m: continue
                cs, rs = m.group(1), int(m.group(2))
                t = c_el.attrib.get("t", "")
                f_el = next((ch for ch in c_el if ch.tag.split("}")[-1] == "f"), None)
                v_el = next((ch for ch in c_el if ch.tag.split("}")[-1] == "v"), None)
                is_el = next((ch for ch in c_el if ch.tag.split("}")[-1] == "is"), None)
                if f_el is not None and f_el.text:
                    f_count += 1
                val = ""
                if t == "s" and v_el is not None and v_el.text:
                    try: val = ss[int(v_el.text)]
                    except: val = ""
                elif t == "inlineStr" and is_el is not None:
                    val = "".join(is_el.itertext())
                elif v_el is not None and v_el.text:
                    val = v_el.text
                if f_el is not None and f_el.text:
                    val = f"{val} [F:{f_el.text[:25]}]"
                if rs <= max_rows:
                    rows.setdefault(rs, {})[cs] = str(val)[:22]
        print(f"    SHEET '{sn}' (formula_cells={f_count}):")
        for rs in sorted(rows.keys())[:max_rows]:
            line = " | ".join(f"{k}:{v}" for k, v in list(rows[rs].items())[:max_cols])
            print(f"      R{rs:02d}: {line}")

for uni, pmid, pmcid, doi, want, sfilt in TARGETS:
    print(f"\n=========================================")
    print(f"[{uni}] PMID={pmid} {pmcid} DOI={doi} ({want})")
    print("  PubMed:", check_pubmed_status(pmid))
    url = get_esm_url(doi, want)
    if not url:
        print("  ESM URL NOT FOUND")
        continue
    r = requests.get(url, headers=HEADERS, timeout=30)
    if r.status_code != 200:
        print("  ESM DOWNLOAD ERR:", r.status_code)
        continue
    if want.lower().endswith(".zip"):
        zf = zipfile.ZipFile(io.BytesIO(r.content))
        for nm in zf.namelist():
            if any(x.lower() in nm.lower() for x in sfilt):
                dump_xlsx(zf.read(nm), f"{want}::{nm}", max_rows=14, max_cols=16)
    else:
        dump_xlsx(r.content, want, max_rows=14, max_cols=16, sheet_filter=sfilt)
