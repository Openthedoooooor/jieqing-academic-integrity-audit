from base import *
import pickle
db=pickle.load(open('cache.bin','rb'))
def show(k,t,a=1,b=10,l=125):
 for i,r in enumerate(db[k][t][a-1:b],a):print(i,'|'.join(str(x if x!=None else '') for x in r).rstrip('|')[:l])
if __name__=='__main__':exec(sys.argv[1])
