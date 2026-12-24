"""All coefficients rational. No fitting tolerance."""
import sympy as s
from functools import reduce
def relation(rows,ys,d):
 A=s.Matrix(len(rows),d,lambda i,j:rows[i][j])
 U=A.row_join(s.Matrix(len(rows),1,ys))
 R,p=U.rref()
 if d in p:return None
 c=[s.S.Zero]*d
 for i,k in enumerate(p):c[k]=R[i,d]
 assert A*s.Matrix(c)==U[:,d]
 return c,A.nullspace()
def prefix(seq,d):
 if min(map(len,seq))<d:return None
 rows=[];ys=[]
 for a in seq:
  for i in range(len(a)-d):rows.append(a[i:i+d]);ys.append(a[i+d])
 return relation(rows,ys,d)
def project(a,C,n):
 c,N=C;v=list(a[-len(c):]);out=[]
 for _ in range(n):
  if any(sum(x*y for x,y in zip(v,u)) for u in N):break
  val=sum(x*y for x,y in zip(v,c));out.append(val);v=v[1:]+[val]
 return out
def infer(seq,n,method):
 if method=='single' and len(seq)>1:return [infer([a],n,'joint')[0] for a in seq]
 if method=='difference':
  out=[]
  for a in seq:
   z=a[:];ends=[]
   while len(z)>1 and any(z):
    ends.append(z[-1]);z=[y-x for x,y in zip(z,z[1:])]
   if any(z) or not ends:out.append([]);continue
   pred=[]
   for _ in range(n):
    for i in reversed(range(len(ends)-1)):ends[i]+=ends[i+1]
    pred.append(ends[0])
   out.append(pred)
  return out
 if method=='leader':
  for a in seq:
   for d in range(1,min(len(a)//2,8)+1):
    t=prefix([a],d)
    if t and not t[1] and all(len(b)>=d and project(b[:d],t,len(b)-d)==b[d:] for b in seq):
     return [project(b,t,n) for b in seq]
  return [[] for a in seq]
 for d in range(1,min(8,min(map(len,seq))-1)+1):
  t=prefix(seq,d)
  if not t:continue
  if method=='free':t=(t[0],[])
  if method=='unique' and t[1]:break
  return [project(a,t,n) for a in seq]
 return [[] for a in seq]
def discover(X,F,g,cap=10):
 # Krylov space constructed from the requested output alone
 sub=dict(zip(X,F));Q=[];u=s.expand(g)
 for _ in range(cap+1):
  if s.total_degree(u,*X)>16:return None
  if Q:
   coeff=[s.Poly(z,*X,domain='QQ').as_dict() for z in Q+[u]]
   rows=[[a.get(k,0) for a in coeff] for k in sorted(set().union(*coeff))]
   sol=relation([r[:-1] for r in rows],[r[-1] for r in rows],len(Q))
   if sol:
    c=sol[0]
    # Independent substitution, not the xreplace used to generate candidates
    for j,z in enumerate(Q):
     expected=Q[j+1] if j+1<len(Q) else sum(a*b for a,b in zip(c,Q))
     assert s.expand(z.subs(sub,simultaneous=True)-expected)==0
    return Q,c
  Q.append(u)
  if len(Q)<=cap:u=s.expand(u.xreplace(sub))
 return None
def jump(c,n):
 # x^n modulo the discovered monic relation
 d=len(c)
 def mul(a,b):
  v=[0]*(2*d-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):v[i+j]+=x*y
  for i in range(2*d-2,d-1,-1):
   for j,x in enumerate(c):v[i-d+j]+=v[i]*x
  return v[:d]
 a=[1]+[0]*(d-1);b=([0,1]+[0]*(d-2)) if d>1 else c
 while n:
  if n%2:a=mul(a,b)
  n//=2
  if n:b=mul(b,b)
 return a
