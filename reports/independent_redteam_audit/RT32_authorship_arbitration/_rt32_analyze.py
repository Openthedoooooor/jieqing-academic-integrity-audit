#!/usr/bin/env python3
import json
import math
import os
import re
import unicodedata

def norm(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-z0-9\s]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

def is_mainland_cn(text):
    if not text:
        return False
    t = text.lower()
    # Explicitly exclude Hong Kong, Taiwan, Macau
    if re.search(r"\b(hong kong|taiwan|taipei|macau|macao|hku|cuhk|hkust|polyu|cityu|ntu.*taiwan|sinica)\b", t):
        # Check if there's also a clearly mainland city in same string
        if not re.search(r"\b(beijing|shanghai|guangzhou|shenzhen|hangzhou|nanjing|wuhan|chengdu|xian|xi'an|tianjin|chongqing|changsha|jinan|hefei|xiamen|qingdao|harbin|changchun|shenyang|suzhou|zhengzhou|kunming|lanzhou|nanning|fuzhou|nanchang|taiyuan|shijiazhuang|p\.?\s*r\.?\s*china|mainland china)\b", t):
            return False
    return bool(re.search(
        r"\b(china|p\.?\s*r\.?\s*c\.?|beijing|shanghai|guangzhou|shenzhen|hangzhou|nanjing|wuhan|chengdu|xi.?an|tianjin|chongqing|changsha|jinan|hefei|xiamen|qingdao|harbin|changchun|shenyang|suzhou|zhengzhou|kunming|lanzhou|nanning|fuzhou|nanchang|taiyuan|shijiazhuang|peking|tsinghua|fudan|zhejiang|sichuan|shandong|wuhan|sun yat-sen|huazhong|xi.?an jiaotong|southern medical|central south|university of science and technology of china|chinese academy of sciences|chinese academy of medical sciences|peking union|westlake|nankai|jilin|dalian|harbin medical|nanjing medical|china agricultural|soochow|zhengzhou university|capital medical|army medical|fmmu|smmu|wenzhou medical|anhui medical|fujian medical|guangxi medical|tianjin medical|kunming medical)\b",
        t
    ))

def is_hk_tw_mo(text):
    if not text:
        return False
    t = text.lower()
    return bool(re.search(r"\b(hong kong|taiwan|taipei|kaohsiung|tainan|macau|macao|hku|cuhk|hkust|polyu|cityu|hkbu)\b", t))

def name_match(target, candidate):
    tn = norm(target)
    cn = norm(candidate)
    if not tn or not cn:
        return False
    if tn == cn:
        return True
    tt = tn.split()
    ct = cn.split()
    if len(tt) >= 2 and len(ct) >= 2:
        # Match last name exact and first token exact or hyphen-collapsed
        t_last, t_first = tt[-1], "".join(tt[:-1])
        c_last, c_first = ct[-1], "".join(ct[:-1])
        if t_last == c_last and (t_first == c_first or t_first.startswith(c_first) or c_first.startswith(t_first)):
            if len(min(t_first, c_first)) >= 2:
                return True
        # Reversed order (Last First)
        if tt[0] == ct[-1] and "".join(tt[1:]) == "".join(ct[:-1]):
            return True
    return False

def match_author_record(cname, pm_authors, oa_authors, nat_ld_authors):
    pm_hit = None
    for a in (pm_authors or []):
        if name_match(cname, a.get("name", "")):
            pm_hit = a
            break
    oa_hit = None
    for a in (oa_authors or []):
        if name_match(cname, a.get("name", "")):
            oa_hit = a
            break
    ld_hit = None
    for a in (nat_ld_authors or []):
        if name_match(cname, a.get("name", "")):
            ld_hit = a
            break
    affs = []
    if pm_hit and pm_hit.get("affs"):
        affs = pm_hit["affs"]
    elif ld_hit and ld_hit.get("affs"):
        affs = ld_hit["affs"]
    elif oa_hit and oa_hit.get("raw_affs"):
        affs = oa_hit["raw_affs"]
    primary_aff = affs[0] if affs else ""
    primary_cn = is_mainland_cn(primary_aff)
    any_cn = any(is_mainland_cn(a) for a in affs)
    oa_countries = oa_hit.get("countries", []) if oa_hit else []
    primary_oa_cn = False
    if oa_hit and oa_hit.get("institutions"):
        primary_oa_cn = (oa_hit["institutions"][0].get("country") == "CN")
    # Combine signal
    is_primary_mainland = primary_cn or (not primary_aff and primary_oa_cn)
    is_hk_tw = is_hk_tw_mo(primary_aff)
    if is_hk_tw and not primary_cn:
        is_primary_mainland = False
    return {
        "name": cname,
        "pm_pos": f"{pm_hit['pos']}/{pm_hit['total']}" if pm_hit else "",
        "pm_emails": pm_hit.get("emails", []) if pm_hit else [],
        "orcid": (oa_hit.get("orcid") if oa_hit else "") or (pm_hit["orcids"][0] if (pm_hit and pm_hit.get("orcids")) else ""),
        "oa_id": oa_hit.get("id", "") if oa_hit else "",
        "oa_is_corr": oa_hit.get("is_corr", False) if oa_hit else False,
        "oa_countries": oa_countries,
        "primary_aff": primary_aff,
        "all_affs_count": len(affs),
        "primary_is_mainland_cn": is_primary_mainland,
        "any_aff_is_mainland_cn": any_cn,
        "primary_is_hk_tw_mo": is_hk_tw,
        "all_affs": affs,
    }

def main():
    with open("rt32_inputs.json", encoding="utf-8") as f:
        inp = json.load(f)
    with open("rt32_raw_results.json", encoding="utf-8") as f:
        raw = json.load(f)

    pubmed = raw["pubmed"]
    openalex = raw["openalex"]
    nature_pages = raw["nature_pages"]

    print("=== NATURE-27 STRICT CORRESPONDING-AUTHOR ARBITRATION ===")
    nat27_out = []
    for idx, p in enumerate(inp["nature_27"], 1):
        doi = p["doi"].strip().lower()
        pmid = str(p.get("pmid", "")).strip()
        pm = pubmed.get(pmid, {})
        oa = openalex.get(doi, {})
        np_info = nature_pages.get(doi, {})
        corr_names = np_info.get("corr_names", [])
        if not corr_names and oa.get("authorships"):
            corr_names = [a["name"] for a in oa["authorships"] if a.get("is_corr")]
        if not corr_names and pm.get("authors"):
            corr_names = [a["name"] for a in pm["authors"] if a.get("emails")]
        corr_details = [
            match_author_record(cn, pm.get("authors"), oa.get("authorships"), np_info.get("ld_authors"))
            for cn in corr_names
        ]
        n_mainland_corr = sum(1 for c in corr_details if c["primary_is_mainland_cn"])
        n_any_cn_corr = sum(1 for c in corr_details if c["any_aff_is_mainland_cn"])
        n_overseas_corr = sum(1 for c in corr_details if not c["primary_is_mainland_cn"])
        if n_mainland_corr > 0 and n_overseas_corr == 0:
            cls = "MAINLAND_ONLY_CORR"
        elif n_mainland_corr > 0 and n_overseas_corr > 0:
            cls = "CO_CORR_MAINLAND_AND_OVERSEAS"
        elif n_any_cn_corr > 0:
            cls = "OVERSEAS_PRIMARY_SECONDARY_MAINLAND"
        else:
            cls = "OVERSEAS_ONLY_CORR"

        # Also check last/co-last Chinese authors even if not corr
        pm_auths = pm.get("authors", [])
        last_3 = [
            {
                "pos": f"{a['pos']}/{a['total']}",
                "name": a["name"],
                "aff0": a["affs"][0] if a["affs"] else "",
                "cn0": is_mainland_cn(a["affs"][0]) if a["affs"] else False,
            }
            for a in pm_auths[-3:]
        ] if pm_auths else []

        rec = {
            "idx": idx,
            "doi": doi,
            "pmid": pmid,
            "year": p.get("pub_year", ""),
            "pi_listed_in_manifest": p.get("pi_or_corresponding", ""),
            "corr_text_nature_com": np_info.get("corr_authors_text", ""),
            "corr_emails_nature_com": np_info.get("corr_emails", []),
            "corr_count": len(corr_details),
            "n_mainland_primary_corr": n_mainland_corr,
            "n_overseas_primary_corr": n_overseas_corr,
            "n_any_cn_corr": n_any_cn_corr,
            "classification": cls,
            "corresponding_authors": corr_details,
            "last_3_authors": last_3,
            "oa_is_retracted": oa.get("is_retracted", False),
        }
        nat27_out.append(rec)
        flag = "!!!" if cls not in ("MAINLAND_ONLY_CORR", "CO_CORR_MAINLAND_AND_OVERSEAS") else ""
        print(f"N{idx:02d} {doi} [{cls}] {flag} corr={len(corr_details)} (CN_prim={n_mainland_corr}, OS_prim={n_overseas_corr}) :: {[c['name'] + ('[CN]' if c['primary_is_mainland_cn'] else '[OS]') for c in corr_details]}")

    print("\n=== C1-C11 L1 PAPER ATTRIBUTION AUDIT ===")
    cluster_pi_targets = {
        "C1": ["Xiaoping Miao", "Jianbo Tian"],
        "C2": ["Yingying Qin", "Zi-Jiang Chen", "Zijiang Chen"],
        "C3": ["Lei Li", "Jin Zeng", "Yizeng Fan"],
        "C4": ["Aifu Lin", "Tianhua Zhou"],
        "C5": ["Lili Zhou", "Lei Zheng"],
        "C6": ["Peng Jiang", "Ertao Wang", "Zuhua He"],
        "C7": ["Xinyang Hu", "Hui Xie", "Guozhi Xiao", "Bo Huang", "Wei Li", "Qingming Luo", "Ronghua Xu"],
        "C10": ["Wei Li", "Chao Liu", "Wen Liu"],
        "C11": ["Zhigang Xu", "Zhenyu Zhang", "Mien-Chie Hung", "Limin Liu"],
    }

    clusters_out = {}
    for cid in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C10", "C11"]:
        cd = inp["clusters"][cid]
        seen = set()
        rows_out = []
        print(f"\n--- {cid} ({cd['folder']}) ---")
        for r in cd["rows"]:
            sev = r.get("severity") or r.get("tier") or r.get("level") or ""
            if sev and "L1" not in sev.upper():
                continue
            doi = (r.get("doi") or r.get("DOI") or "").strip().lower()
            pmid = (r.get("pmid") or r.get("PMID") or "").strip()
            key = (doi, pmid)
            if key in seen:
                continue
            seen.add(key)
            ring = r.get("ring") or r.get("lab_id") or r.get("lab_cluster") or r.get("pi_name") or ""
            pm = pubmed.get(pmid, {})
            oa = openalex.get(doi, {})
            np_info = nature_pages.get(doi, {})
            corr_names = np_info.get("corr_names", [])
            if not corr_names and oa.get("authorships"):
                corr_names = [a["name"] for a in oa["authorships"] if a.get("is_corr")]
            if not corr_names and pm.get("authors"):
                corr_names = [a["name"] for a in pm["authors"] if a.get("emails")]
            corr_details = [
                match_author_record(cn, pm.get("authors"), oa.get("authorships"), np_info.get("ld_authors"))
                for cn in corr_names
            ]
            # Check each target PI on this paper
            pi_matches = []
            for tpi in cluster_pi_targets.get(cid, []):
                rec = match_author_record(tpi, pm.get("authors"), oa.get("authorships"), np_info.get("ld_authors"))
                if rec["pm_pos"] or rec["oa_id"]:
                    is_corr_pub = any(name_match(tpi, cn) for cn in corr_names)
                    rec["is_publisher_corr"] = is_corr_pub
                    rec["is_corr_any"] = is_corr_pub or rec["oa_is_corr"] or bool(rec["pm_emails"])
                    pi_matches.append(rec)

            # Determine if paper has at least one Mainland primary corr
            n_cn_corr = sum(1 for c in corr_details if c["primary_is_mainland_cn"])
            n_os_corr = sum(1 for c in corr_details if not c["primary_is_mainland_cn"])

            item = {
                "doi": doi,
                "pmid": pmid,
                "ring": ring,
                "tier": sev,
                "pi_field_in_csv": r.get("pi_name") or r.get("authors_key") or r.get("corresponding_authors") or r.get("corresponding_or_last") or r.get("pi_authorship") or "",
                "journal": pm.get("journal") or r.get("journal", ""),
                "n_authors": pm.get("n_authors", 0),
                "n_mainland_primary_corr": n_cn_corr,
                "n_overseas_primary_corr": n_os_corr,
                "corr_authors": [{"name": c["name"], "pos": c["pm_pos"], "cn_prim": c["primary_is_mainland_cn"], "aff0": c["primary_aff"][:120]} for c in corr_details],
                "target_pi_matches": [
                    {
                        "name": m["name"],
                        "pos": m["pm_pos"],
                        "is_corr_any": m["is_corr_any"],
                        "is_pub_corr": m["is_publisher_corr"],
                        "oa_is_corr": m["oa_is_corr"],
                        "emails": m["pm_emails"],
                        "orcid": m["orcid"],
                        "aff0": m["primary_aff"][:140],
                    }
                    for m in pi_matches
                ],
                "oa_is_retracted": oa.get("is_retracted", False),
            }
            rows_out.append(item)
            pm_str = ", ".join(f"{m['name']}@{m['pm_pos']}{'*CORR*' if m['is_corr_any'] else '(mid)'}" for m in pi_matches) or "NONE_OF_NAMED_SEED_PIS"
            print(f"  {ring:26s} | {doi:28s} | CNc={n_cn_corr} OSc={n_os_corr} | {pm_str}")
        clusters_out[cid] = rows_out

    with open("rt32_analysis.json", "w", encoding="utf-8") as f:
        json.dump({"nature_27": nat27_out, "clusters": clusters_out}, f, ensure_ascii=False, indent=2)
    print("\nSaved rt32_analysis.json, bytes:", os.path.getsize("rt32_analysis.json"))

if __name__ == "__main__":
    main()
