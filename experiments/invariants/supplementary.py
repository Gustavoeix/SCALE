import json,collections
A=list(map(json.loads,open('transfer.jsonl')))
assert len(A)==64
S=[a for a in A if a[1]=='score']
for j,names in enumerate([['base'],['hint'],['branch1','branch-1','tree'],['local0','local1']]):
 b=[a for a in A if a[1] in names]
 print(names,sum(a[2]==a[j+3] for a in S),len(b),sum(a[5] for a in b),round(sum(a[6] for a in b),3))
D={(a[0],a[1]):a for a in map(json.loads,open('test.jsonl'))}
for i in (100,101,108,109):
 votes=[D[i,'base'][4]]+[D[i,'rep'+str(j)][4] for j in range(1,10)]
 print(i,collections.Counter(votes).most_common(1)[0][0],D[i,'base'][5])
