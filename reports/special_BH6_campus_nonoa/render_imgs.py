import os, pymupdf
out = r"d:\coding\论文审查\reports\special_BH6_campus_nonoa\inspect_imgs"
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(r"d:\coding\论文审查\data\bohuang_campus_downloads\29491374_10.1038_s41467-018-03225-9\29491374_main.pdf")
doc[3].get_pixmap(dpi=150).save(os.path.join(out, "29491374_p4.png"))
doc.close()
doc2 = pymupdf.open(r"d:\coding\论文审查\data\bohuang_campus_downloads\26268733_10.1038_ncomms8951\26268733_main.pdf")
doc2[8].get_pixmap(dpi=140).save(os.path.join(out, "26268733_p9.png"))
doc2[11].get_pixmap(dpi=140).save(os.path.join(out, "26268733_p12.png"))
doc2.close()
print("Rendered 3 pages OK")
