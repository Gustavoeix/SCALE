from engine import *
import random,sys
big='big' in sys.argv
data=json.load(open('public.json'))
for i,q,Y in data:
 if big and i not in [0,1,2,3,6,9,10,12,14,15,16,19]:continue
 arms=['pure','core'] if big else ['pure','core','retrieve','example','normalize','long']
 if not big and i in [0,2,10,14]:
  arms+=['draw'+str(j) for j in range(1,10)]+['branch1','branch2','merge']
 r=random.Random(i+132);r.shuffle(arms)
 if 'merge' in arms:arms.remove('merge');arms.append('merge')
 h={}
 for arm in arms:
  start=time.perf_counter()
  p=prompt(q,Y,arm);seed=i*31+77
  if arm.startswith('draw'):seed+=int(arm[4:])
  if arm.startswith('branch'):p+=(' Factor the count.' if arm=='branch1' else ' Expand the count.')
  if arm=='merge':p+=' Consider '+h['branch1']+' and '+h['branch2']+'. Revise.'
  d=ask(p,seed,48 if arm=='long' else 24)
  h[arm]=d['content']
  z=poly(h[arm]);a=complete(z,Y)
  d.update(i=i,arm=arm,prompt=p,seed=seed,seconds=time.perf_counter()-start,parses=bool(z))
  print(json.dumps(d),flush=True)
