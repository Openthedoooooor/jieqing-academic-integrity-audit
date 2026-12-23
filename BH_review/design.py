from peek import *
for i,pat in [(9,'Extended Data Fig. 5'),(12,'Extended Data Fig. 5'),(2,'Extended Data Fig. 9'),(8,'MMTV-PyMT'),(7,'f ,|f, [A-Z]'),(11,'DMH \('),(15,'Fig. 6 '),(20,'fasting'),(16,'independent experiments')]:
 s=Path('txt/'+str(i)+'.txt').read_text(encoding='utf8')
 hits=list(re.finditer(pat,s,re.I))
 for x in (hits[:1] if i in [9,12,2,11,15] else hits[:7]):
  print(i,s[max(0,x.start()-35):x.end()+({9:1150,12:1350,2:1300,11:590,15:420}.get(i,115))])
print(Path('fig6_1.txt').read_text(encoding='utf8')[2570:3210])
show('08_al','Supplementary Figure 7',247,255,140);show('02_11','Figure 6b',2,3,270)
show('02_11','Figure 6a',2,3,350)
