import subprocess,json,urllib.parse,concurrent.futures
qs=['The convergence rate of the sandwich algorithm for approximating convex functions','Affine relationships among variables of a program','Inferring linear relationships among variables of a program','A randomized algorithm for checking equivalence of multiplicity tree automata','Optimal approximation of convex functions by piecewise linear functions','The power law of channel upgrading and the unknown-input case','A geometric approach to the data processing inequality for KL divergence','Learning invariants using decision trees and implication counterexamples','Quantization of probability distributions under norm based distortion measures']
def query(q):
 u='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':q,'rows':3})
 try:
  d=json.loads(subprocess.check_output(['curl','-Ls','--max-time','15',u]))
  return '## '+q+'\n\n'+'\n'.join('- %s %s %s'%(i.get('published',{}).get('date-parts',[[None]])[0][0],i.get('title',[''])[0],'https://doi.org/'+i['DOI']) for i in d['message']['items'])
 except Exception as e:return q+str(e)
with concurrent.futures.ThreadPoolExecutor(4) as pool:print('\n\n'.join(pool.map(query,qs)))
