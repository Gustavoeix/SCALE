from proof import *
for b in (2,3,5,8):
 w=[(a+3)**2-2 for a in range(b)]
 G,*_=solve(b,w,'rank')
 A,x,names,k=build(b,w)
 for wordlen in range(5):
  for word in product(range(b),repeat=wordlen):
   v=x;num=0
   for a in word:v=act(v,trans(A[a]));num=num*b+a
   def f(key):return v.get(names.index(key),0)
   assert f('N')==num and f('F')==sum(num//b**j for j in range(1,wordlen+1))
   assert f('T')==sum(w[a] for a in word)**2>=f('U')==sum(w[a]**2 for a in word)
   assert all(not dot(g,v) for g in G)
   for a in range(b):
    for j in range(b):
     assert f(('P',a,j))==sum(word[t]==a and word[u]==j for t in range(wordlen) for u in range(t+1,wordlen))
 print('base',b,'ok')
# Sign hypothesis matters
A,x,n,k=build(2,[-1,1]);v=act(act(x,trans(A[0])),trans(A[1]))
assert v.get(1,0)<v[2]
