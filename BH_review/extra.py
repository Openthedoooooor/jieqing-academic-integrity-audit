from peek import *
import pymupdf as pdf
for n,term in [(7,'OVA-B16'),(14,'siHK2'),(16,'TRIB3-shRNA'),(8,'PPP1R3')]:
 doc=pdf.open(next(folder(n).glob('原文*.pdf')))
 for p in doc:
  s=' '.join(p.get_text().split())
  if term.lower() in s.lower() and ('Fig.' in s or 'Figure' in s):
   pos=s.lower().rfind(term.lower());print(n,p.number+1,s[pos-55:pos+110])
for n in [4,5,13,17,18,19]:
 for f in folder(n).glob('*.pdf'):
  doc=pdf.open(f);print(n,f.name[:24],' '.join(doc[0].get_text().split())[:138])
for k,t in [('09_3','1-i'),('09_3','1-j'),('09_21','5c')]:show(k,t,1,9)
print('counts')
for r in db['02_11']['Figure 6b'][2:13]:
 print(r[1],set(round(y-x,4) for x,y in zip(r[2:7],r[3:8])),[set(round(y-x,4) for x,y in zip(r[2:8],r[j:j+6])) for j in [8,14]])
print('09',sum(x==y for r,s in zip(db['09_21']['5c'][2:5],db['09_21']['5c'][5:8]) for j in [1,2,3,4,6,7,8,9] for x,y in [(r[j],s[j])]))
