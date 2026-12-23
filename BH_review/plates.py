from base import *
import cv2 as c,numpy as np,pymupdf as pdf,itertools
c.setNumThreads(1)
data=[['paper','A','B','matches','inliers','scale','NCC','overlap_B']]
for n,boxes in {'15':[(9,40,244,54,259),(9,83,244,97,259)],'20':[(2,84,375,125,407),(2,128,375,169,407),(2,84,410,125,442),(3,69,119,105,147)],'21':[(3,194,54,226,82),(6,91,40,141,92)]}.items():
 doc=pdf.open(next(folder(n).glob('*.pdf')));pics=[]
 for page,*b in boxes:
  p=doc[page-1].get_pixmap(matrix=pdf.Matrix(6,6),clip=pdf.Rect(*(x/.65 for x in b)),colorspace=pdf.csGRAY)
  a=np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width);pics.append(c.resize(a,(600,600),interpolation=c.INTER_CUBIC) if n=="21" else a)
 def feat(a):return c.SIFT_create(contrastThreshold=.008).detectAndCompute(c.createCLAHE(3,(6,6)).apply(a),None)
 for i,j in itertools.combinations(range(len(pics)),2):
  a,b=pics[i],pics[j];k,d=feat(a);l,e=feat(b)
  good=[x for x,y in c.BFMatcher().knnMatch(d,e,k=2) if x.distance<.78*y.distance]
  if len(good)<3:print(n,len(good));continue
  M,s=c.estimateAffinePartial2D(np.float32([k[x.queryIdx].pt for x in good]),np.float32([l[x.trainIdx].pt for x in good]),ransacReprojThreshold=3)
  M=c.findTransformECC(b,a,c.invertAffineTransform(M).astype(np.float32),c.MOTION_AFFINE,(3,80,1e-6))[1] if n=="15" else M; M=c.invertAffineTransform(M) if n=="15" else M; v=c.warpAffine(a,M,b.shape[::-1]);mask=v>0;mask=c.erode(mask.astype('uint8'),np.ones((7,7),np.uint8))>0
  data.append([n,i+1,j+1,len(good),s.sum(),round(np.linalg.norm(M[0,:2]),4),round(np.corrcoef(v[mask],b[mask])[0,1],4),round(mask.mean(),3)]);print(data[-1])
  v[~mask]=b[~mask];over=c.merge([b,b,v]);over[~mask]=0
  diff=c.applyColorMap(c.convertScaleAbs(c.absdiff(v,b),alpha=5),c.COLORMAP_INFERNO);diff[~mask]=0
  def color(x):return c.cvtColor(c.resize(x,b.shape[::-1]),c.COLOR_GRAY2BGR)
  c.imwrite(n+str(i+1)+str(j+1)+'.png',np.hstack([color(a),color(b),over,diff]))
save('pairs',data)

