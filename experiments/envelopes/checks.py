from fractions import Fraction as F
from random import Random
r=Random(83)
for k in range(1,33):
 for j in range(2*k+1):
  t=F(j,2*k)
  loss=(1-t)**2/2-sum(max(F(0),F(2*i+1,2*k)-t) for i in range(k))/k
  assert loss==F(j%2,8*k*k)
# finite envelopes with ties, exact rational inequalities
for trial in range(500):
 lines=[(r.randrange(-20,21),r.randrange(-12,13)) for _ in range(12)]
 def query(x):
  return min((a+b*x,b) for a,b in lines)
 nodes=sorted({0,32,*r.sample(range(1,32),4)})
 seen=[(i,*query(i)) for i in nodes]
 def H(x):return min(y+s*(x-i) for i,y,s in seen)
 sec=[]
 for l,h in zip(nodes,nodes[1:]):
  y,s=query(l);z,t=query(h);m=F(z-y,h-l)
  sec.append((l,y,m))
  for x in range(l,h+1):
   c=y+(x-l)*m
   assert c<=query(x)[0]<=H(x)
   assert H(x)-c==min((s-m)*(x-l),(m-t)*(h-x))
 for x in range(33):
  assert min(y+(x-i)*m for i,y,m in sec)==max(y+(x-i)*m for (i,y,m),h in zip(sec,nodes[1:]) if i<=x<=h)
 for eps in [F(1,8),1,4]:
  def adaptive(l,h):
   y,s=query(l);z,t=query(h)
   if (h-l)*(s-t)<=4*eps or h-l==1:
    for x in range(l,h+1):assert min(y+s*(x-l),z+t*(x-h))-query(x)[0]<=eps
    return 0
   b=(l+h)//2
   return 1+adaptive(l,b)+adaptive(b,h)
  cuts=adaptive(0,32)
  assert cuts**2<=16*32*(query(0)[1]-query(32)[1])/(4*eps)
print('OK: C1 K=1..32, S1/S2 500 envelopes, 1500 adaptive runs')
