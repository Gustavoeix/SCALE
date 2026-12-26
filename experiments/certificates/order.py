import random,trees,statistics,time,csv,sys
from fractions import Fraction
trees_fit=trees.fit
base=trees.create
writer=csv.writer(sys.stdout)
writer.writerow(['h','seed','mode','calls','us'])
for h in (8,16,32):
 for seed in range(6):
  def perm(h):
   global z
   leaf,A=base(h)
   rest=list(range(3,len(A)));random.Random(seed).shuffle(rest)
   p=[0,1,2]+rest;out=[None]*len(p)
   for i,row in enumerate(A):out[p[i]]={(p[j],p[k]):v for (j,k),v in row.items()}
   y={p[i]:v for i,v in leaf.items()}
   if mode!='persist':return y,out
   # Recover ordering using self-dependence only, without variable names.
   free=sorted(range(3,len(out)),key=lambda j:not any(j in t for t in out[j]))
   z={v:i for i,v in enumerate([0,1,2]+free)}
   return {z[i]:v for i,v in y.items()},[{(z[i],z[j]):v for (i,j),v in out[r].items()} for r in z]
  trees.create=perm
  def fit(B,n,k):
   G=trees_fit(B,n,k)
   return None if G is None else [{j:Fraction(v,g[i]) for j,v in g.items()} for i,g in enumerate(G)]

  trees.fit=fit
  for mode in ('adaptive','tensor','persist'):
   ts=[]
   for rep in range(3):
    start=time.perf_counter_ns();g,c=trees.discover(h,"adaptive" if mode=="persist" else mode);ts.append((time.perf_counter_ns()-start)/1000)
   if mode=='adaptive':ref=g
   if mode=="persist":g=[{list(z)[i]:v for i,v in row.items()} for row in g]
   assert ref==g
   writer.writerow([h,seed,mode,c,statistics.median(ts)])
