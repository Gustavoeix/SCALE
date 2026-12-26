from pilot import ask
import random,json,time,itertools
for i in range(300,308):
 r=random.Random(i);a,b=[r.randrange(2,10) for _ in range(2)]
 moves=[(a,r.choice([-a,a]),0),(r.choice([-b,b]),0,b)]
 O=list(itertools.product([-1,1],repeat=2));r.shuffle(O)
 q=f'Inventory increments {moves[0]} or {moves[1]}. Which is invariant? '+' '.join(f'{k}:x{u:+d}y{v:+d}z' for k,(u,v) in zip("ABCD",O))+' Letter:'
 keys="ABCD"
 def surviving(j):
  x,y,z=moves[j]
  return ''.join(k for k,(u,v) in zip(keys,O) if x+y*u+z*v==0)
 def call(tag,p,letters,seed):
  start=time.perf_counter();w,t,d=ask(p,letters,seed)
  print(json.dumps([i,tag,p,letters,w,t,time.perf_counter()-start]),flush=True)
  return w
 base=call('base',q,keys,i)
 hint=call('hint',q+' First rule permits '+surviving(0)+'.',keys,i)
 branches=[call('branch'+str(j),q,''.join(k for k,(u,v) in zip(keys,O) if u==j),i) for j in [-1,1]]
 tree=call('tree',q+' Compare '+''.join(branches)+'.',''.join(branches),i)
 votes=[call('local'+str(j),q+' Consider only move '+str(j+1)+'.',keys,i+j) for j in range(2)]
 merged=keys[O.index(tuple(O[keys.index(v)][j] for j,v in enumerate(votes)))]
 truth=next(k for k in surviving(0) if k in surviving(1))
 print(json.dumps([i,'score',truth,base,hint,tree,merged]),flush=True)
