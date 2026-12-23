from native import *
c.setNumThreads(1)
for x,w in [(13,157),(14,195)]:
 a=get(x)[:,:w];b=get(48)[:,:243]
 def feat(a):return c.SIFT_create(contrastThreshold=.01).detectAndCompute(c.resize(a,None,fx=3,fy=3),None)
 k,d=feat(a);l,e=feat(b)
 good=[u for u,v in c.BFMatcher().knnMatch(d,e,k=2) if u.distance<.78*v.distance]
 M,s=c.estimateAffinePartial2D(np.float32([k[u.queryIdx].pt for u in good])/3,np.float32([l[u.trainIdx].pt for u in good])/3,ransacReprojThreshold=1.5)
 print(x,len(good),sum(s),M)
 if x==13:continue
 v=c.warpAffine(a,M,b.shape[::-1]);mask=v>0;mask=c.erode(mask.astype('uint8'),np.ones((7,7),np.uint8))>0
 print(np.corrcoef(v[mask],b[mask])[0,1],mask.mean())
 over=c.merge([b,b,v]);over[~mask]=0
 diff=c.applyColorMap(c.convertScaleAbs(c.absdiff(v,b),alpha=5),c.COLORMAP_INFERNO);diff[~mask]=0
 def color(z):return c.cvtColor(c.resize(z,b.shape[::-1]),c.COLOR_GRAY2BGR)
 c.imwrite('correct21.png',np.hstack([color(a),color(b),over,diff]))
