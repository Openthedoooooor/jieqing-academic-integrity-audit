from base import *
import requests,concurrent.futures
def query(r):
 d=r['DOI']
 j=requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params=dict(query='DOI:"'+d+'" AND SRC:MED',format='json',resultType='core'),timeout=30).json()['resultList']['result'][0]
 a=j['authorList']['author'];return [r['序号'],d,r['PMID'],j['id'],j['title'],' | '.join(x.get('fullName','') for x in a),str(j.get('commentCorrectionList','—')),','.join(str(i+1)+'/'+str(len(a)) for i,x in enumerate(a) if x.get('lastName')=='Huang' and x.get('firstName')=='Bo')]
def safe(r):
 for _ in range(3):
  try:return query(r)
  except Exception as e:print(r['序号'],e)
 return [r['序号']]
with concurrent.futures.ThreadPoolExecutor(5) as pool:save('verified',[['ID','DOI','old','correct','title','authors','notices','Bo Huang'],*pool.map(safe,rows)])
