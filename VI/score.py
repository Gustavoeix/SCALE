import sys
from engine import *
from problems import items
from baselines import keyword
from collections import Counter
from statistics import median
def load(fn):
 data=json.load(open('public.json'))
 D={}
 for a in map(json.loads,open(fn)):
  i=a['i'];_,q,Y=data[i]
  text=a['content'];p=poly(text);z=complete(p,Y)
  ref=complete(poly(items[i][2]),Y)
  a.update(raw=p==ref,solved=z==ref,p=p,z=z,fit=bool(p and all(ev(p,j)==y for j,y in enumerate(Y,1))))
  assert (i,a['arm']) not in D
  D[i,a['arm']]=a
 return D
def describe(fn):
 D=load(fn)
 for name,low,high in [('primary',0,16),('control',16,20),('late',9,16)]:
  ids=sorted(set(i for i,m in D if low<=i<high))
  print(fn,name,len(ids))
  def report(B):
   return [sum(a[k] for a in B) for k in ['parses','raw','solved','tokens_evaluated','tokens_predicted']]+[round(sum(a['seconds'] for a in B),3)]
  for m in ['pure','core','normalize','long','example','retrieve']:
   if (ids[0],m) not in D:continue
   B=[D[i,m] for i in ids];print(m,*report(B),'correct after completion',[i for i in ids if D[i,m]['solved']])
  for m,f in [('linear',lambda q:'0'),('square',lambda q:'n*n'),('keyword',keyword)]:
   print(m,sum(poly(f(items[i][0]))[2:]==poly(items[i][2])[2:] for i in ids))
 print('input output elapsed',*[sum(a[k] for a in D.values()) for k in ['tokens_evaluated','tokens_predicted','seconds']])
 if (0,'draw1') in D:
  for i in (0,2,10,14):
   B=[D[i,'pure']]+[D[i,'draw'+str(j)] for j in range(1,10)]
   for k in [2,5,10]:
    A=B[:k];p=Counter(a['p'] for a in A if a['p']).most_common(1)
    v=next((a for a in A if p and a['p']==p[0][0]),A[0])
    b=min(A,key=lambda a:(not a['fit'],not a['parses'],len(a['content'])))
    print('batch',i,k,'plurality best oracle completed-oracle',int(v['raw']),int(b['raw']),int(any(a['raw'] for a in A)),int(any(a['solved'] for a in A)),*report(A)[3:])
   print('tree',i,int(D[i,'merge']['raw']),int(D[i,'merge']['solved']),report([D[i,m] for m in ['branch1','branch2','merge']])[3:])
if __name__=='__main__':describe(sys.argv[1])
