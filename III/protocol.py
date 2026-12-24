"""Offline blinded A-I trial generator and scorer. No inference or external transfers."""
import argparse,json,random,pathlib
p=argparse.ArgumentParser()
p.add_argument('action',choices=['prepare','score'])
p.add_argument('directory',type=pathlib.Path)
p.add_argument('--seed',type=int)
a=p.parse_args();d=a.directory
if a.action=='prepare':
 assert a.seed is not None
 d.mkdir(parents=True,exist_ok=False)
 rng=random.Random(a.seed);key={};requests=[]
 for i in range(24):
  x,y,z=[rng.randint(-20,20) for j in range(3)]
  n=rng.randint(200,5000);b=rng.choice([1,2,-1,3]);c=rng.randint(-4,4)
  question=f'Estado inicial ({x},{y},{z}). Repita (x,y,z) -> (x+1,y+({b})*x*x+({c}),z+y) simultaneamente {n} vezes. Determine o z final e justifique.'
  for j in range(n):x,y,z=x+1,y+b*x*x+c,z+y
  key[str(i)]=z
  for regime in ['equal','natural']:
   for arm in 'ABCDEFGHI':
    requests.append(dict(id=f'{i}-{arm}-{regime}',arm=arm,regime=regime,question=question,contexts=10 if arm=='I' else 1))
 rng.shuffle(requests)
 (d/'private.json').write_text(json.dumps(key))
 (d/'requests.jsonl').write_text(''.join(json.dumps(q)+'\n' for q in requests))
else:
 key=json.loads((d/'private.json').read_text())
 expected={q['id']:q for q in map(json.loads,(d/'requests.jsonl').read_text().splitlines())}
 stats={}
 for row in map(json.loads,(d/'results.jsonl').read_text().splitlines()):
  q=expected.pop(row['id']);k=q['arm'],q['regime']
  s=stats.setdefault(k,[0]*7);s[0]+=1
  s[1]+=int(row['answer']==key[row['id'].split('-')[0]] and row['proof_ok'] is True)
  for j,f in enumerate(['cost','calls','tokens','external_ms','strategies'],2):
   assert row[f]>=0;s[j]+=row[f]
 if expected:raise ValueError('Missing items, include failures')
 for k,s in sorted(stats.items()):print(k,s,'rate',s[1]/s[0],'cost/valid',s[2]/s[1] if s[1] else None)
