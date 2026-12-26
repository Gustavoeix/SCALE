import json,time
from collections import defaultdict,Counter
from ramsey import tasks,solve,independent
D=defaultdict(list)
for f in ['seeds.jsonl','repeats.jsonl']:
 for i,_,w,p,t,s in map(json.loads,open(f)):D[i].append((int(w[::-1],2),p,t,s))
assert all(len(D[i])==10 for i in range(12))
for n in [1,2,5,10]:
 for equal in [True,False]:
  start=time.perf_counter()
  statuses=[];checks=direct=distinct=0;inp=out=ts=0
  for i,task in enumerate(tasks):
   seeds=D[i][:n];distinct+=len(set(x for x,*_ in seeds))
   direct+=any([independent(*task,x) for x,*_ in seeds])
   states=set()
   for j,(x,p,t,s) in enumerate(seeds):
    inp+=p;out+=t;ts+=s
    state,y,trace=solve(*task,x,'orbit-center',48//n+(j<48%n) if equal else 48)
    checks+=len(trace);states.add(state)
   assert not {'empty','yes'}<=states
   statuses.append('yes' if 'yes' in states else 'empty' if 'empty' in states else 'open')
  print(n,equal,Counter(statuses),'direct',direct,'distinct',distinct,'checks',checks,'tokens',inp,out,'seconds',round(ts,3),round(time.perf_counter()-start,3))
