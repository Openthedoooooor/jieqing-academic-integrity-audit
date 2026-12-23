import json, math, re, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from scipy import stats

UA = "ScientificIntegrityAudit/1.0 (mailto:audit@research.org)"

def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return -1, str(e)

def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def check_stat_paper(rec):
    doi = rec["doi"]
    pmcid = rec.get("pmcid", "")
    res = {
        "doi": doi,
        "pmcid": pmcid,
        "pmid": rec.get("pmid", ""),
        "journal": rec.get("journal", ""),
        "pub_year": rec.get("pub_year", ""),
        "source_streams": rec.get("source_streams", ""),
        "xml_status": None,
        "methods_stat_snippets": [],
        "relevant_tables": [],
        "relevant_legends": [],
    }
    if not pmcid:
        return res
    st, xmltxt = fetch(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")
    res["xml_status"] = st
    if st != 200 or not xmltxt:
        return res
    # Save raw XML on R2
    with open(f"/home/auditor/rt_work/rt14/{pmcid}.xml", "w", encoding="utf-8") as f:
        f.write(xmltxt)

    # Extract statistical analysis / multiple comparison mentions
    plain = strip_tags(xmltxt)
    for kw in ["bonferroni", "benjamini", "holm", "dunnett", "tukey", "sidak", "fdr", "false discovery", "one-sided", "one-tailed", "welch", "fisher exact", "exact test", "firth", "penalized", "profile likelihood", "bootstrap", "robust", "macro", "micro", "harmonic", "cross-validation", "fold"]:
        for m in re.finditer(kw, plain, re.I):
            s = max(0, m.start() - 120)
            e = min(len(plain), m.end() + 180)
            res["methods_stat_snippets"].append({"kw": kw, "ctx": plain[s:e]})
            if len(res["methods_stat_snippets"]) > 25:
                break

    # Extract all <table-wrap> tables (compact)
    for m in re.finditer(r"<table-wrap[^>]*>(.*?)</table-wrap>", xmltxt, re.S):
        tw = m.group(1)
        label_m = re.search(r"<label[^>]*>(.*?)</label>", tw, re.S)
        cap_m = re.search(r"<caption[^>]*>(.*?)</caption>", tw, re.S)
        label = strip_tags(label_m.group(1)) if label_m else ""
        cap = strip_tags(cap_m.group(1)) if cap_m else ""
        rows = []
        for rm in re.finditer(r"<tr[^>]*>(.*?)</tr>", tw, re.S):
            cells = [strip_tags(cm.group(1)) for cm in re.finditer(r"<t[hd][^>]*>(.*?)</t[hd]>", rm.group(1), re.S)]
            if any(cells):
                rows.append(cells)
        foot_m = re.search(r"<table-wrap-foot[^>]*>(.*?)</table-wrap-foot>", tw, re.S)
        foot = strip_tags(foot_m.group(1)) if foot_m else ""
        # Keep tables mentioning regression, OR, HR, CI, F1, Sens, Wald, multivariate, predictive, MR, IVW
        hay = (label + " " + cap + " " + " ".join(" ".join(r) for r in rows[:5])).lower()
        if any(k in hay for k in ["or", "hr", "ci", "wald", "multivaria", "logistic", "cox", "sensitivity", "specificity", "f1", "auc", "egger", "ivw", "model", "weighted", "odds", "regression", "hazard"]):
            res["relevant_tables"].append({
                "label": label,
                "caption": cap[:500],
                "footnote": foot[:500],
                "rows": rows[:40],
            })

    # For PMC11714174 (advs.202406766) and PMC10007818 (s12974-023-02756-3), grab exact figure legends containing t/F/p
    if pmcid in ("PMC11714174", "PMC10007818"):
        for m in re.finditer(r"<fig[^>]*>(.*?)</fig>", xmltxt, re.S):
            fg = m.group(1)
            lab = strip_tags(re.search(r"<label[^>]*>(.*?)</label>", fg, re.S).group(1)) if re.search(r"<label[^>]*>(.*?)</label>", fg, re.S) else ""
            cap = strip_tags(re.search(r"<caption[^>]*>(.*?)</caption>", fg, re.S).group(1)) if re.search(r"<caption[^>]*>(.*?)</caption>", fg, re.S) else ""
            if any(k in cap for k in ["0.0215", "16.67", "1.981", "3.115", "1.198", "3.991", "6.120", "5.059", "3.478"]):
                res["relevant_legends"].append({"label": lab, "caption": cap[:3000]})
        # Also search plain text for those exact strings
        for needle in ["0.0215", "16.67", "5.059", "3.478", "1.981", "3.115", "1.198", "3.991", "6.120"]:
            for m in re.finditer(re.escape(needle), plain):
                res["relevant_legends"].append({"needle": needle, "ctx": plain[max(0, m.start()-150):min(len(plain), m.end()+200)]})
    return res

def main():
    with open("/home/auditor/rt_work/rt14/stat_vec_16.json") as f:
        sv = json.load(f)
    stat14 = [r for r in sv if "Statcheck" in r.get("l1_modalities", "")]
    print(f"Fetching XML for {len(stat14)} statcheck papers...")
    out = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(check_stat_paper, r) for r in stat14]
        for fut in as_completed(futs):
            out.append(fut.result())
    with open("/home/auditor/rt_work/rt14/stat14_xml_extracted.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("DONE stat14_xml_extracted.json")

if __name__ == "__main__":
    main()
