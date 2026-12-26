from proof import push,fit,dot,add
from itertools import product
from time import perf_counter_ns
import random,statistics,tracemalloc,csv,sys

def create(h):
 # L leaves E external path length Q squared leaves
 # I internal H internal path length P unordered leaf pairs D depth histogram
 names=['L','E','Q','1','I','H','P']+list(range(h))
 leaf={0:1,2:1,3:1,7:1}
 A=[{} for _ in names]
 def term(k,i,j,v=1):A[k][i,j]=v
 def both(k,i):
  term(k,i,3);term(k,3,i)
 term(3,3,3)
 for i in [0,1,2,4,5,6]:both(i,i)
 both(1,0);term(2,0,0,2);term(4,3,3);both(5,4);term(6,0,0)
 for i in range(1,h):both(i+7,i+6)
 return leaf,A

def combine(A,x,y):
 return {i:z for i,row in enumerate(A) if (z:=sum(a*x.get(k,0)*y.get(l,0) for (k,l),a in row.items()))}

def certify(A,leaf,G,mode):
 # g_i has pivot i and only free coordinates otherwise
 assert all(g[i]==1 and all(j==i or j>=len(G) for j in g) for i,g in enumerate(G))
 assert all(not dot(g,leaf) for g in G)
 R=[{j:-v for j,v in g.items() if j!=i} for i,g in enumerate(G)]+[{j:1} for j in range(len(G),len(A))]
 if mode=='pairs':
  basis=[{i:r[j] for i,r in enumerate(R) if j in r} for j in range(len(G),len(A))]
  for x,y in product(basis,repeat=2):
   v=combine(A,x,y)
   if any(dot(g,v) for g in G):return False
 else:
  for g in G:
   residual={}
   for k,a in g.items():
    for (i,j),v in A[k].items():
     for s,c in R[i].items():
      for t,d in R[j].items():add(residual,{(s,t):a*v*c*d})
   if residual:return False
 return True

def discover(h,mode):
 leaf,A=create(h);n=len(A);B={};V=[];calls=0
 def visit(x):
  if push(B,x):V.append(x)
 visit(leaf);j=0
 if mode=="adaptive":
  # At each new independent sample, try a sparse interpolation and prove globally.
  while j<len(V):
   for i in range(j+1):
    for l,r in ([(i,j)] if i==j else [(i,j),(j,i)]):
     old=len(V);visit(combine(A,V[l],V[r]));calls+=1
     if len(V)>old:
      G=fit(B,n,3)
      if G is not None and certify(A,leaf,G,mode):return G,calls
   j+=1
  raise ValueError("no proof")
 while j<len(V) and len(V)<n-3:
  for i in range(j+1):
   for l,r in ([(i,j)] if i==j else [(i,j),(j,i)]):
    visit(combine(A,V[l],V[r]));calls+=1
    if len(V)==n-3:break
   if len(V)==n-3:break
  j+=1
 G=fit(B,n,3)
 assert certify(A,leaf,G,mode)
 return G,calls
if __name__=='__main__':
 writer=csv.writer(sys.stdout);writer.writerow(['h','method','calls','us','peak'])
 for h in (3,8,16,32):
  ref=None
  for mode in ('pairs','tensor','adaptive'):
   times=[]
   for _ in range(7):
    t=perf_counter_ns();G,c=discover(h,mode);times.append((perf_counter_ns()-t)/1000)
   assert ref is None or G==ref
   ref=G
   tracemalloc.start();discover(h,mode);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
   writer.writerow([h,mode,c,statistics.median(times),peak])
   leaf,A=create(h)
   # skew term passes diagonal tests and fails on two different subtrees
   A[1][0,3]+=1;A[1][3,0]-=1
   assert not certify(A,leaf,G,mode)
   y=combine(A,leaf,leaf)
   assert all(dot(g,combine(A,y,y))==0 for g in G)
   assert dot(G[1],combine(A,y,leaf))!=0
 print(G,file=sys.stderr)
