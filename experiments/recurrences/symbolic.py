from core import *
import sys,csv,random,time,tracemalloc,statistics
x,y,z=s.symbols('x y z');X=(x,y,z)
def task(name,seed):
 F,g={
 'dev':((x+1,y+x*x,z),y),
 'valid':((y,x+y,z),x*y),
 'geo':((x-y,x+y,z**2+1),x*x+y*y),
 'sum4':((x+1,y+x**4,z*z),y),
 'pell':((3*x+4*y,2*x+3*y,z+x*x),x*x-2*y*y),
 'comb':((y,x+y,z+x),z*z),
 'escape':((x*x+y,y+1,z),x),
 'fraction':((x+y,y+1,z**2),x*y+2*x),
 'prob':(((x+2*y)/3,(2*x+y)/3,z+1),(x-y)**2)
 }[name]
 v=s.Matrix([1,2,0])
 if not seed:return F,g,tuple(v)
 r=random.Random(seed)
 M=s.eye(3)
 for _ in range(6):
  a,b=r.sample(range(3),2);M[a,:]+=r.choice([-2,-1,1,2])*M[b,:]
 h=s.Matrix([r.randint(-2,2) for i in X])
 inv=dict(zip(X,M.inv()*(s.Matrix(X)-h)))
 return tuple(s.expand(a.xreplace(inv)) for a in M*s.Matrix(F)+h),s.expand(g.xreplace(inv)),tuple(M*v+h)
def solve(name,seed,n,mode):
 F,g,v=task(name,seed)
 if mode=='iterate':
  # Symbolic term-by-term pullback. Safe cutoff avoids unbounded degree.
  for j in range(n):
   if s.total_degree(g,*X)>16:return None
   g=s.expand(g.xreplace(dict(zip(X,F))))
  return g.xreplace(dict(zip(X,v))),0
 if mode=='numeric':
  if name=='escape' or (name=='geo' and seed and n>12):return None
  if not seed and name=='geo':F=F[:2]+(z,)
  fn=s.lambdify(X,F,'math',cse=True)
  if name=='prob':return None
  v=tuple(map(int,v))
  for _ in range(n):v=fn(*v)
  return g.xreplace(dict(zip(X,v))),0
 t=discover(X,F,g,cap=4 if mode=='cap4' else 10)
 if not t:return None
 Q,c=t;u=[a.xreplace(dict(zip(X,v))) for a in Q]
 if mode=='step':
  for _ in range(n):u=u[1:]+[sum(a*b for a,b in zip(u,c))]
  return u[0],len(c)
 return sum(a*b for a,b in zip(jump(c,n),u)),len(c)
if __name__=='__main__':
 refs={}
 w=csv.writer(sys.stdout);w.writerow('case seed n mode rank us peak'.split())
 for name in sys.argv[1:]:
  for seed in (0,37,91):
   for n in (12,2000):
    for mode in (['jump','cap4','step','iterate','numeric'] if n==12 else ['jump','step','numeric']):
     if seed and name=='escape':continue
     if mode=='iterate' and name=='escape':continue
     ts=[]
     for _ in range(3):
      t=time.perf_counter_ns();out=solve(name,seed,n,mode);ts.append((time.perf_counter_ns()-t)/1000)
     tracemalloc.start();assert solve(name,seed,n,mode)==out
     peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
     if mode=='jump' and not seed:refs[n]=out
     if out:assert refs[n] and refs[n][0]==out[0],(name,seed,n,mode)
     w.writerow([name,seed,n,mode,out[1] if out else 'NA',statistics.median(ts),peak])
