import re
from pathlib import Path
import fitz

BASE = Path.home() / "audit_C153_materials_chem_w2"
DATA = BASE / "data"
EV = BASE / "evidence"

doc = fitz.open(str(DATA / "10.1038_s41557-026-02283-7/MOESM1_ESM.pdf"))
for i in range(2, len(doc)):
    t = doc[i].get_text()
    if re.search(r"(Supplementary\s+Fig(ure|\.)?\s*25\b|Fig\.\s*S25\b)", t, re.I):
        print(f"2283-7 actual Fig S25 on SI p.{i+1}")
        doc[i].get_pixmap(dpi=220).save(str(EV / "evidence_2283_FigS25_actual.jpg"), jpg_quality=88)
        break
doc.close()
