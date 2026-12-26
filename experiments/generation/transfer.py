"""Compile witness shapes across moduli, including locally injective nonunits."""
from ramsey import *
def learn(n,a,b,bank,broad):
 C0,C=columns(n//2);S=C0;steps=0;new=[];size=0
 def block(red,U):
  nonlocal S,size
  k=a if red else b
  if len(U)!=k:return
  for u in range(1,n):
   if not broad and gcd(u,n)!=1:continue
   w={(i*u)%n for i in U}
   if len(w)!=k:continue
   h=mask(n,w);bad=C0
   while h:
    j=h&-h;h-=j;col=C[j.bit_length()-1]
    bad&=col if red else C0^col
   S&=C0^bad;size+=1
   if not S:return
 for red,U in bank:
  block(red,U)
  if not S:break
 while S and steps<48:
  x=choose(S,C,0,True);steps+=1
  U=None
  for red,k in [(True,a),(False,b)]:
   rows=[{j for j in range(i+1,n) if bool(mask(n,(i,j))&x)==red} for i in range(n)]
   def dfs(T,L):
    if len(T)==k:return T
    if len(L)<k-len(T):return None
    for j in sorted(L):
     p=dfs(T+[j],L&rows[j])
     if p:return p
   U=dfs([0],rows[0])
   if U:break
  if not U:
   assert independent(n,a,b,x)
   return 'yes',steps,size,new
  new.append((red,U));block(red,U)
  assert not (S>>x&1)
 return ('empty' if not S else 'open'),steps,size,new
if __name__=='__main__':
 bank=[];t=time.perf_counter()
 for task in tasks:
  _,_,_,new=learn(*task,[],False);bank.extend(new)
 print('compile_ms',1000*(time.perf_counter()-t),len(bank))
 for n in range(19,37):
  if n in {x[0] for x in tasks}:continue
  a,b=(3,7) if n<24 else (4,5) if n<33 else (5,5)
  for name,old,broad in [('cold',[],False),('local',[],True),('transfer',bank,True)]:
   t=time.perf_counter();state,j,c,_=learn(n,a,b,old,broad)
   print(n,a,b,name,state,j,c,round(1000*(time.perf_counter()-t),3))
