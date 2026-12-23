#!/usr/bin/env python3
"""
Step 3B: Finalize harvest_manifest.json & need_institutional_pdf.csv directly from
all 1,039 papers in c46_portfolios.json and all harvested files on disk (unpacking any zips).
"""
import csv
import json
import os
import re
import time
import zipfile
from pathlib import Path

OUT = Path("/home/auditor/10T3/paper_audit/cluster_C46_c8_external_seeds")
HARVEST = OUT / "harvest"
PORTFOLIOS_JSON = OUT / "c46_portfolios.json"

def safe_filename(name):
    name = os.path.basename(name.split("?")[0])
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name)
    return name[:150] or "file.bin"

def unpack_zip_xlsx(zip_path: Path, out_dir: Path):
    extracted = []
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                low = info.filename.lower()
                bn = os.path.basename(low)
                if "__macosx" in low or bn.startswith("~$") or bn.startswith("."):
                    continue
                if low.endswith((".xlsx", ".xls")):
                    out_dir.mkdir(parents=True, exist_ok=True)
                    out_name = safe_filename(zip_path.stem + "__" + info.filename.replace("/", "_"))
                    out_p = out_dir / out_name
                    if not out_p.exists():
                        data = zf.read(info)
                        if len(data) > 500:
                            out_p.write_bytes(data)
                            extracted.append(str(out_p))
                    else:
                        extracted.append(str(out_p))
    except Exception:
        pass
    return extracted

t0 = time.time()
pf = json.loads(PORTFOLIOS_JSON.read_text(encoding="utf-8"))

jobs = []
for sub, plist in pf["subclusters"].items():
    for p in plist:
        if not p.get("is_retracted") and not p.get("is_notice"):
            jobs.append((sub, p))
for r3k, plist in pf["ring3"].items():
    for p in plist:
        jobs.append((r3k, p))

results = []
summary_by_sub = {}
paywall_rows = []

for sub, p in sorted(jobs, key=lambda x: (x[0], -int(x[1].get("year") or "0"), x[1].get("pmid", ""))):
    pmid = str(p.get("pmid", ""))
    pmcid = (p.get("pmcid") or "").strip().upper()
    doi = (p.get("doi") or "").strip()
    key = pmcid if pmcid else f"PMID_{pmid}"
    pdir = HARVEST / sub / key
    xlsxs = []
    xmls = []
    if pdir.exists():
        # Unpack any zips not yet unpacked
        for zp in pdir.glob("*.zip"):
            unpack_zip_xlsx(zp, pdir / "unzipped")
        seen = set()
        for fp in sorted(pdir.rglob("*")):
            if not fp.is_file():
                continue
            ext = fp.suffix.lower()
            if ext in (".xlsx", ".xls", ".xml"):
                try:
                    rp = os.path.realpath(fp)
                    sz = os.path.getsize(rp)
                    if sz < 200 or (rp, sz) in seen:
                        continue
                    seen.add((rp, sz))
                    if ext in (".xlsx", ".xls"):
                        xlsxs.append(str(fp))
                    elif ext == ".xml":
                        xmls.append(str(fp))
                except Exception:
                    pass

    rec = {
        "subcluster": sub,
        "ring": p.get("ring", ""),
        "pmid": pmid,
        "pmcid": pmcid,
        "doi": doi,
        "year": p.get("year", ""),
        "journal": p.get("journal", ""),
        "title": p.get("title", ""),
        "matched_pis": p.get("matched_pis", []),
        "is_trigger_seed": p.get("is_trigger_seed", False),
        "in_prior_cluster_hits": p.get("in_prior_cluster_hits", False),
        "has_erratum": p.get("has_erratum", False),
        "key": key,
        "xlsx_files": xlsxs,
        "xml_files": xmls,
    }
    results.append(rec)

    st = summary_by_sub.setdefault(sub, {
        "ring": p.get("ring", ""),
        "papers_total": 0,
        "papers_with_xlsx": 0,
        "xlsx_files_raw": 0,
        "papers_with_xml": 0,
        "papers_auditable": 0,
        "need_institutional_pdf": 0,
    })
    st["papers_total"] += 1
    if xlsxs:
        st["papers_with_xlsx"] += 1
        st["xlsx_files_raw"] += len(xlsxs)
    if xmls:
        st["papers_with_xml"] += 1
    if xlsxs or xmls:
        st["papers_auditable"] += 1
    else:
        st["need_institutional_pdf"] += 1
        pis_str = "; ".join(f"{m['pi']} ({m['role']})" for m in rec["matched_pis"])
        paywall_rows.append({
            "subcluster": sub,
            "ring": rec["ring"],
            "pmid": pmid,
            "pmcid": pmcid,
            "doi": doi,
            "year": rec["year"],
            "journal": rec["journal"],
            "matched_pis": pis_str,
            "has_erratum": rec["has_erratum"],
            "title": rec["title"],
        })

with open(OUT / "need_institutional_pdf.csv", "w", newline="", encoding="utf-8-sig") as f:
    cols = ["subcluster", "ring", "pmid", "pmcid", "doi", "year", "journal", "matched_pis", "has_erratum", "title"]
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(paywall_rows)

manifest = {
    "runtime_sec": round(time.time() - t0, 1),
    "summary_by_subcluster": summary_by_sub,
    "records": results,
}
(OUT / "harvest_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

print("=== FINALIZED HARVEST MANIFEST SUMMARY ===")
tot_p = tot_aud = tot_xp = tot_xf = tot_xml = tot_pw = 0
for sc, st in sorted(summary_by_sub.items()):
    tot_p += st["papers_total"]
    tot_aud += st["papers_auditable"]
    tot_xp += st["papers_with_xlsx"]
    tot_xf += st["xlsx_files_raw"]
    tot_xml += st["papers_with_xml"]
    tot_pw += st["need_institutional_pdf"]
    print(f"  {sc:28s}: total={st['papers_total']:3d} | auditable={st['papers_auditable']:3d} | xlsx_papers={st['papers_with_xlsx']:3d} ({st['xlsx_files_raw']:4d} files) | xml_papers={st['papers_with_xml']:3d} | paywalled={st['need_institutional_pdf']:3d}")
print(f"  {'GRAND TOTAL':28s}: total={tot_p:3d} | auditable={tot_aud:3d} | xlsx_papers={tot_xp:3d} ({tot_xf:4d} files) | xml_papers={tot_xml:3d} | paywalled={tot_pw:3d}")
