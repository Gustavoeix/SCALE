from ramsey import *
from statistics import median
R=[json.loads(l) for l in open('graphs.jsonl')]
assert len(R)==420
for m in ('scan','cut','center','orbit','orbit-center'):
 for tag in ('model','zero','random'):
  V=[a for a in R if a[2]==m and (a[1]==tag or tag=='random' and a[1].isdigit())]
  print(m,tag,len(V),'yes@1,8,24,48',*[sum(a[3]=='yes' and len(a[-1])<=k for a in V) for k in (1,8,24,48)],'empty',sum(a[3]=='empty' for a in V),'checks',sum(len(a[-1]) for a in V),'ms',round(sum(a[-2] for a in V)/1000,1))
for a in R:
 if a[1:3]==['model','orbit-center']:print(tasks[a[0]],a[3:5],len(a[-1]))
print('seeds',list(map(sum,zip(*[json.loads(l)[3:] for l in open('seeds.jsonl')]))))
