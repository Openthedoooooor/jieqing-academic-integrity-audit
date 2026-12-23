import io, re, time, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

TARGETS = [
    ("FAFU", "42209471", "10.1038/s41467-026-73656-2", "41467_2026_73656_MOESM4_ESM.xlsx", ["Figure 5b", "Figure 5d", "Figure 5e", "Figure 5f"]),
    ("AHAU", "43000427", "10.1038/s41467-026-78457-1", "41467_2026_78457_MOESM6_ESM.xlsx", ["Figure 5", "Supplementary Fig.14"]),
]

for uni, pmid, doi, want, sfilt in TARGETS:
    print(f"\n=== [{uni}] PMID={pmid} DOI={doi} ({want}) ===")
    rp = requests.get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json", headers=HEADERS, timeout=15)
    if rp.status_code == 200:
        d = rp.json().get("result", {}).get(pmid, {})
        print("  PubMed:", d.get("pubdate"), d.get("pubtype"), "retract_refs:", [x for x in d.get("references", []) if "retract" in str(x).lower() or "errat" in str(x).lower()])
    rh = requests.get(f"https://doi.org/{doi}", headers=HEADERS, timeout=25, allow_redirects=True)
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^\s"\'<>]+\.(?:xlsx|xls|xlsm|zip)', rh.text, re.I)))
    url = next((u for u in urls if want.lower() in u.lower()), None)
    if not url:
        print("  URL not found")
        continue
    data = None
    for att in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=90)
            if r.status_code == 200:
                data = r.content
                break
        except Exception as e:
            print(f"  retry {att+1}: {e}")
            time.sleep(2)
    if not data:
        print("  FAILED DOWNLOAD")
        continue
    zf = zipfile.ZipFile(io.BytesIO(data))
    names = zf.namelist()
    ss = []
    if "xl/sharedStrings.xml" in names:
        root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
        for si in root:
            if si.tag.split("}")[-1] == "si":
                ss.append("".join(si.itertext()))
    rels = {rel.attrib.get("Id", ""): rel.attrib.get("Target", "") for rel in ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))}
    snames = {}
    for sh in ET.fromstring(zf.read("xl/workbook.xml")).iter():
        if sh.tag.split("}")[-1] == "sheet":
            nm = sh.attrib.get("name", "")
            rid = next((v for k, v in sh.attrib.items() if k.endswith("}id") or k == "id"), "")
            tgt = rels.get(rid, "")
            if tgt:
                if not tgt.startswith("xl/"): tgt = "xl/" + tgt.lstrip("/")
                snames[tgt.replace("xl/xl/", "xl/")] = nm
    for sf in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        sn = snames.get(sf, Path(sf).stem)
        if not any(f.lower() in sn.lower() for f in sfilt):
            continue
        root = ET.fromstring(zf.read(sf))
        rows = {}
        fc = 0
        for row_el in root.iter():
            if row_el.tag.split("}")[-1] != "row": continue
            for c_el in row_el:
                if c_el.tag.split("}")[-1] != "c": continue
                m = re.match(r"^([A-Z]+)(\d+)$", c_el.attrib.get("r", ""))
                if not m: continue
                cs, rs = m.group(1), int(m.group(2))
                t = c_el.attrib.get("t", "")
                f_el = next((ch for ch in c_el if ch.tag.split("}")[-1] == "f"), None)
                v_el = next((ch for ch in c_el if ch.tag.split("}")[-1] == "v"), None)
                if f_el is not None and f_el.text: fc += 1
                val = ss[int(v_el.text)] if (t == "s" and v_el is not None and v_el.text) else (v_el.text if v_el is not None else "")
                if rs <= 10:
                    rows.setdefault(rs, {})[cs] = str(val)[:20]
        print(f"  SHEET '{sn}' (f={fc}):")
        for rs in sorted(rows.keys())[:10]:
            print(f"    R{rs:02d}: " + " | ".join(f"{k}:{v}" for k, v in list(rows[rs].items())[:12]))
