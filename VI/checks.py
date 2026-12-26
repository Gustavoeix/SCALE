import sys
from engine import *
from problems import items
import sympy as s
X=s.symbols('n')
for _,f,ref in items:
 assert all(ev(poly(ref),n)==f(n) for n in range(1,20))
for name in sys.argv[1:]:
 for d in map(json.loads,open(name)):
  # Check accepted arithmetic against a separate exact symbolic engine.
  z=poly(d['content'])
  if z is None:continue
  def calc(t):
   if isinstance(t,ast.Constant):return s.Integer(t.value)
   if isinstance(t,ast.Name):return X
   if isinstance(t,ast.UnaryOp):return -calc(t.operand)
   x,y=calc(t.left),calc(t.right)
   if isinstance(t.op,ast.Div):return x/y
   if isinstance(t.op,ast.Mult):return x*y
   if isinstance(t.op,ast.Sub):return x-y
   return x+y
  assert s.expand(calc(ast.parse(d['content'],mode='eval').body)-sum(v*X**j for j,v in enumerate(z)))==0
print('ok')
