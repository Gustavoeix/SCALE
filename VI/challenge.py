"""Post hoc solver comparison, not part of the preregistered contest."""
import transfer as t
from pysat.solvers import Minisat22
from ramsey import *
def solve_sat(n,a,b,lift):
 m=n//2
 with Minisat22() as s:
  for j in range(1,m+1):s.add_clause([j,-j])
  for step in range(48):
   if not s.solve():return 'empty',step,None
   x=sum(1<<(v-1) for v in s.get_model() if v>0)
   bad=violation(n,a,b,x)
   if bad is None:
    assert independent(n,a,b,x);return 'yes',step+1,x
   r,h=bad
   for z in orbit(n,h) if lift else [h]:
    s.add_clause([(-1 if r else 1)*j for j in range(1,m+1) if z>>(j-1)&1])
  return ('open' if s.solve() else 'empty'),48,None
extra=[(i,3,7) if i<24 else (i,4,5) if i<33 else (i,5,5) for i in range(19,37) if i not in {a for a,b,c in tasks}]
for T in (tasks,extra):
 for lift in (False,True):
  u=time.perf_counter();A=[solve_sat(*q,lift) for q in T]
  print(lift,A,sum(x[1] for x in A),round((time.perf_counter()-u)*1000,2))
def show(n,a,b,x):
 print('transfer',n,a,b,[j for j in range(1,n//2+1) if x>>(j-1)&1]);return independent(n,a,b,x)
bank=[]
for q in tasks:bank.extend(t.learn(*q,[],False)[3])
t.independent=show
for q in extra:t.learn(*q,bank,True)
