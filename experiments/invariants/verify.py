import re,json,time,statistics
from signs import compile_laws
def solve(prompt):
 rows=re.findall(r'\((-?\d+), (-?\d+), (-?\d+)\)',prompt)
 assert len(rows)==2
 edges=[]
 for row in rows:
  (i,x),(j,y)=[(i,int(v)) for i,v in enumerate(row) if int(v)]
  assert abs(x)==abs(y)
  edges.append((i,j,-x//y))
 size,(_,sign)=compile_laws(3,edges)
 assert size==1
 return next(k for k,y,z in re.findall(r'([ABCD]):x([+-]1)y([+-]1)z',prompt) if sign==[1,int(y),int(z)])
items=[(a[2],a[5]) for a in map(json.loads,open('test.jsonl')) if a[1]=='base']
T=[]
for _ in range(101):
 t=time.perf_counter_ns()
 for q,a in items:assert solve(q)==a
 T.append((time.perf_counter_ns()-t)/1000)
print(len(items),statistics.median(T))
