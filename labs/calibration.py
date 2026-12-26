"""Check simultaneous dual witnesses by difference constraints. Exhaustive small audit."""
from itertools import combinations,permutations
def calibrate(n,edges,claims):
    arcs=[(a,b,w) for i,j,w in edges for a,b in [(i,j),(j,i)]]
    arcs.extend((b,a,-c) for a,b,c in claims)
    p=[0]*n
    for _ in range(n):
        change=False
        for u,v,w in arcs:
            if p[v]>p[u]+w:p[v]=p[u]+w;change=True
        if not change:
            assert all(abs(p[u]-p[v])<=w for u,v,w in edges)
            assert all(p[b]-p[a]==w for a,b,w in claims)
            return p
    return None
def audit():
    n=6;edges=[(i,(i+1)%n,1) for i in range(n)]
    def d(a,b):return min(abs(a-b),n-abs(a-b))
    goals=[(a,b,d(a,b)) for a,b in permutations(range(n),2)]
    count=ok=0;example=None
    for t in combinations(goals,3):
        valid=calibrate(n,edges,t) is not None
        independent=all(sum(d(a,t[j][1]) for (a,b,w),j in zip(t,order))>=sum(w for a,b,w in t) for order in permutations(range(3)))
        assert valid==independent
        count+=1;ok+=valid
        if not valid and all(calibrate(n,edges,p)!=None for p in combinations(t,2)):example=t
    print(count,ok,example)
    for m in (3,4,5,8):
        n=2*m;edges=[(i,(i+1)%n,2 if i%2==0 else 1) for i in range(n)]
        t=[(i,i+1,2) for i in range(0,n,2)]
        print(m,calibrate(n,edges,t),[calibrate(n,edges,s) is not None for s in combinations(t,m-1)])
    for m in range(3,21):
        n=2*m;edges=[(i,(i+1)%n,m if i%2==0 else m-1) for i in range(n)]
        t=[(i,i+1,m) for i in range(0,n,2)]
        assert calibrate(n,edges,t) is None
        assert all(calibrate(n,edges,s)!=None for s in combinations(t,m-1))
    print('corrected family verified through m=20')
if __name__=='__main__':audit()
