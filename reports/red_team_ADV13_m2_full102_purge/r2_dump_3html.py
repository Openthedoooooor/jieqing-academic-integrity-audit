import os, json
from r2_adv13_verify_65 import parse_html_file, parse_xml_file, auto_audit_table

out = []
for pmc in ["PMC13202893", "PMC12553575", "PMC10272646"]:
    out.append("=" * 80 + " " + pmc)
    p = os.path.join("xml", pmc + ".html")
    if not os.path.exists(p):
        p = os.path.join("xml", pmc + ".xml")
    res = parse_html_file(p) if p.endswith(".html") else parse_xml_file(p)
    for t in res["tables"]:
        aa = auto_audit_table(t)
        if len(aa.get("cols_found", {})) >= 2:
            out.append(f"  TABLE {t['label']} rows={t['n_rows']} cols={aa.get('cols_found')}")
            for r_i, row in enumerate(t["grid"][:28]):
                out.append(f"    R{r_i:02d}: " + " | ".join(c[:30] for c in row[:12]))
    for h in res.get("hints", [])[:5]:
        out.append("  HINT: " + h[:220])
print("\n".join(out))
