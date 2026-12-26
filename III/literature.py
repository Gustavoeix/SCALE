import subprocess,json,urllib.parse,concurrent.futures
queries=['Constrained lumping of polynomial differential equations','Koopman invariant subspaces and finite linear representations','Multi-sequence linear shift register synthesis','Joint linear complexity of multisequences','The convergence rate of the sandwich algorithm for approximating convex functions','Optimal piecewise linear approximation of convex functions','Quantization convex order approximation call functions','Learning multiplicity tree automata','Learning nonlinear weighted automata','On the complexity of computing a term of a linearly recurrent sequence','Discovering nonlinear dynamics from data','Automatic generation of polynomial invariants']
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
