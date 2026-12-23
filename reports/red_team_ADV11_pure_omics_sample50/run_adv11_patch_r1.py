#!/usr/bin/env python3
"""Phase 2 patch: resolve NO_PROBE papers & check DAS snippets via NCBI PMC efetch XML on R1."""
import json, os, re, ssl, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

WORKDIR = os.path.dirname(os.path.abspath(__file__))
RAW_JSON = os.path.join(WORKDIR, "adv11_raw_results.json")
PATCH_JSON = os.path.join(WORKDIR, "adv11_patch_results.json")

HEADERS = {"User-Agent": "ADV11-Forensic-RedTeam/1.0 (mailto:research-audit@example.org)"}
SSL_CTX = ssl.create_default_context()
ACC_RE = re.compile(r"\b(MTBLS\d+|PXD\d+|IPX\d+|GSE\d+|PRJNA\d+|PRJEB\d+|PRJDB\d+|PRJCA\d+|[SED]RP\d+|[SED]RR\d+|CRA\d+|HRA\d+|OMIX\d+|ST\d{6}|MSV\d+)\b", re.I)

def http_get(url, timeout=25):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", errors="replace")[:1500]
        except Exception:
            body = ""
        return e.code, body
    except Exception as e:
        return -1, str(e)

def text_of(elem):
    return re.sub(r"\s+", " ", "".join(elem.itertext())).strip() if elem is not None else ""

def fetch_ncbi_pmc_xml(pmcid):
    num = re.sub(r"^PMC", "", str(pmcid).strip(), flags=re.I)
    if not num.isdigit():
        return None
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
    code, body = http_get(url, timeout=30)
    if code == 200 and "<article" in body:
        return body
    return None

def extract_das_info(xml_text, target_grp, claimed=None):
    root = ET.fromstring(xml_text)
    das_texts, methods_texts = [], []
    for note in root.findall(".//notes"):
        ntype = (note.attrib.get("notes-type") or "").lower()
        t = text_of(note)
        if "data" in ntype or "availab" in ntype or re.search(r"data availability|accession|deposited", t, re.I):
            das_texts.append(t)
    for sec in root.findall(".//sec"):
        stitle = text_of(sec.find("title"))
        stype = (sec.attrib.get("sec-type") or "").lower()
        if "data-availability" in stype or re.search(r"data\s+availab|data\s+deposit|accession|availability\s+of\s+data", stitle, re.I):
            das_texts.append(text_of(sec))
        elif "method" in stype or re.search(r"method|experimental|material", stitle, re.I):
            ft = text_of(sec)
            if len(ft) < 60000:
                methods_texts.append(ft)
    das_blob = " || ".join(dict.fromkeys(das_texts))
    methods_blob = " || ".join(dict.fromkeys(methods_texts))
    ref_blob = " || ".join(text_of(r) for r in root.findall(".//ref-list"))
    body_blob = text_of(root.find(".//body"))

    das_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(das_blob)))
    m_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(methods_blob)))
    all_accs = list(dict.fromkeys(m.upper() for m in ACC_RE.findall(das_blob + " " + body_blob)))

    cand = []
    for a in (claimed or []) + das_accs + m_accs + all_accs:
        if target_grp == "MTBLS" and a.startswith("MTBLS"):
            cand.append(a)
        elif target_grp == "PXD/IPX" and a.startswith(("PXD", "IPX", "MSV")):
            cand.append(a)
        elif target_grp == "GSE/PRJNA" and a.startswith(("GSE", "PRJNA", "PRJEB", "PRJDB", "SRP", "ERP", "DRP", "SRR", "ERR", "DRR")):
            cand.append(a)
    cand = list(dict.fromkeys(cand))

    locs = {}
    for a in cand[:8]:
        pat = re.compile(r"\b" + re.escape(a) + r"\b", re.I)
        in_d = bool(pat.search(das_blob))
        in_m = bool(pat.search(methods_blob))
        in_b = bool(pat.search(body_blob))
        in_r = bool(pat.search(ref_blob))
        src = das_blob if in_d else (methods_blob if in_m else body_blob)
        mm = pat.search(src)
        snip = src[max(0, mm.start()-140):min(len(src), mm.end()+140)] if mm else ""
        locs[a] = {"in_das": in_d, "in_methods": in_m, "in_body": in_b, "in_ref": in_r, "snippet": snip}

    return {
        "das_accs": das_accs[:20],
        "methods_accs": m_accs[:20],
        "selected_accs": cand[:8],
        "acc_locations": locs,
        "das_preview": das_blob[:1200],
        "mentions_controlled": bool(re.search(r"controlled[- ]access|data access committee|\bdac\b|gsa-human|hra\d+|ethical approval|privacy|restricted access|upon reasonable request|dbgap|ega", das_blob.lower())),
        "mentions_embargo": bool(re.search(r"embargo|upon publication|after publication|until publication|under review|in preparation|curat", das_blob.lower())),
    }

def probe_mtbls(acc):
    au = acc.upper()
    wc, wb = http_get(f"https://www.ebi.ac.uk/metabolights/ws/studies/{au}")
    mc, mb = http_get(f"https://www.ebi.ac.uk/metabolights/ws/studies/{au}/meta-info")
    if wc == 200 or ("status:public" in mb.lower()):
        st = "public"
    elif wc in (401, 403) or mc in (401, 403):
        st = "private_or_curation_401"
    elif wc == 404:
        st = "not_found_404"
    else:
        st = f"http_{wc}"
    return {"accession": au, "repo": "MTBLS", "ws_code": wc, "meta_code": mc, "status": st, "meta_msg": mb[:180]}

def probe_pxd(acc):
    au = acc.upper()
    prc, prb = http_get(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{au}")
    pcc, pcb = http_get(f"https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID={au}&outputMode=JSON")
    ipc, ipb = http_get(f"https://www.iprox.cn/proxi/datasets/{au}")
    pc_pub = (pcc == 200 and au in pcb.upper() and "not yet released" not in pcb.lower() and "private" not in pcb.lower() and "no dataset" not in pcb.lower())
    ip_pub = (ipc == 200 and au in ipb.upper() and "error" not in ipb[:80].lower())
    if prc == 200 or pc_pub or ip_pub:
        st = "public"
    elif prc in (401, 403) or (pcc == 200 and "private" in pcb.lower()):
        st = "private_or_embargoed"
    elif prc == 404 and not pc_pub and not ip_pub:
        st = "not_found_404"
    else:
        st = f"unreleased_pride{prc}_pc{pcc}_iprox{ipc}"
    return {"accession": au, "repo": "PXD/IPX", "pride_code": prc, "pc_code": pcc, "pc_public": pc_pub, "iprox_code": ipc, "iprox_public": ip_pub, "status": st, "pride_msg": prb[:160] if prc != 200 else "OK_200"}

def probe_ncbi(acc):
    au = acc.upper()
    if au.startswith("GSE"):
        db, term = "gds", f"{au}[ACCN]"
    elif au.startswith(("PRJNA", "PRJEB", "PRJDB")):
        db, term = "bioproject", f"{au}[PRJA]"
    else:
        db, term = "sra", f"{au}[ACCN]"
    c, b = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}&term={urllib.parse.quote(term)}&retmode=json")
    ids = []
    if c == 200:
        try:
            ids = json.loads(b).get("esearchresult", {}).get("idlist", [])
        except Exception:
            pass
    sra_ids = []
    if not ids and db == "bioproject":
        c2, b2 = http_get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=sra&term={urllib.parse.quote(au)}[BIOPROJECT]&retmode=json")
        if c2 == 200:
            try:
                sra_ids = json.loads(b2).get("esearchresult", {}).get("idlist", [])
            except Exception:
                pass
    st = "public" if (ids or sra_ids) else ("not_found_404" if c == 200 else f"http_{c}")
    return {"accession": au, "repo": "GSE/PRJNA", "db": db, "count": len(ids), "sra_fallback_count": len(sra_ids), "status": st}

with open(RAW_JSON, "r", encoding="utf-8") as f:
    data = json.load(f)

patches = {}
for r in data["results"]:
    doi = r.get("doi", "")
    pmcid = r.get("pmcid", "")
    need_probe = len(r.get("repo_probes", [])) == 0
    need_xml = not r.get("pmc_xml", {}).get("available")
    # Also fetch for GSE/PRJNA and PXD/IPX missing XML so we verify own-data DAS!
    if need_probe or (need_xml and r.get("repo_group") in ("GSE/PRJNA", "PXD/IPX")):
        print(f"[PATCH] {doi} ({pmcid}) grp={r['repo_group']} need_probe={need_probe}", flush=True)
        xml_text = fetch_ncbi_pmc_xml(pmcid) if pmcid else None
        if xml_text:
            try:
                info = extract_das_info(xml_text, r["repo_group"], r.get("claimed_accessions", []))
                new_probes = []
                if need_probe:
                    for a in info["selected_accs"][:5]:
                        if a.startswith("MTBLS"): new_probes.append(probe_mtbls(a))
                        elif a.startswith(("PXD", "IPX", "MSV")): new_probes.append(probe_pxd(a))
                        elif a.startswith(("GSE", "PRJNA", "PRJEB", "PRJDB", "SRP", "ERP", "DRP", "SRR", "ERR", "DRR")): new_probes.append(probe_ncbi(a))
                        time.sleep(0.2)
                patches[doi] = {"ncbi_pmc_ok": True, "info": info, "probes": new_probes}
            except Exception as e:
                patches[doi] = {"ncbi_pmc_ok": False, "error": str(e)}
        else:
            patches[doi] = {"ncbi_pmc_ok": False, "error": "no_xml"}
        time.sleep(0.35)

# Also re-check PXD mirror details for the 4 already-public PXDs
pxd_details = {}
for r in data["results"]:
    if r.get("repo_group") == "PXD/IPX":
        for p in r.get("repo_probes", []):
            pxd_details[p["accession"]] = {
                "pride_code": p.get("pride_code"),
                "pride_pub_date": p.get("pride_pub_date"),
                "pc_code": p.get("proteomecentral_code"),
                "pc_public": p.get("pc_public"),
                "iprox_code": p.get("iprox_code"),
                "iprox_public": p.get("iprox_public"),
            }

with open(PATCH_JSON, "w", encoding="utf-8") as f:
    json.dump({"patches": patches, "pxd_existing_details": pxd_details}, f, ensure_ascii=False, indent=2)
print(f"[PATCH] DONE. Saved {PATCH_JSON} ({len(patches)} patched DOIs)", flush=True)
