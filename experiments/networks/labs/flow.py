"""Exact rational summation on ports (denominator power, positive integer shift)."""
from collections import defaultdict,Counter
from heapq import heappush,heappop
def graph(lemmas,goals):
    adj=defaultdict(list); layers=defaultdict(set)
    for a,b in lemmas+goals:
        for k,t in (a,b):layers[k].add(t)
    def link(a,b,w,i):
        adj[a].append((b,w,i));adj[b].append((a,w,-i))
    for i,(a,b) in enumerate(lemmas,1):link(a,b,1,i)
    for k,T in layers.items():
        T=sorted(T)
        for a,b in zip(T,T[1:]):link((k,a),(k,b),b-a,0)
    return adj
def schedule(goals,method):
    if method=='independent':return [(a,[i]) for i,(a,b) in enumerate(goals)]
    if method=='left':
        D=defaultdict(list)
        for i,(a,b) in enumerate(goals):D[a].append(i)
        return list(D.items())
    D=defaultdict(set)
    for i,(a,b) in enumerate(goals):D[a].add(i);D[b].add(i)
    todo=[]
    while D:
        v=max(D,key=lambda u:len(D[u]))
        I=sorted(D[v]);todo.append((v,I))
        for i in I:
            for u in goals[i]:
                D[u].remove(i)
                if not D[u]:del D[u]
    return todo
def solve(L,G,method):
    A=graph(L,G);plan=schedule(G,method);out=[None]*len(G);visits=0;checks=0
    for root,I in plan:
        targets={i:(G[i][1] if root==G[i][0] else G[i][0]) for i in I}
        todo=set(targets.values());H=[(0,root)];d={};prev={};tent={root:0}
        while todo and H:
            w,u=heappop(H)
            if u in d:continue
            d[u]=w;todo.discard(u)
            if not todo:break
            for v,c,e in A[u]:
                if w+c<tent.get(v,float('inf')):
                    tent[v]=w+c;prev[v]=(u,e)
                    heappush(H,(w+c,v))
        visits+=len(d)
        # Recheck a truncated dual potential, or a closed component.
        limit=max(d.values())
        for u,du in d.items():
            for v,c,e in A[u]:
                assert abs(du-d.get(v,limit))<=c and (not todo or v in d)
                checks+=1
        for i,v in targets.items():
            if v not in d:continue
            cost=d[v];path=[]
            while v!=root:
                u,e=prev[v];path.append((u,v,e));v=u
            if root==G[i][0]:path.reverse()
            else:path=[(v,u,-e) for u,v,e in path]
            # Reconstruct and verify a literal lemma chain plus telescope intervals.
            cur=G[i][0];weight=0
            for a,b,e in path:
                assert cur==a
                if e:
                    assert (a,b)==(L[e-1] if e>0 else L[-e-1][::-1])
                    weight+=1
                else:
                    assert a[0]==b[0]
                    weight+=abs(b[1]-a[1])
                cur=b
            assert cur==G[i][1] and weight==cost
            out[i]=(cost,path)
    return out,len(plan),visits,checks
