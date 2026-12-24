"""Post-test demonstration: merge proven companion operators by polynomial LCM."""
from core import *
from time import perf_counter_ns
from statistics import median
import tracemalloc
x,y,t=s.symbols('x y t')
models=[
 ((x,y),(x-y,x+y),x*x+y*y,(1,2)),  # area scaling
 ((x,), (2*x,),x,(1,)),             # binary word count
 ((x,y),(y,x+y),x*x,(0,1)),
 ((x,y),(y,x+y),x*y,(1,3)),
 ((x,y),(x+1,y+x),y,(0,0)),
 ((x,), (x+1,), x*x,(2,))]
def run(mode,n):
 polys=[];states=[]
 for X,F,g,v in models:
  Q,c=discover(X,F,g)
  p=s.Poly(t**len(c)-sum(a*t**i for i,a in enumerate(c)),t,domain='QQ')
  polys.append(p);states.append([a.xreplace(dict(zip(X,v))) for a in Q])
 groups=[];out=[None]*len(models)
 for j,p in enumerate(polys):
  for k,(q,I) in enumerate(groups):
   if mode=='all' or (mode=='same' and p==q) or (mode=='nested' and (p.rem(q).is_zero or q.rem(p).is_zero)):
    groups[k]=p.lcm(q),I+[j];break
  else:groups.append((p,[j]))
 for q,I in groups:
  c=[-q.nth(j) for j in range(q.degree())]
  w=jump(c,n)
  for i in I:
   p=polys[i];assert q.rem(p).is_zero
   a=states[i];b=[-p.nth(j) for j in range(p.degree())]
   while len(a)<len(w):a.append(sum(x*y for x,y in zip(b,a[-len(b):])))
   out[i]=sum(x*y for x,y in zip(w,a))
 return out,[q.degree() for q,_ in groups]
for n in [30,3000]:
 for mode in ['independent','same','nested','all']:
  ts=[]
  for _ in range(5):
   u=perf_counter_ns();out,d=run(mode,n);ts.append((perf_counter_ns()-u)/1000)
  if mode=='independent':ref=out
  assert ref==out
  tracemalloc.start();run(mode,n);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
  print(n,mode,d,round(median(ts)),peak)
