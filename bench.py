"""Integer DAG, nodes topologically sorted. Output is optimal cost and explicit path."""
import random,time,statistics,tracemalloc,csv,sys,platform
def instance(seed,n,mode):
 r=random.Random(seed)
 g=[[]]
 for j in range(1,401):
  row=[]
  for k in range(5):
   i=r.randrange(max(0,j-12),j)
   b=r.randrange(-20,21)
   a=r.randrange(1,1000)
   if mode=='stable': b=j-i
   if mode=='dense': i=j-1; a,b=((2*j-1,-2) if k else (0,0))
   row.append((i,a,b))
  g.append(row)
 return g
def solve(g,n,method):
 out=[None]*n
 count=0
 def oracle(x):
  nonlocal count
  count+=1
  d=[0]; pred=[None]
  for row in g[1:]:
   val,k=min((d[i]+a+b*x,k) for k,(i,a,b) in enumerate(row))
   d.append(val);pred.append(k)
  path=[]; j=len(g)-1; slope=0
  while j:
   k=pred[j];path.append(k);j,_,b=g[j][k];slope+=b
  # Independent Bellman certificate check, including all selected predecessors
  for v in range(1,len(g)):
   for k,(i,a,b) in enumerate(g[v]):
    z=d[i]+a+b*x-d[v]
    assert z>=0 and (k!=pred[v] or z==0)
  out[x]=(d[-1],tuple(path))
  return slope
 if method=='single':
  for x in range(n):oracle(x)
 elif method=='sweep':
  x=0
  while x<n:
   count+=1
   D=[(0,0)];P=[None];end=n-1
   for row in g[1:]:
    c=[(D[i][0]+a+D[i][1]*x+b*x,k,D[i][1]+b) for k,(i,a,b) in enumerate(row)]
    y,k,s=min(c);P.append(k);D.append((y-s*x,s))
    for z,h,t in c:
     assert z>=y
     if t<s:end=min(end,x+(z-y)//(s-t))
   p=[];v=len(g)-1
   while v:p.append(P[v]);v=g[v][P[v]][0]
   a,b=D[-1]
   for h in range(x,end+1):out[h]=(a+b*h,tuple(p))
   x=end+1
 else:
  slopes={}
  def rec(l,r):
   if l>r:return
   for i in (l,r):
    if out[i] is None:slopes[i]=oracle(i)
   if r-l<2:return
   y,p=out[l];z,q=out[r];s=slopes[l];t=slopes[r]
   if y+s*(r-l)==z:
    for h in range(l+1,r):out[h]=(y+s*(h-l),tuple(list(p)))
   else:
    m=(l+r)//2 if method=='bisect' else (z-t*r-y+s*l)//(s-t)
    m=max(l,min(r-1,m))
    rec(l,m);rec(m+1,r)
  rec(0,n-1)
 return out,count
def check(g,out):
 for x,(y,p) in enumerate(out):
  j=len(g)-1
  for k in p:j,a,b=g[j][k];y-=a+x*b
  assert j==y==0
if __name__=='__main__':
 print(platform.platform(),sys.version,file=sys.stderr)
 w=csv.writer(sys.stdout);w.writerow('mode n seed method calls median_ms peak_bytes'.split())
 for mode in ('stable','mixed','dense'):
  for n in (10,128):
   for seed in range(3):
    g=instance(seed,n,mode)
    for method in ('single','sweep','bisect','cross'):
     times=[]
     for _ in range(5):
      start=time.perf_counter_ns();out,count=solve(g,n,method);check(g,out)
      times.append((time.perf_counter_ns()-start)/1e6)
     if method=='single':ref=[y for y,p in out]
     assert ref==[y for y,p in out]
     tracemalloc.start();res=solve(g,n,method);check(g,res[0])
     peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
     w.writerow((mode,n,seed,method,count,round(statistics.median(times),3),peak))
