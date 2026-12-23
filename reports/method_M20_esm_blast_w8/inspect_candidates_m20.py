import json

cands = json.load(open(r"d:\coding\论文审查\reports\method_M20_esm_blast_w8\candidates_m20.json", encoding="utf-8"))

def fmt_hit(h):
    if not h:
        return "-"
    if isinstance(h, dict):
        return f"{h.get('gene','?')}/{h.get('species','?')}/{h.get('mm','?')}mm/{h.get('acc','?')}"
    return str(h)[:60]

lines = []
for i, c in enumerate(cands, 1):
    ev = str(c.get("evidence", "")).replace("\n", " ")[:180]
    line = (
        f"[{i:03d}] {c.get('defect_type','')} | {c.get('pmcid','')} ({c.get('year','')}, {c.get('journal_key','')}) "
        f"| {c.get('source_channel','')} | {c.get('assay_type','')} "
        f"| gene={c.get('gene_raw','')} (norm={c.get('gene_norm','')}) "
        f"| sp={c.get('species','')} / psp={c.get('paper_species','')} "
        f"| F={fmt_hit(c.get('f_hit'))} | R={fmt_hit(c.get('r_hit'))} "
        f"| cap={str(c.get('caption',''))[:40]} | ev={ev}"
    )
    lines.append(line)

out_p = r"d:\coding\论文审查\reports\method_M20_esm_blast_w8\candidates_m20_full.txt"
with open(out_p, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"Wrote {len(lines)} lines to {out_p}")
for l in lines:
    print(l[:260])
