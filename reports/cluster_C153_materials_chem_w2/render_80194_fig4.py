from pathlib import Path
import fitz, re

BASE = Path.home() / "audit_C153_materials_chem_w2"
pdf = BASE / "data/10.1038_s41467-026-80194-4/article.pdf"
doc = fitz.open(str(pdf))
for i in range(len(doc)):
    txt = doc[i].get_text()
    if re.search(r"Fig\.\s*4\s*\|", txt):
        print(f"Found Fig. 4 caption on page {i+1}")
        pix = doc[i].get_pixmap(dpi=250)
        out = BASE / "evidence/evidence_80194_Fig4_actual.jpg"
        pix.save(str(out), jpg_quality=88)
        # Also save a tight crop of bottom half where j usually sits
        rect = doc[i].rect
        crop = fitz.Rect(0, rect.height * 0.45, rect.width, rect.height * 0.85)
        pix_c = doc[i].get_pixmap(dpi=300, clip=crop)
        out_c = BASE / "evidence/evidence_80194_Fig4j_crop.jpg"
        pix_c.save(str(out_c), jpg_quality=90)
        print(f"Saved {out} ({out.stat().st_size}) and {out_c} ({out_c.stat().st_size})")
        break
doc.close()
