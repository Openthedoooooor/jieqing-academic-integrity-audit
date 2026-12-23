#!/usr/bin/env python3
import json, os, re, xml.etree.ElementTree as ET

BASE = os.path.expanduser("~/audit_C160")
XML_DIR = os.path.join(BASE, "xml")
DL_DIR = os.path.join(BASE, "downloads")

def parse_basic(xfile):
    meta = {"pmcid": os.path.splitext(os.path.basename(xfile))[0], "pmid": "", "doi": "", "year": "", "journal": "", "title": "", "last_author": ""}
    try:
        art = ET.parse(xfile).getroot()
        for aid in art.findall(".//article-meta/article-id"):
            t = aid.get("pub-id-type")
            v = (aid.text or "").strip()
            if t == "pmid" and v.isdigit(): meta["pmid"] = v
            elif t == "doi" and v: meta["doi"] = v.lower().rstrip(".")
        jt = art.find(".//journal-title")
        if jt is not None: meta["journal"] = "".join(jt.itertext()).strip()
        at = art.find(".//article-title")
        if at is not None: meta["title"] = re.sub(r"\s+", " ", "".join(at.itertext())).strip()[:160]
        for pd in art.findall(".//article-meta/pub-date"):
            y = pd.find("year")
            if y is not None and (y.text or "").strip().isdigit():
                meta["year"] = (y.text or "").strip()
                break
        aus = art.findall(".//contrib-group/contrib[@contrib-type='author']")
        if aus:
            c = aus[-1]
            sn = (c.find(".//surname").text or "").strip() if c.find(".//surname") is not None else ""
            gn = (c.find(".//given-names").text or "").strip() if c.find(".//given-names") is not None else ""
            meta["last_author"] = f"{gn} {sn}".strip()
    except Exception:
        pass
    return meta

manifest = {"arm1": {}, "arm2": {}, "download_stats": {"rebuilt_from_disk": True}}
tot_files = 0
for hid in sorted(os.listdir(XML_DIR)):
    hdir = os.path.join(XML_DIR, hid)
    if not os.path.isdir(hdir): continue
    arm_key = "arm1" if hid.startswith("A1_") else "arm2"
    arm_lbl = "Arm1_SerialHub" if arm_key == "arm1" else "Arm2_Ring3"
    recs = []
    for fn in sorted(os.listdir(hdir)):
        if not fn.endswith(".xml"): continue
        xfile = os.path.join(hdir, fn)
        m = parse_basic(xfile)
        pmcid = m["pmcid"]
        pdir = os.path.join(DL_DIR, hid, pmcid)
        sfiles = []
        if os.path.isdir(pdir):
            for sf in sorted(os.listdir(pdir)):
                sp = os.path.join(pdir, sf)
                if os.path.isfile(sp) and os.path.getsize(sp) > 200:
                    sfiles.append(sp)
                    tot_files += 1
        recs.append({
            "hub_id": hid, "arm": arm_lbl,
            "pmcid": pmcid, "pmid": m["pmid"], "doi": m["doi"],
            "year": m["year"], "journal": m["journal"], "title": m["title"],
            "last_author": m["last_author"], "author_role": "primary_last" if arm_key=="arm2" else "target_hub_author",
            "xml_path": xfile, "sup_downloaded": sfiles,
        })
    manifest[arm_key][hid] = recs
    with_sd = sum(1 for r in recs if r["sup_downloaded"])
    n_f = sum(len(r["sup_downloaded"]) for r in recs)
    print(f"{hid:22s}: {len(recs):3d} XMLs, {with_sd:2d} papers w/ SD ({n_f:3d} files)")

manifest["download_stats"]["total_valid_files"] = tot_files
out_m = os.path.join(BASE, "harvest_manifest.json")
with open(out_m, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)
print(f"SAVED {out_m} (total valid downloaded files = {tot_files})")
