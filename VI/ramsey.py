"""Circulant graph witness synthesis. Bit j-1 colors distance j red."""
from math import gcd
from random import Random
import itertools,time,sys,json,tracemalloc
def mask(n,U):
 return sum(1<<(d-1) for d in {min(abs(i-j),n-abs(i-j)) for i,j in itertools.combinations(U,2)})
def violation(n,a,b,x):
 # Rotate clique to include zero.
 for red,k in [(True,a),(False,b)]:
  rows=[sum(1<<j for j in range(n) if i!=j and bool(x&mask(n,(i,j)))==red) for i in range(n)]
  def dfs(U,p):
   if len(U)==k:return mask(n,U)
   while len(U)+p.bit_count()>=k:
    i=(p&-p).bit_length()-1;p^=1<<i
    bad=dfs(U+[i],p&rows[i])
    if bad:return bad
  bad=dfs([0],rows[0])
  if bad:return red,bad
def columns(m):
 N=1<<m;full=(1<<N)-1
 return full,[full//((1<<(1<<j))+1)<<(1<<j) for j in range(m)]
def choose(S,C,seed,center):
 for j,col in enumerate(C):
  y=S&col;z=S^y
  if center and y.bit_count()!=z.bit_count():S=y if y.bit_count()>z.bit_count() else z
  else:S=(y or z) if (seed>>j)&1 else (z or y)
 return S.bit_length()-1
def orbit(n,h):
 return {sum(1<<(min(d,n-d)-1) for d in [(i*u)%n for i in range(1,n//2+1) if h>>(i-1)&1]) for u in range(1,n) if gcd(u,n)==1}
def solve(n,a,b,seed,method,cap=48):
 m=n//2;S,C=columns(m);full=S
 trace=[]
 for i in range(cap):
  if not S:return 'empty',None,trace
  x=choose(S,C,seed,'center' in method)
  bad=violation(n,a,b,x)
  if not bad:
   assert independent(n,a,b,x)
   trace.append([x,S.bit_count(),0,0]);return 'yes',x,trace
  red,h=bad;old=S.bit_count()
  if method=='scan':S^=1<<x
  else:
   for H in orbit(n,h) if 'orbit' in method else [h]:
    cut=full
    for j,col in enumerate(C):
     if H>>j&1:cut&=col if red else full^col
    S&=full^cut
  trace.append([x,old,int(red),h])
  assert old>S.bit_count()
 return ('empty' if not S else 'open'),None,trace
def independent(n,a,b,x):
 # Sets and backtracking on every vertex, without fixing a root
 for c,k in [(1,a),(0,b)]:
  adj=[{j for j in range(i+1,n) if (x>>(min(j-i,n-j+i)-1))&1==c} for i in range(n)]
  def free(V,r):
   return len(V)<r or (r>1 and all(free(V&adj[v],r-1) for v in V))
  if not free(set(range(n)),k):return False
 return True
tasks=[(16,4,4),(17,4,4),(18,4,4),(21,3,7),(23,3,7),(25,3,8),(27,3,8),(29,4,5),(31,4,5),(33,4,5),(35,5,5),(37,5,5)]
def generate():
 import urllib.request
 for i,(n,a,b) in enumerate(tasks):
  p=f'<|im_start|>user\nColor edges on a cycle of {n} vertices by circular distance. Avoid red cliques of size {a} and blue cliques of size {b}. Give exactly {n//2} bits in distance order, 1=red, 0=blue. Bits only.<|im_end|>\n<|im_start|>assistant\n'
  start=time.perf_counter()
  params=dict(prompt=p,n_predict=24,seed=6610+i,temperature=.65,cache_prompt=False,grammar='root ::= '+' '.join(['[01]']*(n//2)))
  d=json.load(urllib.request.urlopen('http://127.0.0.1:8493/completion',json.dumps(params).encode()))
  assert len(d['content'])==n//2
  print(json.dumps([i,p,d['content'],d['tokens_evaluated'],d['tokens_predicted'],time.perf_counter()-start]),flush=True)
def trial():
 for line in open('seeds.jsonl'):
  i,p,w,*_=json.loads(line);task=tasks[i]
  for label,x in [('model',int(w[::-1],2)),('zero',0)]+[(str(j),Random(i*300+j).getrandbits(len(w))) for j in range(5)]:
   for method in ['scan','cut','center','orbit','orbit-center']:
    t=time.perf_counter_ns();state,y,trace=solve(*task,x,method);us=(time.perf_counter_ns()-t)/1000
    print(json.dumps([i,label,method,state,y,us,trace]),flush=True)
if __name__=='__main__':{'sample':generate,'test':trial}[sys.argv[1]]()
