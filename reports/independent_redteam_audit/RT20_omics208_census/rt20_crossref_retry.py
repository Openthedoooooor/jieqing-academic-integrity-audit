#!/usr/bin/env python3
import json, os, re, ssl, time, urllib.error, urllib.parse, urllib.request

WORKDIR = os.path.expanduser("~/rt_work/rt20")
IN_PATH = os.path.join(WORKDIR, "rt20_live_results.json")
OUT_PATH = os.path.join(WORKDIR, "rt20_crossref_retry.json")
UA = "RT20-IndependentAudit/1.0 (mailto:rt20-audit@research-verify.org)"
CTX = ssl.create_default_context()

def fetch_cr(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                time.sleep(2.5 * (attempt + 1))
                continue
            return e.code, ""
        except Exception:
            if attempt < 3:
                time.sleep(1.5 * (attempt + 1))
                continue
            return None, ""
    return None, ""

with open(IN_PATH, encoding="utf-8") as f:
    res = json.load(f)

retry_dois = [d for d, v in res["crossref"].items() if v["notice_flag"] == "HTTP_429"]
print(f"Retrying {len(retry_dois)} Crossref HTTP_429 DOIs politely...", flush=True)
out = {}
for i, doi in enumerate(retry_dois, 1):
    time.sleep(0.35)
    st, body = fetch_cr(doi)
    rec = {"doi": doi, "http": st, "notice_flag": f"HTTP_{st}" if st != 200 else "CLEAN", "title": None, "updated_by": [], "relation": {}}
    if st == 200:
        msg = json.loads(body).get("message", {})
        t = msg.get("title", [])
        rec["title"] = t[0][:150] if t else None
        rec["updated_by"] = msg.get("updated-by", []) or []
        rec["relation"] = msg.get("relation", {}) or {}
        flags = []
        for item in rec["updated_by"]:
            ut = str(item.get("type", "")).lower()
            if any(k in ut for k in ("retract", "erratum", "corrig", "correct", "concern", "expression")):
                flags.append(f"updated-by:{ut}:{item.get('DOI','')}")
        for k in rec["relation"]:
            if any(w in k.lower() for w in ("retract", "errat", "corrig", "correct", "concern", "update")):
                flags.append(f"relation:{k}")
        if rec["title"] and re.match(r"^\s*(retracted|retraction|erratum|corrigendum|expression of concern)\b", rec["title"], re.I):
            flags.append("title_prefix")
        if flags:
            rec["notice_flag"] = "; ".join(flags)
    out[doi] = rec
    if i % 20 == 0 or i == len(retry_dois):
        print(f"  progress {i}/{len(retry_dois)}", flush=True)

# Fetch notice titles for any corrections found
notice_dois = []
for src in (res["crossref"], out):
    for d, v in src.items():
        if "updated-by:" in v.get("notice_flag", ""):
            for m in re.findall(r"updated-by:[^:]+:([^;\s]+)", v["notice_flag"]):
                notice_dois.append((d, m))

notices = {}
for orig, ndoi in notice_dois:
    time.sleep(0.3)
    st, body = fetch_cr(ndoi)
    if st == 200:
        msg = json.loads(body).get("message", {})
        notices[orig] = {"notice_doi": ndoi, "title": (msg.get("title") or [""])[0], "abstract": (msg.get("abstract") or "")[:400]}

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump({"retried": out, "notice_details": notices}, f, ensure_ascii=False, indent=2)
print(f"DONE -> {OUT_PATH}", flush=True)
