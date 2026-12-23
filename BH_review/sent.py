from peek import *
for n,term in [(8,'Briefly, treatment with DDP'),(8,'L–N, DDP'),(7,'Fig. 4 |'),(11,'DMH (10'),(16,'Fig. 2 Silencing'),(3,'SIGLEC15'),(5,'NANOG'),(10,'Fli1'),(13,'Sox2'),(17,'Human TGFB1'),(18,'Itgb3 expression'),(19,'Cxcl1')]:
 s=Path('txt/'+str(n)+'.txt').read_text(encoding='utf8');p=s.lower().find(term.lower());print(n,s[p-110:p+(950 if n in [7,8,16] else 180)] if p>0 else '-')
print(Path('fig2_15.txt').read_text(encoding='utf8')[2390:2900])
print(Path('fig1_6.txt').read_text(encoding='utf8')[2750:3220])
print(Path('fig2_6.txt').read_text(encoding='utf8')[860:1390])
