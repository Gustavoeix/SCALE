import json,csv,sys,time,statistics,random,tracemalloc
from core import *
from sympy.concrete.guess import find_simple_recurrence_vector as classic
def predict(V,m,n):
 if m=='pade':
  out=[]
  for a in V:
   try:c=classic(list(map(s.Integer,a)))
   except IndexError:
    print("SymPy IndexError",a,file=sys.stderr);c=[0]
   out.append(project(a,([-x/c[0] for x in c[:0:-1]],[]),n) if len(c)>1 and c[0] else [])
  return out
 if m=='single':return infer(V,n,m)
 if m=='gate':
  out=[]
  for i,a in enumerate(V):
   trial=[]
   for b in [None]+[z for j,z in enumerate(V) if j!=i]:
    S=[a] if b is None else [a,b]
    p=infer([v[:-2] for v in S],n+2,'joint')
    if all(len(t)==n+2 and t[:2]==v[-2:] for v,t in zip(S,p)):
     trial.append(tuple(p[0][2:]))
   out.append(list(trial[0]) if len(set(trial))==1 else [])
  return out
 if m=='auto':
  ans=infer(V,n,'single')
  for i,a in enumerate(V):
   if len(ans[i])==n:continue
   opts={tuple(infer([a,b],n,'joint')[0]) for j,b in enumerate(V) if j!=i}
   opts={v for v in opts if len(v)==n}
   if len(opts)==1:ans[i]=list(opts.pop())
  return ans
data=json.load(open('extra.json'))
w=csv.writer(sys.stdout);w.writerow('block L method size correct wrong us peak'.split())
for k in range(61,86,5):
 V=[data[str(j)]['values'] for j in range(k,k+5) if 'values' in data[str(j)]]
 for L in (5,8,14):
  for m in ('pade','single','auto','gate'):
   ts=[]
   for _ in range(3):
    t=time.perf_counter_ns();p=predict([v[:L] for v in V],m,6);ts.append((time.perf_counter_ns()-t)/1000)
   tracemalloc.start();assert predict([v[:L] for v in V],m,6)==p
   peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
   yes=sum(u==v[L:L+6] for u,v in zip(p,V))
   w.writerow([k,L,m,len(V),yes,sum(len(x)==6 for x in p)-yes,statistics.median(ts),peak])
