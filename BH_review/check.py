from base import *
from PIL import Image
import pymupdf as pdf
for i in [15,20,21]:
 im=Image.open(next(folder(i).glob('*.jpg')));im.thumbnail((760,570));im.save(str(i)+'ref.png')
 doc=pdf.open(next(folder(i).glob('*.pdf')))
 for pg in {15:[9],20:[2,3],21:[3,6]}[i]:
  p=doc[pg-1];print(i,pg,[(x['xref'],x['width'],x['height'],tuple(round(v*.65) for v in x['bbox'])) for x in p.get_image_info(xrefs=True)][:10])
  if i==21:print(p.get_text().split('Figure')[1][:700])
  if i==15:p.get_pixmap(matrix=pdf.Matrix(4,4),clip=pdf.Rect(45,363,180,480)).save('labels.png')
