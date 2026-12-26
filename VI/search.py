import subprocess,json,urllib.parse,concurrent.futures
queries=["circulant Ramsey graphs cyclic colorings","Ramsey Graphs and the Search for Counterexamples","Mathematical discoveries from program search with large language models","Symbolic Regression with a Language Model","Combinatorial Sketching for Finite Programs","Solving Quantitative Reasoning Problems with Language Models","Counterexample guided inductive synthesis","Learning to solve complex tasks by iterating amplification"]
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
