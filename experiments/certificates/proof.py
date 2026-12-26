"""Exact sparse integer algebra. Words are read from left to right."""
from math import gcd
from itertools import product
from collections import deque
import random,time,csv,tracemalloc,sys,platform
def add(x,y,m=1):
 for k,v in y.items():
  z=x.get(k,0)+v*m
  if z:x[k]=z
  else:x.pop(k,None)
 return x
def reduce_vec(x,B):
 x=x.copy()
 while x:
  k=min(x)
  if k not in B:break
  y=B[k]; a=x[k]; b=y[k]
  if b!=1:x={i:v*b for i,v in x.items()}
  add(x,y,-a)
 if x:
  g=gcd(*x.values())*(1 if x[min(x)]>0 else -1)
  if g!=1:x={i:v//g for i,v in x.items()}
 return x
def push(B,x):
 y=reduce_vec(x,B)
 if y:B[min(y)]=y
 return bool(y)
def trans(M):
 T={}
 for i,row in M.items():
  for j,a in row.items():T.setdefault(j,{})[i]=a
 return T
def act(x,M):
 z={}
 for i,v in x.items():add(z,M.get(i,{}),v)
 return z
def dot(x,y):return sum(v*y.get(i,0) for i,v in x.items())
def build(b,weights):
 # coordinates ordered by cost of elimination: targets, auxiliary, dictionary
 names=['N','T','U','S']+[('Q',i,j) for i in range(b) for j in range(i,b)]+['F']+[('C',i) for i in range(b)]+[('P',i,j) for i in range(b) for j in range(b)]+['one']
 idx={x:i for i,x in enumerate(names)}
 A=[]
 for a,w in enumerate(weights):
  M={i:{i:1} for i in idx.values()}
  def inc(u,v,m):
   if m:add(M[idx[u]],{idx[v]:m})
  inc('N','N',b-1);inc('N','one',a);inc('F','N',1)
  inc('S','one',w);inc('T','S',2*w);inc('T','one',w*w);inc('U','one',w*w)
  inc(('C',a),'one',1)
  for i in range(b):
   inc(('P',i,a),('C',i),1)
   q=('Q',min(i,a),max(i,a))
   inc(q,('C',i),1+(i==a))
   if i==a:inc(q,'one',1)
  A.append(M)
 return A,{idx['one']:1},names,idx['F']
def closure(seeds,mats):
 B={};queue=deque(seeds)
 while queue:
  v=queue.popleft()
  if push(B,v):
   x=B[next(reversed(B))]
   for M in mats:queue.append(act(x,M))
 return B
def check(B,seeds,mats):
 assert all(not reduce_vec(x,B) for x in seeds)
 for x in B.values():
  for M in mats:assert not reduce_vec(act(x,M),B)
def fit(B,n,k):
 # solve equations on sampled reachable columns, dictionary variables first
 E={}
 for row in B.values():push(E,{(i-k)%n:v for i,v in row.items()})
 if any(i>=n-k for i in E):return None
 out=[]
 from fractions import Fraction
 for j in range(k):
  x={j+n-k:1}
  for i in sorted(E,reverse=True):
   t=dot(E[i],x)
   if t:x[i]=-Fraction(t,E[i][i])
  from math import lcm
  m=lcm(*(a.denominator for a in x.values()))
  out.append({(i+k)%n:int(v*m) for i,v in x.items()})
 return out
def solve(b,w,mode):
 A,x,names,k=build(b,w);T=[trans(m) for m in A];n=len(names)
 if mode=='forward':
  B=closure([x],T);goals=fit(B,n,k)
  check(B,[x],T)
  assert all(not dot(g,v) for g in goals for v in B.values())
  return goals,len(B),0,1
 B={};q=deque([x]);rounds=0
 while q:
  v=q.popleft()
  if not push(B,v):continue
  for m in T:q.append(act(v,m))
  if len(B)<n-k and mode!='early':continue
  rounds+=1
  goals=fit(B,n,k)
  if goals is None:raise ValueError('insufficient dictionary')
  if mode=='rank':
   # Annulment of all generators plus invariance of the kernel via row tests
   D={}; assert all(push(D,g) for g in goals)
   if all(not dot(g,x) and all(not reduce_vec(act(g,m),D) for m in A) for g in goals):
    return goals,len(B),len(D),rounds
   continue
  total=0
  for batch in ([[g] for g in goals] if mode=='separate' else [goals]):
   D=closure(batch,A);total+=len(D)
   if any(dot(g,x) for g in D.values()):break
   check(D,batch,A)
  else:return goals,len(B),total,rounds
 raise ValueError('no proof')
def counter(g,A,x):
 Q=deque([(g,())]);B={}
 while Q:
  v,w=Q.popleft()
  if dot(v,x):return w
  if push(B,v):
   for a,m in enumerate(A):Q.append((act(v,m),(a,)+w))
 return None
if __name__=='__main__':
 print(platform.platform(),sys.version,file=sys.stderr)
 writer=csv.writer(sys.stdout);writer.writerow('base weights method samples proof_rank rounds us peak'.split())
 for b in (2,4,7):
  for seed in (0,83,99):
   rng=random.Random(seed);w=list(range(b)) if not seed else [rng.randrange(1,10) for _ in range(b)]
   ref=solve(b,w,'forward')[0]
   A,x,n,k=build(b,w)
   for g in ref:
    assert counter(g,A,x) is None
    bad=add(g.copy(),{n.index(('P',b-1,b-1)):1})
    assert counter(bad,A,x)==(b-1,b-1)
   modes=['forward','separate','joint','rank','early'];times={i:[] for i in modes}
   for rep in range(5):
    rng.shuffle(modes)
    for mode in modes:
     t=time.perf_counter_ns();out=solve(b,w,mode);times[mode].append((time.perf_counter_ns()-t)/1000)
     assert out[0]==ref
   for mode in sorted(modes):
    tracemalloc.start();g,r,d,h=solve(b,w,mode);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
    writer.writerow([b,seed,mode,r,d,h,sorted(times[mode])[2],peak])
