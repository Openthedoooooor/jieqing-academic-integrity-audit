from peek import *
for n,pat in [(3,'TPC1|TPCN1|TPCN2'),(5,'gapdh|NANOG,'),(10,'supplementary table 9'),(13,'mouse (?:Aldh|Sox|Oct|Nanog|Klf)'),(17,'Human TGFB1'),(18,'Itgb3,'),(19,'Cxcl1,')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8')
 for m in list(re.finditer(pat,s,re.I))[-6:]:
  print(n,s[s.rfind('\n',0,m.start())+1:][:22],re.sub('[A-Za-z]{10,}','…',s[m.start()-30:m.end()+18]))
for n in [2,6,9,12]:
 print(n,[(i,len(v)) for i,v in enumerate(Path('txt/'+str(n)+'.txt').read_text(encoding='utf8').splitlines()) if 'Extended Data Fig. 5' in v])
print('02',sum(abs(r[7]-1.154*r[5])<1e-9 for r in db['02_27']['Extended data Fig.9g'][2:27]))
