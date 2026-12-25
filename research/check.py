import subprocess,json,urllib.parse,concurrent.futures
queries=["Information in propositional proofs and algorithmic proof search","Eluder Dimension and the Sample Complexity of Optimistic Exploration Russo Van Roy","A formal theory of inductive inference Solomonoff","Discrete residues and summability","Optimal transport old and new Villani","The Steiner problem in graphs"]
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
