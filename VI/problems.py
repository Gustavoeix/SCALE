"""Instance authoring. Only question, readings and index reach the inference client."""
import json,random
# Counting rules for the meter and independently written polynomial references.
items=[
('Find the area of a rectangle with sides n and n+3.',lambda n:n*(n+3),'n*n+3*n'),
('Find the volume of a cube of side n.',lambda n:n**3,'n*n*n'),
('Find the sum of integers from 1 through n.',lambda n:sum(range(1,n+1)),'n*(n+1)/2'),
('Count unordered pairs of distinct students among n students.',lambda n:sum(range(n)),'n*(n-1)/2'),
('Find the area of a triangle of base 2*n and height n.',lambda n:n*n,'n*n'),
('Find the volume of a box with sides n,n,2*n.',lambda n:2*n**3,'2*n*n*n'),
('Count all two-letter strings from n letters with repetition.',lambda n:n**2,'n*n'),
('Find the sum of the first n positive even integers.',lambda n:sum(2*j for j in range(1,n+1)),'n*(n+1)'),
('Find the area of a square of side 3*n.',lambda n:(3*n)**2,'9*n*n'),
('Count ordered triples of distinct symbols from n symbols.',lambda n:n*(n-1)*(n-2),'n*n*n-3*n*n+2*n'),
('Find the sum of squares from 1 through n.',lambda n:sum(j*j for j in range(1,n+1)),'n*(n+1)*(2*n+1)/6'),
('Count edges of a complete undirected simple graph on n vertices.',lambda n:sum(range(n)),'n*(n-1)/2'),
('Count all rectangles in an n by n grid of cells with sides on grid lines.',lambda n:sum(range(n+1))**2,'n*n*(n+1)*(n+1)/4'),
('Find the sum of cubes from 1 through n.',lambda n:sum(j**3 for j in range(1,n+1)),'n*n*(n+1)*(n+1)/4'),
('Count all subsets of size three in an n element set.',lambda n:sum(j*(j-1)//2 for j in range(n)),'n*(n-1)*(n-2)/6'),
('Find the squared distance from (0,0) to (n,2*n).',lambda n:n*n+(2*n)**2,'5*n*n'),
('Find the perimeter of a square of side n.',lambda n:4*n,'4*n'),
('Count odd numbers from 1 to 2*n inclusive.',lambda n:n,'n'),
('Find the distance traveled in n hours at speed 7.',lambda n:7*n,'7*n'),
('Count endpoints with multiplicity of n segments.',lambda n:2*n,'2*n')]
if __name__=='__main__':
 data=[]
 for i,(q,f,_) in enumerate(items):
  r=random.Random(4200+i);a,b=r.sample(range(1,10),2)
  data.append([i,q,[f(j)+a*j+b for j in [1,2]]])
 print(json.dumps(data,indent=1))
