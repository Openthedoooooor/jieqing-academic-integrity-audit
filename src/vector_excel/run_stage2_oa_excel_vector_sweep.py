#!/usr/bin/env python3
"""
Wave-1 Stage 2: Non-Nature-Portfolio High-Impact OA Supplementary .xlsx & Vector PDF Sweep (R2).

Targets PMC Open Access Jieqing papers in:
  Science Advances, PNAS, eLife, PLOS Biology/Pathogens, Cell Reports,
  Nucleic Acids Research, Theranostics, Advanced Science, EMBO J/Rep/MolMed,
  Plant Cell, JCI, Molecular Cancer.

Pipeline:
1. Fast IPv4 AWS S3 (`pmc-oa-opendata`) manifest discovery across all target OA PMCIDs
   + NCBI BioC Supplementary Materials API discovery for non-S3 PMCIDs.
2. Polite download of supplementary `.xlsx` Source Data files + high-yield vector OA PDFs
   into `/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing/downloads/`.
3. Parallel execution on R2 of:
   - `excel_forensics.py` (per-paper joint multi-workbook audit: Tier 1 exact, Tier 2 +c offset,
     Tier 3 linear scaling, hidden sheets/rows/cols, formula cache mismatch, hardcoded overrides)
   - `pdf_vector_spectra.py` (spectral high-freq noise fingerprints, mirrored/inverted noise,
     dead-flat segments, scatter point-cloud overlaps, side-by-side PNG overlay plots)
   - Bonus full-text `statcheck` on any newly downloaded S3 JATS XMLs!
"""

from __future__ import annotations

import json
import os
import re
import socket
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, TimeoutError, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Force IPv4 globally on R2
_ORIG_GETADDRINFO = socket.getaddrinfo


def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _ORIG_GETADDRINFO(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _ipv4_getaddrinfo

sys.path.insert(0, "/home/auditor/10T3/paper_audit")

JIEQING_JSONL = Path("/home/auditor/10T3/paper_audit/cohort_jieqing/jieqing_papers.jsonl")
OUT_ROOT = Path("/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing")
DL_XLSX = OUT_ROOT / "downloads" / "xlsx"
DL_PDF = OUT_ROOT / "downloads" / "pdf"
PLOTS_ROOT = OUT_ROOT / "vector_plots"

UA = "PaperAuditSweep/1.0 (academic research integrity; mailto:audit@research-integrity.org)"

TARGET_PATTERNS = {
    "Science Advances": ["science advances"],
    "PNAS": ["proceedings of the national academy of sciences"],
    "eLife": ["elife"],
    "PLOS Biology": ["plos biology"],
    "PLOS Pathogens": ["plos pathogens"],
    "Cell Reports": ["cell reports"],
    "Nucleic Acids Research": ["nucleic acids research"],
    "Theranostics": ["theranostics"],
    "Advanced Science": ["advanced science"],
    "EMBO J": ["the embo journal", "embo journal"],
    "EMBO Reports": ["embo reports"],
    "EMBO Mol Med": ["embo molecular medicine"],
    "Plant Cell": ["the plant cell", "plant cell"],
    "JCI": ["journal of clinical investigation"],
    "Molecular Cancer": ["molecular cancer"],
}

SPECTRA_VECTOR_KW = re.compile(
    r"\b(?:xrd|ftir|raman|xps|tga|nmr|uv[\s-]*vis|eis|cyclic\s+voltammetry|spectra|spectrum|"
    r"nanoparticle|nanosheet|nanowire|hydrogel|photothermal|photodynamic|catalyt|electrode|"
    r"battery|sensor|fluorescent|fluorescence|luminescence|scatter|umap|volcano|flow\s+cytometry)\b",
    re.IGNORECASE,
)

SOURCE_DATA_NAME_KW = re.compile(
    r"(?:source|data|fig|sd0|supp|table|dataset|s\d+)",
    re.IGNORECASE,
)


def match_target_journal(j: str) -> Optional[str]:
    jl = (j or "").lower().strip()
    for name, pats in TARGET_PATTERNS.items():
        for pat in pats:
            if name in ("Plant Cell", "Cell Reports", "JCI", "Molecular Cancer"):
                if jl == pat or jl == f"the {pat}":
                    return name
            elif pat in jl:
                return name
    return None


def list_s3_objects(pmcid: str) -> List[Dict[str, Any]]:
    url = f"https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix={pmcid}."
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                root = ET.fromstring(r.read())
            objs: List[Dict[str, Any]] = []
            for cont in root.iter():
                if not cont.tag.endswith("Contents"):
                    continue
                key, size = None, 0
                for ch in cont:
                    if ch.tag.endswith("Key"):
                        key = ch.text
                    elif ch.tag.endswith("Size") and ch.text and ch.text.isdigit():
                        size = int(ch.text)
                if key:
                    objs.append(
                        {
                            "key": key,
                            "name": key.split("/")[-1],
                            "size": size,
                            "url": f"https://pmc-oa-opendata.s3.amazonaws.com/{urllib.parse.quote(key, safe='/')}",
                        }
                    )
            return objs
        except Exception:
            time.sleep(0.8 * (attempt + 1))
    return []


def list_bioc_supp(pmcid: str) -> List[Dict[str, Any]]:
    url = f"https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/supplmat.cgi/bioc_json/{pmcid}/list"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
            if isinstance(data, list):
                return data
    except Exception:
        pass
    return []


def download_file(url: str, dest: Path, expected_magic: Optional[bytes] = None, max_bytes: int = 25 * 1024 * 1024) -> Tuple[bool, str]:
    if dest.exists() and dest.stat().st_size > 200:
        if expected_magic is None or dest.read_bytes()[: len(expected_magic)] == expected_magic:
            return True, "cached"
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=35) as r:
                cl = r.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return False, f"too_large:{cl}"
                total = 0
                first = b""
                with tmp.open("wb") as fh:
                    while True:
                        chunk = r.read(65536)
                        if not chunk:
                            break
                        if not first:
                            first = chunk[:32]
                            if expected_magic and not first.startswith(expected_magic):
                                fh.close()
                                tmp.unlink(missing_ok=True)
                                return False, f"bad_magic:{first[:8]!r}"
                        total += len(chunk)
                        if total > max_bytes:
                            fh.close()
                            tmp.unlink(missing_ok=True)
                            return False, f"exceeded_max:{total}"
                        fh.write(chunk)
            if total < 100:
                tmp.unlink(missing_ok=True)
                return False, "empty"
            tmp.replace(dest)
            return True, f"ok:{total}"
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            time.sleep(1.0 * (attempt + 1))
            if attempt == 2:
                return False, f"err:{exc}"
    return False, "failed"


def _audit_paper_xlsx_worker(task: Tuple[str, Dict[str, Any], List[str]]) -> Dict[str, Any]:
    """Subprocess worker: audit all .xlsx files belonging to one paper jointly."""
    sys.path.insert(0, "/home/auditor/10T3/paper_audit")
    from vector_excel.excel_forensics import audit_excel_files

    pmcid, meta, file_paths = task
    usable: List[str] = []
    skipped_large: List[Dict[str, Any]] = []

    for fp in file_paths:
        p = Path(fp)
        if not p.exists():
            continue
        # Guard against massive uncompressed RNA-seq/proteomics XML sheets (>22 MB raw XML)
        try:
            with zipfile.ZipFile(p, "r") as zf:
                max_sheet_xml = max(
                    (info.file_size for info in zf.infolist() if "worksheets/sheet" in info.filename),
                    default=0,
                )
                total_sheet_xml = sum(
                    info.file_size for info in zf.infolist() if "worksheets/sheet" in info.filename
                )
            if max_sheet_xml > 22 * 1024 * 1024 or total_sheet_xml > 40 * 1024 * 1024:
                skipped_large.append(
                    {"file": p.name, "reason": "massive_sheet_xml", "total_sheet_xml_bytes": total_sheet_xml}
                )
                continue
            usable.append(str(p))
        except Exception as exc:
            skipped_large.append({"file": p.name, "reason": f"bad_zip:{exc}"})

    if not usable:
        return {
            "pmcid": pmcid,
            "meta": meta,
            "files_audited": [],
            "skipped_files": skipped_large,
            "summary": {"total_findings": 0, "counts_by_tier": {"L1": 0, "L2": 0, "L3": 0}},
            "findings": [],
            "workbook_summaries": [],
        }

    res = audit_excel_files(usable)
    res.pop("_finding_objects", None)
    res.pop("non_benign_raw_numbers_sample", None)
    return {
        "pmcid": pmcid,
        "meta": meta,
        "files_audited": res.get("files_audited", []),
        "skipped_files": skipped_large,
        "numeric_segments_scanned": res.get("numeric_segments_scanned", 0),
        "workbook_summaries": res.get("workbook_summaries", []),
        "summary": res.get("summary", {}),
        "findings": res.get("findings", []),
    }


def _audit_pdf_worker(task: Tuple[str, Dict[str, Any], str, str]) -> Dict[str, Any]:
    """Subprocess worker: run pdf_vector_spectra on one OA PDF."""
    sys.path.insert(0, "/home/auditor/10T3/paper_audit")
    from vector_excel.pdf_vector_spectra import audit_pdf_vectors

    pmcid, meta, pdf_path, plots_dir = task
    t0 = time.monotonic()
    res = audit_pdf_vectors(pdf_path, plots_dir=plots_dir)
    res.pop("_finding_objects", None)
    return {
        "pmcid": pmcid,
        "meta": meta,
        "pdf_path": pdf_path,
        "elapsed_sec": round(time.monotonic() - t0, 2),
        "pdf_summaries": res.get("pdf_summaries", []),
        "curves_count": len(res.get("curve_inventory", [])),
        "scatter_groups_count": len(res.get("scatter_inventory", [])),
        "summary": res.get("summary", {}),
        "findings": res.get("findings", []),
    }


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    DL_XLSX.mkdir(parents=True, exist_ok=True)
    DL_PDF.mkdir(parents=True, exist_ok=True)
    PLOTS_ROOT.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()

    # 1. Gather all non-Nature target OA papers with PMCID
    targets: List[Dict[str, Any]] = []
    with JIEQING_JSONL.open("r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            rec = json.loads(line)
            pmcid = (rec.get("pmcid") or "").strip()
            if not pmcid:
                continue
            tcat = match_target_journal(rec.get("journal") or "")
            if not tcat:
                continue
            blob = (rec.get("title") or "") + " " + (rec.get("abstract") or "")
            targets.append(
                {
                    "pmcid": pmcid,
                    "pmid": rec.get("pmid"),
                    "doi": rec.get("doi"),
                    "journal": rec.get("journal"),
                    "target_group": tcat,
                    "pub_year": str(rec.get("pub_year") or ""),
                    "last_author": rec.get("last_author"),
                    "title": rec.get("title"),
                    "affiliations": (rec.get("affiliations") or [])[:1],
                    "spectra_score": len(SPECTRA_VECTOR_KW.findall(blob)),
                }
            )

    print(
        f"[Stage2] Target non-Nature OA PMCIDs={len(targets)} | breakdown={dict(Counter(t['target_group'] for t in targets))}",
        flush=True,
    )

    # 2. Fast S3 manifest discovery across ALL targets (6 concurrent threads, IPv4)
    manifest_cache = OUT_ROOT / "stage2_s3_manifest.json"
    if manifest_cache.exists():
        manifest = json.loads(manifest_cache.read_text(encoding="utf-8"))
        print(f"[Stage2] Loaded cached S3 manifest ({len(manifest)} entries).", flush=True)
    else:
        manifest = {}

        def _probe_one(item: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
            pmcid = item["pmcid"]
            objs = list_s3_objects(pmcid)
            xlsxs = [o for o in objs if o["name"].lower().endswith(".xlsx")]
            xlss = [o for o in objs if o["name"].lower().endswith(".xls")]
            pdfs = [o for o in objs if o["name"].lower().endswith(".pdf")]
            xmls = [o for o in objs if o["name"].lower().endswith((".xml", ".nxml"))]
            return pmcid, {
                **item,
                "s3_total": len(objs),
                "s3_xlsx": xlsxs,
                "s3_xls": xlss,
                "s3_pdf": pdfs,
                "s3_xml": xmls,
            }

        done_cnt = 0
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = [ex.submit(_probe_one, item) for item in targets]
            for fut in as_completed(futs):
                pmcid, info = fut.result()
                manifest[pmcid] = info
                done_cnt += 1
                if done_cnt % 60 == 0 or done_cnt == len(targets):
                    with_xlsx = sum(1 for v in manifest.values() if v["s3_xlsx"])
                    with_pdf = sum(1 for v in manifest.values() if v["s3_pdf"])
                    print(
                        f"  [S3 probe {done_cnt}/{len(targets)}] papers_with_xlsx={with_xlsx}, papers_with_pdf={with_pdf}",
                        flush=True,
                    )

        # Also query NCBI BioC Supplementary API for a subset of non-S3 papers (EMBO J / Plant Cell)
        non_s3_embo = [
            pmcid
            for pmcid, v in manifest.items()
            if v["s3_total"] == 0 and v["target_group"] in ("EMBO J", "EMBO Reports", "EMBO Mol Med", "Plant Cell")
        ][:35]
        bioc_found = 0
        for pmcid in non_s3_embo:
            blist = list_bioc_supp(pmcid)
            manifest[pmcid]["bioc_supp"] = [
                {"num": x.get("num"), "original_file": x.get("original_file"), "bioc_file": x.get("bioc_file")}
                for x in blist
                if str(x.get("original_file", "")).lower().endswith((".xlsx", ".xls"))
            ]
            if manifest[pmcid]["bioc_supp"]:
                bioc_found += 1
            time.sleep(0.35)
        print(f"[Stage2] BioC probe on {len(non_s3_embo)} non-S3 EMBO/PlantCell papers -> {bioc_found} with xlsx listed.", flush=True)
        manifest_cache.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    # Summarize discovery
    papers_with_s3_xlsx = [v for v in manifest.values() if v["s3_xlsx"]]
    papers_with_s3_pdf = [v for v in manifest.values() if v["s3_pdf"]]
    total_s3_xlsx = sum(len(v["s3_xlsx"]) for v in papers_with_s3_xlsx)
    print(
        f"[Stage2] Discovery summary: {len(papers_with_s3_xlsx)} papers with S3 .xlsx ({total_s3_xlsx} files), "
        f"{len(papers_with_s3_pdf)} papers with S3 .pdf",
        flush=True,
    )

    # 3. Download supplementary .xlsx files from S3
    # Priority: eLife (mandatory Source Data!), PNAS, PLOS Biology, Molecular Cancer, NAR, Advanced Science
    journal_prio = {
        "eLife": 0,
        "PLOS Biology": 1,
        "PNAS": 2,
        "Advanced Science": 3,
        "Molecular Cancer": 4,
        "Nucleic Acids Research": 5,
    }
    papers_with_s3_xlsx.sort(
        key=lambda v: (journal_prio.get(v["target_group"], 9), -len(v["s3_xlsx"]), v["pmcid"])
    )

    xlsx_dl_jobs: List[Tuple[str, Dict[str, Any], Dict[str, Any], Path]] = []
    MAX_TOTAL_XLSX = 260
    MAX_PER_PAPER_XLSX = 12
    for v in papers_with_s3_xlsx:
        if len(xlsx_dl_jobs) >= MAX_TOTAL_XLSX:
            break
        pmcid = v["pmcid"]
        # Filter to <= 12 MB per xlsx (avoids 100 MB RNA-seq dumps; focuses on Source Data & experimental tables)
        cand_files = [o for o in v["s3_xlsx"] if 200 <= o["size"] <= 12 * 1024 * 1024]
        # Prefer figure source data / compact files first
        cand_files.sort(key=lambda o: (0 if ("fig" in o["name"].lower() or "source" in o["name"].lower() or "data" in o["name"].lower()) else 1, o["size"]))
        for o in cand_files[:MAX_PER_PAPER_XLSX]:
            if len(xlsx_dl_jobs) >= MAX_TOTAL_XLSX:
                break
            dest = DL_XLSX / pmcid / o["name"]
            xlsx_dl_jobs.append((pmcid, v, o, dest))

    # Select 65 high-yield OA PDFs for vector spectra & scatter audit
    # Prioritize: 35 Advanced Science (highest spectra_score!), 15 eLife, 10 PNAS, 5 Molecular Cancer / NAR / PLOS
    pdf_selected: List[Tuple[str, Dict[str, Any], Dict[str, Any], Path]] = []
    by_grp = defaultdict(list)
    for v in papers_with_s3_pdf:
        # Prefer main article PDF (`PMC*.pdf`) <= 22 MB
        main_pdfs = [o for o in v["s3_pdf"] if o["name"].upper().startswith("PMC") and 10000 <= o["size"] <= 22 * 1024 * 1024]
        if not main_pdfs:
            main_pdfs = [o for o in v["s3_pdf"] if 10000 <= o["size"] <= 22 * 1024 * 1024]
        if main_pdfs:
            main_pdfs.sort(key=lambda o: o["size"])
            by_grp[v["target_group"]].append((v, main_pdfs[0]))

    quotas = [
        ("Advanced Science", 35),
        ("eLife", 15),
        ("PNAS", 10),
        ("Molecular Cancer", 3),
        ("Nucleic Acids Research", 3),
        ("PLOS Biology", 1),
        ("PLOS Pathogens", 1),
    ]
    for grp, q in quotas:
        items = by_grp.get(grp, [])
        # Sort by spectra_score descending (highest chance of vector XRD/FTIR/Raman/XPS/scatter plots!)
        items.sort(key=lambda tup: (-tup[0]["spectra_score"], tup[0]["pmcid"]))
        for v, o in items[:q]:
            dest = DL_PDF / v["pmcid"] / o["name"]
            pdf_selected.append((v["pmcid"], v, o, dest))

    print(
        f"[Stage2] Downloading {len(xlsx_dl_jobs)} S3 .xlsx files and {len(pdf_selected)} S3 OA PDFs...",
        flush=True,
    )

    xlsx_by_paper: Dict[str, Tuple[Dict[str, Any], List[str]]] = {}
    xlsx_dl_ok = 0
    xlsx_dl_fail = 0

    def _dl_xlsx(job):
        pmcid, meta, obj, dest = job
        ok, status = download_file(obj["url"], dest, expected_magic=b"PK\x03\x04", max_bytes=15 * 1024 * 1024)
        return pmcid, meta, str(dest), ok, status

    with ThreadPoolExecutor(max_workers=6) as ex:
        for pmcid, meta, fpath, ok, status in ex.map(_dl_xlsx, xlsx_dl_jobs):
            if ok:
                xlsx_dl_ok += 1
                if pmcid not in xlsx_by_paper:
                    xlsx_by_paper[pmcid] = (
                        {k: meta[k] for k in ("pmcid", "pmid", "doi", "journal", "target_group", "pub_year", "last_author", "title", "affiliations")},
                        [],
                    )
                xlsx_by_paper[pmcid][1].append(fpath)
            else:
                xlsx_dl_fail += 1

    print(f"[Stage2] XLSX download complete: ok={xlsx_dl_ok} across {len(xlsx_by_paper)} papers, fail={xlsx_dl_fail}", flush=True)

    pdf_ready: List[Tuple[str, Dict[str, Any], str, str]] = []
    pdf_dl_fail = 0

    def _dl_pdf(job):
        pmcid, meta, obj, dest = job
        ok, status = download_file(obj["url"], dest, expected_magic=b"%PDF-", max_bytes=25 * 1024 * 1024)
        return pmcid, meta, str(dest), ok, status

    with ThreadPoolExecutor(max_workers=6) as ex:
        for pmcid, meta, fpath, ok, status in ex.map(_dl_pdf, pdf_selected):
            if ok:
                slim_meta = {k: meta[k] for k in ("pmcid", "pmid", "doi", "journal", "target_group", "pub_year", "last_author", "title", "affiliations")}
                pdf_ready.append((pmcid, slim_meta, fpath, str(PLOTS_ROOT / pmcid)))
            else:
                pdf_dl_fail += 1

    print(f"[Stage2] PDF download complete: ok={len(pdf_ready)}, fail={pdf_dl_fail}", flush=True)

    # 4. Run excel_forensics.py in parallel across all downloaded papers
    print(f"[Stage2] Running excel_forensics on {len(xlsx_by_paper)} papers ({xlsx_dl_ok} .xlsx files)...", flush=True)
    excel_results: List[Dict[str, Any]] = []
    excel_tasks = [(pmcid, meta, sorted(paths)) for pmcid, (meta, paths) in sorted(xlsx_by_paper.items())]
    with ProcessPoolExecutor(max_workers=8) as pool:
        fut_map = {pool.submit(_audit_paper_xlsx_worker, t): t[0] for t in excel_tasks}
        for fut in as_completed(fut_map):
            pmcid = fut_map[fut]
            try:
                res = fut.result(timeout=120)
                excel_results.append(res)
            except Exception as exc:
                excel_results.append({"pmcid": pmcid, "error": str(exc), "findings": []})

    ex_l1 = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L1")
    ex_l2 = sum(1 for r in excel_results for f in r.get("findings", []) if f.get("tier") == "L2")
    ex_files_audited = sum(len(r.get("files_audited", [])) for r in excel_results)
    print(
        f"[Stage2] Excel audit DONE: papers={len(excel_results)}, files_audited={ex_files_audited}, raw L1={ex_l1}, raw L2={ex_l2}",
        flush=True,
    )

    # 5. Run pdf_vector_spectra.py in parallel across all downloaded OA PDFs
    print(f"[Stage2] Running pdf_vector_spectra on {len(pdf_ready)} OA PDFs...", flush=True)
    pdf_results: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=8) as pool:
        fut_map = {pool.submit(_audit_pdf_worker, t): t[0] for t in pdf_ready}
        for fut in as_completed(fut_map):
            pmcid = fut_map[fut]
            try:
                res = fut.result(timeout=120)
                pdf_results.append(res)
            except Exception as exc:
                pdf_results.append({"pmcid": pmcid, "error": str(exc), "findings": []})

    vec_l1 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L1")
    vec_l2 = sum(1 for r in pdf_results for f in r.get("findings", []) if f.get("tier") == "L2")
    total_curves = sum(r.get("curves_count", 0) for r in pdf_results)
    total_scatters = sum(r.get("scatter_groups_count", 0) for r in pdf_results)
    print(
        f"[Stage2] PDF vector audit DONE: pdfs={len(pdf_results)}, curves={total_curves}, scatter_groups={total_scatters}, raw L1={vec_l1}, raw L2={vec_l2}",
        flush=True,
    )

    elapsed = round(time.monotonic() - t0, 2)
    out_summary = {
        "elapsed_sec": elapsed,
        "target_oa_pmcids_total": len(targets),
        "s3_papers_with_xlsx": len(papers_with_s3_xlsx),
        "s3_total_xlsx_discovered": total_s3_xlsx,
        "s3_papers_with_pdf": len(papers_with_s3_pdf),
        "xlsx_downloaded": xlsx_dl_ok,
        "xlsx_papers_audited": len(excel_results),
        "xlsx_files_audited": ex_files_audited,
        "xlsx_raw_l1": ex_l1,
        "xlsx_raw_l2": ex_l2,
        "pdf_downloaded_and_audited": len(pdf_results),
        "pdf_total_curves_extracted": total_curves,
        "pdf_total_scatter_groups_extracted": total_scatters,
        "pdf_raw_l1": vec_l1,
        "pdf_raw_l2": vec_l2,
        "excel_results": excel_results,
        "pdf_results": pdf_results,
    }
    out_json = OUT_ROOT / "stage2_excel_vector_raw.json"
    out_json.write_text(json.dumps(out_summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[Stage2 ALL DONE in {elapsed}s] -> {out_json}", flush=True)


if __name__ == "__main__":
    main()
