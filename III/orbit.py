"""Post-test synthesis from F alone. No target invariant, clock or polynomial basis supplied."""
import sympy as s
from time import perf_counter_ns
import tracemalloc,statistics,random
def normalize(X,F,limit=7):
 sub=dict(zip(X,F))
 R=[list(X)]
 for _ in range(limit+1):
  row=[s.expand(v.xreplace(sub)-v) for v in R[-1]]
  if not any(row):break
  R.append(row)
 else:return None
 polys=[s.Poly(v,*X) for v in R[1]]
 mons=sorted({m for p in polys for m in p.monoms()}|{(0,)*len(X)})
 M=s.Matrix([[p.coeff_monomial(m) for p in polys] for m in mons])
 b=s.Matrix([int(not any(m)) for m in mons])
 sol=s.linsolve((M,b))
 if not sol:return None
 a=next(iter(sol));u=sum(v.subs({t:0 for t in v.free_symbols})*x for v,x in zip(a,X))
 assert s.expand(u.xreplace(sub)-u)==1
 t=s.Dummy('t')
 def lift(z):
  return [s.expand(sum(r[i]*s.prod(z-j for j in range(k))/s.factorial(k) for k,r in enumerate(R))) for i in range(len(X))]
 P=lift(-u)
 assert all(not s.expand(v.subs(sub,simultaneous=True)-v) for v in P)
 assert all(not s.expand(v.xreplace(dict(zip(X,P))).subs(t,u)-x) for v,x in zip(lift(t),X))
 return len(R)-1,u,P
X=s.symbols('x y z');x,y,z=X
for case,F in [('squares',(x+1,y+x*x,z+y)),('shear',(x+y,y,z)),('stretch',(x+1,2*y,z))]:
 for seed in (0,53,89):
  M=s.eye(3);r=random.Random(seed)
  if seed:
   for _ in range(5):
    i,j=r.sample(range(3),2);M[i,:]+=r.choice([-1,1])*M[j,:]
  G=tuple(s.expand(v.xreplace(dict(zip(X,M.inv()*s.Matrix(X))))) for v in M*s.Matrix(F))
  times=[]
  for _ in range(3):
   start=perf_counter_ns();res=normalize(X,G);times.append((perf_counter_ns()-start)/1000)
  tracemalloc.start();normalize(X,G);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
  assert bool(res)==(case=='squares')
  print(case,seed,round(statistics.median(times)),peak,res if seed==0 else bool(res))
