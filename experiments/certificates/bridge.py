"""Close proof goals under contexts with one known reachable child."""
from trees import create,discover,certify,combine
from proof import add,push,dot,reduce_vec
from collections import deque
def close(A,anchors,goals):
 D={};q=deque(goals)
 while q:
  g=q.popleft()
  if not push(D,g):continue
  for x in anchors:
   assert not dot(g,x)
   for side in (0,1):
    out={}
    for k,m in g.items():
     for ij,v in A[k].items():
      add(out,{ij[side]:v*m*x.get(ij[1-side],0)})
    q.append(out)
 return D
for h in (3,8,16,32):
 leaf,A=create(h)
 G,_=discover(h,'adaptive')
 for indices in [[1],[2],[1,2],[0,1,2]]:
  D=close(A,[leaf],[G[i] for i in indices])
  assert len(D)==len(set(indices+([0] if 1 in indices else [])))
  assert all(not reduce_vec(G[j],D) for j in indices+([0] if 1 in indices else []))
  # certify on kernel, including unused target coordinates as free variables
  for u in range(len(A)):
   if u in D:continue
   x={u:1}
   for k in sorted(D,reverse=True):
    assert D[k][k]==1
    x[k]=-dot(D[k],x)
   assert all(not dot(g,x) for g in D.values())
   for v in range(len(A)):
    if v in D:continue
    y={v:1}
    for k in sorted(D,reverse=True):y[k]=-dot(D[k],y)
    assert all(not dot(g,combine(A,x,y)) for g in D.values())
 print(h,'OK')
