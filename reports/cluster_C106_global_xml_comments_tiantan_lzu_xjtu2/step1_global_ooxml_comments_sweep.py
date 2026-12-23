#!/usr/bin/env python3
"""
Cluster C106 — ARM 1: Historic Global R2 OOXML Comments / Threaded-Comments / Revision-Log Retro-Sweep.
Scans ALL .xlsx / .xlsm workbooks across /home/auditor/10T3/paper_audit/ using pure zipfile central-directory
inspection (ultra-fast, <= 12 workers, nice=10) to extract EVERY:
  - xl/comments*.xml
  - xl/threadedComments/*.xml
  - xl/revisions/*.xml (and xl/revisionHeaders.xml / revisionLog*.xml)
  - docProps/core.xml & docProps/app.xml metadata for all files with comments/revisions
Also checks ALL prior cluster hit CSVs to distinguish:
  (A) Brand-new unflagged papers vs
  (B) Already-flagged L1/L2 hits gaining a NEW smoking-gun comment upgrade!
"""
import csv
import hashlib
import json
import os
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
try:
    os.nice(10)
except Exception:
    pass

ROOT = Path("/home/auditor/10T3/paper_audit")
OUT = ROOT / "cluster_C106_global_xml_comments_tiantan_lzu_xjtu2"
OUT.mkdir(parents=True, exist_ok=True)

# High-signal smoking-gun keywords (Chinese & English)
HIGH_RISK_RE = re.compile(
    r"(合成|教学|模拟|假数据|造假|伪造|编造|编的|凑|微调|手动改|改一下|改了|修改了|调一下|调大|调小|补一下|补数据|补齐|"
    r"显著性|不显著|卡线|造的|删掉|删除|剔除|替换|拷贝|复制|粘贴|重算|p_fdr|p_perm|benjamini|"
    r"\bsynthetic\b|\bfake\b|\bdummy\b|\bmock\b|\bfabricat|\bmanipulat|\bforged\b|\bcheat|"
    r"\btweak|\badjusted\s+manually|\bmanual\s+adjust|\bchatgpt\b|\bclaude\b|\bdeepseek\b|\bgpt-?[345o]|\bllm\b|"
    r"\bai[- ]?generated|\bnot\s+real|\bfor\s+teaching|\bshould\s+not\s+be\s+used|\bplaceholder|\breplace\s+with|\bmake\s+significant)",
    re.I,
)
MEDIUM_RISK_RE = re.compile(
    r"(假|编|改|调|补|删|显著|异常|错误|问题|待定|核对|确认|审稿|回复|reviewer|revision|check|verify|error|wrong|outlier|remove|exclude|missing|note|todo|fix|change|modify|copy|paste|duplicate|ai\b)",
    re.I,
)

def strip_ns(tag):
    return tag.split("}")[-1] if isinstance(tag, str) else ""

def parse_core_app(zf):
    meta = {}
    for p in ("docProps/core.xml", "docProps/app.xml"):
        if p in zf.namelist():
            try:
                root = ET.fromstring(zf.read(p))
                for el in root.iter():
                    t = strip_ns(el.tag)
                    if t in ("creator", "lastModifiedBy", "created", "modified", "Application", "title", "subject", "description") and el.text:
                        meta[t] = el.text.strip()[:120]
            except Exception:
                pass
    return meta

def parse_comments_xml(raw_bytes):
    out = []
    try:
        root = ET.fromstring(raw_bytes)
        authors = []
        for el in root.iter():
            if strip_ns(el.tag) == "author":
                authors.append((el.text or "").strip())
        for el in root.iter():
            if strip_ns(el.tag) == "comment":
                ref = el.attrib.get("ref", "")
                aid = el.attrib.get("authorId", "")
                au = authors[int(aid)] if aid.isdigit() and int(aid) < len(authors) else aid
                txt = "".join(t.text or "" for t in el.iter() if strip_ns(t.tag) == "t")
                txt = re.sub(r"\s+", " ", txt).strip()
                # Strip Microsoft boilerplate wrapper for threaded comments
                txt_clean = re.sub(
                    r"\[Threaded comment\]\s*Your version of Excel allows you to read this threaded comment;.*?Learn more: https://go\.microsoft\.com/fwlink/\?linkid=\d+\s*Comment:\s*",
                    "", txt, flags=re.I
                ).strip()
                if txt_clean:
                    out.append({"ref": ref, "author": au[:60], "text": txt_clean[:1200]})
    except Exception:
        pass
    return out

def parse_threaded_xml(raw_bytes):
    out = []
    try:
        root = ET.fromstring(raw_bytes)
        for el in root.iter():
            if strip_ns(el.tag) == "threadedComment":
                ref = el.attrib.get("ref", "")
                dt = el.attrib.get("dT", "")
                txt = "".join(t.text or "" for t in el.iter() if strip_ns(t.tag) == "text")
                txt = re.sub(r"\s+", " ", txt).strip()
                if txt:
                    out.append({"ref": ref, "dt": dt[:30], "text": txt[:1200]})
    except Exception:
        pass
    return out

def parse_revision_xml(raw_bytes, name):
    out = []
    try:
        root = ET.fromstring(raw_bytes)
        # Count revision actions (rcc = cell change, rrc = row/col insert/del, rdn = defined name, etc.)
        tags = Counter(strip_ns(el.tag) for el in root.iter())
        rcc_samples = []
        for el in root.iter():
            if strip_ns(el.tag) == "rcc":
                r_ref = ""
                old_v = ""
                new_v = ""
                for ch in el:
                    ct = strip_ns(ch.tag)
                    if ct == "oc":
                        r_ref = ch.attrib.get("r", r_ref)
                        old_v = "".join(ch.itertext()).strip()[:60]
                    elif ct == "nc":
                        r_ref = ch.attrib.get("r", r_ref)
                        new_v = "".join(ch.itertext()).strip()[:60]
                if old_v or new_v:
                    rcc_samples.append(f"{r_ref}:{old_v}->{new_v}")
                if len(rcc_samples) >= 8:
                    break
        if tags.get("rcc", 0) or tags.get("rrc", 0) or tags.get("header", 0):
            out.append({
                "file": name,
                "counts": {k: v for k, v in tags.items() if k in ("rcc", "rrc", "rcft", "rcmt", "header", "sheetIdMap")},
                "samples": rcc_samples,
            })
    except Exception:
        pass
    return out

def inspect_one_workbook(path_str):
    p = Path(path_str)
    try:
        sz = p.stat().st_size
        if sz < 512 or sz > 250 * 1024 * 1024:
            return None
        with zipfile.ZipFile(p) as zf:
            names = zf.namelist()
            comment_files = [n for n in names if re.match(r"^xl/comments\d*\.xml$", n, re.I)]
            threaded_files = [n for n in names if n.lower().startswith("xl/threadedcomments/") and n.lower().endswith(".xml")]
            rev_files = [n for n in names if "revision" in n.lower() and n.lower().endswith(".xml")]
            if not comment_files and not threaded_files and not rev_files:
                return None

            meta = parse_core_app(zf)
            comments = []
            for cf in comment_files:
                for c in parse_comments_xml(zf.read(cf)):
                    c["xml"] = cf
                    comments.append(c)
            threaded = []
            for tf in threaded_files:
                for t in parse_threaded_xml(zf.read(tf)):
                    t["xml"] = tf
                    threaded.append(t)
            revisions = []
            for rf in rev_files:
                revisions.extend(parse_revision_xml(zf.read(rf), rf))

            if not comments and not threaded and not revisions:
                return None

            all_txt = " | ".join([c["text"] for c in comments] + [t["text"] for t in threaded])
            hi_matches = sorted({m.group(0) for m in HIGH_RISK_RE.finditer(all_txt)})
            med_matches = sorted({m.group(0) for m in MEDIUM_RISK_RE.finditer(all_txt)})
            has_cjk = bool(re.search(r"[\u4e00-\u9fff]", all_txt))

            # SHA-256 for exact deduplication across clusters
            sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
            return {
                "path": path_str,
                "sha16": sha,
                "size": sz,
                "meta": meta,
                "n_comments": len(comments),
                "n_threaded": len(threaded),
                "n_revisions": len(revisions),
                "has_cjk": has_cjk,
                "hi_keywords": hi_matches,
                "med_keywords": med_matches,
                "comments": comments[:40],
                "threaded": threaded[:40],
                "revisions": revisions[:10],
            }
    except Exception:
        return None

def extract_paper_id(path_str):
    rel = path_str.replace(str(ROOT) + "/", "")
    parts = rel.split("/")
    cluster = parts[0] if parts else ""
    pmc = ""
    pmid = ""
    doi_hint = ""
    m = re.search(r"(PMC\d{5,})", path_str, re.I)
    if m: pmc = m.group(1).upper()
    m2 = re.search(r"PMID[_-]?(\d{6,9})", path_str, re.I)
    if m2: pmid = m2.group(1)
    # Nature filename pattern: 41467_2025_67214_MOESM... -> 10.1038/s41467-025-67214
    m3 = re.search(r"(\d{5})_(\d{4})_(\d+)_MOESM", Path(path_str).name)
    if m3:
        doi_hint = f"10.1038/s{m3.group(1)}-{m3.group(2)[2:]}-{m3.group(3)}"
    return cluster, pmc, pmid, doi_hint

def main():
    t0 = time.time()
    print(f"[ARM1-GLOBAL] Indexing all .xlsx/.xlsm workbooks under {ROOT}...", flush=True)
    all_files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        # Prune venvs, __pycache__, .git, node_modules
        dirnames[:] = [d for d in dirnames if d not in ("venv", ".venv", "__pycache__", ".git", "node_modules") and not d.startswith(".")]
        for fn in filenames:
            if fn.startswith("._") or fn.startswith("~$"):
                continue
            low = fn.lower()
            if low.endswith(".xlsx") or low.endswith(".xlsm"):
                all_files.append(os.path.join(dirpath, fn))
    print(f"[ARM1-GLOBAL] Found {len(all_files)} .xlsx/.xlsm workbooks in {time.time()-t0:.1f}s. Scanning with 12 workers...", flush=True)

    hits = []
    done = 0
    with ProcessPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(inspect_one_workbook, fp) for fp in all_files]
        for fut in as_completed(futs):
            done += 1
            res = fut.result()
            if res is not None:
                hits.append(res)
            if done % 5000 == 0 or done == len(all_files):
                print(f"  Scanned {done}/{len(all_files)} ({time.time()-t0:.1f}s) | workbooks_with_comments_or_revs={len(hits)}", flush=True)

    # Deduplicate identical workbooks by sha16 while preserving all cluster occurrences
    by_sha = defaultdict(list)
    for h in hits:
        cluster, pmc, pmid, doi_hint = extract_paper_id(h["path"])
        h["cluster"] = cluster
        h["pmcid"] = pmc
        h["pmid"] = pmid
        h["doi_hint"] = doi_hint
        by_sha[h["sha16"]].append(h)

    unique_hits = []
    for sha, grp in by_sha.items():
        rep = dict(grp[0])
        rep["all_clusters"] = sorted({g["cluster"] for g in grp})
        rep["all_paths"] = [g["path"] for g in grp]
        # Prefer a record that has a PMCID if any copy has one
        for g in grp:
            if g["pmcid"] and not rep["pmcid"]:
                rep["pmcid"] = g["pmcid"]
            if g["pmid"] and not rep["pmid"]:
                rep["pmid"] = g["pmid"]
        unique_hits.append(rep)

    # Load all prior flagged hit IDs across C1-C105 so we know what is ALREADY flagged vs BRAND-NEW!
    prior_flagged_pmcs = set()
    prior_flagged_pmids = set()
    prior_flagged_dois = set()
    for csvp in ROOT.glob("cluster_C*/*hit*.csv"):
        if "cluster_C106" in str(csvp):
            continue
        try:
            txt = csvp.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(r"PMC\d{5,}", txt, re.I):
                prior_flagged_pmcs.add(m.upper())
            for m in re.findall(r"10\.\d{4,9}/[^\s,;\"']+", txt):
                prior_flagged_dois.add(m.lower().rstrip(".)]"))
            for m in re.findall(r"PMID[_:]?(\d{6,9})", txt, re.I):
                prior_flagged_pmids.add(m)
        except Exception:
            pass

    for u in unique_hits:
        u["already_flagged_prior"] = bool(
            (u["pmcid"] and u["pmcid"] in prior_flagged_pmcs)
            or (u["pmid"] and u["pmid"] in prior_flagged_pmids)
        )

    # Sort by priority: hi_keywords desc, has_cjk desc, n_revisions desc, n_threaded desc, n_comments desc
    unique_hits.sort(key=lambda x: (len(x["hi_keywords"]), int(x["has_cjk"]), x["n_revisions"], x["n_threaded"], x["n_comments"]), reverse=True)

    out_data = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "elapsed_sec": round(time.time() - t0, 1),
        "total_workbooks_scanned": len(all_files),
        "raw_workbooks_with_comments_or_revisions": len(hits),
        "unique_workbooks_with_comments_or_revisions": len(unique_hits),
        "unique_with_hi_keywords": sum(1 for u in unique_hits if u["hi_keywords"]),
        "unique_with_cjk_comments": sum(1 for u in unique_hits if u["has_cjk"]),
        "unique_with_revisions": sum(1 for u in unique_hits if u["n_revisions"] > 0),
        "unique_with_threaded": sum(1 for u in unique_hits if u["n_threaded"] > 0),
        "entries": unique_hits,
    }
    (OUT / "global_comments_raw.json").write_text(json.dumps(out_data, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n=== ARM 1 GLOBAL OOXML RETRO-SWEEP COMPLETE in {time.time()-t0:.1f}s ===", flush=True)
    print(f"  Total .xlsx/.xlsm scanned      : {len(all_files)}", flush=True)
    print(f"  Unique w/ comments or revisions: {len(unique_hits)} (raw copies={len(hits)})", flush=True)
    print(f"  Unique w/ HIGH-RISK keywords   : {out_data['unique_with_hi_keywords']}", flush=True)
    print(f"  Unique w/ CJK (Chinese) text   : {out_data['unique_with_cjk_comments']}", flush=True)
    print(f"  Unique w/ revision logs        : {out_data['unique_with_revisions']}", flush=True)
    print(f"  Unique w/ threaded comments    : {out_data['unique_with_threaded']}", flush=True)

    print("\n--- TOP 60 HIGH-PRIORITY / CJK / THREADED / REVISION WORKBOOKS ---", flush=True)
    for idx, u in enumerate(unique_hits[:60], 1):
        fn = Path(u["path"]).name
        sample_c = ""
        if u["comments"]:
            sample_c = f"[{u['comments'][0]['ref']}] {u['comments'][0]['text'][:140]}"
        elif u["threaded"]:
            sample_c = f"[{u['threaded'][0]['ref']}] {u['threaded'][0]['text'][:140]}"
        elif u["revisions"]:
            sample_c = f"REV:{u['revisions'][0]}"
        print(f"  {idx:02d}. [{','.join(u['all_clusters'][:2])}] {u['pmcid'] or u['pmid'] or fn[:22]:15s} | prior={str(u['already_flagged_prior']):5s} | hi={u['hi_keywords'][:4]} | cjk={u['has_cjk']} | c={u['n_comments']},th={u['n_threaded']},rv={u['n_revisions']} | {sample_c}", flush=True)

if __name__ == "__main__":
    main()
