import json,time,statistics,tracemalloc,random,csv,sys
from core import *
data=json.load(open('oeis.json'))
def get(i):return data[str(i)].get('values',[])
def auto(S,n):
 # Pair candidates with a lower-order or identifiable common model.
 # Suppress conflicting transfers.
 pred=infer(S,n,'single')
 for i,a in enumerate(S):
  if len(pred[i])==n:continue
  choices=set()
  for j,b in enumerate(S):
   if i==j:continue
   t=infer([a,b],n,'joint')[0]
   if len(t)==n:choices.add(tuple(t))
  if len(choices)==1:pred[i]=list(choices.pop())
 return pred
def evaluate(S,L,n,m):
 seq=[v[:L] for v in S]
 return auto(seq,n) if m=='auto' else infer(seq,n,m)
w=csv.writer(sys.stdout);w.writerow('group L seed method size answered correct terms right us peak'.split())
def test(tag,ids,L,seed):
 n=6;r=random.Random(seed);S=[]
 for i in ids:
  a=get(i);start=r.randrange(4) if seed else 0
  if len(a)>=start+L+n:S.append(a[start:start+L+n])
 if not S:return
 r.shuffle(S)
 methods=['joint','single','difference','unique','free','leader','auto']
 r.shuffle(methods)
 for m in methods:
  ts=[]
  for _ in range(3):
   t=time.perf_counter_ns();out=evaluate(S,L,n,m);ts.append((time.perf_counter_ns()-t)/1000)
  tracemalloc.start();assert evaluate(S,L,n,m)==out
  peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
  w.writerow([tag,L,seed,m,len(S),sum(len(x)==n for x in out),sum(x==a[L:] for x,a in zip(out,S)),sum(map(len,out)),sum(x==y for p,a in zip(out,S) for x,y in zip(p,a[L:])),statistics.median(ts),peak])
groups={'lucas':[45,32,204],'poly':[290,217,326,578,292],'mixed':[45,129,40,41,108,290]}
for i in range(1,31,5):groups['blind'+str(i)]=list(range(i,i+5))
for tag,ids in groups.items():
 for L in (3,5,8,14):
  for seed in (0,73,211):test(tag,ids,L,seed)
