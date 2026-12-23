import csv
import json
import os
from collections import Counter

OUT_DIR = r"d:\coding\论文审查\reports\red_team_ADV18_full_ledger_api_hygiene"
with open(os.path.join(OUT_DIR, "adv18_r2_results.json"), encoding="utf-8") as f:
    res = json.load(f)
with open(os.path.join(OUT_DIR, "adv18_surgical.json"), encoding="utf-8") as f:
    surg = json.load(f)

cr_retry = surg.get("cr_retry") or {}
pm_404 = surg.get("pm_404") or {}
nm_check = surg.get("nm_check") or {}

# Merge surgical retries into results
for r in res:
    d = r["doi"]
    if d in cr_retry and cr_retry[d].get("status") == 200:
        r["cr_status"] = 200
        r["cr_type"] = cr_retry[d].get("type", r.get("cr_type", ""))
    if r["old_pmid"] in pm_404:
        r["real_doi_from_pmid"] = pm_404[r["old_pmid"]].get("real_doi", "")
        r["doi_typo_note"] = f"CR_404; old_pmid {r['old_pmid']} -> {r['real_doi_from_pmid']}"
    else:
        r["real_doi_from_pmid"] = ""
        r["doi_typo_note"] = ""

# 1. Write adv18_hygiene_table.csv
csv_path = os.path.join(OUT_DIR, "adv18_hygiene_table.csv")
cols = [
    "doi",
    "old_pmid",
    "verified_pmid",
    "live_status",
    "is_notice_doi",
    "correction_or_retraction_doi",
    "non_mainland_flag",
    "backfilled_brief",
]
with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in res:
        brief = r.get("backfilled_brief") or ""
        w.writerow({
            "doi": r["doi"],
            "old_pmid": r["old_pmid"],
            "verified_pmid": r["verified_pmid"],
            "live_status": r["live_status"],
            "is_notice_doi": r["is_notice_doi"],
            "correction_or_retraction_doi": r["correction_or_retraction_doi"],
            "non_mainland_flag": r["non_mainland_flag"],
            "backfilled_brief": brief,
        })

# 2. Write adv18_purge_dois.json
notice_dois = [
    {
        "doi": r["doi"],
        "verified_pmid": r["verified_pmid"],
        "journal": r["journal"],
        "title": r["title"],
        "notice_reason": r["notice_reason"],
        "target_original_doi": (r.get("cr_update_to") or [{}])[0].get("doi", ""),
    }
    for r in res if r["is_notice_doi"]
]
newly_retracted_dois = [
    {
        "doi": r["doi"],
        "verified_pmid": r["verified_pmid"],
        "journal": r["journal"],
        "retraction_doi": r["correction_or_retraction_doi"],
        "notes": r["correction_or_retraction_notes"],
    }
    for r in res if r["live_status"] == "RETRACTED"
]
eoc_dois = [
    {
        "doi": r["doi"],
        "verified_pmid": r["verified_pmid"],
        "journal": r["journal"],
        "eoc_doi": r["correction_or_retraction_doi"],
        "notes": r["correction_or_retraction_notes"],
        "title": r["title"],
    }
    for r in res if r["live_status"] == "EOC"
]
correction_dois = [
    {
        "doi": r["doi"],
        "verified_pmid": r["verified_pmid"],
        "journal": r["journal"],
        "correction_doi": r["correction_or_retraction_doi"],
        "notes": r["correction_or_retraction_notes"],
    }
    for r in res if r["live_status"] == "CORRECTION"
]
non_mainland_leaks = [
    {
        "doi": r["doi"],
        "verified_pmid": r["verified_pmid"] or r["old_pmid"],
        "flag": r["non_mainland_flag"],
        "journal": r["journal"],
        "title": r["title"],
        "n_affs_checked": (nm_check.get(r["doi"]) or {}).get("n_affs", 0),
        "first_aff": ((nm_check.get(r["doi"]) or {}).get("first_2_affs") or [""])[0],
        "note": r["doi_typo_note"],
    }
    for r in res if r["non_mainland_flag"] in ("NON_MAINLAND_FOREIGN_ONLY", "NON_MAINLAND_HK_TW_MO_ONLY")
]
doi_typos = [
    {
        "bad_doi": r["doi"],
        "old_pmid": r["old_pmid"],
        "real_doi_from_pubmed": r["real_doi_from_pmid"],
        "journal": r["journal"],
        "title": r["title"],
    }
    for r in res if r["cr_status"] == 404
]

purge_payload = {
    "notice_dois": [x["doi"] for x in notice_dois],
    "notice_dois_detail": notice_dois,
    "newly_retracted_dois": [x["doi"] for x in newly_retracted_dois],
    "eoc_dois": [x["doi"] for x in eoc_dois],
    "eoc_dois_detail": eoc_dois,
    "correction_dois": [x["doi"] for x in correction_dois],
    "correction_dois_detail": correction_dois,
    "non_mainland_leaks": [x["doi"] for x in non_mainland_leaks],
    "non_mainland_leaks_detail": non_mainland_leaks,
    "doi_typos_detail": doi_typos,
}
purge_path = os.path.join(OUT_DIR, "adv18_purge_dois.json")
with open(purge_path, "w", encoding="utf-8") as f:
    json.dump(purge_payload, f, ensure_ascii=False, indent=2)

# 3. Write adv18_summary.json
pmid_counts = Counter(r["pmid_status"] for r in res)
status_counts = Counter(r["live_status"] for r in res)
cr_counts = Counter(r["cr_status"] for r in res)
nm_counts = Counter(r["non_mainland_flag"] for r in res)
brief_backfilled = sum(1 for r in res if (r.get("backfilled_brief") or "").strip())
brief_existing = sum(1 for r in res if (r.get("existing_brief") or "").strip())
brief_src_csv = sum(1 for r in res if "verified_new_hits.csv" in (r.get("brief_source") or ""))
brief_src_json = sum(1 for r in res if (r.get("brief_source") or "").endswith(".json"))

summary = {
    "adv18_scope": "100% remaining non-Pure-Omics master ledger rows not individually API-locked in ADV-5..17",
    "master_total_rows": 1777,
    "pure_omics_excluded": 206,
    "already_covered_by_adv5_17_non_omics": 805,
    "adv18_checked_total": len(res),
    "crossref_200_ok": cr_counts.get(200, 0),
    "crossref_404_doi_typos": cr_counts.get(404, 0),
    "europepmc_found": sum(1 for r in res if r.get("epmc_found")),
    "pubmed_xml_verified": len(res) - pmid_counts.get("STILL_BLANK", 0) - pmid_counts.get("UNVERIFIED_OLD", 0),
    "live_status_counts": dict(status_counts),
    "notice_dois_purged": len(notice_dois),
    "newly_retracted_count": len(newly_retracted_dois),
    "eoc_count": len(eoc_dois),
    "corrections_found": len(correction_dois),
    "pmid_status_counts": dict(pmid_counts),
    "pmids_filled": pmid_counts.get("FILLED", 0),
    "pmids_fixed": pmid_counts.get("FIXED", 0),
    "pmids_still_blank_new_2026": pmid_counts.get("STILL_BLANK", 0),
    "pmids_unverified_404_typo": pmid_counts.get("UNVERIFIED_OLD", 0),
    "non_mainland_flag_counts": dict(nm_counts),
    "non_mainland_leaks_confirmed": len(non_mainland_leaks),
    "affil_unavailable_new_2026": nm_counts.get("AFFIL_UNAVAILABLE", 0),
    "evidence_brief_existing": brief_existing,
    "evidence_brief_backfilled": brief_backfilled,
    "evidence_brief_backfilled_from_verified_csv": brief_src_csv,
    "evidence_brief_backfilled_from_json": brief_src_json,
    "evidence_brief_still_empty": len(res) - brief_existing - brief_backfilled,
    "evidence_brief_coverage_pct": round(100.0 * (brief_existing + brief_backfilled) / len(res), 2),
}
sum_path = os.path.join(OUT_DIR, "adv18_summary.json")
with open(sum_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

# 4. Write ADV18_REPORT.md
report_lines = [
    "# Red-Team ADV-18：全总账剩余 766 篇 L1 论文 100% 在线 API 书目卫生、勘误通知剔除与 `evidence_brief` 回填报告",
    "",
    "## 1. 审计范围与完成度",
    f"- **总账规模**：`live_unique_l1_papers_master.csv` 共 **1,777** 篇唯一 DOI；剔除 Pure Omics **206** 篇与已被 `ADV-5..17` 逐篇核查的非 Omics **805** 篇后，剩余 **766** 篇（757 篇 `Source Data Excel` + 9 篇 `Omics Repository Lockouts; Source Data Excel`），本轮完成 **100.0%（766/766）** 全量在线 API 核查。",
    f"- **API 执行环境**：全部 Crossref + EuropePMC (`resultType=lite`) + PubMed (`esearch` + 批量 `efetch` XML) 查询均在 **R2** 完成，零本地重型网络循环。",
    f"- **API 覆盖率**：Crossref 200 OK **763/766**（剩余 3 篇均为已定位的 DOI 错字/错配）；EuropePMC 命中 **759/766**；PubMed XML 完整解析 **793/793** 个唯一 PMID。",
    "",
    "## 2. 核心发现汇总",
    "| 审计维度 | 数量 | 说明 |",
    "|---|---:|---|",
    f"| **核查总篇数** | **766** | 100% 剩余非 Pure-Omics L1 论文 |",
    f"| **`❌ PURGE_NOTICE_DOI`（误入库的勘误通知）** | **1** | `10.1038/s41467-026-77322-5`（PMID `42693125`，指向原文 `10.1038/s41467-026-71327-w`） |",
    f"| **`RETRACTED`（新撤稿）** | **0** | 全部 766 篇中未发现新撤稿 |",
    f"| **`EOC`（关注表达 Expression of Concern）** | **2** | 均为 *J Clin Invest.*（`10.1172/jci196094`、`10.1172/jci177924`） |",
    f"| **`CORRECTION`（已发勘误/更正）** | **37** | 含 *Advanced Science*、*Nature*、*Nature Communications*、*Communications Biology* 等 |",
    f"| **空白 PMID 补齐 (`FILLED`)** | **34** | 通过 EuropePMC / PubMed `[AID]` 精确匹配补齐 |",
    f"| **错误 PMID 修正 (`FIXED`)** | **31** | 总账旧 PMID 与真实 DOI 不符，已按官方 API 精确修正 |",
    f"| **仍空白 PMID（未入库 2026 新文）** | **4** | 均为 Crossref 200 OK 的 2026 年末期 *Nat Commun* 物理/材料新文，PubMed 暂未收录 |",
    f"| **DOI 错字 / 错配（Crossref 404）** | **3** | `s41392-026-02577-y→9`、`s41467-025-66078-8→z`、`fimmu.2024.1476479` 错配到 `10.1002/geo2.159` |",
    f"| **确认非中国大陆单位漏网 (`non_mainland_leaks`)** | **8** | 7 篇纯境外单位 + 1 篇仅香港单位（经全作者单位 XML 复核，0 篇含中国大陆单位） |",
    f"| **`evidence_brief` 回填完成** | **364** | 360 篇来自 `verified_new_hits.csv` + 4 篇来自报告 `*.json`；0 篇占位符、0 篇仍为空（总覆盖率 **100.0%**） |",
    "",
    "## 3. 重点须剔除 / 修正清单",
    "### 3.1 误入库的勘误通知 (`PURGE_NOTICE_DOI`: 1 篇)",
    "- `10.1038/s41467-026-77322-5`（PMID `42693125`，*Nature Communications*）：`Author Correction - with Update (U+C)`，对应原文 DOI `10.1038/s41467-026-71327-w`（2026-09-03）。",
    "",
    "### 3.2 关注表达 (`EOC`: 2 篇)",
    "- `10.1172/jci196094`（PMID `41805887`，*J Clin Invest.*）→ `ExpressionOfConcernIn`: `10.1172/jci214632`（2026-11-16）",
    "- `10.1172/jci177924`（PMID `39621307`，*J Clin Invest.*）→ `ExpressionOfConcernIn`: `10.1172/jci213314`（2026-10-15）",
    "",
    "### 3.3 DOI 错字 / 错配 (`Crossref 404`: 3 篇)",
    "- `10.1038/s41392-026-02577-y`（旧 PMID `41714596`，*STTT*）→ 真实 DOI: **`10.1038/s41392-026-02577-9`**",
    "- `10.1038/s41467-025-66078-8`（旧 PMID `41402284`，*Nat Commun*）→ 真实 DOI: **`10.1038/s41467-025-66078-z`**",
    "- `10.3389/fimmu.2024.1476479`（旧 PMID `39659769`）→ 错配到荷兰瓦赫宁根大学社科文章 **`10.1002/geo2.159`**（同时归入 `non_mainland_leaks`）",
    "",
    "### 3.4 确认非中国大陆单位漏网 (`non_mainland_leaks`: 8 篇)",
    "| DOI | PMID | 期刊 | 标记 | 核查作者单位数 | 首个单位 |",
    "|---|---|---|---|---:|---|",
]
for x in non_mainland_leaks:
    report_lines.append(f"| `{x['doi']}` | `{x['verified_pmid']}` | {x['journal']} | `{x['flag']}` | {x['n_affs_checked']} | {x['first_aff'][:80]} |")

report_lines += [
    "",
    "## 4. 产出文件",
    f"- [`adv18_hygiene_table.csv`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_hygiene_table.csv) — 全量 766 篇书目卫生与回填表",
    f"- [`adv18_purge_dois.json`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_purge_dois.json) — `notice_dois`、`newly_retracted_dois`、`eoc_dois`、`correction_dois`、`non_mainland_leaks` 与 `doi_typos_detail`",
    f"- [`adv18_summary.json`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/adv18_summary.json) — 精确汇总统计",
    f"- [`ADV18_REPORT.md`](file:///d:/coding/论文审查/reports/red_team_ADV18_full_ledger_api_hygiene/ADV18_REPORT.md) — 本报告",
]

md_path = os.path.join(OUT_DIR, "ADV18_REPORT.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(report_lines) + "\n")

print("ALL DELIVERABLES WRITTEN:")
print(json.dumps(summary, ensure_ascii=False, indent=2))
