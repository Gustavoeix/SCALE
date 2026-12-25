"""Hand-coded domain control, written with knowledge of benchmark questions.
Deliberately strong in-domain control, not a blind learning baseline."""
def keyword(q):
 q=q.lower()
 if 'sum' in q:
  if 'cubes' in q:return 'n*n*(n+1)*(n+1)/4'
  if 'squares' in q:return 'n*(n+1)*(2*n+1)/6'
  if 'even' in q:return 'n*(n+1)'
  return 'n*(n+1)/2'
 if 'volume' in q:return 'n*n*n'
 if 'triples' in q:return 'n*n*n'
 if 'subset' in q:return 'n*(n-1)*(n-2)/6'
 if 'unordered' in q or 'edges' in q:return 'n*(n-1)/2'
 if 'grid' in q:return 'n*n*(n+1)*(n+1)/4'
 if 'area' in q or 'squared' in q or 'strings' in q:return 'n*n'
 return '0'
