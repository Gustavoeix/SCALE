import json,collections,statistics
R=[json.loads(l) for l in open('test.jsonl')]
assert len(R)==100
D={(x[0],x[1]):x for x in R}
def yes(x):return x[4]==x[5]
for arm in ['base','hint','example','mask']:
 A=[D[i,arm] for i in range(100,116)]
 print(arm,'correct',sum(map(yes,A)),'wins losses',sum(yes(a) and not yes(D[a[0],'base']) for a in A),sum(not yes(a) and yes(D[a[0],'base']) for a in A),'input',sum(a[6] for a in A),'seconds',round(sum(a[7] for a in A),3))
for i in [100,101,108,109]:
 A=[D[i,'base']]+[D[i,'rep'+str(j)] for j in range(1,10)]
 print(i,collections.Counter(a[4] for a in A),A[0][5],round(sum(a[7] for a in A),3))
print('total',sum(a[6] for a in R),sum(x[7] for x in R))
