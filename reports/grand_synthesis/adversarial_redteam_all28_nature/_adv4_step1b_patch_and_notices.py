#!/usr/bin/env python3
import json, zipfile, sys
from pathlib import Path

BASE = Path.home() / "adv4_nature28"
sys.path.insert(0, str(BASE))
import _adv4_step1_bib_dl as s1

data = json.loads((BASE / "step1_bib_and_downloads.json").read_text(encoding="utf-8"))
for item in data:
    if not item["pubmed"].get("ok"):
        item["pubmed"] = s1.check_pubmed(item["pmid"], item["doi"])
        print("Retried PM", item["idx"], item["pubmed"].get("ok"), item["pubmed"].get("error", ""))
    if not item["crossref"].get("ok"):
        item["crossref"] = s1.check_crossref(item["doi"])
        print("Retried CR", item["idx"], item["crossref"].get("ok"), item["crossref"].get("error", ""))
    pm_c = item["pubmed"].get("comments_corrections") or []
    cr_u = item["crossref"].get("updated_by") or []
    if pm_c or cr_u:
        print(f"NOTICE [{item['idx']:02d}] {item['doi']} | PMID={item['pmid']}")
        if pm_c:
            print("  PM:", json.dumps(pm_c, ensure_ascii=False))
        if cr_u:
            print("  CR:", json.dumps(cr_u, ensure_ascii=False))
(BASE / "step1_bib_and_downloads.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

# Unzip any .zip archives inside downloads/
for zp in sorted((BASE / "downloads").rglob("*.zip")):
    out_d = zp.parent / (zp.stem + "_unzipped")
    if not out_d.exists():
        try:
            with zipfile.ZipFile(zp) as zf:
                zf.extractall(out_d)
            n_x = len(list(out_d.rglob("*.xlsx")))
            print("UNZIPPED", zp.relative_to(BASE / "downloads"), "->", n_x, "xlsx")
        except Exception as e:
            print("UNZIP ERR", zp.name, e)
    else:
        n_x = len(list(out_d.rglob("*.xlsx")))
        print("ALREADY UNZIPPED", zp.relative_to(BASE / "downloads"), "->", n_x, "xlsx")
print("DONE step1b")
