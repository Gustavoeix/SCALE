"""Second-stage sampling. First samples already observed. No tuning."""
import urllib.request,time,json
from ramsey import tasks
for line in open('seeds.jsonl'):
 i,p,w,*_=json.loads(line)
 for j in range(1,10):
  start=time.perf_counter()
  req=dict(prompt=p,n_predict=24,seed=6610+i+100*j,temperature=.65,cache_prompt=False,grammar='root ::= '+' '.join(['[01]']*len(w)))
  d=json.load(urllib.request.urlopen('http://127.0.0.1:8493/completion',json.dumps(req).encode()))
  assert len(d['content'])==len(w)
  print(json.dumps([i,j,d['content'],d['tokens_evaluated'],d['tokens_predicted'],time.perf_counter()-start]),flush=True)
