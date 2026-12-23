from peek import *
import pymupdf as pdf
p=pdf.open(next(folder(8).glob('*supp.pdf')))[15]
print(len(p.get_drawings()),[(x['bbox'],x['width']) for x in p.get_image_info() if x['bbox'][3]>520][-5:])
for d in p.get_drawings():
 if d['rect'].x0>198 and d['rect'].x1<260 and d['rect'].width>20 and d['rect'].y0>548:print(d['rect'],d['color'],len(d['items']))
for n in (3,4,5,10,13,17,18,19):
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8');print(n,[s[m.start()-34:m.end()+43] for m in list(re.finditer('(?i)primer sequences|primers used|real-time PCR primers|mouse primers|target sequences|qPCR primers',s))[:2]])
print([x[:1] for x in db['10_2']['supp table9'][20:31]])
