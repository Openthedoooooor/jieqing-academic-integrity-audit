from base import *
import pymupdf as pdf,cv2 as c,numpy as np
doc=pdf.open(next(folder(21).glob('*.pdf')))
for x in doc[2].get_image_info(xrefs=True):
 if x['bbox'][0]>285:print(x['xref'],x['width'],x['height'],x['bbox'])
def get(i):return c.imdecode(np.frombuffer(doc.extract_image(i)['image'],np.uint8),0)
for x in doc[2].get_image_info(xrefs=True):
 if x['bbox'][0]<285 or x['width']<350:continue
 a=get(x['xref']);b=get(48)[:,:242]
 def test(k):
  u=c.resize(a[:115,:115],None,fx=k,fy=k);_,s,_,pt=c.minMaxLoc(c.matchTemplate(b,u,c.TM_CCOEFF_NORMED));return s,k,pt
 print(max(test(k/100) for k in range(55,166)))
