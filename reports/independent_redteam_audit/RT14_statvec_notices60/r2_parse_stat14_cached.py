import json, os, re, glob, urllib.request

def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

with open("/home/auditor/rt_work/rt14/stat_vec_16.json") as f:
    sv = json.load(f)
stat14 = [r for r in sv if "Statcheck" in r.get("l1_modalities", "")]

# Build map of cached XMLs
xml_dirs = [
    "/home/auditor/audit_M8_crosspaper_stat_collision/xml",
    "/home/auditor/10T3/paper_audit/sweep_stat_vector_jieqing/xml_s3_cache",
    "/home/auditor/10T3/paper_audit/sweep_biomed_statcheck_w2/zhi_zhang_ring1/PMC11714174",
]

def find_xml(pmcid):
    for d in xml_dirs:
        p = os.path.join(d, f"{pmcid}.xml")
        if os.path.exists(p) and os.path.getsize(p) > 5000:
            return p
    # Fallback NCBI efetch db=pmc
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid.replace('PMC','')}&retmode=xml"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ScientificIntegrityAudit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read().decode("utf-8", errors="replace")
            if len(data) > 5000 and "<article" in data:
                outp = f"/home/auditor/rt_work/rt14/{pmcid}.xml"
                with open(outp, "w", encoding="utf-8") as fo:
                    fo.write(data)
                return outp
    except Exception as e:
        print(f"NCBI fetch failed for {pmcid}: {e}")
    return None

out = []
for rec in stat14:
    pmcid = rec["pmcid"]
    xp = find_xml(pmcid)
    entry = {
        "doi": rec["doi"], "pmcid": pmcid, "pmid": rec["pmid"],
        "journal": rec["journal"], "pub_year": rec["pub_year"],
        "source_streams": rec["source_streams"],
        "xml_path": xp, "stat_methods_hits": [], "tables": [], "legends": [],
    }
    if not xp:
        out.append(entry)
        continue
    xmltxt = open(xp, encoding="utf-8", errors="replace").read()
    plain = strip_tags(xmltxt)
    for kw in ["bonferroni", "benjamini", "holm", "dunnett", "tukey", "sidak", "fdr", "false discovery",
               "one-sided", "one-tailed", "two-sided", "two-tailed", "welch", "fisher", "firth",
               "penalized", "profile likelihood", "bootstrap", "robust", "macro", "micro", "harmonic",
               "cross-validation", "fold", "logistic regression", "cox regression", "proportional hazards",
               "mendelian", "two-sample", "mr-egger", "ivw", "anova"]:
        ms = list(re.finditer(re.escape(kw), plain, re.I))
        if ms:
            m = ms[0]
            entry["stat_methods_hits"].append({
                "kw": kw, "count": len(ms),
                "ctx": plain[max(0, m.start()-80):min(len(plain), m.end()+140)]
            })

    # Extract tables
    for m in re.finditer(r"<table-wrap[^>]*>(.*?)</table-wrap>", xmltxt, re.S):
        tw = m.group(1)
        lab_m = re.search(r"<label[^>]*>(.*?)</label>", tw, re.S)
        cap_m = re.search(r"<caption[^>]*>(.*?)</caption>", tw, re.S)
        lab = strip_tags(lab_m.group(1)) if lab_m else ""
        cap = strip_tags(cap_m.group(1)) if cap_m else ""
        foot_m = re.search(r"<table-wrap-foot[^>]*>(.*?)</table-wrap-foot>", tw, re.S)
        foot = strip_tags(foot_m.group(1)) if foot_m else ""
        rows = []
        for rm in re.finditer(r"<tr[^>]*>(.*?)</tr>", tw, re.S):
            cells = [strip_tags(cm.group(1)) for cm in re.finditer(r"<t[hd][^>]*>(.*?)</t[hd]>", rm.group(1), re.S)]
            if any(cells):
                rows.append(cells)
        hay = (lab + " " + cap).lower()
        if any(k in hay for k in ["multivaria", "logistic", "cox", "predictive", "performance", "mendelian", "mr ", "table 2", "table 3", "table 4", "table 5", "table 6", "table 9", "odds", "regression", "survival", "model"]):
            entry["tables"].append({"label": lab, "caption": cap[:350], "footnote": foot[:350], "rows": rows[:35]})

    if pmcid in ("PMC11714174", "PMC10007818"):
        for needle in ["0.0215", "16.67", "5.059", "3.478", "1.981", "3.115", "1.198", "3.991", "6.120", "6.12"]:
            for m in re.finditer(re.escape(needle), plain):
                entry["legends"].append({"needle": needle, "ctx": plain[max(0, m.start()-120):min(len(plain), m.end()+180)]})
    out.append(entry)

with open("/home/auditor/rt_work/rt14/stat14_parsed.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("FOUND XMLS:", sum(1 for x in out if x["xml_path"]), "/", len(out))
for x in out:
    print(f"  {x['pmcid']:12s} tables={len(x['tables']):2d} legends={len(x['legends']):2d} path={bool(x['xml_path'])}")
