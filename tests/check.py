import sys
sys.path.insert(0,'labs')
from trial import generate
from flow import solve
from fractions import Fraction as Q
from math import inf
from itertools import product
for seed in range(10):
    L,G=generate(('mixed','cut','local','scattered')[seed%4],5,seed+1200)
    # Independent control expands all unit shifts, then uses all-pairs distances.
    V=set(a for pair in L+G for a in pair)
    W=set((k,j) for k,t in V for j in range(1,t+1))
    D={u:{u:0} for u in W}
    for (k,t) in W:
        if t>1:D[k,t][k,t-1]=D[k,t-1][k,t]=1
    for u,v in L:D[u][v]=D[v][u]=1
    for z in W:
        for i in list(D[z]):
            for j,b in D[z].items():
                D[i][j]=min(D[i].get(j,inf),D[i][z]+b)
    for (u,v),ans in zip(G,solve(L,G,'both')[0]):
        assert (ans[0] if ans else inf)==D[u].get(v,inf)
        if not ans:continue
        for n in (0,3):
            def h(a):return Q(1,(n+a[1])**a[0])
            value=0
            for a,b,e in ans[1]:
                if e:
                    x,y=L[abs(e)-1];value+=(h(x)-h(y))*(1 if e>0 else -1)
                else:
                    x,y=sorted([a[1],b[1]])
                    value+=(1 if x==a[1] else -1)*sum(h((a[0],j))-h((a[0],j+1)) for j in range(x,y))
            assert h(u)-h(v)==value
print('100 requests checked against expanded all-pairs control')
