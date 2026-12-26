"""Exact active completion under an explicit common recurrence promise."""
from core import *
import random,collections
def active(prefixes,d,read):
 a=[list(v) for v in prefixes];asked=[];free=0
 while True:
  t=prefix(a,d)
  if t is None:raise ValueError('inconsistent promise')
  if not t[1]:return a,t,asked,free
  ambiguous=None
  for i,v in enumerate(a):
   p=project(v,t,d+1)
   if len(p)<d+1:
    ambiguous=i,p;break
  if ambiguous is None:return a,t,asked,free
  i,p=ambiguous
  a[i].extend(p);free+=len(p)
  a[i].append(read(i,len(a[i])));asked.append(i)
def generate(c,v,n):
 a=v[:]
 while len(a)<n:a.append(sum(x*y for x,y in zip(a[-len(c):],c)))
 return a
def check():
 stats=collections.Counter()
 for seed in range(100):
  r=random.Random(seed);d=r.randrange(1,6);c=[r.randint(-2,2) for _ in range(d)]
  full=[generate(c,[r.randint(-1,1) for _ in range(d)],80) for _ in range(r.randrange(1,5))]
  if seed%4==0:full=[generate([1],[i],80) for i in range(1,4)]
  a=[v[:r.randint(d,2*d)] for v in full]
  def rank(S):return s.Matrix([v[j:j+d] for v in S for j in range(len(v)-d)]).rank()
  b,t,q,f=active(a,d,lambda i,j:full[i][j])
  assert len(q)==rank([v[:3*d] for v in full])-rank(a)
  for v,z in zip(b,full):
   assert v==z[:len(v)] and project(v,t,10)==z[len(v):len(v)+10]
  stats['cases']+=1;stats['paid']+=len(q);stats['skipped']+=f
  stats['underdetermined']+=bool(t[1])
 print(stats)
if __name__=='__main__':check()
