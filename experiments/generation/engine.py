"""Compact expression grammar, exact polynomial arithmetic and opaque client."""
import ast,json,os,time,urllib.request
from fractions import Fraction as F
from math import comb
def poly(text):
 def walk(t):
  if isinstance(t,ast.Name) and t.id=='n':return [0,1]
  if isinstance(t,ast.Constant) and type(t.value)==int and 0<=t.value<=9999:return [t.value]
  if isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.USub):return [-x for x in walk(t.operand)]
  if not isinstance(t,ast.BinOp):raise ValueError
  a,b=walk(t.left),walk(t.right)
  if isinstance(t.op,ast.Mult):
   if len(a)+len(b)>14:raise ValueError
   z=[0]*(len(a)+len(b)-1)
   for i,x in enumerate(a):
    for j,y in enumerate(b):z[i+j]+=x*y
   return z
  if isinstance(t.op,ast.Div) and len(b)==1 and b[0]:return [F(x,b[0]) for x in a]
  if isinstance(t.op,(ast.Add,ast.Sub)):
   z=a+[0]*max(0,len(b)-len(a))
   for j,y in enumerate(b):z[j]+=y if isinstance(t.op,ast.Add) else -y
   return z
  raise ValueError
 try:
  p=walk(ast.parse(text.strip(),mode='eval').body)
  while len(p)>1 and p[-1]==0:p.pop()
  return tuple(map(F,p))
 except (ValueError,SyntaxError,OverflowError):return None
def ev(p,n):return sum(x*n**i for i,x in enumerate(p))
def complete(p,Y):
 if not p:return None
 # Unique affine residual from readings at 1,2
 r,t=[y-ev(p,i) for i,y in enumerate(Y,1)]
 z=list(p)+[0]*max(0,2-len(p));z[0]+=2*r-t;z[1]+=t-r
 while len(z)>1 and z[-1]==0:z.pop()
 return tuple(z)
def ask(prompt,seed,limit=20):
 msg='<|im_start|>user\n'+prompt+'<|im_end|>\n<|im_start|>assistant\nf(n) = '
 params=dict(prompt=msg,n_predict=limit,temperature=0.65,seed=seed,cache_prompt=False,grammar='root ::= expr\nexpr ::= atom ([+*/-] atom)*\natom ::= "n" | [0-9] [0-9]? | "(" expr ")"')
 url='http://127.0.0.1:'+os.getenv('PORT','8493')+'/completion'
 with urllib.request.urlopen(url,json.dumps(params).encode(),timeout=90) as h:d=json.load(h)
 return {k:d[k] for k in ('content','tokens_evaluated','tokens_predicted','timings')}
examples=[('square of side n','n*n'),('two different objects chosen without order','n*(n-1)/2'),('volume of a cube','n*n*n'),('sum from 1 to n','n*(n+1)/2')]
def prompt(q,Y,arm):
 s=f'{q} Add unknown a*n+b. Totals at n=1,2: {Y[0]},{Y[1]}. '
 tail='Use n,+,-,*,/ and parentheses. Formula only.'
 if arm=='retrieve':
  a,b=max(examples,key=lambda z:len(set(z[0].split())&set(q.lower().split())))
  s=f'Example before fees: {a} = {b}. '+s
 if arm=='example':s='Example: n squared with totals 4,9 gives n*n+2*n+1. '+s
 if arm=='core':return q+' Give the count as a formula. '+tail
 if arm=='normalize':s+=f'Linear interpolation: ({Y[1]-Y[0]})*n+({2*Y[0]-Y[1]}). '
 return s+'Give total as a formula. '+tail
