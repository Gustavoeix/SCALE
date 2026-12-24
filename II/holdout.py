"""Freeze the self-dependence heuristic. Replace depth bins with exponential leaf profiles.
Reference via saturated fit and universal tensor check."""
import trees,random,csv,sys,time,statistics,tracemalloc
from fractions import Fraction
orig=trees.fit
def normal(B,n,k):
 G=orig(B,n,k)
 return None if G is None else [{j:Fraction(v,g[i]) for j,v in g.items()} for i,g in enumerate(G)]
trees.fit=normal
base=trees.create
def run(h,seed,method):
 perm=[]
 def create(h):
  nonlocal perm
  leaf,A=base(h)
  for j in range(7,len(A)):
   leaf[j]=1
   A[j]={(j,3):j-5,(3,j):j-5}
  free=list(range(3,len(A)));random.Random(seed).shuffle(free)
  if method=='persist':free.sort(key=lambda j:not any(j in t for t in A[j]))
  if method=='slope':
   def slope(j):return sum(v*leaf.get(b,0) for (a,b),v in A[j].items() if a==j)
   targets={slope(j) for j in range(3)}
   free.sort(key=lambda j:slope(j) not in targets)
  perm=[0,1,2]+free
  idx={k:i for i,k in enumerate(perm)}
  return {idx[i]:v for i,v in leaf.items()},[{(idx[a],idx[b]):v for (a,b),v in A[j].items()} for j in perm]
 trees.create=create
 G,c=trees.discover(h,'tensor' if method=='tensor' else 'adaptive')
 return [{perm[i]:v for i,v in g.items()} for g in G],c
writer=csv.writer(sys.stdout);writer.writerow(['h','seed','method','calls','us','peak'])
for h in (4,8,12):
 for seed in range(101,107):
  for method in ('tensor','adaptive','persist','slope'):
   times=[]
   for _ in range(3):
    start=time.perf_counter_ns();g,c=run(h,seed,method);times.append((time.perf_counter_ns()-start)/1000)
   if method=='tensor':ref=g
   assert ref==g
   tracemalloc.start();run(h,seed,method);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
   writer.writerow([h,seed,method,c,statistics.median(times),peak])
