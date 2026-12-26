from itertools import combinations
import ast,json,sys,tracemalloc
from ramsey import solve,tasks
for line in open('challenge.txt'):
 if not line.startswith('transfer'):continue
 _,n,a,b,D=line.split(' ',4);n,a,b=map(int,(n,a,b));D=set(ast.literal_eval(D))
 for red,k in [(True,a),(False,b)]:
  for subset in combinations(range(n),k):
   assert not all((min(j-i,n+i-j) in D)==red for i,j in combinations(subset,2))
 print('all subsets passed',n,a,b)
for i,p,w,*_ in map(json.loads,open('seeds.jsonl')):
 tracemalloc.start()
 y=solve(*tasks[i],int(w[::-1],2),'orbit-center')
 peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
 print('model orbit-center',i,y[0],peak)
