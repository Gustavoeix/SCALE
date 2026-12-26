"""Independent census of forbidden distance supports, without using search code."""
from itertools import combinations
import json,time
def supports(n,k):
 seen=set()
 for tail in combinations(range(1,n),k-1):
  S=0
  for a,b in combinations((0,)+tail,2):
   S|=1<<(min(b-a,n+a-b)-1)
  seen.add(S)
 return seen
from functools import lru_cache
@lru_cache(None)
def column(d,j):return ((1<<(1<<d))-1)//((1<<j)+1)
def clause(n,S,red):
 d=(n//2);v=(1<<(1<<d))-1
 while S:
  j=S&-S;S-=j
  low=column(d,j)
  v &= low<<j if red else low
 return v
def perm(n,h,u):
 d=set()
 for j in range(n//2):
  if h>>j&1:
   t=u*(j+1)%n;d.add(min(t,n-t))
 return sum(1<<(i-1) for i in d)
def check(i,t,row):
 n,a,b=t;allbits=(1<<(1<<(n//2)))-1
 B=supports(n,a);W=supports(n,b)
 live=allbits
 # no multiplicative symmetry reduction in independent census
 for r,T in [(1,B),(0,W)]:
  for h in sorted(T,key=int.bit_count):
   if live:live&=~clause(n,h,r)
 assert (live==0)==(row[3]=='empty')
 if row[3]=='yes':assert live>>row[4]&1
 # replay learned exclusions independently
 from math import gcd
 live2=allbits
 for x,count,r,h in row[-1]:
  assert live2.bit_count()==count and live2>>x&1
  if not h:continue
  assert h in (B if r else W)
  for u in range(1,n):
   if gcd(n,u)==1:live2&=~clause(n,perm(n,h,u),r)
 assert live2&live==live and (live2!=0 or not live)
 print(i,t,'exact solutions',live.bit_count(),'time_ms',round((time.perf_counter()-start)*1000,2))
if __name__=='__main__':
 from ramsey import tasks
 for row in map(json.loads,open('graphs.jsonl')):
  if row[1:3]==['model','orbit-center']:
   start=time.perf_counter();check(row[0],tasks[row[0]],row)
