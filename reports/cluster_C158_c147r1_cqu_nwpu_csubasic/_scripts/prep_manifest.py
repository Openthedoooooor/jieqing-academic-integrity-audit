import json
from pathlib import Path

p = Path.home() / "audit_C158/meta/manifest.json"
m = json.loads(p.read_text(encoding="utf-8"))
STRATA = {
    "C158_A1_SDFMU_ZhimingLu": ("Ring1_C147_H01_SDFMU", "Shandong First Medical University / Shandong Provincial Hospital"),
    "C158_A2_SHU_QingxunHu": ("Ring1_C132_H03_SHU", "Shanghai University"),
    "C158_B1_CQU_Ring3": ("Ring3_Baseline_CQU", "Chongqing University (CQU)"),
    "C158_B2_NWPU_Ring3": ("Ring3_Baseline_NWPU", "Northwestern Polytechnical University (NWPU)"),
    "C158_B3_CSUBasic_Ring3": ("Ring3_Baseline_CSU_Basic", "Central South University (Campus Basic Life Sci / Basic Med Sci, excl. Xiangya)"),
}
papers = []
for hub, plist in m.items():
    if hub == "papers" or not isinstance(plist, list):
        continue
    st, inst = STRATA[hub]
    for r in plist:
        r2 = dict(r)
        r2["hub_id"] = hub
        r2["stratum"] = st
        r2["institution"] = inst
        r2["pi_name"] = r.get("matched_author") or r.get("last_author", "")
        papers.append(r2)
m["papers"] = papers
p.write_text(json.dumps(m, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"Prepared manifest papers={len(papers)}")
