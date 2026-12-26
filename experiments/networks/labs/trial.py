from flow import solve
from random import Random
import csv,sys,time,tracemalloc,statistics
def generate(case,k,seed):
    r=Random(seed)
    def p(i):return (i,r.randrange(1,6*k+1))
    L=[]
    for i in range(1,k):
        if case!='cut' or i!=k//2:L.append((p(i),p(i+1)))
    for _ in range(2*k):
        i,j=r.sample(range(1,k+1),2)
        if case!='cut' or (i<=k//2)==(j<=k//2):L.append((p(i),p(j)))
    s=[p(1),p(2)];t=[p(i) for i in range(k//2+1,k+1)]
    G=[]
    for j in range(2*k):
        a,b=r.choice(s),r.choice(t)
        if case=='scattered':a,b=p(r.randrange(1,k//2+1)),p(r.randrange(k//2+1,k+1))
        if case=='local':a,b=(1,j+1),(1,j+2)
        if case!='local' and r.randrange(2):a,b=b,a
        G.append((a,b))
    return L,G
def trial(cases,seeds,sizes):
    w=csv.writer(sys.stdout);w.writerow('case k seed method solved cost compressed roots visits checks us peak'.split())
    for case in cases:
        for k in sizes:
            for seed in seeds:
                L,G=generate(case,k,seed)
                methods=['independent','left','both'];r=Random(seed)
                times={m:[] for m in methods};ref=None
                for _ in range(3):
                    r.shuffle(methods)
                    for m in methods:
                        t=time.perf_counter_ns();a=solve(L,G,m);times[m].append((time.perf_counter_ns()-t)/1000)
                        costs=[q[0] if q else None for q in a[0]]
                        if ref is None:ref=costs
                        assert ref==costs
                for m in methods:
                    tracemalloc.start();out,*stats=solve(L,G,m);peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
                    w.writerow([case,k,seed,m,sum(bool(q) for q in out),sum(q[0] for q in out if q),sum(len(q[1]) for q in out if q),*stats,statistics.median(times[m]),peak])
if __name__=='__main__':
    if sys.argv[1]=='dev':trial(['mixed'],[1],[6])
    else:trial(['mixed','scattered','local','cut'],[107,151,293,367,503],[12,36])
