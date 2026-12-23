import csv
import json
import os
import random
import re
from collections import Counter

SEED = 20261216
OUT_DIR = r"d:\coding\论文审查\reports\red_team_ADV16_non_nature_excel_and_pdfvec"
os.makedirs(OUT_DIR, exist_ok=True)

MASTER = r"d:\coding\论文审查\ledger\macro_analysis\live_unique_l1_papers_master.csv"
TOP100 = r"d:\coding\论文审查\ledger\macro_analysis\top100_p0_serial_labs.csv"
BH = r"d:\coding\论文审查\reports\bohuang_complete_25yr_forensic_dossier\bohuang_master_verified_hits_dedup.csv"
ADV9 = r"d:\coding\论文审查\reports\red_team_ADV9_nature_flagships_sample40\adv9_verdicts.csv"


def load_dois(path):
    s = set()
    if not os.path.exists(path):
        return s
    with open(path, encoding="utf-8-sig", errors="ignore") as f:
        for row in csv.DictReader(f):
            for k in ("doi", "DOI"):
                v = (row.get(k) or "").strip().lower()
                if v:
                    s.add(v)
    return s


excl = load_dois(TOP100) | load_dois(BH) | load_dois(ADV9)


def classify_publisher(journal, doi):
    jl = (journal or "").lower().strip()
    dl = (doi or "").lower().strip()
    # EMBO Press first (2024+ uses 10.1038/s44318/s44319/s44321)
    if "embo" in jl or "mol syst biol" in jl or dl.startswith("10.15252/") or re.match(r"^10\.1038/s443(18|19|20|21)-", dl):
        return "EMBO"
    # Exclude Nature / Springer Nature flagship & Communications journals
    if (
        dl.startswith("10.1038/")
        or re.search(r"\b(nature|nat\.?|communications|commun\.?|scientific reports|npj)\b", jl)
    ):
        return "EXCLUDE_NATURE"
    if "jci" in jl or "journal of clinical investigation" in jl or "j clin invest" in jl or dl.startswith("10.1172/"):
        return "JCI"
    if "plos" in jl or dl.startswith("10.1371/"):
        return "PLOS"
    if "elife" in jl or dl.startswith("10.7554/"):
        return "eLife"
    if "science advances" in jl or "sci adv" in jl or "science translational" in jl or dl.startswith("10.1126/"):
        return "Science/AAAS"
    if (
        dl.startswith("10.1016/")
        or re.search(r"\b(cell reports|neuron|iscience|immunity|cancer cell|molecular cell|developmental cell|cell)\b", jl)
        and "cell proliferation" not in jl
        and "cell death" not in jl
        and "cell research" not in jl
        and "journal of cell biology" not in jl
    ):
        return "Cell Press / Elsevier"
    return "Other (Wiley/PNAS/BMC/etc.)"


with open(MASTER, encoding="utf-8-sig", errors="ignore") as f:
    rows = list(csv.DictReader(f))

pdf_vec = []
pools = {}
for r in rows:
    mod = (r.get("l1_modalities") or "")
    all_mod = (r.get("all_modalities") or "")
    d = (r.get("doi") or "").strip().lower()
    if "pdf-vector" in (mod + " " + all_mod).lower():
        item = dict(r)
        item["stratum"] = "PDF-Vector"
        item["pub_group"] = "PDF-Vector (Nat Commun)"
        pdf_vec.append(item)
        continue
    if "Source Data Excel" not in mod:
        continue
    if d in excl:
        continue
    pub = classify_publisher(r.get("journal", ""), d)
    if pub == "EXCLUDE_NATURE":
        continue
    pools.setdefault(pub, []).append(r)

print("PDF-Vector count:", len(pdf_vec))
print("Non-Nature Excel pool sizes (after excluding Top-100, BH, ADV9):")
for k, v in sorted(pools.items(), key=lambda x: -len(x[1])):
    print(f"  {k:30s}: {len(v)}")

# Deterministic stratified sampling with SEED=20261216
rng = random.Random(SEED)
quotas = {
    "JCI": 8,
    "PLOS": 8,
    "eLife": 7,
    "EMBO": 6,
    "Science/AAAS": 5,
    "Cell Press / Elsevier": 4,
    "Other (Wiley/PNAS/BMC/etc.)": 2,
}

selected = []
for item in pdf_vec:
    selected.append(item)

for pub, q in quotas.items():
    pool = list(pools.get(pub, []))
    pool.sort(key=lambda x: (x.get("doi") or "").lower())
    take = min(q, len(pool))
    picked = rng.sample(pool, take)
    for r in picked:
        item = dict(r)
        item["stratum"] = "Non-Nature Excel"
        item["pub_group"] = "Cell Press / Other" if pub in ("Cell Press / Elsevier", "Other (Wiley/PNAS/BMC/etc.)") else pub
        item["pub_subgroup"] = pub
        selected.append(item)

print(f"\nTotal selected: {len(selected)} (PDF-Vector={len(pdf_vec)}, Excel={len(selected)-len(pdf_vec)})")
gc = Counter(x["pub_group"] for x in selected)
for g, c in gc.items():
    print(f"  {g:30s}: {c}")

# Write manifest CSV and JSON
fieldnames = [
    "idx", "stratum", "pub_group", "pub_subgroup", "doi", "pmcid", "pmid",
    "pub_year", "journal", "l1_modalities", "excel_mechanisms",
    "clusters", "institution", "pi_or_corresponding", "title", "evidence_brief"
]
csv_path = os.path.join(OUT_DIR, "adv16_manifest.csv")
with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for i, x in enumerate(selected, 1):
        row = {k: x.get(k, "") for k in fieldnames}
        row["idx"] = i
        if not row["pub_subgroup"]:
            row["pub_subgroup"] = row["pub_group"]
        w.writerow(row)

json_path = os.path.join(OUT_DIR, "adv16_manifest.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump({
        "seed": SEED,
        "excl_counts": {"top100": len(load_dois(TOP100)), "bh": len(load_dois(BH)), "adv9": len(load_dois(ADV9)), "total_excl": len(excl)},
        "pool_sizes": {k: len(v) for k, v in pools.items()},
        "quotas": quotas,
        "total_selected": len(selected),
        "papers": [
            {k: x.get(k, "") for k in fieldnames if k != "idx"} | {"idx": i}
            for i, x in enumerate(selected, 1)
        ],
    }, f, ensure_ascii=False, indent=2)

print("Wrote:", csv_path)
print("Wrote:", json_path)
