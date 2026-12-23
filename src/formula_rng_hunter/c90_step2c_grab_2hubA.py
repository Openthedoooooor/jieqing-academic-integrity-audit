#!/usr/bin/env python3
"""Quick 10s rescue for Li Bai 38332012 (.zip) and Chenhui Wang 28561022 (.xlsx)."""
import json, re, subprocess
from pathlib import Path
import sys

OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
sys.path.insert(0, str(OUT_DIR / "scripts"))
from c90_step2_harvest import XLSX_ROOT, HUB_ORDER, safe_slug, is_valid_excel_bytes, curl_text, unpack_archive_bytes, UA

S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((OUT_DIR / "step2_c90_harvest_manifest.json").read_text(encoding="utf-8"))
PMAP = {p["pmid"]: p for plist in S1["hub_papers"].values() for p in plist}

for pm in ("38332012", "28561022"):
    p = PMAP.get(pm)
    if not p:
        continue
    slug = p["doi"].lower().split("10.1038/", 1)[1]
    code, txt = curl_text(f"https://www.nature.com/articles/{slug}", timeout=20)
    urls = sorted(set(re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt)))
    pdir = XLSX_ROOT / p["hub"] / f"{pm}_{safe_slug(p['doi'])}"
    for u in urls:
        if u.lower().endswith((".xlsx", ".xls", ".zip", ".rar")):
            tmpf = Path("/tmp") / f"c90_rescue_{pm}_{safe_slug(u.split('/')[-1])}"
            subprocess.run(["curl", "-sSL", "--http1.1", "--max-time", "90", "-A", UA, "-o", str(tmpf), u], capture_output=True, timeout=95)
            if tmpf.exists() and tmpf.stat().st_size > 500:
                raw = tmpf.read_bytes()
                if u.lower().endswith((".xlsx", ".xls")) and is_valid_excel_bytes(raw):
                    pdir.mkdir(parents=True, exist_ok=True)
                    dest = pdir / safe_slug(u.split("/")[-1])
                    dest.write_bytes(raw)
                    print(f"  RESCUED {p['hub']} PMID={pm}: {dest.name} ({len(raw)//1024} KB)")
                elif u.lower().endswith((".zip", ".rar")):
                    sv, na = unpack_archive_bytes(raw, Path(u).suffix, pdir, 20)
                    print(f"  UNPACKED {p['hub']} PMID={pm} ({u.split('/')[-1]}, {len(raw)//1024} KB): {len(sv)} xlsx")
            tmpf.unlink(missing_ok=True)

# Refresh S2 manifest cleanly
disk_by_pmid, hub_disk = {}, {}
for hk in HUB_ORDER:
    hdir = XLSX_ROOT / hk
    pdirs = [d for d in sorted(hdir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if hdir.exists() else []
    xcnt = 0
    for d in pdirs:
        pm = d.name.split("_", 1)[0]
        fs = sorted(str(x) for x in d.glob("*.xls*"))
        disk_by_pmid[pm] = {"hub": hk, "files": fs}
        xcnt += len(fs)
    hub_disk[hk] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
    print(f"  UPDATED {hk:32s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")
S2["final_disk_by_hub"] = hub_disk
S2["final_disk_by_pmid"] = disk_by_pmid
(OUT_DIR / "step2_c90_harvest_manifest.json").write_text(json.dumps(S2, indent=2, ensure_ascii=False), encoding="utf-8")
