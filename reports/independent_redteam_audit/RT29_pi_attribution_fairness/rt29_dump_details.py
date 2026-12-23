#!/usr/bin/env python3
import json

r1 = json.load(open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT29_pi_attribution_fairness\rt29_r1_audit_results.json", encoding="utf-8"))

targets = [
    "Bo Huang", "Wen Liu", "Jun Cui", "Yong Xu", "Xiaoping Miao", "Yong Liu",
    "Peng Jiang", "Bo Zhong", "Xiao Yu", "Wei Li", "Yan Liu", "Sheng Wang",
    "Wei Zhao", "Lei Zhang", "Ji Li", "Zhiqiang Liu", "Chao Liu", "Zhi Zhang",
    "Bin Li", "Wei Zhang", "Yan Zhang", "Dali Li", "Li Zhang", "Hui Xie",
    "Jing Zhang", "Tao Wang", "Xinyang Hu", "Chaojun Li", "Tao Cheng",
    "Yang Hou", "Guozhi Xiao", "Zi-Jiang Chen", "Lei Zheng", "Aifu Lin",
    "Jing Liu", "Yuguo Chen"
]

lines = []
for t in targets:
    info = r1["master_pi_audit"].get(t)
    if not info:
        continue
    lines.append(f"\n=== {t} (n={info['paper_count']}, mid={info['middle_non_corr_count']}, hom_flag={info['homonym_collision_suspected']}, noncn={info['non_cn_corr_count']}) ===")
    for p in info["papers"]:
        pos = f"{p['pos']}/{p['total_authors']}({p['author_position']})" if p["pos"] else "NOT_FOUND"
        corr = "CORR" if p["is_corresponding"] else ("MID" if p["is_middle_non_corr"] else "SEN/OTH")
        nc = " NONCN" if p["non_cn_corr"] else ""
        rt = " RETR" if p["retracted"] else ""
        er = f" ERR({len(p['notices'])})" if p["notices"] else ""
        lines.append(f"  [{corr}{nc}{rt}{er}] {p['doi']} | {p['year']} | {p['journal'][:24]} | pos={pos} | orcid={p['orcid']} | oa={p['oa_id']} | inst={p['inst_fp']} | mod={p['modality'][:16]} | rawPI={p['master_pi_raw'][:45]}")
        if p["raw_aff_sample"]:
            lines.append(f"      aff: {p['raw_aff_sample'][:130]}")
        if p["emails"]:
            lines.append(f"      email: {p['emails']}")

out_txt = r"d:\coding\论文审查\reports\independent_redteam_audit\RT29_pi_attribution_fairness\detailed_dump.txt"
with open(out_txt, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"Wrote {out_txt} ({len(lines)} lines)")
