#!/usr/bin/env python3
"""
Cluster C144 — Script 4: Publisher OA Source Data Excel Harvester for C109 Ring-1 Hubs
Specifically targets Springer Nature / BMC / Nature Portfolio (10.1038/*, 10.1186/*)
papers where EuropePMC supplementaryFiles ZIP omits publisher-hosted MOESM*_ESM.xlsx files
(crucial for Shanghai Sixth Wei Jia / Xiaojiao Zheng and Nanchang Univ Shaoping Nie!).
"""
import concurrent.futures
import json
import re
import time
from pathlib import Path

import openpyxl
import requests
import numpy as np
import math

WORK = Path.home() / "audit_C144"
DL_DIR = WORK / "c109_r1_nature_sd"
DL_DIR.mkdir(parents=True, exist_ok=True)
EX_PATH = WORK / "exclusion.json"
OUT_JSON = WORK / "c109_ring1_nature_results.json"

HDR = {"User-Agent": "Mozilla/5.0 (compatible; ScientificIntegrityAudit/1.0)"}
MAX_THREADS = 4

ex_data = json.loads(EX_PATH.read_text(encoding="utf-8")) if EX_PATH.exists() else {"pmids": [], "dois": [], "pmcids": []}
EX_PMIDS = set(ex_data.get("pmids", []))
EX_DOIS = set(d.lower() for d in ex_data.get("dois", []))
SEED_PMIDS = {"37636040", "41145761", "35440584", "38007572"}

HUBS = [
    ("C109_R1_SJTU6_JiaZheng", '(("Wei Jia" OR "Xiaojiao Zheng") AND ("Sixth People" OR "Hong Kong Baptist University")) AND OPEN_ACCESS:Y AND (PUBLISHER:"Springer" OR PUBLISHER:"Nature")'),
    ("C109_R1_NCU_ShaopingNie", '(("Shaoping Nie" OR "Shao-Ping Nie") AND "Nanchang University") AND OPEN_ACCESS:Y AND (PUBLISHER:"Springer" OR PUBLISHER:"Nature")'),
    ("C109_R1_ZJCH_ChengDu", '(("Xiangdong Cheng" OR "Lingbin Du") AND "Zhejiang Cancer Hospital") AND OPEN_ACCESS:Y AND (PUBLISHER:"Springer" OR PUBLISHER:"Nature")'),
]

XLSX_URL_RE = re.compile(r'https://static-content\.springer\.com/esm/[^"\'>\s]+\.xlsx?', re.I)

def search_epmc(query):
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    out = []
    cursor = "*"
    for _ in range(3):
        try:
            r = requests.get(url, params={"query": query, "format": "json", "pageSize": 100, "resultType": "core", "cursorMark": cursor}, timeout=25, headers=HDR)
            if r.status_code != 200:
                break
            d = r.json()
            batch = d.get("resultList", {}).get("result", [])
            if not batch:
                break
            out.extend(batch)
            nxt = d.get("nextCursorMark")
            if not nxt or nxt == cursor:
                break
            cursor = nxt
        except Exception:
            break
    return out

def count_dp(val):
    if val is None or isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        return 0
    s = f"{val:.12g}"
    if "e" in s.lower():
        return 6
    if "." in s:
        return len(s.split(".")[1].rstrip("0"))
    return 0

def scan_xlsx(path):
    anoms = []
    try:
        wb_v = openpyxl.load_workbook(path, data_only=True, read_only=True)
        wb_f = openpyxl.load_workbook(path, data_only=False, read_only=True)
        for sn in wb_v.sheetnames[:35]:
            ws_v = wb_v[sn]
            ws_f = wb_f[sn]
            vals, frms = [], []
            for ri, row in enumerate(ws_v.iter_rows(values_only=True)):
                if ri >= 400: break
                vals.append(list(row[:60]))
            for ri, row in enumerate(ws_f.iter_rows(values_only=True)):
                if ri >= 400: break
                frms.append(list(row[:60]))
            nr = len(vals)
            nc = max((len(r) for r in vals), default=0)
            if nr < 3 or nc < 2: continue
            num = np.full((nr, nc), np.nan)
            has_f = np.zeros((nr, nc), dtype=bool)
            dp = np.zeros((nr, nc), dtype=np.int16)
            for r in range(nr):
                for c in range(len(vals[r])):
                    v = vals[r][c]
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                        num[r, c] = float(v)
                        dp[r, c] = count_dp(v)
                    if r < len(frms) and c < len(frms[r]) and isinstance(frms[r][c], str) and frms[r][c].startswith("="):
                        has_f[r, c] = True
            # Check exact col clones & constant non-zero offsets & midpoints (<f>==0)
            hdr = [str(x)[:20] if x is not None else "" for x in (vals[0] if vals else [])]
            acols = [c for c in range(nc) if np.sum(~np.isnan(num[:, c])) >= 4 and np.nanstd(num[:, c]) > 1e-6]
            for i in range(len(acols)):
                c1 = acols[i]
                for j in range(i + 1, len(acols)):
                    c2 = acols[j]
                    m = (~np.isnan(num[:, c1])) & (~np.isnan(num[:, c2])) & (~has_f[:, c1]) & (~has_f[:, c2])
                    if np.sum(m) < 4: continue
                    idxs = np.where(m)[0]
                    diffs = num[idxs, c2] - num[idxs, c1]
                    mdp = int(np.max(np.maximum(dp[idxs, c1], dp[idxs, c2])))
                    ex_m = np.abs(diffs) < 1e-9
                    if np.sum(ex_m) >= 4 and mdp >= 3:
                        ei = idxs[ex_m]
                        if len(set(np.round(num[ei, c1], 6))) >= 3:
                            anoms.append({
                                "detector": "EXACT_COL_CLONE", "wb": path.name, "sheet": sn,
                                "c1": f"{c1+1}:{hdr[c1] if c1<len(hdr) else ''}",
                                "c2": f"{c2+1}:{hdr[c2] if c2<len(hdr) else ''}",
                                "n": int(len(ei)), "max_dp": mdp,
                                "sample": [float(x) for x in num[ei[:4], c1]],
                            })
                    else:
                        nz = np.abs(diffs) > 1e-9
                        if np.sum(nz) >= 5:
                            rd = np.round(diffs[nz], 6)
                            uv, uc = np.unique(rd, return_counts=True)
                            bk = int(np.argmax(uc))
                            if uc[bk] >= 5 and mdp >= 2 and uc[bk] / len(rd) >= 0.45:
                                off = float(uv[bk])
                                oi = idxs[np.abs(diffs - off) < 1e-6]
                                if len(set(np.round(num[oi, c1], 6))) >= 4:
                                    anoms.append({
                                        "detector": "CONST_OFFSET_COL", "wb": path.name, "sheet": sn,
                                        "c1": f"{c1+1}:{hdr[c1] if c1<len(hdr) else ''}",
                                        "c2": f"{c2+1}:{hdr[c2] if c2<len(hdr) else ''}",
                                        "offset": off, "n": int(uc[bk]), "max_dp": mdp,
                                        "sample_a": [float(x) for x in num[oi[:4], c1]],
                                        "sample_b": [float(x) for x in num[oi[:4], c2]],
                                    })
            # Midpoint check
            if 3 <= len(acols) <= 30:
                for i in range(len(acols)):
                    cm = acols[i]
                    for j in range(max(0, i-4), min(len(acols), i+5)):
                        if j == i: continue
                        c1 = acols[j]
                        for k in range(j+1, min(len(acols), i+5)):
                            if k == i: continue
                            c2 = acols[k]
                            m = (~np.isnan(num[:, cm])) & (~np.isnan(num[:, c1])) & (~np.isnan(num[:, c2])) & (~has_f[:, cm])
                            if np.sum(m) < 5: continue
                            idxs = np.where(m)[0]
                            nt = np.abs(num[idxs, c1] - num[idxs, c2]) > 1e-4
                            hit = (np.abs(num[idxs, cm] - 0.5*(num[idxs, c1] + num[idxs, c2])) < 1e-7) & nt
                            if np.sum(hit) >= 5:
                                hi = idxs[hit]
                                mdp = int(np.max(dp[hi, cm]))
                                if mdp >= 3:
                                    anoms.append({
                                        "detector": "EXACT_MIDPOINT_COL", "wb": path.name, "sheet": sn,
                                        "c_mid": cm+1, "c1": c1+1, "c2": c2+1,
                                        "n": int(len(hi)), "max_dp": mdp,
                                        "sample": [[float(num[r,c1]), float(num[r,c2]), float(num[r,cm])] for r in hi[:3]]
                                    })
        wb_v.close()
        wb_f.close()
    except Exception:
        pass
    return anoms

def process_paper(hub_id, item):
    pmid = str(item.get("pmid", ""))
    doi = str(item.get("doi", "")).lower()
    if not doi or pmid in SEED_PMIDS or pmid in EX_PMIDS or doi in EX_DOIS:
        return None
    if not (doi.startswith("10.1038/") or doi.startswith("10.1186/")):
        return None
    try:
        r = requests.get(f"https://doi.org/{doi}", timeout=18, headers=HDR, allow_redirects=True)
        if r.status_code != 200:
            return {"hub_id": hub_id, "pmid": pmid, "doi": doi, "wbs": 0, "anoms": []}
        urls = sorted(set(XLSX_URL_RE.findall(r.text)))[:10]
    except Exception:
        return {"hub_id": hub_id, "pmid": pmid, "doi": doi, "wbs": 0, "anoms": []}

    pdir = DL_DIR / hub_id / pmid
    pdir.mkdir(parents=True, exist_ok=True)
    wbs = 0
    anoms = []
    for u in urls:
        if not u.lower().endswith(".xlsx"):
            continue
        fname = u.split("/")[-1][:80]
        fp = pdir / fname
        try:
            if not fp.exists():
                rr = requests.get(u, timeout=20, headers=HDR)
                if rr.status_code == 200 and rr.content[:4] == b"PK\x03\x04" and len(rr.content) < 30 * 1024 * 1024:
                    fp.write_bytes(rr.content)
                else:
                    continue
            wbs += 1
            anoms.extend(scan_xlsx(fp))
        except Exception:
            continue
    return {
        "hub_id": hub_id, "pmid": pmid, "pmcid": item.get("pmcid", ""), "doi": doi,
        "pub_year": item.get("pubYear"), "journal": item.get("journalTitle"),
        "wbs": wbs, "anoms": anoms
    }

def main():
    summary = {}
    hits = []
    for hub_id, q in HUBS:
        raw = search_epmc(q)
        print(f"[{hub_id}] Springer/Nature OA hits={len(raw)}")
        res = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as ex:
            futs = [ex.submit(process_paper, hub_id, it) for it in raw]
            for fut in concurrent.futures.as_completed(futs):
                try:
                    x = fut.result()
                    if x: res.append(x)
                except Exception:
                    pass
        n_xl = sum(1 for x in res if x["wbs"] > 0)
        n_wb = sum(x["wbs"] for x in res)
        n_an = sum(1 for x in res if x["anoms"])
        summary[hub_id] = {"nature_oa_checked": len(res), "excel_papers": n_xl, "workbooks": n_wb, "anom_papers": n_an}
        print(f"[{hub_id}] DONE: {summary[hub_id]}")
        for x in res:
            if x["anoms"]:
                hits.append(x)
    OUT_JSON.write_text(json.dumps({"summary": summary, "hits": hits}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("=== NATURE SD HARVEST DONE ===")

if __name__ == "__main__":
    main()
