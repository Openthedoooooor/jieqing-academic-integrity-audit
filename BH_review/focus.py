from peek import *
import pymupdf as pdf,openpyxl
w=openpyxl.load_workbook(next(folder(2).glob('*MOESM11*')))
for s in list(w)[:2]:print(s.title,[(c,d.min,d.max,d.hidden) for c,d in s.column_dimensions.items() if d.hidden],s.merged_cells,[(v.coordinate,v.style_id) for v in s[3]][:30])
r=db['08_al']['Supplementary Figure 7']
for i in [3,8,13]:
 for j in [3,8]:
  for a in range(250,266):
   hits=sum(abs(x-y)<1e-7 for l in range(5) for x,y in zip(r[a+l][j:j+5],r[274+l][i:i+5]))
   if hits>=4:print(i,j,a+1,hits)
for x in r[274:280]:print(x[:18])
doc=pdf.open(next(folder(8).glob('*supp.pdf')))
for p in [doc[15],doc[16]]:
 p.get_pixmap(matrix=pdf.Matrix(.9,.9)).save('supp'+str(p.number+1)+'.png')
for i,term in [(11,'DMH (10'),(16,'height of each column'),(4,'ECAR and OCR analysis'),(2,'For a - d , g')]:
 s=Path('txt/'+str(i)+'.txt').read_text(encoding='utf8');p=s.find(term);print(s[s.rfind('\n',0,p)+1:][:40],s[p:p+440])
print(Path('fig2_15.txt').read_text(encoding='utf8')[2850:3060])
