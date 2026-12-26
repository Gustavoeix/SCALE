"""Signed conservation constraints. Count all completions or return a contradiction."""
from itertools import product
import random
def compile_laws(n,edges):
 adj=[[] for _ in range(n)]
 for i,j,s in edges:
  assert s in (-1,1)
  adj[i].append((j,s));adj[j].append((i,s))
 c=[None]*n;sign=[1]*n;r=0
 for i in range(n):
  if c[i]!=None:continue
  Q=[i];c[i]=r;r+=1
  for u in Q:
   for v,s in adj[u]:
    if c[v]==None:
     c[v]=c[u];sign[v]=sign[u]*s;Q.append(v)
    elif sign[v]!=sign[u]*s:return 0,None
 return 2**(r-1),(c,sign)
if __name__=='__main__':
 for seed in range(200):
  r=random.Random(seed);n=r.randrange(3,11)
  E=[(*r.sample(range(n),2),r.choice([-1,1])) for _ in range(r.randrange(2,20))]
  count,ans=compile_laws(n,E)
  assert count==sum(all(x[i]==s*x[j] for i,j,s in E) for x in product([-1,1],repeat=n) if x[0]==1)
 for n in range(3,51):
  E=[(i,(i+1)%n,1 if i else -1) for i in range(n)]
  assert not compile_laws(n,E)[0]
  assert all(compile_laws(n,E[:i]+E[i+1:])[0]==1 for i in range(n))
 print('200 brute force comparisons and 48 minimal obstructions passed')
