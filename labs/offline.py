"""Offline randomized trial design. Does not contact any model."""
import argparse,random,json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['prepare','score'])
p.add_argument('folder',type=Path)
p.add_argument('--seed',type=int)
a=p.parse_args();D=a.folder
arms='base search consistency best10 tree graph compression network information combined independent10'.split()
if a.mode=='prepare':
    assert a.seed is not None
    D.mkdir(exist_ok=False)
    r=random.Random(a.seed);keys={};jobs=[]
    for i in range(24):
        a,b,c,d=r.sample(range(1,25),4)
        if i%2:
            k=r.randint(2,6);l=k if i%4==1 else k+1
            problem=f'Is 1/(n+{a}) - 1/(n+{b})^{k} + 1/(n+{c})^{l} - 1/(n+{d}) the difference R(n)-R(n+1) of a rational function? Return 1 or 0 and prove.'
            keys[str(i)]=int(k==l)
        else:
            n=r.randint(50,500)
            problem=f'From (x,y)=({a},{b}) apply (x+1,y+{c}*x*x+{d}) simultaneously {n} times. Return final y with a proof for general horizon.'
            keys[str(i)]=b+sum(c*j*j+d for j in range(a,a+n))
        for arm in arms:
            for regime in ('natural','equal'):
                jobs.append(dict(id=f'{i}-{arm}-{regime}',task=problem,arm=arm,regime=regime))
    r.shuffle(jobs)
    (D/'private.json').write_text(json.dumps(keys))
    (D/'jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs))
else:
    keys=json.loads((D/'private.json').read_text())
    jobs={j['id']:j for j in map(json.loads,(D/'jobs.jsonl').read_text().splitlines())}
    scores={}
    for row in map(json.loads,(D/'responses.jsonl').read_text().splitlines()):
        j=jobs.pop(row['id']);s=scores.setdefault((j['arm'],j['regime']),[0]*7);s[0]+=1
        s[1]+=int(row['answer']==keys[j['id'].split('-')[0]] and row['proof_ok'] is True)
        for i,k in enumerate(['cost','calls','tokens_in','tokens_out','external_ms'],2):
            assert row[k]>=0;s[i]+=row[k]
    if jobs:raise ValueError('Include all failed attempts')
    for k,s in sorted(scores.items()):print(k,s,s[1]/s[0],s[2]/s[1] if s[1] else None)
