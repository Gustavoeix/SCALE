import subprocess,json,urllib.parse,concurrent.futures
queries=["Multi-sequence linear shift register synthesis varying length","Learning with a restricted focus of attention eluder dimension","Eluder Dimension and the Sample Complexity of Optimistic Exploration","Exact learning of monotone Boolean functions from membership queries","Learning monotone Boolean functions Hansel chains","Graph of Thoughts Solving Elaborate Problems with Large Language Models","Time bounded Kolmogorov complexity Levin search","Proof complexity and the complexity of proof search","Query learning and optimal decision trees","Learning to prove theorems via interacting with proof assistants"]
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
