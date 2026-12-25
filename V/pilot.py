import json,random,time,urllib.request,itertools,sys
def ask(prompt,letters,seed):
 p='<|im_start|>user\n'+prompt+'<|im_end|>\n<|im_start|>assistant\n'
 params=dict(prompt=p,n_predict=1,temperature=0.8,seed=seed,cache_prompt=False,grammar='root ::= ['+letters+']')
 d=json.load(urllib.request.urlopen('http://127.0.0.1:8493/completion',json.dumps(params).encode()))
 assert d['content'] in letters and d['tokens_predicted']==1
 return d['content'],d['tokens_evaluated'],d['timings']
def trial(i):
 r=random.Random(i);m=r.randrange(1,9);n=r.randrange(1,9)
 rows=[(m,r.choice([-m,m]),0),(0,n,r.choice([-n,n]))]
 if i%2:rows.reverse()
 opts=list(itertools.product([1,-1],repeat=2));r.shuffle(opts)
 keys='ABCD'
 prompt=('Stocks change by ' if i<108 else 'A point moves by ')+str(rows[0])+' or '+str(rows[1])+'. Which stays constant? '+ ' '.join(f'{k}:x{a:+d}y{b:+d}z' for k,(a,b) in zip(keys,opts))+' Reply one letter.'
 def filter1(keys,row):
  x,y,z=row
  return ''.join(k for k in keys if x+opts['ABCD'.index(k)][0]*y+opts['ABCD'.index(k)][1]*z==0)
 arms=['base','hint','mask','example']
 if i in (100,101,108,109):arms+=['rep'+str(j) for j in range(1,10)]
 r.shuffle(arms)
 for arm in arms:
  start=time.perf_counter()
  good=filter1(keys,rows[0]) if arm in ('hint','mask') else keys
  q=prompt+(' First move leaves only '+good+'.' if arm=='hint' else ' Example: (1,1,0) preserves x-y+z.' if arm=='example' else '')
  a,t,stats=ask(q,good if arm=='mask' else keys,i*100+(int(arm[3:]) if arm.startswith('rep') else 0))
  truth=filter1(filter1(keys,rows[0]),rows[1])
  assert len(truth)==1
  print(json.dumps([i,arm,q,good,a,truth,t,time.perf_counter()-start,stats]),flush=True)
if __name__=='__main__':
 for i in (range(100,116) if sys.argv[1]=='test' else [2]):trial(i)
