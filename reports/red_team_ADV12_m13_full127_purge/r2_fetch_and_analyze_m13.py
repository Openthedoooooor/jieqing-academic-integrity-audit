#!/usr/bin/env python3
"""R2 script: Full 127/127 raw PMC XML download & forensic mathematical closure audit for M13.
Reuses ~/adv8_work/m13_xml for the 30 ADV-8 papers and fetches the remaining 97 directly on R2.
"""

import json
import math
import os
import re
import shutil
import time
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.expanduser("~/adv12_m13_purge")
XML_DIR = os.path.join(BASE, "xml")
ADV8_XML_DIR = os.path.expanduser("~/adv8_work/m13_xml")
os.makedirs(XML_DIR, exist_ok=True)

with open(os.path.join(BASE, "m13_all127_input.json"), "r", encoding="utf-8") as f:
    ITEMS = json.load(f)

UA = {"User-Agent": "Mozilla/5.0 (compatible; AcademicIntegrityAudit/1.0)"}

def fetch_url(url, timeout=30, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            if i == retries - 1:
                return None
            time.sleep(1.5 * (i + 1))
    return None

def download_pmc_xml(pmcid):
    path = os.path.join(XML_DIR, f"{pmcid}.xml")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path, "cached"
    adv8_path = os.path.join(ADV8_XML_DIR, f"{pmcid}.xml")
    if os.path.exists(adv8_path) and os.path.getsize(adv8_path) > 500:
        shutil.copyfile(adv8_path, path)
        return path, "adv8_cache"
    pmc_num = pmcid.replace("PMC", "")
    url1 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc_num}&retmode=xml"
    raw = fetch_url(url1, timeout=30, retries=2)
    if raw and (b"<article" in raw[:5000] or b"<table-wrap" in raw):
        with open(path, "wb") as f:
            f.write(raw)
        return path, "ncbi"
    url2 = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    raw = fetch_url(url2, timeout=30, retries=2)
    if raw and (b"<article" in raw[:5000] or b"<table-wrap" in raw):
        with open(path, "wb") as f:
            f.write(raw)
        return path, "epmc"
    return None, "failed"

def check_pubmed_status(pmids):
    out = {}
    pmids = [str(p).strip() for p in pmids if str(p).strip()]
    for i in range(0, len(pmids), 50):
        chunk = pmids[i:i+50]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={','.join(chunk)}&retmode=json"
        raw = fetch_url(url, timeout=30)
        if not raw:
            continue
        try:
            d = json.loads(raw.decode("utf-8", errors="ignore")).get("result", {})
            for p in chunk:
                rec = d.get(p, {})
                ptypes = rec.get("pubtype", [])
                refs = rec.get("references", [])
                retracted = any("retract" in str(t).lower() for t in ptypes) or any("retraction" in str(r.get("reftype", "")).lower() for r in refs)
                erratum = any("erratum" in str(r.get("reftype", "")).lower() or "corrigend" in str(r.get("reftype", "")).lower() for r in refs)
                out[p] = {"retracted": retracted, "erratum": erratum, "pubtype": ptypes}
        except Exception:
            pass
    return out

def elem_text(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()

def parse_html_table(tbl):
    rows = []
    span_map = {}
    for tr in tbl.findall(".//tr"):
        row = []
        col = 0
        cells = [c for c in tr if c.tag in ("td", "th")]
        c_idx = 0
        while c_idx < len(cells) or col in span_map:
            if col in span_map:
                rem, txt = span_map[col]
                row.append(txt)
                if rem <= 1:
                    del span_map[col]
                else:
                    span_map[col] = (rem - 1, txt)
                col += 1
                continue
            if c_idx >= len(cells):
                break
            cell = cells[c_idx]
            c_idx += 1
            txt = elem_text(cell)
            try:
                cs = int(cell.attrib.get("colspan", "1") or "1")
            except ValueError:
                cs = 1
            try:
                rs = int(cell.attrib.get("rowspan", "1") or "1")
            except ValueError:
                rs = 1
            cs = max(1, min(cs, 30))
            rs = max(1, min(rs, 30))
            for k in range(cs):
                row.append(txt)
                if rs > 1:
                    span_map[col + k] = (rs - 1, txt)
            col += cs
        if any(x.strip() for x in row):
            rows.append(row)
    return rows

def norm_tbl_label(s):
    m = re.search(r"table\s*s?\s*(\d+)", str(s), re.I)
    if m:
        prefix = "s" if re.search(r"table\s*s\s*\d+", str(s), re.I) else ""
        return f"{prefix}{m.group(1)}"
    return ""

def parse_float(s):
    if s is None:
        return None
    st = str(s).strip()
    st = st.replace("−", "-").replace("–", "-").replace("—", "-").replace(",", "")
    st = st.lstrip("<>≤≥= ")
    m = re.search(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", st)
    if not m:
        return None
    try:
        return float(m.group(0))
    except Exception:
        return None

def parse_or_ci(raw_or, raw_ci, raw_or_ci):
    or_v = parse_float(raw_or)
    lo, hi = None, None
    if raw_ci:
        s = str(raw_ci).replace("−", "-").replace("–", "-").replace("—", "-").replace(",", " ")
        nums = re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)
        if len(nums) >= 2:
            # Handle format like 0.98-.84 carefully
            m_sep = re.search(r"([-+]?\d*\.?\d+)\s*(?:to|~|-|–|—|,|;|\s+)\s*([-+]?\d*\.?\d+|\.\d+)", str(raw_ci).replace("−", "-").replace("–", "-").replace("—", "-"))
            if m_sep:
                try:
                    lo = float(m_sep.group(1))
                    hi = float(m_sep.group(2))
                except Exception:
                    pass
            if lo is None:
                try:
                    lo, hi = float(nums[0]), float(nums[1])
                except Exception:
                    pass
    if raw_or_ci:
        s = str(raw_or_ci).replace("−", "-").replace("–", "-").replace("—", "-")
        m = re.search(r"([-+]?\d*\.?\d+)\s*[\(\[]\s*([-+]?\d*\.?\d+)\s*(?:to|~|-|,|;|\s+)\s*([-+]?\d*\.?\d+|\.\d+)\s*[\)\]]", s, re.I)
        if m:
            try:
                if or_v is None:
                    or_v = float(m.group(1))
                lo = float(m.group(2))
                hi = float(m.group(3))
            except Exception:
                pass
    return or_v, lo, hi

def normal_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def p_from_z(z):
    if z is None or z < 0:
        return None
    if z > 37:
        return 0.0
    return 2.0 * (1.0 - normal_cdf(z))

def p_from_chi2_df1(x):
    if x is None or x < 0:
        return None
    return p_from_z(math.sqrt(x))

def analyze_row(row):
    rc = row.get("raw_cells") or {}
    checks = row.get("checks") or []
    detail = str(row.get("detail") or "")
    hdr = str(row.get("hdr") or "")
    var = str(row.get("variable") or "")

    B = parse_float(rc.get("B"))
    SE = parse_float(rc.get("SE"))
    W = parse_float(rc.get("Wald"))
    Z = parse_float(rc.get("Z"))
    P_raw = str(rc.get("P") or "")
    P = parse_float(P_raw)
    OR, lo, hi = parse_or_ci(rc.get("OR"), rc.get("CI"), rc.get("OR_CI"))
    if P_raw.strip().startswith("<"):
        p_is_lt = True
    else:
        p_is_lt = False

    flags = []
    # Check 1: Z labeled as Wald
    if B is not None and SE is not None and SE > 0 and W is not None:
        z_calc = B / SE
        chi2_calc = z_calc ** 2
        if abs(abs(W) - abs(z_calc)) <= 0.06 or (abs(z_calc) > 0.1 and abs(abs(W) - abs(z_calc)) / abs(z_calc) <= 0.03):
            flags.append("Z_LABELED_AS_WALD")
        # Check if Wald is actually LRT/Firth chi2 consistent with P
        if P is not None and W > 0 and not p_is_lt:
            p_w = p_from_chi2_df1(W)
            if p_w is not None and abs(p_w - P) <= 0.015:
                if abs(W - chi2_calc) > 0.1:
                    flags.append("WALD_MATCHES_P_POSSIBLE_LRT")
        elif P is not None and p_is_lt and W > 0:
            p_w = p_from_chi2_df1(W)
            if p_w is not None and p_w < P + 0.002:
                if abs(W - chi2_calc) > 0.1:
                    flags.append("WALD_MATCHES_P_POSSIBLE_LRT")

    # Check 2: Wald chi2 labeled as Z
    if B is not None and SE is not None and SE > 0 and Z is not None:
        z_calc = B / SE
        chi2_calc = z_calc ** 2
        if abs(Z - chi2_calc) <= 0.12 or (chi2_calc > 0.5 and abs(Z - chi2_calc) / chi2_calc <= 0.03):
            flags.append("WALD_CHI2_LABELED_AS_Z")

    # Check 3: B is actually Z (B^2 == Wald or B == Z)
    if B is not None and W is not None and abs(W - B * B) <= 0.06:
        flags.append("B_IS_ACTUALLY_Z_SQ_WALD")
    if B is not None and Z is not None and abs(abs(B) - abs(Z)) <= 0.05:
        flags.append("B_IS_ACTUALLY_Z")

    # Check 4: exp(B) vs OR closure
    expB_ok = False
    dropped_minus = False
    if B is not None and OR is not None and OR > 0:
        if abs(B) < 30:
            eb = math.exp(B)
            ebm = math.exp(-B)
            if abs(eb - OR) <= 0.025 or abs(eb - OR) / OR <= 0.03:
                expB_ok = True
            elif abs(ebm - OR) <= 0.025 or abs(ebm - OR) / OR <= 0.03:
                dropped_minus = True
                flags.append("DROPPED_MINUS_SIGN")

    # Check 5: OR inside CI & rounding
    or_inside_ci = None
    ci_inverted = False
    ci_dropped_digit = False
    ci_near_bound = False
    profile_ci_possible = False
    if lo is not None and hi is not None:
        if lo > hi:
            ci_inverted = True
            # Check dropped leading digit e.g. 0.98-.84 or 1.00-.88
            if 0 < hi < 1.0 and lo >= 0.5:
                for add_d in (1.0, 2.0, 3.0, 4.0, 5.0, 10.0):
                    if hi + add_d > lo:
                        if OR is not None and lo - 0.02 <= OR <= hi + add_d + 0.02:
                            ci_dropped_digit = True
                            flags.append("DROPPED_LEADING_DIGIT_CI")
                            break
        elif OR is not None:
            if lo <= OR <= hi:
                or_inside_ci = True
                # Check if geometric mean of CI ≈ OR (within 35%) and exp(B) ≈ OR (or B is absent)
                if lo > 0 and hi > 0 and OR > 0:
                    gmean = math.sqrt(lo * hi)
                    ratio_g = max(gmean / OR, OR / gmean)
                    if ratio_g <= 1.40 and (expB_ok or B is None):
                        # Profile likelihood CIs are slightly asymmetric around B
                        profile_ci_possible = True
                        flags.append("PROFILE_LIKELIHOOD_CI_CAND")
            else:
                or_inside_ci = False
                dist = min(abs(OR - lo), abs(OR - hi))
                if dist <= 0.02:
                    ci_near_bound = True
                    flags.append("ROUNDING_2DP_CI_BOUND")
                if abs(OR - 1.0) <= 0.005:
                    flags.append("OR_EQUALS_1")

    # Check 6: Linear beta header check
    hdr_low = hdr.lower()
    has_or_hdr = bool(re.search(r"\b(or|aor|hr|ahr|rr|arr|odds\s*ratio|hazard\s*ratio|risk\s*ratio|subhazard|shr|irr)\b", hdr_low))
    has_beta_hdr = bool(re.search(r"\b(beta|β|coef|coefficient|md|smd|estimate|b)\b", hdr_low))
    if has_beta_hdr and not has_or_hdr:
        flags.append("NO_OR_HEADER_POSSIBLE_LINEAR")
    if OR is not None and OR < 0:
        flags.append("NEGATIVE_OR_VALUE")
    if lo is not None and lo < 0:
        flags.append("NEGATIVE_CI_BOUND")

    # Check 7: P > 1 check
    if P is not None and P > 1.0:
        flags.append("P_GT_1")
        if re.search(r"inflection|threshold|cutoff|cut-off|k\b|point", var + " " + hdr, re.I):
            flags.append("PARSER_SHIFT_INFLECTION")

    # Check 8: Rounding on exp(B) vs OR
    if B is not None and OR is not None and OR > 0 and abs(B) < 30:
        if abs(math.exp(B) - OR) <= 0.02:
            flags.append("ROUNDING_2DP_EXPB")

    # Check 9: C4 P-value flip caused by Z_LABELED_AS_WALD
    if "Z_LABELED_AS_WALD" in flags and P is not None and B is not None and SE is not None and SE > 0:
        p_z = p_from_z(abs(B / SE))
        if p_z is not None and (abs(p_z - P) <= 0.02 or (p_is_lt and p_z < P + 0.005)):
            flags.append("P_MATCHES_Z_NOT_CHI2")

    return {
        "table_label": row.get("table_label", ""),
        "block_name": row.get("block_name", ""),
        "variable": var[:60],
        "checks": checks,
        "raw_cells": rc,
        "detail": detail[:220],
        "B": B, "SE": SE, "W": W, "Z": Z, "OR": OR, "lo": lo, "hi": hi, "P": P,
        "expB_ok": expB_ok,
        "or_inside_ci": or_inside_ci,
        "ci_inverted": ci_inverted,
        "flags": sorted(set(flags)),
    }

def extract_xml_context(xml_path):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
    except Exception as e:
        return {"error": str(e), "tables": {}, "method_flags": []}

    full_text = re.sub(r"\s+", " ", "".join(root.itertext()))
    method_flags = []
    kw_map = {
        "firth": r"\bFirth\b|logistf",
        "profile_likelihood": r"profile[- ]likelihood|confint\(",
        "penalized_regression": r"penalized (?:logistic|Cox|likelihood|regression)",
        "exact_logistic": r"exact logistic",
        "likelihood_ratio_test": r"likelihood[- ]ratio test|\bLRT\b",
        "score_test": r"\bscore test\b",
        "bootstrap_ci": r"bootstrap(?:ped)?\s*(?:95%\s*)?(?:CI|confidence)",
        "bayesian": r"\bBayesian\b|\bcredible interval\b",
        "linear_regression": r"\blinear regression\b|\bOLS\b|\bbeta coefficient\b",
        "poisson_or_negbin": r"\bPoisson regression\b|\bnegative binomial\b",
        "g_ee_or_mixed": r"\bGEE\b|generalized estimating|mixed[- ]effects|random[- ]effects",
        "spss": r"\bSPSS\b",
        "stata": r"\bStata\b",
        "r_software": r"\bR\s+(?:version|software|package|statistical|4\.|3\.)",
    }
    for k, pat in kw_map.items():
        if re.search(pat, full_text, re.I):
            method_flags.append(k)

    tables = {}
    for tw in root.findall(".//table-wrap"):
        label = elem_text(tw.find("label"))
        caption = elem_text(tw.find("caption"))
        foot = elem_text(tw.find("table-wrap-foot"))
        tbl_el = tw.find(".//table")
        grid = parse_html_table(tbl_el) if tbl_el is not None else []
        key = norm_tbl_label(label) or label
        tables[key] = {
            "label": label,
            "caption": caption[:400],
            "foot": foot[:400],
            "n_rows": len(grid),
            "header_rows": grid[:3],
            "grid": grid,
        }
    return {"tables": tables, "method_flags": method_flags, "error": ""}

def main():
    print(f"Starting download/cache for {len(ITEMS)} M13 papers...")
    xml_map = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(download_pmc_xml, it["pmcid"]): it["pmcid"] for it in ITEMS}
        for fut in as_completed(futs):
            pmc = futs[fut]
            xml_map[pmc] = fut.result()

    src_counts = {}
    for pmc, (p, src) in xml_map.items():
        src_counts[src] = src_counts.get(src, 0) + 1
    print("XML source counts:", src_counts)

    pmids = [it["pmid"] for it in ITEMS if it.get("pmid")]
    live_status = check_pubmed_status(pmids)
    print(f"Checked PubMed live status for {len(live_status)}/{len(pmids)} PMIDs")

    results = []
    for it in ITEMS:
        pmc = it["pmcid"]
        path, src = xml_map.get(pmc, (None, "missing"))
        vr = it.get("v2_record") or {}
        rows = vr.get("rows") or []
        analyzed_rows = [analyze_row(r) for r in rows]

        ctx = extract_xml_context(path) if path else {"tables": {}, "method_flags": [], "error": "download_failed"}
        # Pull table headers/captions/footnotes for claimed tables
        claimed_tbls = {}
        for r in analyzed_rows:
            tk = norm_tbl_label(r["table_label"]) or r["table_label"]
            if tk in ctx["tables"] and tk not in claimed_tbls:
                t = ctx["tables"][tk]
                claimed_tbls[tk] = {
                    "label": t["label"],
                    "caption": t["caption"],
                    "foot": t["foot"],
                    "n_rows": t["n_rows"],
                    "header_rows": [[c[:40] for c in hr[:12]] for hr in t["header_rows"]],
                }

        all_row_flags = sorted({fl for r in analyzed_rows for fl in r["flags"]})
        results.append({
            "doi": it["doi"],
            "pmcid": pmc,
            "pmid": it["pmid"],
            "journal": it["journal"],
            "pub_year": it["pub_year"],
            "is_adv8": bool(it.get("adv8")),
            "adv8": it.get("adv8"),
            "xml_source": src,
            "xml_error": ctx.get("error", ""),
            "pubmed_live": live_status.get(str(it.get("pmid", "")), {}),
            "method_flags": ctx.get("method_flags", []),
            "v2_checks": vr.get("checks", []),
            "v2_reason": vr.get("reason", ""),
            "v2_n_broken_rows": vr.get("n_broken_rows", 0),
            "v2_max_ratio": vr.get("max_ratio", 0),
            "all_row_flags": all_row_flags,
            "claimed_tables": claimed_tbls,
            "analyzed_rows": analyzed_rows,
        })

    out_json = os.path.join(BASE, "m13_all127_forensic.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False)
    print(f"Wrote {out_json} ({os.path.getsize(out_json)} bytes)")

    # Write human-readable digest for the 97 non-ADV8 papers
    lines = []
    idx = 0
    for rec in results:
        if rec["is_adv8"]:
            continue
        idx += 1
        lines.append("=" * 95)
        lines.append(f"NON-ADV8 #{idx:02d} | {rec['pmcid']} | PMID={rec['pmid']} | DOI={rec['doi']} | {rec['journal']} ({rec['pub_year']})")
        lines.append(f"XML={rec['xml_source']} | LIVE={rec['pubmed_live']} | checks={rec['v2_checks']} | n_broken={rec['v2_n_broken_rows']} | max_ratio={rec['v2_max_ratio']}")
        lines.append(f"METHOD_FLAGS={rec['method_flags']}")
        lines.append(f"ROW_FLAGS={rec['all_row_flags']}")
        for tk, t in list(rec["claimed_tables"].items())[:2]:
            lines.append(f"  TBL {t['label']}: CAP={t['caption'][:180]}")
            if t["foot"]:
                lines.append(f"      FOOT={t['foot'][:180]}")
            for hr in t["header_rows"][:2]:
                lines.append(f"      HDR: " + " | ".join(hr))
        for ri, r in enumerate(rec["analyzed_rows"][:6]):
            lines.append(f"  R{ri:02d} [{r['table_label']} | {r['variable'][:30]}] checks={r['checks']} flags={r['flags']}")
            lines.append(f"      raw={r['raw_cells']}")
            lines.append(f"      det={r['detail'][:170]}")
        if len(rec["analyzed_rows"]) > 6:
            lines.append(f"  ... ({len(rec['analyzed_rows'])-6} more broken rows)")
    dig_path = os.path.join(BASE, "m13_97_digest.txt")
    with open(dig_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {dig_path} ({os.path.getsize(dig_path)} bytes)")

if __name__ == "__main__":
    main()
