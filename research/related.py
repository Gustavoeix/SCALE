import subprocess,json,urllib.parse,concurrent.futures
queries=["Discrete residues and rational summability","Computing discrete residues of rational functions","Rational summation Abramov","Graph of thoughts","Minimum cycle bases algorithms","Shortest path queries vertex cover","A new look at Levin search","The Information in Propositional Proofs"]
def search(q):
 url='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',url]))
  return '## '+q+'\n\n'+'\n'.join('- '+i['title'][0]+' https://doi.org/'+i['DOI'] for i in d['message']['items'])
 except Exception as e:return q+' '+str(e)
with concurrent.futures.ThreadPoolExecutor(3) as pool:print('\n\n'.join(pool.map(search,queries)))
