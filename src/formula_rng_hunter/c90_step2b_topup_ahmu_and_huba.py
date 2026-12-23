#!/usr/bin/env python3
"""
Cluster C90 Step 2b:
  1. Audit Li Bai, Rongying Zhang, and Chenhui Wang's non-review journals & rescue any PLOS/Nature/Springer/eLife/PMC xlsx/zip/rar!
  2. Top up C90_B2_AHMU_Hefei_Ring3 from 15 -> 28-32 open-Excel papers (strictly <= 3 per last author,
     excl. Hua Wang & ALL C1-C89!) by targeting AHMU 2021-2026 Nature Portfolio (Nat Commun, Commun Biol,
     Cell Death Dis, STTT, Cell Discov, Mol Psychiatry, NPJ, etc.) + PLOS + eLife!
  3. Fetch any newly added PMC XMLs & refresh step1/step2 manifests!
"""
import csv
import json
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import sys
OUT_DIR = Path("/home/auditor/10T3/paper_audit/cluster_C90_libai_cas_ion_ahmu")
sys.path.insert(0, str(OUT_DIR / "scripts"))
from c90_step1_enumerate_hubs import esearch, efetch_pubmed, check_rw
from c90_step2_harvest import (
    XLSX_ROOT, XML_DIR, GEO_ROOT, HUB_ORDER, SPREADSHEET_EXT_RE, ARCHIVE_EXT_RE,
    safe_slug, is_valid_excel_bytes, curl_text, curl_download_bytes, unpack_archive_bytes,
    harvest_one, batch_fetch_pmc_xmls,
)

S1 = json.loads((OUT_DIR / "step1_c90_enumerated.json").read_text(encoding="utf-8"))
PRIOR = json.loads((OUT_DIR / "prior_excluded_c1_c89.json").read_text(encoding="utf-8"))
excl_pmids = set(str(x) for x in PRIOR["pmids"])
excl_dois = set(str(x).strip().lower() for x in PRIOR["dois"])

# Track already-kept PMIDs/DOIs in C90
used_pmids = set(excl_pmids) | {p["pmid"] for plist in S1["hub_papers"].values() for p in plist}
used_dois = set(excl_dois) | {p["doi"].lower() for plist in S1["hub_papers"].values() for p in plist if p.get("doi")}


def try_plos_rescue(paper: dict) -> list[str]:
    doi = (paper.get("doi") or "").strip().lower()
    if not doi.startswith("10.1371/"):
        return []
    pmid = paper["pmid"]
    hub = paper["hub"]
    pdir = XLSX_ROOT / hub / f"{pmid}_{safe_slug(doi)}"
    if pdir.exists() and list(pdir.glob("*.xls*")):
        return sorted(str(x) for x in pdir.glob("*.xls*"))
    # PLOS journal slug mapping
    code, txt = curl_text(f"https://doi.org/{doi}", timeout=20)
    if code != 200 or not txt:
        return []
    saved = []
    for u in sorted(set(re.findall(r'https://journals\.plos\.org/[^"\'<>\s]+type=supplementary[^"\'<>\s]+', txt))):
        u = u.replace("&amp;", "&")
        raw = curl_download_bytes(u, timeout=25)
        if is_valid_excel_bytes(raw):
            pdir.mkdir(parents=True, exist_ok=True)
            fn = safe_slug(re.sub(r".*id=", "", u))
            if not SPREADSHEET_EXT_RE.search(fn):
                fn += ".xlsx"
            dest = pdir / fn
            dest.write_bytes(raw)
            saved.append(str(dest))
        elif raw[:2] == b"PK":
            s_arc, _ = unpack_archive_bytes(raw, ".zip", pdir, 18 - len(saved))
            saved.extend(s_arc)
    return saved


def main():
    t0 = time.time()
    # 1. Print journals of Li Bai, Rongying Zhang, Chenhui Wang and try PLOS rescue on ALL Hub A papers!
    for hk in ("C90_A1a_USTC_LiBai", "C90_A2a_HUST_RongyingZhang", "C90_A2b_HUST_ChenhuiWang"):
        nr = [p for p in S1["hub_papers"][hk] if not p["is_review"]]
        jc = Counter(p["journal_iso"] for p in nr)
        print(f"  {hk} non-review journals ({len(nr)}): {dict(jc.most_common(12))}")
        for p in nr:
            if p["doi"].lower().startswith("10.1371/"):
                sv = try_plos_rescue(p)
                if sv:
                    print(f"    PLOS RESCUED {hk} PMID={p['pmid']}: {len(sv)} xlsx")
            elif p["doi"].lower().startswith("10.1038/"):
                # Re-check nature.com directly to see why it had 0 xlsx
                slug = p["doi"].lower().split("10.1038/", 1)[1]
                code, txt = curl_text(f"https://www.nature.com/articles/{slug}", timeout=16)
                urls = re.findall(r'https://static-content\.springer\.com/esm/[^"\'<>\s]+', txt) if txt else []
                print(f"    Nature check {hk} PMID={p['pmid']} ({p['year']} {p['journal_iso']}): http={code}, esm_links={len(urls)}, exts={Counter(Path(u.split('?')[0]).suffix.lower() for u in urls)}")

    # 2. Top up C90_B2_AHMU_Hefei_Ring3 with high-Source-Data-rate Nature Portfolio + PLOS + eLife papers!
    q_b2_hi = (
        '"Anhui Medical University"[ad] AND 2021:2026[dp] AND ('
        '"Nat Commun"[ta] OR "Commun Biol"[ta] OR "Commun Med"[ta] OR "Nat Med"[ta] OR "Nat Immunol"[ta] '
        'OR "Nat Metab"[ta] OR "Nat Aging"[ta] OR "Nat Cell Biol"[ta] OR "Nat Biomed Eng"[ta] '
        'OR "Nat Struct Mol Biol"[ta] OR "Nat Microbiol"[ta] OR "Cell Discov"[ta] OR "Cell Res"[ta] '
        'OR "Signal Transduct Target Ther"[ta] OR "Cell Death Dis"[ta] OR "Cell Death Differ"[ta] '
        'OR "Mol Psychiatry"[ta] OR "Transl Psychiatry"[ta] OR "Oncogene"[ta] OR "Leukemia"[ta] '
        'OR "NPJ"[ta] OR "Elife"[ta] OR "PLoS Biol"[ta] OR "PLoS Genet"[ta] OR "PLoS Pathog"[ta] OR "BMC Biol"[ta]'
        ') NOT Review[pt] NOT "Published Erratum"[pt]'
    )
    cnt_hi, ids_hi = esearch(q_b2_hi, 400)
    new_ids = [pm for pm in ids_hi if pm not in used_pmids]
    print(f"\nAHMU high-yield Nature/PLOS/eLife pool: {cnt_hi} total, {len(new_ids)} not yet in C1-C90; fetching PubMed XML...")
    recs = efetch_pubmed(new_ids[:250])

    seen_pi = Counter(p["sublab"].lower().strip() for p in S1["hub_papers"]["C90_B2_AHMU_Hefei_Ring3"])
    added_b2 = []
    for pm in new_ids[:250]:
        r = recs.get(pm)
        if not r or r["is_notice"] or r["is_review"] or not r["authors"]:
            continue
        if r["pmid"] in used_pmids or (r.get("doi") and r["doi"].lower() in used_dois):
            continue
        au_names = {a["full_name"].lower().replace("-", " ").strip() for a in r["authors"]}
        if "hua wang" in au_names:
            continue
        last_au = r["authors"][-1]
        la_aff = " ".join(last_au["affs"]).lower()
        if "anhui medical university" not in la_aff:
            continue
        la_key = last_au["full_name"].lower().strip()
        if seen_pi[la_key] >= 3:
            continue
        seen_pi[la_key] += 1
        rc = dict(r)
        rc["hub"] = "C90_B2_AHMU_Hefei_Ring3"
        rc["sublab"] = last_au["full_name"]
        rc["matched_pi"] = [last_au["full_name"]]
        added_b2.append(rc)
        used_pmids.add(r["pmid"])
        if r.get("doi"):
            used_dois.add(r["doi"].lower())
        if len(added_b2) >= 55:
            break

    print(f"Selected {len(added_b2)} additional AHMU high-yield Nature/PLOS/eLife candidates across {len(seen_pi)} total distinct PIs!")
    S1["hub_papers"]["C90_B2_AHMU_Hefei_Ring3"].extend(added_b2)

    # Check RW on added_b2
    rw_new, _ = check_rw({p["pmid"]: p for p in added_b2})
    for p in added_b2:
        if p["pmid"] in rw_new:
            p["rw_hit"] = rw_new[p["pmid"]]

    # Update hub_summary for B2 & save S1
    plist = S1["hub_papers"]["C90_B2_AHMU_Hefei_Ring3"]
    S1["hub_summary"]["C90_B2_AHMU_Hefei_Ring3"].update({
        "total_new_enumerated": len(plist),
        "non_review_new": len([p for p in plist if not p["is_review"]]),
        "open_target_journals_new": len([p for p in plist if not p["is_review"]]),
        "with_pmcid_new": len([p for p in plist if p.get("pmcid")]),
        "distinct_sublabs": len(seen_pi),
        "errata_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "errata_in": p["errata_in"]} for p in plist if p["errata_in"]],
        "retraction_papers": [{"pmid": p["pmid"], "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "sublab": p["sublab"], "retraction_in": p["retraction_in"], "rw": p.get("rw_hit")} for p in plist if p["retraction_in"] or p.get("rw_hit")],
    })
    (OUT_DIR / "step1_c90_enumerated.json").write_text(json.dumps(S1, indent=2, ensure_ascii=False), encoding="utf-8")

    # Fetch missing PMC XMLs for added_b2 + harvest spreadsheets (10 threads!)
    # Re-run harvest_one on added_b2 (plus PLOS rescue)
    print(f"Harvesting open Source Data for {len(added_b2)} new AHMU candidates (10 threads)...")
    def harvest_b2_one(p):
        if p["doi"].lower().startswith("10.1371/"):
            sv = try_plos_rescue(p)
            if sv:
                return {"pmid": p["pmid"], "files": sv, "status": "plos_direct", "unpacked_archives": 0}
        return harvest_one(p)

    with ThreadPoolExecutor(max_workers=10) as ex:
        for res in ex.map(harvest_b2_one, added_b2):
            if res["files"]:
                print(f"  AHMU TOPUP HIT PMID={res['pmid']} ({res['status']}): {len(res['files'])} xlsx")

    # Fetch newly added PMC XMLs
    batch_fetch_pmc_xmls()

    # Rebuild full step2_c90_harvest_manifest.json cleanly
    S2_old = json.loads((OUT_DIR / "step2_c90_harvest_manifest.json").read_text(encoding="utf-8"))
    disk_by_pmid, hub_disk = {}, {}
    tot_p, tot_x = 0, 0
    print(f"\n=== FINAL POST-TOPUP C90 ON-DISK CORPUS ({time.time()-t0:.1f}s) ===")
    for hk in HUB_ORDER:
        hdir = XLSX_ROOT / hk
        pdirs = [d for d in sorted(hdir.glob("*")) if d.is_dir() and list(d.glob("*.xls*"))] if hdir.exists() else []
        xcnt = 0
        for d in pdirs:
            pm = d.name.split("_", 1)[0]
            fs = sorted(str(x) for x in d.glob("*.xls*"))
            disk_by_pmid[pm] = {"hub": hk, "files": fs}
            xcnt += len(fs)
        tot_p += len(pdirs)
        tot_x += xcnt
        hub_disk[hk] = {"papers_with_xlsx": len(pdirs), "total_xlsx": xcnt}
        print(f"  {hk:32s}: {len(pdirs):3d} papers / {xcnt:4d} spreadsheets")

    # Refresh omics_map across ALL cached PMC XMLs
    omics_map = {}
    for hk in HUB_ORDER:
        for p in S1["hub_papers"][hk]:
            accs = set(p.get("geo_sra", []))
            pmcid = (p.get("pmcid") or "").strip()
            if pmcid:
                xp = XML_DIR / f"{pmcid}.xml"
                if xp.exists():
                    body = re.split(r"<back\b|<ref-list\b", xp.read_text(encoding="utf-8", errors="ignore"), maxsplit=1)[0]
                    accs.update(re.findall(r"\b(?:GSE\d{4,7}|PRJNA\d{5,8}|PXD\d{5,7}|CRA\d{5,7})\b", body))
            if accs:
                omics_map[p["pmid"]] = {"hub": hk, "sublab": p.get("sublab", ""), "year": p["year"], "journal": p["journal_iso"], "doi": p["doi"], "pmcid": pmcid, "accessions": sorted(accs)}

    S2_old["final_disk_by_hub"] = hub_disk
    S2_old["final_disk_by_pmid"] = disk_by_pmid
    S2_old["xml_cached_count"] = len(list(XML_DIR.glob("*.xml")))
    S2_old["omics_discovered_by_pmid"] = omics_map
    (OUT_DIR / "step2_c90_harvest_manifest.json").write_text(json.dumps(S2_old, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  GRAND TOTAL C90 CORPUS: {tot_p} papers / {tot_x} spreadsheets (+ {S2_old['xml_cached_count']} PMC XMLs, {len(omics_map)} omics papers)")


if __name__ == "__main__":
    main()
