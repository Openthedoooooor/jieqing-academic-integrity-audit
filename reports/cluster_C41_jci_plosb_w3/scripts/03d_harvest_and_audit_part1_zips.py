#!/usr/bin/env python3
"""Step 3d: Download, unzip, and run the exact same multi-weapon Excel audit battery on the
4 Part-1 Cluster C41 papers whose Source Data .xlsx/.xls were bundled inside AWS S3 .zip files."""

import json
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
S3_BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com"
sys.path.insert(0, str(BASE / "scripts"))
import importlib.util
spec = importlib.util.spec_from_file_location("audit03", str(BASE / "scripts/03_run_full_excel_audit.py"))
audit03 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit03)

ZIP_TARGETS = [
    ("C41_L2_QiangZou_SJTU", "PMC12534476", "PMC12534476.1/41467_2025_64296_MOESM4_ESM.zip"),
    ("C41_L2_QiangZou_SJTU", "PMC9605972", "PMC9605972.1/41467_2022_33891_MOESM4_ESM.zip"),
    ("C41_L3_DawangZhou_XMU", "PMC8749467", "PMC8749467.1/EMMM-14-e14296-s005.zip"),
    ("C41_L4_JiaWeiWang_CEMPS", "PMC12308677", "PMC12308677.1/koaf137_supplementary_data.zip"),
]

def main():
    p1_path = BASE / "metadata/part1_harvest_manifest.json"
    p1 = json.loads(p1_path.read_text(encoding="utf-8"))
    by_pmc = {r["pmcid"]: r for r in p1 if r.get("pmcid")}

    extra_results = []
    for lid, pmcid, s3key in ZIP_TARGETS:
        out_dir = BASE / "xlsx_part1" / lid / pmcid
        out_dir.mkdir(parents=True, exist_ok=True)
        zpath = out_dir / Path(s3key).name
        if zpath.exists() and not zipfile.is_zipfile(zpath):
            zpath.unlink()
        if not zpath.exists():
            res_dl = subprocess.run(["curl", "-sS", "-L", "--max-time", "180", "-o", str(zpath), f"{S3_BUCKET}/{s3key}"], check=False)
            if res_dl.returncode != 0 or not zipfile.is_zipfile(zpath):
                print(f"  [{lid}] {pmcid}: download failed rc={res_dl.returncode}, skipping")
                if zpath.exists():
                    zpath.unlink()
                continue
        extracted = []
        with zipfile.ZipFile(zpath, "r") as zf:
            for info in zf.infolist():
                if info.is_dir() or "__MACOSX" in info.filename:
                    continue
                low = info.filename.lower()
                if low.endswith(".xlsx") or low.endswith(".xls"):
                    safe_name = Path(info.filename).name
                    dest = out_dir / safe_name
                    if not dest.exists():
                        dest.write_bytes(zf.read(info.filename))
                    if dest.stat().st_size <= 45 * 1024 * 1024:
                        extracted.append({
                            "file": dest.name, "path": str(dest),
                            "size": dest.stat().st_size, "source": "s3_zip"
                        })
        print(f"  [{lid}] {pmcid}: unzipped {len(extracted)} Excel files: {[e['file'] for e in extracted[:6]]}")
        if extracted and pmcid in by_pmc:
            rec = by_pmc[pmcid]
            existing_p = {f["path"] for f in rec["xlsx_files"]}
            for e in extracted:
                if e["path"] not in existing_p:
                    rec["xlsx_files"].append(e)
            rec["access_status"] = "OPEN_EXCEL_HARVESTED"
            task = {
                "cohort": "Part1_C41",
                "bucket": lid,
                "paper_id": pmcid,
                "pmid": rec["pmid"],
                "pmcid": pmcid,
                "doi": rec["doi"],
                "journal": rec["journal"],
                "year": rec["year"],
                "title": rec["title"],
                "files": extracted,
            }
            ares = audit03.audit_one_paper(task)
            extra_results.append(ares)
            print(
                f"    AUDIT => efL1={len(ares['ef_l1_findings'])} rngL1={len(ares['rng_l1_findings'])} "
                f"rat={len(ares['ratio_hits'])} t01={len(ares['tail01_hits'])} int={len(ares['int_prefix_tail_hits'])} "
                f"icDup={len(ares['intra_col_dup_hits'])} seq={len(ares['seq6_hits'])} sym={len(ares['sym_trip_hits'])} "
                f"chi2={len(ares['digit_chi2_hits'])} ox={len(ares['ooxml_flags'])} err={ares['errors']}"
            )

    p1_path.write_text(json.dumps(p1, indent=2, ensure_ascii=False), encoding="utf-8")
    (BASE / "results/part1_zip_extra_audit.json").write_text(
        json.dumps(extra_results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("DONE Step 3d!")

if __name__ == "__main__":
    main()
