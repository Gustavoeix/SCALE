import subprocess,json,urllib.parse,concurrent.futures
queries=["Nice polynomial maps","Algebraic Theory of Locally Nilpotent Derivations","Convex order and quantization approximation of probability measures","Computing the closest piecewise linear approximation to a convex function","The convergence rate of the sandwich algorithm for approximating convex functions"]
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
