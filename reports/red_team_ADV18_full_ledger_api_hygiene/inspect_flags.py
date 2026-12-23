import json

with open(r"d:\coding\论文审查\reports\red_team_ADV18_full_ledger_api_hygiene\adv18_r2_results.json", encoding="utf-8") as f:
    res = json.load(f)

print("=== PURGE_NOTICE_DOI ===")
for r in res:
    if r["is_notice_doi"]:
        print(r["doi"], "|", r["old_pmid"], "->", r["verified_pmid"], "|", r["journal"], "|", r["notice_reason"], "|", r["title"][:120])

print("\n=== EOC ===")
for r in res:
    if r["live_status"] == "EOC":
        print(r["doi"], "|", r["verified_pmid"], "|", r["journal"], "|", r["correction_or_retraction_doi"], "|", r["correction_or_retraction_notes"], "|", r["title"][:100])

print("\n=== NON_MAINLAND & AFFIL_UNAVAILABLE ===")
for r in res:
    if r["non_mainland_flag"] != "MAINLAND_OK":
        print(r["non_mainland_flag"], "|", r["doi"], "|", r["verified_pmid"], "|", r["journal"], "| affs:", [a[:120] for a in r["affs_sample"][:2]])

print("\n=== CR NON-200 ===")
for r in res:
    if r["cr_status"] != 200:
        print("CR=", r["cr_status"], "|", r["doi"], "| epmc=", r["epmc_found"], "| pmid=", r["old_pmid"], "->", r["verified_pmid"], "|", r["journal"], "|", r["title"][:80])

print("\n=== STILL_BLANK / UNVERIFIED_OLD ===")
for r in res:
    if r["pmid_status"] in ("STILL_BLANK", "UNVERIFIED_OLD"):
        print(r["pmid_status"], "|", r["doi"], "| old=", r["old_pmid"], "| verified=", r["verified_pmid"], "|", r["journal"], "|", r["title"][:80])

print("\n=== FIXED PMIDS (all) ===")
fixed = [r for r in res if r["pmid_status"] == "FIXED"]
print(f"Total FIXED: {len(fixed)}")
for r in fixed[:15]:
    print(f"  {r['doi']} | old={r['old_pmid']} -> verified={r['verified_pmid']} | {r['journal']} | {r['title'][:60]}")

print("\n=== CORRECTION (sample 10 / total) ===")
corr = [r for r in res if r["live_status"] == "CORRECTION"]
print(f"Total CORRECTION: {len(corr)}")
for r in corr[:10]:
    print(f"  {r['doi']} | {r['verified_pmid']} | {r['journal']} | notice={r['correction_or_retraction_doi']} | {r['correction_or_retraction_notes'][:80]}")
