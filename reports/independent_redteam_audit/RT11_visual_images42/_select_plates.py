import json
from pathlib import Path

with open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT11_visual_images42\_image_index.json", encoding="utf-8") as f:
    idx = json.load(f)

with open(r"d:\coding\论文审查\reports\red_team_ADV6_all_visual_images\visual_39_with_proofs.json", encoding="utf-8") as f:
    v39 = json.load(f)

v39_map = {r["doi"]: r.get("matched_imgs", []) for r in v39}

out = {}
for i, (doi, info) in enumerate(idx.items(), 1):
    canonical = [p for p in v39_map.get(doi, []) if Path(p).exists()]
    extras = [p for p in info["hits"] if p not in canonical and Path(p).exists()]
    out[doi] = {
        "idx": i,
        "pmcid": info["pmcid"],
        "pmid": info["pmid"],
        "verdict": info["verdict"],
        "stream": info["stream"],
        "canonical_plates": canonical,
        "extra_hits": extras[:5],
        "n_extra": len(extras),
    }
    tag = "CANON" if canonical else "NO_CANON"
    print(f"{i:2d}. {doi:30s} | {info['pmcid']:11s} | {info['verdict']:30s} | {tag:8s} ({len(canonical)}+{len(extras)})")
    for p in (canonical[:2] if canonical else extras[:3]):
        rel = p.replace("d:\\coding\\论文审查\\", "").replace("D:\\coding\\论文审查\\", "")
        sz = Path(p).stat().st_size // 1024
        print(f"    [{sz:4d}KB] {rel}")

with open(r"d:\coding\论文审查\reports\independent_redteam_audit\RT11_visual_images42\_selected_plates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
