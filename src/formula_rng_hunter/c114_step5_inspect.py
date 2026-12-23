import json, re, requests
from collections import Counter
from pathlib import Path

B = Path("/home/auditor/10T3/paper_audit/cluster_C114_shanghaitech_wiv_cas_ion_r1")
S1 = json.loads((B / "step1_c114_enumerated.json").read_text(encoding="utf-8"))
S2 = json.loads((B / "step2_c114_harvest_manifest.json").read_text(encoding="utf-8"))
S3 = json.loads((B / "step3_c114_sweep_results.json").read_text(encoding="utf-8"))

print("S1 keys:", list(S1.keys()))
print("S2 keys:", list(S2.keys()))
print("S3 keys:", list(S3.keys()))
for k in S1:
    if k != "hub_papers":
        print(f"S1[{k}]:", str(S1[k])[:400])
for k in S2:
    if k not in ("final_disk_by_pmid", "pmc_xmls"):
        print(f"S2[{k}]:", str(S2[k])[:300])
for k in S3:
    if k not in ("per_workbook", "per_paper"):
        print(f"S3[{k}]:", str(S3[k])[:300])

PM = {}
PM_HUB = {}
for hub, pl in S1["hub_papers"].items():
    for p in pl:
        PM[p["pmid"]] = p
        PM_HUB.setdefault(p["pmid"], []).append(hub)

print("\nHub counts S1:", {k: len(v) for k, v in S1["hub_papers"].items()})
disk_by_hub = Counter(v["hub"] for v in S2["final_disk_by_pmid"].values())
print("Hub counts S2 (open-Excel):", dict(disk_by_hub))
wb_by_hub = Counter()
xls_by_hub = Counter()
for pmid, info in S2["final_disk_by_pmid"].items():
    h = info["hub"]
    wb_by_hub[h] += len(info["files"])
    xls_by_hub[h] += sum(1 for f in info["files"] if f.lower().endswith(".xls"))
print("WB counts by hub:", dict(wb_by_hub), "total=", sum(wb_by_hub.values()))
print("Legacy .xls by hub:", dict(xls_by_hub), "total=", sum(xls_by_hub.values()))

# Check Arm-1 distinct senior PIs & primary affiliations
for arm_hub, kw in [("C114_Arm1_ShanghaiTech", "shanghaitech"), ("C114_Arm1_WIV_CAS", "wuhan institute of virology")]:
    pmids = [pm for pm, inf in S2["final_disk_by_pmid"].items() if inf["hub"] == arm_hub]
    last_authors = []
    prim_cnt = 0
    non_prim = []
    for pm in sorted(pmids):
        p = PM[pm]
        la = p["authors"][-1]
        last_authors.append(la["full_name"])
        affs = la.get("affiliations", [])
        is_prim = bool(affs) and (kw in affs[0].lower())
        if is_prim:
            prim_cnt += 1
        else:
            non_prim.append((pm, la["full_name"], affs[:2]))
    print(f"\n{arm_hub}: n={len(pmids)}, distinct_LA={len(set(last_authors))}, primary_aff0_match={prim_cnt}/{len(pmids)}")
    for x in non_prim:
        print("  non-primary aff0:", x)

# Check Arm-2 Direct-PI vs Middle-Co-Author counts
ARM2_TARGETS = {
    "C114_Arm2_CAMS_PingpingLi": ["pingping li", "ping-ping li"],
    "C114_Arm2_ION_ZhenLiu_QiangSun": ["zhen liu", "qiang sun"],
    "C114_Arm2_ION_HaiboZhou": ["haibo zhou", "hai-bo zhou"],
    "C114_Arm2_WIV_MinHuaLuo": ["min-hua luo", "minhua luo"],
    "C114_Arm2_Fudan_DuojiaoWu_YanLu": ["duojiao wu", "duo-jiao wu", "yan lu"],
    "C114_Arm2_AHMU_GangqiaoZhou": ["gangqiao zhou", "gang-qiao zhou"],
    "C114_Arm2_AHMU_ZongweiLi": ["zongwei li", "zong-wei li"],
    "C114_Arm2_AHMU_JiajieTu": ["jiajie tu", "jia-jie tu"],
}
print("\n=== ARM 2 DIRECT-PI vs MIDDLE-COAUTHOR BREAKDOWN ===")
for hub, targets in ARM2_TARGETS.items():
    pmids = [pm for pm, inf in S2["final_disk_by_pmid"].items() if inf["hub"] == hub]
    direct, mid, unk = [], [], []
    for pm in sorted(pmids):
        p = PM[pm]
        auths = p.get("authors", [])
        la_name = auths[-1]["full_name"].lower() if auths else ""
        # Check last author or corresponding email
        is_direct = False
        matched_roles = []
        for idx, au in enumerate(auths):
            fn = au["full_name"].lower()
            if any(t == fn or t in fn for t in targets):
                has_email = any("@" in a for a in au.get("affiliations", []))
                is_last = (idx == len(auths) - 1)
                is_second_last_corr = (idx >= len(auths) - 3 and has_email)
                if is_last or has_email:
                    is_direct = True
                matched_roles.append(f"{au['full_name']}#{idx+1}/{len(auths)}(email={has_email},last={is_last})")
        if is_direct:
            direct.append((pm, matched_roles))
        elif matched_roles:
            mid.append((pm, matched_roles))
        else:
            unk.append((pm, [a["full_name"] for a in auths[-3:]]))
    print(f"  {hub}: total_excel={len(pmids)} | direct_PI={len(direct)} {[x[0] for x in direct]} | middle={len(mid)} {[x[0] for x in mid]} | unk={len(unk)}")

print("\n=== ALL 13 VERIFIED L1/L2 HITS EXACT METADATA ===")
print("PM keys sample:", list(PM["42248902"].keys()))
HITS = ["42248902","41730905","42115176","43079083","39122688","38342927","38071238","37903783","36050503","42230551","38319415","34887590","37157031"]
for pmid in HITS:
    p = PM[pmid]
    au = p["authors"]
    corrs = [a["full_name"] for a in au if any("@" in af for af in a.get("affiliations", []))]
    j = p.get("journal") or p.get("journal_title") or p.get("journal_iso") or p.get("journal_abbr") or p.get("medline_ta") or ""
    yr = p.get("year") or p.get("pub_year") or ""
    hub = S2["final_disk_by_pmid"].get(pmid, {}).get("hub") or (PM_HUB.get(pmid, [""])[0] + " [PMC_XML_ONLY]")
    print(f"  PMID {pmid} | {yr} | {j} | DOI={p.get('doi')} | PMC={p.get('pmcid')} | hub={hub}")
    print(f"    Title: {p.get('title')}")
    print(f"    FA={au[0]['full_name']} | LA={au[-1]['full_name']} | Corrs={corrs}")

# Live check exact DOI for 43079083 and 41951736
for pmid in ["43079083", "41951736"]:
    doi = PM[pmid]["doi"]
    slug = doi.split("/")[-1]
    r = requests.get(f"https://www.nature.com/articles/{slug}", headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
    flags = [lbl for pat, lbl in [(r"Author Correction to this article","AUTHOR_CORR"),(r"Publisher Correction to this article","PUB_CORR"),(r"This article has been retracted","RETRACTED")] if re.search(pat, r.text, re.I)]
    print(f"  LIVE CHECK {pmid} ({doi}): HTTP {r.status_code} | flags={flags}")
