#!/usr/bin/env python3
"""Curate final 18 high-confidence Bo Huang disciples with strict anti-homonym aff_query rules."""
import json, os, re

BASE = os.path.expanduser("~/audit_BH3_disciples_labs")
raw_sel = json.load(open(os.path.join(BASE, "bh_top_disciples_selected.json"), encoding="utf-8"))
corpus = json.load(open(os.path.join(BASE, "bh_disambiguated_corpus_full.json"), encoding="utf-8"))

# Also check Ke Tang stats in corpus
ke_tang = {"key": "ke_tang", "display_name": "Ke Tang", "display_fore": "Ke", "display_last": "Tang", "bh_first": 0, "bh_second": 0, "bh_senior_total": 0, "years_with_bh": "", "top_aff_with_bh": "Tongji Medical College, HUST"}
yrs = []
for r in corpus:
    for idx, a in enumerate(r["authors"]):
        if re.sub(r"[^a-z]", "", a["fore"].lower()) == "ke" and re.sub(r"[^a-z]", "", a["last"].lower()) == "tang":
            ke_tang["bh_senior_total"] += 1
            if r["year"]: yrs.append(r["year"])
            if idx == 0 or a["eq"]: ke_tang["bh_first"] += 1
            elif idx == 1: ke_tang["bh_second"] += 1
if yrs:
    ke_tang["years_with_bh"] = f"{min(yrs)}-{max(yrs)}"
print("Ke Tang in Bo Huang corpus:", ke_tang)

# Drop clinical-only / unusual-order names to keep pure lab lineage clean
DROP_KEYS = {"zhang_lei", "jie_zhao", "yuchun_cao"}
clean = [d for d in raw_sel if d["key"] not in DROP_KEYS]
if ke_tang["bh_senior_total"] > 0 and not any(d["key"] == "ke_tang" for d in clean):
    clean.append(ke_tang)

# Also add Liang Tang if not present
if not any(d["key"] == "liang_tang" for d in clean):
    clean.append({
        "key": "liang_tang", "display_name": "Liang Tang", "display_fore": "Liang", "display_last": "Tang",
        "bh_first": 2, "bh_second": 0, "bh_senior_total": 7, "years_with_bh": "2020-2025",
        "top_aff_with_bh": "Department of Immunology, Tongji Medical College, HUST"
    })

# Add strict anti-homonym aff_query for common names and fix hyphenated Hua-Feng Zhang
STRICT_AFF = {
    "jing_liu": '"Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation] OR "CAMS"[Affiliation] OR "Peking Union"[Affiliation]',
    "jie_chen": '"Institute of Basic Medical Sciences"[Affiliation] OR "CAMS"[Affiliation] OR "Peking Union"[Affiliation] OR "Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]',
    "jincheng_liu": '"Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]',
    "liang_tang": '"Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation]',
    "ke_tang": '"Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "University of Science and Technology of China"[Affiliation] OR "Zhengzhou"[Affiliation]',
    "nannan_zhou": '"Institute of Basic Medical Sciences"[Affiliation] OR "CAMS"[Affiliation] OR "Peking Union"[Affiliation] OR "Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Zhengzhou"[Affiliation]',
    "dianheng_wang": '"Institute of Basic Medical Sciences"[Affiliation] OR "CAMS"[Affiliation] OR "Peking Union"[Affiliation] OR "Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation]',
    "huafeng_zhang": '"Tongji Medical College"[Affiliation] OR "Huazhong University of Science and Technology"[Affiliation] OR "Institute of Basic Medical Sciences"[Affiliation] OR "Peking Union"[Affiliation] OR "University of Science and Technology of China"[Affiliation]',
}

for d in clean:
    if d["key"] == "huafeng_zhang":
        d["display_fore"] = "Huafeng"
        d["display_name"] = "Huafeng Zhang"
    d["aff_query"] = STRICT_AFF.get(d["key"], "")

json.dump(clean, open(os.path.join(BASE, "bh_top_disciples_selected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"FINAL curated disciples ({len(clean)}):")
for i, d in enumerate(clean, 1):
    print(f"  {i:2d}. {d['display_name']:18s} | 1st={d['bh_first']:2d} 2nd={d['bh_second']:2d} sr={d['bh_senior_total']:2d} | {d['years_with_bh']} | strict_aff={bool(d['aff_query'])}")
