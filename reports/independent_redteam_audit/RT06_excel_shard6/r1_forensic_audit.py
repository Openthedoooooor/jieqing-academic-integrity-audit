import concurrent.futures
import json
import math
import os
import re
import subprocess
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict

import numpy as np
import openpyxl
import requests

WORKDIR = os.path.expanduser("~/rt_work/rt06")
API_JSON = os.path.join(WORKDIR, "api_metadata.json")
CLAIMS_JSON = os.path.join(WORKDIR, "claims_extracted.json")
WB_DIR = os.path.join(WORKDIR, "workbooks")
OUT_JSON = os.path.join(WORKDIR, "r1_forensic_results.json")
os.makedirs(WB_DIR, exist_ok=True)

HEADERS = {"User-Agent": "RedTeamScientificIntegrityAudit/1.0 (mailto:audit@example.org)"}
KB_PAIRS = {"12", "23", "34", "45", "56", "67", "78", "89"}
KB_RUNS = ("12345", "23456", "34567", "45678", "56789", "98765", "87654", "76543", "65432", "54321", "1234", "4321")
MAX_DL_BYTES = 60 * 1024 * 1024  # 60 MB cap per file

def build_local_cache_index(art_ids):
    """Quickly find already-cached MOESM xlsx/zip files on R1 matching Shard 6 article IDs."""
    cache = defaultdict(list)
    search_roots = []
    home = os.path.expanduser("~")
    for entry in os.listdir(home):
        if entry.startswith(("audit_", "adv")):
            p = os.path.join(home, entry)
            if os.path.isdir(p):
                search_roots.append(p)
    # Also check common 10T3/6T1 dirs only at shallow depth
    id_set = set(art_ids)
    pat = re.compile(r"41467_(\d{4})_(\d+)_MOESM\d+_ESM\.(xlsx|zip|xls)$", re.I)
    for root_dir in search_roots:
        for r, dirs, files in os.walk(root_dir):
            # skip huge unrelated subdirs
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "node_modules", "images", "pdfs")]
            for fn in files:
                m = pat.search(fn)
                if m:
                    num = m.group(2)
                    if num in id_set:
                        full = os.path.join(r, fn)
                        if full not in cache[num]:
                            cache[num].append(full)
    return cache

def download_file(url, dest_path, timeout=45):
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 1000:
        return True, "cached_dl"
    try:
        with requests.get(url, headers=HEADERS, stream=True, timeout=timeout) as r:
            if r.status_code != 200:
                return False, f"HTTP_{r.status_code}"
            cl = r.headers.get("Content-Length")
            if cl and int(cl) > MAX_DL_BYTES:
                return False, f"TOO_LARGE_{int(cl)//1048576}MB"
            total = 0
            tmp = dest_path + ".part"
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(chunk_size=65536):
                    if chunk:
                        total += len(chunk)
                        if total > MAX_DL_BYTES:
                            f.close()
                            os.remove(tmp)
                            return False, "TOO_LARGE_STREAM"
                        f.write(chunk)
            os.replace(tmp, dest_path)
            return True, "downloaded"
    except Exception as e:
        return False, f"ERR_{type(e).__name__}"

def unpack_zip_workbooks(zip_path, out_dir):
    extracted = []
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            for info in zf.infolist():
                if info.filename.lower().endswith(".xlsx") and not os.path.basename(info.filename).startswith("~$"):
                    if info.file_size > 40 * 1024 * 1024:
                        continue
                    safe_name = os.path.basename(info.filename)
                    target = os.path.join(out_dir, f"zip_{safe_name}")
                    if not os.path.exists(target):
                        with zf.open(info) as src, open(target, "wb") as dst:
                            dst.write(src.read())
                    extracted.append(target)
    except Exception:
        pass
    return extracted

def inspect_ooxml_raw(xlsx_path):
    """Parse raw OOXML XMLs inside xlsx zip for exact formula counts, comments, core props, hidden sheets."""
    meta = {
        "file": os.path.basename(xlsx_path),
        "size_bytes": os.path.getsize(xlsx_path),
        "core": {},
        "sheets": [],
        "workbook_total_formulas": 0,
        "formula_samples": [],
        "suspicious_offset_formulas": [],
        "total_comments": 0,
        "comment_samples": [],
        "valid_ooxml": False,
    }
    try:
        with zipfile.ZipFile(xlsx_path, "r") as zf:
            names = zf.namelist()
            meta["valid_ooxml"] = "xl/workbook.xml" in names
            if not meta["valid_ooxml"]:
                return meta

            # core.xml
            if "docProps/core.xml" in names:
                try:
                    croot = ET.fromstring(zf.read("docProps/core.xml"))
                    for el in croot:
                        tag = el.tag.split("}")[-1]
                        if tag in ("creator", "lastModifiedBy", "created", "modified", "title") and el.text:
                            meta["core"][tag] = el.text.strip()[:120]
                except Exception:
                    pass

            # workbook.xml -> sheet names & state
            wb_xml = zf.read("xl/workbook.xml").decode("utf-8", errors="ignore")
            sheet_entries = []
            for m in re.finditer(r'<sheet\b[^>]*>', wb_xml):
                tag = m.group(0)
                nm = re.search(r'name="([^"]*)"', tag)
                st = re.search(r'state="([^"]*)"', tag)
                sheet_entries.append({
                    "name": nm.group(1) if nm else "",
                    "state": st.group(1) if st else "visible",
                })

            # Count formulas per worksheet XML
            ws_files = sorted(
                [n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)],
                key=lambda x: int(re.search(r"sheet(\d+)", x).group(1))
            )
            total_f = 0
            for idx, wsf in enumerate(ws_files):
                sname = sheet_entries[idx]["name"] if idx < len(sheet_entries) else wsf
                sstate = sheet_entries[idx]["state"] if idx < len(sheet_entries) else "visible"
                try:
                    raw = zf.read(wsf)
                    if len(raw) > 25 * 1024 * 1024:
                        # fast regex count on huge sheet XML
                        txt = raw.decode("utf-8", errors="ignore")
                        fcnt = len(re.findall(r"<f(?:\s|>)", txt))
                    else:
                        txt = raw.decode("utf-8", errors="ignore")
                        fcnt_all = len(re.findall(r"<f(?:\s|>)", txt))
                        fcnt = fcnt_all
                        if fcnt_all > 0:
                            # Linear-time cell scan using XML iterparse (no regex backtracking!)
                            try:
                                import io
                                for _, elem in ET.iterparse(io.BytesIO(raw), events=("end",)):
                                    if elem.tag.endswith("}c") or elem.tag == "c":
                                        coord = elem.attrib.get("r", "")
                                        for ch in elem:
                                            if ch.tag.endswith("}f") or ch.tag == "f":
                                                ftxt = (ch.text or "").strip()
                                                if ftxt:
                                                    if len(meta["formula_samples"]) < 15:
                                                        meta["formula_samples"].append(f"{sname}!{coord}={ftxt[:80]}")
                                                    if re.match(r"^\$?[A-Z]+\$?\d+\s*[+\-*/]\s*\d+(?:\.\d+)?$", ftxt):
                                                        if len(meta["suspicious_offset_formulas"]) < 25:
                                                            meta["suspicious_offset_formulas"].append(f"{sname}!{coord}={ftxt[:80]}")
                                        elem.clear()
                                        if len(meta["formula_samples"]) >= 15 and len(meta["suspicious_offset_formulas"]) >= 25:
                                            break
                            except Exception:
                                pass
                except Exception:
                    fcnt = -1
                total_f += max(0, fcnt)
                meta["sheets"].append({"name": sname, "state": sstate, "formulas": fcnt})
            meta["workbook_total_formulas"] = total_f

            # comments
            cfiles = [n for n in names if re.match(r"xl/comments\d*\.xml$", n)]
            for cf in cfiles:
                try:
                    ctxt = zf.read(cf).decode("utf-8", errors="ignore")
                    txts = re.findall(r"<t[^>]*>(.*?)</t>", ctxt, re.S)
                    cleaned = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip() for t in txts if t.strip()]
                    meta["total_comments"] += len(cleaned)
                    for ct in cleaned[:5]:
                        if len(meta["comment_samples"]) < 10:
                            meta["comment_samples"].append(ct[:150])
                except Exception:
                    pass
    except Exception as e:
        meta["error"] = f"{type(e).__name__}: {e}"
    return meta

def is_trivial_series(vals):
    """Return True if values are all zeros, all identical, or simple arithmetic/wavelength index."""
    if len(vals) < 4:
        return True
    arr = np.array(vals, dtype=float)
    if np.all(~np.isfinite(arr)):
        return True
    if np.std(arr) < 1e-12:
        return True
    if len(set(round(float(x), 8) for x in arr)) <= 2:
        return True
    # simple monotonic integer / fixed-step axis (wavelength, time, row index)
    diffs = np.diff(arr)
    if np.std(diffs) < 1e-9 and abs(np.mean(diffs)) > 0:
        return True
    # all small integers (0..20)
    if np.all(np.abs(arr - np.round(arr)) < 1e-12) and np.max(np.abs(arr)) <= 50:
        return True
    return False

def col_letter(idx):
    s = ""
    n = idx + 1
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def decimal_places_of_float(x):
    if not math.isfinite(x):
        return 0
    s = f"{x:.10f}".rstrip("0")
    if "." in s:
        return len(s.split(".")[1])
    return 0

def scan_sheet_signals(ws, sname, max_rows=5000, max_cols=100):
    """Run independent forensic checks on one openpyxl read_only worksheet."""
    signals = {
        "exact_col_dups": [],
        "const_offset_cols": [],
        "const_ratio_cols": [],
        "midpoints": [],
        "kb_pairs": None,
        "kb_runs": [],
    }
    rows = []
    try:
        for r_idx, row in enumerate(ws.iter_rows(values_only=True)):
            if r_idx >= max_rows:
                break
            rows.append(list(row[:max_cols]))
    except Exception:
        return signals
    if len(rows) < 4:
        return signals

    nrows = len(rows)
    ncols = max((len(r) for r in rows), default=0)
    if ncols < 2:
        return signals

    # Pad rows
    # Extract column numeric vectors and header hints
    col_data = []  # list of dict: {r_idx: float}
    col_hdrs = []
    for c in range(ncols):
        hdrs = []
        for r in range(min(5, nrows)):
            if c < len(rows[r]) and isinstance(rows[r][c], str) and rows[r][c].strip():
                hdrs.append(rows[r][c].strip()[:40])
        col_hdrs.append(" / ".join(hdrs[:2]))
        d = {}
        for r in range(nrows):
            if c < len(rows[r]):
                v = rows[r][c]
                if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                    d[r] = float(v)
        col_data.append(d)

    # 1. Exact duplicate columns, constant additive offset, constant multiplicative ratio
    # Only compare columns with at least 6 numeric entries
    active_cols = [c for c in range(ncols) if len(col_data[c]) >= 6]
    # Limit pairwise comparisons for super-wide sheets
    active_cols = active_cols[:80]

    for i in range(len(active_cols)):
        c1 = active_cols[i]
        d1 = col_data[c1]
        for j in range(i + 1, len(active_cols)):
            c2 = active_cols[j]
            d2 = col_data[c2]
            common = sorted(set(d1.keys()) & set(d2.keys()))
            if len(common) < 6:
                continue
            v1 = np.array([d1[r] for r in common], dtype=float)
            v2 = np.array([d2[r] for r in common], dtype=float)
            if is_trivial_series(v1) or is_trivial_series(v2):
                continue

            # Exact match (allow 1e-12 float eq)
            eq_mask = np.abs(v1 - v2) < 1e-12
            n_eq = int(np.sum(eq_mask))
            if n_eq >= 6 and n_eq / len(common) >= 0.7:
                # verify matched values aren't trivial
                mv = v1[eq_mask]
                if len(set(round(float(x), 6) for x in mv)) >= 4 and not is_trivial_series(mv):
                    dp = max(decimal_places_of_float(float(x)) for x in mv[:20])
                    if dp >= 1 or len(mv) >= 12:
                        if len(signals["exact_col_dups"]) < 8:
                            signals["exact_col_dups"].append({
                                "sheet": sname,
                                "col1": f"{col_letter(c1)} ({col_hdrs[c1]})",
                                "col2": f"{col_letter(c2)} ({col_hdrs[c2]})",
                                "rows": f"R{common[0]+1}:R{common[-1]+1}",
                                "matched": n_eq,
                                "total_common": len(common),
                                "max_dp": dp,
                                "sample": [round(float(x), 8) for x in mv[:4]],
                            })
                        continue

            # Constant additive offset (nonzero)
            diff = v2 - v1
            if np.std(diff) < 1e-6 and abs(float(np.mean(diff))) > 1e-6:
                dp = max(decimal_places_of_float(float(x)) for x in v1[:20])
                if dp >= 2 and len(common) >= 6:
                    if len(signals["const_offset_cols"]) < 8:
                        signals["const_offset_cols"].append({
                            "sheet": sname,
                            "col1": f"{col_letter(c1)} ({col_hdrs[c1]})",
                            "col2": f"{col_letter(c2)} ({col_hdrs[c2]})",
                            "rows": f"R{common[0]+1}:R{common[-1]+1}",
                            "n": len(common),
                            "diff_mean": round(float(np.mean(diff)), 8),
                            "diff_std": float(f"{np.std(diff):.2e}"),
                            "max_dp": dp,
                            "sample_pair": [[round(float(v1[k]), 6), round(float(v2[k]), 6)] for k in range(min(3, len(common)))],
                        })
                    continue

            # Constant multiplicative ratio (nonzero, non-1)
            nz = (np.abs(v1) > 1e-6) & (np.abs(v2) > 1e-6)
            if int(np.sum(nz)) >= 10:
                u1, u2 = v1[nz], v2[nz]
                if not is_trivial_series(u1) and not is_trivial_series(u2):
                    ratios = u2 / u1
                    med = float(np.median(ratios))
                    if abs(med) > 1e-6 and abs(med - 1.0) > 1e-4:
                        rel_std = float(np.std(ratios) / abs(med))
                        if rel_std < 1e-4:
                            corr = float(np.corrcoef(u1, u2)[0, 1])
                            if corr > 0.99999:
                                if len(signals["const_ratio_cols"]) < 8:
                                    signals["const_ratio_cols"].append({
                                        "sheet": sname,
                                        "col1": f"{col_letter(c1)} ({col_hdrs[c1]})",
                                        "col2": f"{col_letter(c2)} ({col_hdrs[c2]})",
                                        "rows": f"R{common[0]+1}:R{common[-1]+1}",
                                        "n": int(np.sum(nz)),
                                        "ratio_med": round(med, 9),
                                        "rel_std": float(f"{rel_std:.2e}"),
                                        "r": round(corr, 10),
                                        "sample_pair": [[round(float(u1[k]), 6), round(float(u2[k]), 6)] for k in range(min(3, len(u1)))],
                                    })

    # 2. Check symmetric midpoints across adjacent 3-column triplets (c, c+1, c+2)
    mid_hits = []
    for r in range(nrows):
        row = rows[r]
        for c in range(len(row) - 2):
            a, b, d = row[c], row[c+1], row[c+2]
            if all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in (a, b, d)):
                fa, fb, fd = float(a), float(b), float(d)
                if fa != fb and fb != fd and fa != fd:
                    if abs(fd - (fa + fb) / 2.0) < 1e-6 and max(decimal_places_of_float(fa), decimal_places_of_float(fb)) >= 2:
                        if decimal_places_of_float(fd) > max(decimal_places_of_float(fa), decimal_places_of_float(fb)):
                            mid_hits.append(f"{sname}!{col_letter(c)}{r+1}:{col_letter(c+2)}{r+1} [{fa},{fb},{fd}]")
    if len(mid_hits) >= 2:
        signals["midpoints"] = mid_hits[:10]

    # 3. Check keyboard ascending 2-decimal pairs (.12, .23, ..., .89) and literal runs
    kb_total = 0
    kb_match = 0
    kb_runs = []
    for r in range(nrows):
        for c in range(len(rows[r])):
            v = rows[r][c]
            if isinstance(v, float) and math.isfinite(v):
                s = f"{abs(v):.8f}".rstrip("0")
                if "." in s:
                    dec = s.split(".")[1]
                    if len(dec) == 2:
                        kb_total += 1
                        if dec in KB_PAIRS:
                            kb_match += 1
                    if len(dec) >= 4 and any(kr in dec for kr in KB_RUNS):
                        if len(kb_runs) < 10:
                            kb_runs.append(f"{sname}!{col_letter(c)}{r+1}={v}")
    if kb_total >= 20 and kb_match / kb_total >= 0.25:
        # Binomial upper-tail approximation (exact for small n)
        p0 = 0.08
        if kb_total <= 500:
            p_val = sum(
                math.comb(kb_total, k) * (p0 ** k) * ((1 - p0) ** (kb_total - k))
                for k in range(kb_match, kb_total + 1)
            )
        else:
            mu = kb_total * p0
            sd = math.sqrt(kb_total * p0 * (1 - p0))
            z = (kb_match - mu) / sd
            p_val = 0.5 * math.erfc(z / math.sqrt(2))
        if p_val < 1e-6:
            signals["kb_pairs"] = {
                "sheet": sname,
                "matched": kb_match,
                "total_2dp": kb_total,
                "rate": round(kb_match / kb_total, 4),
                "p_val": float(f"{p_val:.3e}"),
            }
    if kb_runs:
        signals["kb_runs"] = kb_runs

    return signals

def audit_one_paper(entry, api, claim, cache_idx):
    doi = entry["doi"]
    art = doi.split("s41467-")[1] if "s41467-" in doi else doi
    num = art.split("-")[1] if "-" in art else art
    pdir = os.path.join(WB_DIR, art)
    os.makedirs(pdir, exist_ok=True)

    # 1. Gather workbooks from R1 cache first
    local_files = list(cache_idx.get(num, []))
    xlsx_paths = []
    dl_log = []

    for lf in local_files:
        if lf.lower().endswith(".xlsx"):
            xlsx_paths.append(lf)
            dl_log.append(f"CACHED:{os.path.basename(lf)}")
        elif lf.lower().endswith(".zip"):
            ex = unpack_zip_workbooks(lf, pdir)
            xlsx_paths.extend(ex)
            dl_log.append(f"CACHED_ZIP:{os.path.basename(lf)}->{len(ex)}xlsx")

    # 2. Download missing OA Source Data from Nature static-content
    esm_urls = list(api.get("all_esm_xlsx", []))
    if not esm_urls:
        for sl in api.get("sd_links", []):
            u = sl.get("url", "")
            if u.lower().split("?")[0].endswith((".xlsx", ".zip", ".xls")) and u not in esm_urls:
                esm_urls.append(u)
    moesm_hints = set(x.lower() for x in (claim.get("moesm_refs") or []))
    # Only download if we don't already have matching cached workbooks, or download hinted MOESM files
    cached_basenames = {os.path.basename(p).lower() for p in xlsx_paths}
    cached_zip_names = {os.path.basename(p).lower() for p in local_files if p.lower().endswith(".zip")}

    to_dl = []
    for u in esm_urls:
        bn = os.path.basename(u.split("?")[0]).lower()
        if bn in cached_basenames or bn in cached_zip_names:
            continue
        if moesm_hints:
            if bn in moesm_hints or "source data" in bn:
                to_dl.append(u)
        else:
            to_dl.append(u)
    # If hints didn't match anything and we have no cached workbooks, download up to 4 esm_urls
    if not to_dl and not xlsx_paths and esm_urls:
        to_dl = esm_urls[:4]

    for u in to_dl[:6]:
        bn = os.path.basename(u.split("?")[0])
        dest = os.path.join(pdir, bn)
        ok, status = download_file(u, dest)
        dl_log.append(f"{status}:{bn}")
        if ok:
            if bn.lower().endswith(".xlsx"):
                xlsx_paths.append(dest)
            elif bn.lower().endswith(".zip"):
                ex = unpack_zip_workbooks(dest, pdir)
                xlsx_paths.extend(ex)
                dl_log.append(f"UNZIP:{bn}->{len(ex)}xlsx")

    # Deduplicate by basename+size
    seen = set()
    uniq_xlsx = []
    for p in xlsx_paths:
        try:
            k = (os.path.basename(p), os.path.getsize(p))
            if k not in seen:
                seen.add(k)
                uniq_xlsx.append(p)
        except Exception:
            pass

    wb_reports = []
    for xp in uniq_xlsx[:8]:
        ooxml = inspect_ooxml_raw(xp)
        agg_signals = {
            "exact_col_dups": [],
            "const_offset_cols": [],
            "const_ratio_cols": [],
            "midpoints": [],
            "kb_pairs": [],
            "kb_runs": [],
        }
        if ooxml["valid_ooxml"] and ooxml["size_bytes"] < 25 * 1024 * 1024:
            try:
                wb = openpyxl.load_workbook(xp, data_only=True, read_only=True)
                for sname in wb.sheetnames[:30]:
                    ws = wb[sname]
                    sig = scan_sheet_signals(ws, sname)
                    for k in ("exact_col_dups", "const_offset_cols", "const_ratio_cols"):
                        agg_signals[k].extend(sig[k])
                    agg_signals["midpoints"].extend(sig["midpoints"])
                    if sig["kb_pairs"]:
                        agg_signals["kb_pairs"].append(sig["kb_pairs"])
                    agg_signals["kb_runs"].extend(sig["kb_runs"])
                wb.close()
            except Exception as e:
                ooxml["scan_error"] = f"{type(e).__name__}: {e}"
        # trim signal lists
        for k in ("exact_col_dups", "const_offset_cols", "const_ratio_cols"):
            agg_signals[k] = agg_signals[k][:8]
        agg_signals["midpoints"] = agg_signals["midpoints"][:8]
        agg_signals["kb_runs"] = agg_signals["kb_runs"][:8]
        wb_reports.append({
            "ooxml": ooxml,
            "signals": agg_signals,
        })

    return {
        "doi": doi,
        "art": art,
        "n_cached_found": len(local_files),
        "n_xlsx_audited": len(wb_reports),
        "dl_log": dl_log,
        "workbooks": wb_reports,
    }

def main():
    with open(os.path.join(WORKDIR, "manifest.json"), "r", encoding="utf-8") as f:
        manifest = json.load(f)
    with open(API_JSON, "r", encoding="utf-8") as f:
        api_map = json.load(f)
    with open(CLAIMS_JSON, "r", encoding="utf-8") as f:
        claims_map = json.load(f)

    art_ids = [m["doi"].split("s41467-")[1].split("-")[1] for m in manifest]
    print(f"Scanning R1 local caches for {len(art_ids)} article IDs...")
    cache_idx = build_local_cache_index(art_ids)
    print(f"Found local cached files for {len(cache_idx)}/{len(art_ids)} DOIs.")

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {
            ex.submit(
                audit_one_paper,
                m,
                api_map.get(m["doi"], {}),
                claims_map.get(m["doi"], {}),
                cache_idx,
            ): m["doi"]
            for m in manifest
        }
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            doi = futs[fut]
            try:
                results[doi] = fut.result()
            except Exception as e:
                results[doi] = {"doi": doi, "error": str(e)}
            done += 1
            res = results[doi]
            if done % 5 == 0 or done == len(manifest):
                print(f"Progress {done}/{len(manifest)} (last={doi.split('s41467-')[1]} xlsx={res.get('n_xlsx_audited',0)})")

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)

    n_wb = sum(1 for v in results.values() if v.get("n_xlsx_audited", 0) > 0)
    n_sig = sum(
        1 for v in results.values()
        if any(
            any(wb.get("signals", {}).get(k) for k in ("exact_col_dups", "const_offset_cols", "const_ratio_cols", "midpoints", "kb_pairs", "kb_runs"))
            or wb.get("ooxml", {}).get("suspicious_offset_formulas")
            for wb in v.get("workbooks", [])
        )
    )
    print(f"DONE. Papers with audited xlsx: {n_wb}/{len(manifest)}. Papers with independent automated signal hit: {n_sig}/{len(manifest)}")

if __name__ == "__main__":
    main()
