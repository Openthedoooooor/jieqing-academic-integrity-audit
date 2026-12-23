import json
d = json.load(open(r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec\adv16_full_verified_rows.json", encoding="utf-8"))
for doi in [
    "10.1038/s41467-026-78361-8",
    "10.1038/s41467-022-34253-1",
    "10.1371/journal.pbio.3001522",
    "10.1038/s44319-026-00759-8",
    "10.1016/j.neuron.2025.09.006",
    "10.1016/j.xcrm.2025.102292",
]:
    print(f"\n================ {doi} ================")
    for entry in d.get(doi, []):
        print("FILE:", entry["file"])
        for k, v in entry["row"].items():
            print(f"  {k}: {str(v)[:500]}")
