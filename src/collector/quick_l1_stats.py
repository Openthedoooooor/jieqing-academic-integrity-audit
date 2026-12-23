import csv
from collections import Counter
rows = list(csv.DictReader(open(r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv", encoding="utf-8-sig")))
pure_omics = sum(1 for r in rows if r["l1_modalities"].strip() == "Omics Repository Lockouts")
hard_core = len(rows) - pure_omics
nat_main = sum(1 for r in rows if r["journal"].strip().lower() == "nature")
nat_sub = sum(1 for r in rows if r["journal"].strip().lower().startswith("nature ") and r["journal"].strip().lower() != "nature communications")
nat_comm = sum(1 for r in rows if r["journal"].strip().lower() == "nature communications")
cns = sum(1 for r in rows if r["journal"].strip().lower() in ("nature", "science", "cell"))
print("Total unique unretracted Mainland CN L1:", len(rows))
print("Hard Core L1 (excl. pure omics):", hard_core)
print("Pure Omics Lockouts L1 only:", pure_omics)
print("CNS (Nature/Science/Cell) L1:", cns, "| Main Nature:", nat_main)
print("Nature Flagship Sub-journals (excl. Nat Commun):", nat_sub)
print("Nature Communications:", nat_comm)
print("Top 15 Journals:", Counter(r["journal"] for r in rows).most_common(15))
